#!/usr/bin/env python3
"""Read-only Gemini -> real authenticated staging MCP probe.

Only non-sensitive, aggregated status and counts from real MCP responses are
sent to Gemini. No source excerpts, NAV identities, business names, hashes,
paths, or indexed records are sent to an external model. This is NOT an AQ
semantic benchmark and does not change production.
"""
from __future__ import annotations

import json
import os
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

from gemini_mcp_synthetic_smoke import generate

_ALLOWED = frozenset({"describe_datascrip_source_inventory", "search_nav_source_symbols"})
_DECLARATIONS = [
    {"name": "describe_datascrip_source_inventory",
     "description": "Check if an authenticated NAV MCP service offers an indexed source inventory. Response is sanitized to booleans.",
     "parameters": {"type": "OBJECT", "properties": {}}},
    {"name": "search_nav_source_symbols",
     "description": "Search a NAV source symbol index using a descriptive query. Tool output is sanitized to counts; no actual symbol names or source leave the MCP test.",
     "parameters": {"type": "OBJECT", "properties": {
         "query": {"type": "STRING", "description": "Short descriptive source search term"}},
         "required": ["query"]}},
]


def mcp_rpc(url: str, token: str, method: str, params: dict, rid: int) -> dict:
    body = json.dumps({"jsonrpc": "2.0", "id": rid,
                       "method": method, "params": params}).encode("utf-8")
    request = Request(url, body, method="POST", headers={
        "Authorization": "Bearer " + token,
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream"})
    try:
        with urlopen(request, timeout=35) as response:
            raw = response.read(2 * 1024 * 1024).decode("utf-8")
    except HTTPError as error:
        raise RuntimeError(f"Authenticated MCP endpoint returned HTTP {error.code}") from None
    except (URLError, TimeoutError):
        raise RuntimeError("Authenticated MCP endpoint unavailable") from None
    if raw.startswith("data:") or "\ndata:" in raw:
        lines = [line[5:].strip() for line in raw.splitlines()
                 if line.startswith("data:") and line[5:].strip() != "[DONE]"]
        if not lines:
            raise RuntimeError("MCP returned empty SSE")
        packet = json.loads(lines[-1])
    else:
        packet = json.loads(raw)
    if packet.get("error"):
        code = packet["error"].get("code")
        raise RuntimeError(f"MCP protocol returned error code {code}")
    return packet.get("result") or {}


def _unwrap(result: dict) -> dict:
    if result.get("isError"):
        raise RuntimeError("MCP tool returned isError")
    content = result.get("structuredContent")
    if isinstance(content, dict):
        return content
    for row in result.get("content", []):
        if isinstance(row, dict) and isinstance(row.get("text"), str):
            try:
                decoded = json.loads(row["text"])
            except ValueError:
                continue
            if isinstance(decoded, dict):
                return decoded
    return {}


def sanitize_tool_result(name: str, result: dict) -> dict:
    """Allowlist response fields. Never forward arbitrary tool-output strings."""
    data = _unwrap(result)
    body = data.get("result") if isinstance(data.get("result"), dict) else data
    status = data.get("status") or body.get("status")
    outcome = {"tool": name, "response_received": True,
               "success": status in ("success", "answered"),
               "runtime_verified": False, "original_source_sent": False}
    if name == "search_nav_source_symbols":
        # Counts are safe, but identities, paths, contents and hashes are not.
        counted = next((value for key, value in body.items()
                        if key in ("matches", "results", "symbols", "evidence")
                        and isinstance(value, list)), None)
        if counted is not None:
            outcome["returned_items_count"] = len(counted)
        outcome["has_results"] = bool(counted)
    return outcome


def run() -> dict:
    key = os.environ.get("GEMINI_API_KEY")
    token = os.environ.get("NAV_MCP_BEARER_TOKEN")
    url = os.environ.get("NAV_STAGING_MCP_URL",
                         "https://nav2015-agent-staging.up.railway.app/")
    if not key or not token:
        raise ValueError("Missing required GitHub Actions secret(s)")
    if url != "https://nav2015-agent-staging.up.railway.app/":
        raise ValueError("Only approved staging MCP endpoint is allowed")
    metadata = mcp_rpc(url, token, "tools/list", {}, 1)
    available = {row["name"] for row in metadata.get("tools", [])
                 if isinstance(row, dict) and isinstance(row.get("name"), str)}
    if not _ALLOWED.issubset(available):
        raise RuntimeError("Staging MCP does not advertise required probe tools")

    # Purposefully avoid sending real source records, discovered object names,
    # source snippets, provider tokens, path, or business values to Gemini.
    question = ("Gunakan tools NAV staging untuk mengecek apakah layanan dan "
                "pencarian simbol tersedia. Lakukan investigasi bebas memakai "
                "tools yang disediakan. Berikan hasil keterjangkauan saja; "
                "jangan menyimpulkan kebenaran bisnis atau eksekusi runtime.")
    history = [{"role": "user", "parts": [{"text": question}]}]
    call_receipts = []
    answer = ""
    for step in range(5):
        response = generate(history, key, declarations=_DECLARATIONS,
                            system_instruction=(
                                "You control tool selection and investigation. "
                                "Responses from staging MCP have been privacy-sanitized "
                                "into boolean statuses and counts. Do not infer "
                                "NAV business meaning or runtime activity from counts. "
                                "You may call tools iteratively or state uncertainty."))
        candidates = response.get("candidates") or []
        if not candidates:
            raise RuntimeError("Gemini produced no candidate response")
        parts = (candidates[0].get("content") or {}).get("parts") or []
        if not parts:
            raise RuntimeError("Gemini produced no response parts")
        history.append({"role": "model", "parts": parts})
        calls = [part["functionCall"] for part in parts if "functionCall" in part]
        if not calls:
            answer = "\n".join(part.get("text", "") for part in parts
                               if isinstance(part.get("text"), str))
            break
        responses = []
        for call in calls:
            name = call.get("name")
            args = call.get("args") or {}
            if name not in _ALLOWED or not isinstance(args, dict):
                raise RuntimeError("Gemini attempted unsupported MCP action")
            if name == "search_nav_source_symbols":
                query = args.get("query")
                if not isinstance(query, str) or len(query) > 100:
                    raise RuntimeError("Unsafe symbol query")
                navargs = {"company": "datascrip", "query": query,
                           "offset": 0, "limit": 5}
            else:
                if args:
                    raise RuntimeError("Inventory tool requires no arguments")
                navargs = {}
            raw = mcp_rpc(url, token, "tools/call", {
                "name": name, "arguments": navargs}, step * 10 + len(responses) + 2)
            sanitized = sanitize_tool_result(name, raw)
            call_receipts.append(sanitized)
            responses.append({"functionResponse": {
                "name": name, "response": {"result": sanitized}}})
        history.append({"role": "user", "parts": responses})
    else:
        raise RuntimeError("Gemini reached bounded investigation turn limit")
    if not call_receipts:
        raise RuntimeError("Gemini did not invoke real staging MCP")
    return {"status": "real_staging_mcp_read_only_invoked",
            "provider": "Gemini", "model": os.getenv("GEMINI_TEST_MODEL", ""),
            "tools_advertised_count": len(available),
            "tool_receipts": call_receipts,
            "gemini_answer": answer[:3000],
            "source_sent_to_external_provider": False,
            "mcp_tool_calls_real": True,
            "answer_semantic_accuracy_scored": False,
            "benchmark_status": "NOT_SCORED"}


if __name__ == "__main__":
    result = run()
    output = Path(os.environ.get("GEMINI_REAL_MCP_REPORT", "gemini-real-mcp-probe.json"))
    output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n",
                      encoding="utf-8")
    print(f"Gemini real MCP probe status={result['status']} "
          f"tools_called={len(result['tool_receipts'])} "
          f"source_sent=False semantic_scored=False")
