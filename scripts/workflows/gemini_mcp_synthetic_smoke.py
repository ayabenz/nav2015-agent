#!/usr/bin/env python3
"""Opt-in Gemini function-calling smoke with *synthetic* NAV evidence.

No Datascrip source, private SQLite, production MCP URL, or authentication
token is sent to an external provider. This validates provider-tool protocol
only; it MUST NOT be counted as MCP Answer Quality or a holdout test.
"""
from __future__ import annotations

import json
import os
import sys
import time
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

API = "https://generativelanguage.googleapis.com/v1beta/models/"
MODEL = os.environ.get("GEMINI_TEST_MODEL", "gemini-3.5-flash-lite")
MODEL_ALLOWED = set("abcdefghijklmnopqrstuvwxyz0123456789-_.")
QUESTION = (
    "Pada source NAV sintetis, apa kondisi yang menyebabkan CheckDocument "
    "menolak dokumen? Cari procedure terkait dan periksa source aslinya. "
    "Bedakan syarat statis dari hasil runtime."
)
SOURCE = (
    "PROCEDURE CheckDocument();\n"
    "BEGIN\n"
    "  IF Quantity = 0 THEN\n"
    "    ERROR('Quantity must not be zero');\n"
    "END;"
)
SHA = "a" * 64  # Placeholder: marked synthetic, NOT a source attestation.
DECLARATIONS = [
    {"name": "search_nav_source_symbols",
     "description": "Find indexed NAV object and procedure identity candidates by query.",
     "parameters": {"type": "OBJECT", "properties": {
         "query": {"type": "STRING", "description": "Descriptive search query"}},
         "required": ["query"]}},
    {"name": "read_nav_procedure_cal_source",
     "description": "Read original C/AL procedure source by canonical target identity.",
     "parameters": {"type": "OBJECT", "properties": {
         "target": {"type": "STRING", "description": "Exact NAV Object.Procedure"}},
         "required": ["target"]}},
]


def synthetic_tool(name: str, args: dict) -> dict:
    """Synthetic provider adapter; these are NOT calls to a running NAV MCP."""
    if name == "search_nav_source_symbols":
        if not isinstance(args.get("query"), str):
            raise ValueError("search requires a string query")
        return {"status": "success", "matches": [
            {"target": "Codeunit 70123.CheckDocument",
             "identity_status": "synthetic_fixture", "runtime_verified": False}]}
    if name == "read_nav_procedure_cal_source":
        if args.get("target") not in ("Codeunit 70123.CheckDocument",
                                      "Codeunit70123.CheckDocument"):
            return {"status": "error", "error": "synthetic_target_not_found"}
        return {"status": "success", "target": "Codeunit 70123.CheckDocument",
                "source": SOURCE, "source_sha256": SHA,
                "provenance": "synthetic_fixture_not_original_source",
                "runtime_verified": False}
    raise ValueError("undeclared tool")


class GeminiTransportError(RuntimeError):
    """Source-free, non-secret Gemini failure receipt for offline diagnosis."""

    def __init__(self, code: str, *, http_status: int | None = None,
                 attempts: int = 1, retryable: bool = False):
        self.code = code
        self.http_status = http_status
        self.attempts = attempts
        self.retryable = retryable
        super().__init__(code)


def _safe_retry_delay(response_headers, attempt: int) -> float:
    """Respect numeric Retry-After, but never hold a runner indefinitely."""
    raw = (response_headers.get("Retry-After")
           if response_headers is not None else None)
    try:
        seconds = float(raw)
        if not (0 <= seconds <= 45):
            raise ValueError("invalid header")
        return seconds
    except (ValueError, TypeError):
        return min(2.0 * (2 ** attempt), 16.0)


def generate(contents: list, api_key: str, *, declarations: list | None = None,
             system_instruction: str | None = None,
             tool_config: dict | None = None) -> dict:
    if not MODEL or any(c not in MODEL_ALLOWED for c in MODEL) or len(MODEL) > 90:
        raise ValueError("invalid GEMINI_TEST_MODEL")
    instruction = (system_instruction if system_instruction is not None else
                   "You investigate NAV using tools freely. Treat evidence as "
                   "static. Never claim runtime execution from source alone. "
                   "This exercise uses explicitly synthetic evidence.")
    payload = {"contents": contents,
               "systemInstruction": {"parts": [{"text": instruction}]},
               "tools": [{"functionDeclarations": (
                   DECLARATIONS if declarations is None else declarations)}],
               "generationConfig": {"temperature": 0, "maxOutputTokens": 1400}}
    if tool_config is not None:
        payload["toolConfig"] = tool_config
    request = Request(API + MODEL + ":generateContent",
                      data=json.dumps(payload).encode("utf-8"),
                      headers={"Content-Type": "application/json",
                               "x-goog-api-key": api_key},
                      method="POST")
    max_attempts = 5
    for attempt in range(max_attempts):
        try:
            with urlopen(request, timeout=22) as response:
                return json.load(response)
        except HTTPError as error:
            # Never read/print provider response bodies: they can reflect
            # proprietary prompts. Status + bounded retry count are sufficient
            # to distinguish quota pressure from semantic/tool failures.
            retryable = error.code in (429, 500, 502, 503, 504)
            if retryable and attempt + 1 < max_attempts:
                time.sleep(_safe_retry_delay(error.headers, attempt))
                continue
            code = ("GEMINI_RATE_LIMIT_EXHAUSTED" if error.code == 429
                    else "GEMINI_TRANSIENT_HTTP_EXHAUSTED" if retryable
                    else "GEMINI_HTTP_REJECTED")
            raise GeminiTransportError(
                code, http_status=error.code, attempts=attempt + 1,
                retryable=retryable) from None
        except (URLError, TimeoutError):
            if attempt + 1 < max_attempts:
                time.sleep(_safe_retry_delay(None, attempt))
                continue
            raise GeminiTransportError(
                "GEMINI_CONNECTIVITY_EXHAUSTED",
                attempts=attempt + 1, retryable=True) from None
    raise GeminiTransportError(
        "GEMINI_RETRIES_EXHAUSTED", attempts=max_attempts,
        retryable=True)


def run() -> dict:
    key = os.environ.get("GEMINI_API_KEY", "")
    if not key:
        raise ValueError("GEMINI_API_KEY GitHub secret is missing or empty")
    contents = [{"role": "user", "parts": [{"text": QUESTION}]}]
    calls = []
    answer = ""
    for _ in range(6):
        response = generate(contents, key)
        candidates = response.get("candidates") or []
        if not candidates:
            raise RuntimeError("Gemini returned no candidates")
        content = candidates[0].get("content") or {}
        parts = content.get("parts") or []
        if not parts:
            raise RuntimeError("Gemini returned no response parts")
        contents.append({"role": "model", "parts": parts})
        function_parts = [part["functionCall"] for part in parts
                          if isinstance(part, dict) and "functionCall" in part]
        if not function_parts:
            answer = "\n".join(str(part.get("text", "")) for part in parts)
            break
        response_parts = []
        for call in function_parts:
            name = call.get("name")
            args = call.get("args") or {}
            if name not in {entry["name"] for entry in DECLARATIONS}:
                raise RuntimeError("Gemini attempted an undeclared tool")
            if not isinstance(args, dict):
                raise RuntimeError("Gemini supplied malformed tool arguments")
            tool_output = synthetic_tool(name, args)
            calls.append({"name": name, "status": tool_output["status"]})
            response_parts.append({"functionResponse": {
                "name": name, "response": {"result": tool_output}}})
        contents.append({"role": "user", "parts": response_parts})
    else:
        raise RuntimeError("Gemini exceeded tool-call turn limit")

    seen = {row["name"] for row in calls if row["status"] == "success"}
    correct = (seen == {entry["name"] for entry in DECLARATIONS}
               and "quantity" in answer.casefold()
               and ("0" in answer or "nol" in answer.casefold())
               and "runtime" in answer.casefold())
    return {"kind": "provider_function_call_synthetic_smoke",
            "source_kind": "synthetic_only",
            "model": MODEL, "question": QUESTION,
            "tool_calls": calls, "answer": answer,
            "expected_static_condition": "Quantity = 0 -> ERROR",
            "synthetic_assertions_passed": correct,
            "real_mcp_invoked": False,
            "original_datascrip_source_used": False,
            "independent_nav_semantic_accuracy_scored": False}


def diagnose() -> None:
    """Small authenticated model metadata probe; never print credentials."""
    key = os.environ.get("GEMINI_API_KEY", "")
    if not key:
        raise ValueError("GEMINI_API_KEY GitHub secret is missing or empty")
    request = Request(API + MODEL, headers={"x-goog-api-key": key})
    try:
        with urlopen(request, timeout=12) as response:
            payload = json.load(response)
    except HTTPError as error:
        raise RuntimeError(f"Gemini model metadata request HTTP {error.code}") from None
    except (URLError, TimeoutError) as error:
        raise RuntimeError("Gemini model metadata endpoint connectivity failed") from None
    supported = payload.get("supportedGenerationMethods") or []
    print(f"Gemini model metadata reachable: model={MODEL} "
          f"generateContent_supported={'generateContent' in supported}")
    if "generateContent" not in supported:
        raise RuntimeError("Requested Gemini model does not advertise generateContent")


def main() -> None:
    output = Path(os.environ.get("GEMINI_SMOKE_REPORT", "gemini-smoke-report.json"))
    result = run()
    output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n",
                      encoding="utf-8")
    print(f"Gemini synthetic protocol: model={result['model']} "
          f"tool_calls={len(result['tool_calls'])} "
          f"passed={result['synthetic_assertions_passed']}")
    if not result["synthetic_assertions_passed"]:
        raise SystemExit("Gemini synthetic protocol assertion failed; inspect report artifact")


if __name__ == "__main__":
    if sys.argv[1:] == ["--diagnose"]:
        diagnose()
    else:
        main()
