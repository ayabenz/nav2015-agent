"""Provider API/runtime diagnosis: no private response bodies and no fake success."""
from __future__ import annotations

import asyncio
import importlib.util
import io
import sys
from pathlib import Path
from urllib.error import HTTPError, URLError

import pytest

ROOT = Path(__file__).resolve().parents[1] / "scripts" / "workflows"
sys.path.insert(0, str(ROOT))
spec = importlib.util.spec_from_file_location(
    "gemini_mcp_synthetic_smoke", ROOT / "gemini_mcp_synthetic_smoke.py")
if "gemini_mcp_synthetic_smoke" in sys.modules:
    provider = sys.modules["gemini_mcp_synthetic_smoke"]
else:
    provider = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = provider
    spec.loader.exec_module(provider)

import aq_independent_synthetic_answer_benchmark as benchmark


def fail(status, retry_after="0"):
    return HTTPError(
        "https://provider.example/generateContent", status,
        "contains-secret-response", {"Retry-After": retry_after},
        io.BytesIO(b"SECRET-SOURCE-DO-NOT-PRINT"))


class Reply:
    def __enter__(self):
        return self

    def __exit__(self, *_):
        return False

    def read(self, *_):
        return b'{"candidates":[]}'


def test_rate_limited_http_failure_gets_explicit_bounded_nonsecret_receipt(monkeypatch):
    waits = []
    calls = []
    def request(_req, timeout):
        calls.append(timeout)
        raise fail(429)
    monkeypatch.setattr(provider, "urlopen", request)
    monkeypatch.setattr(provider.time, "sleep", waits.append)
    with pytest.raises(provider.GeminiTransportError) as raised:
        provider.generate([], "secret-key")
    assert raised.value.code == "GEMINI_RATE_LIMIT_EXHAUSTED"
    assert raised.value.http_status == 429
    assert raised.value.attempts == 5
    assert raised.value.retryable is True
    assert len(calls) == 5 and len(waits) == 4
    assert "SECRET" not in str(raised.value)


def test_transient_service_failure_recovers_without_scoring_as_error(monkeypatch):
    calls = []
    def request(_req, timeout):
        calls.append(timeout)
        if len(calls) == 1:
            raise fail(503)
        return Reply()
    monkeypatch.setattr(provider, "urlopen", request)
    monkeypatch.setattr(provider.time, "sleep", lambda *_: None)
    assert provider.generate([], "secret-key") == {"candidates": []}
    assert len(calls) == 2


def test_retry_after_invalid_or_too_large_is_bounded():
    assert provider._safe_retry_delay({"Retry-After": "8"}, 0) == 8
    assert provider._safe_retry_delay({"Retry-After": "500"}, 0) == 2
    assert provider._safe_retry_delay({"Retry-After": "not-a-delay"}, 2) == 8
    assert provider._safe_retry_delay(None, 8) == 16


def test_connection_failure_does_not_disappear_or_become_semantic_failure(monkeypatch):
    monkeypatch.setattr(provider, "urlopen", lambda *_a, **_k:
                        (_ for _ in ()).throw(URLError("socket failure")))
    monkeypatch.setattr(provider.time, "sleep", lambda *_: None)
    with pytest.raises(provider.GeminiTransportError) as raised:
        provider.generate([], "secret-key")
    assert raised.value.code == "GEMINI_CONNECTIVITY_EXHAUSTED"
    assert raised.value.attempts == 5


def test_benchmark_keeps_phase_and_reason_from_provider(monkeypatch):
    def fail_generate(*_a, **_kw):
        raise benchmark.GeminiTransportError(
            "GEMINI_RATE_LIMIT_EXHAUSTED", http_status=429, attempts=5,
            retryable=True)
    monkeypatch.setattr(benchmark, "generate", fail_generate)
    _, gold = benchmark.source_and_gold(1, benchmark.SCENARIOS[0])
    with pytest.raises(benchmark.BenchmarkStageError) as raised:
        asyncio.run(benchmark.investigate(None, gold, "secret-key"))
    assert raised.value.stage == "gemini_api"
    assert raised.value.reason == "GEMINI_RATE_LIMIT_EXHAUSTED"
    assert raised.value.status == 429
    assert raised.value.attempts == 5
    assert "secret" not in str(raised.value)


def test_existing_independent_gold_and_fail_closed_judgment_preserved():
    _, gold = benchmark.source_and_gold(1, benchmark.SCENARIOS[0])
    assert benchmark.grade(gold["expected"], gold["expected"])["fully_correct"]
    assert not benchmark.grade({}, gold["expected"])["fully_correct"]
