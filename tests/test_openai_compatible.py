from __future__ import annotations

from types import SimpleNamespace

import pytest

from nav_ai.openai_compatible import (
    OpenAICompatibleConfig,
    OpenAICompatibleProvider,
    ProviderAdapterError,
)
from nav_ai.orchestration import AssistantTurn, ToolCall


class FakeCompletions:
    def __init__(self, response=None, error=None):
        self.response = response
        self.error = error
        self.kwargs = None

    def create(self, **kwargs):
        self.kwargs = kwargs
        if self.error:
            raise self.error
        return self.response


def response(content=None, tool_calls=None):
    message = SimpleNamespace(content=content, tool_calls=tool_calls or [])
    return SimpleNamespace(choices=[SimpleNamespace(message=message)])


def tool_call(call_id="call_1", name="search_nav_source_symbols", arguments='{"company":"demo","query":"Item"}'):
    return SimpleNamespace(
        id=call_id,
        function=SimpleNamespace(name=name, arguments=arguments),
    )


def provider_with(completions):
    client = SimpleNamespace(chat=SimpleNamespace(completions=completions))
    return OpenAICompatibleProvider(
        OpenAICompatibleConfig(api_key="test-secret", model="test-model"),
        client=client,
    )


def test_plain_text_response_and_chat_completions_request():
    completions = FakeCompletions(response("Hello"))
    provider = provider_with(completions)

    result = provider.complete([{"role": "user", "content": "Hi"}], [])

    assert result == AssistantTurn(content="Hello")
    assert completions.kwargs["model"] == "test-model"
    assert completions.kwargs["messages"] == [{"role": "user", "content": "Hi"}]
    assert "tools" not in completions.kwargs


def test_function_tools_and_assistant_tool_history_are_converted():
    completions = FakeCompletions(response(tool_calls=[tool_call()]))
    provider = provider_with(completions)
    tools = [{
        "name": "search_nav_source_symbols",
        "description": "Search NAV",
        "input_schema": {"type": "object", "properties": {"query": {"type": "string"}}},
    }]
    messages = [
        {"role": "assistant", "content": None, "tool_calls": [
            {"id": "prior", "name": "search_nav_source_symbols", "arguments": {"query": "Item"}}
        ]},
        {"role": "tool", "tool_call_id": "prior", "content": "{\"status\":\"success\"}"},
    ]

    result = provider.complete(messages, tools)

    assert result.tool_calls == (ToolCall("call_1", "search_nav_source_symbols", {"company": "demo", "query": "Item"}),)
    request = completions.kwargs
    assert request["tools"][0]["function"]["parameters"] == tools[0]["input_schema"]
    assert request["tool_choice"] == "auto"
    assert request["messages"][0]["tool_calls"][0]["function"]["arguments"] == '{"query":"Item"}'
    assert request["messages"][1]["tool_call_id"] == "prior"


def test_missing_credentials_and_model_are_reported(monkeypatch):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    monkeypatch.delenv("NAV_AI_MODEL", raising=False)
    with pytest.raises(ProviderAdapterError, match="OPENAI_API_KEY") as error:
        OpenAICompatibleConfig.from_env()
    assert error.value.code == "MISSING_CREDENTIALS"

    monkeypatch.setenv("OPENAI_API_KEY", "secret")
    with pytest.raises(ProviderAdapterError) as error:
        OpenAICompatibleConfig.from_env()
    assert error.value.code == "MISSING_MODEL"


def test_invalid_timeout_configuration_is_rejected(monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "secret")
    monkeypatch.setenv("NAV_AI_MODEL", "model")
    monkeypatch.setenv("NAV_AI_TIMEOUT", "0")
    with pytest.raises(ProviderAdapterError) as error:
        OpenAICompatibleConfig.from_env()
    assert error.value.code == "INVALID_CONFIGURATION"


def test_timeout_is_mapped_without_leaking_provider_exception_text():
    completions = FakeCompletions(error=TimeoutError("secret header content"))
    with pytest.raises(ProviderAdapterError) as error:
        provider_with(completions).complete([{"role": "user", "content": "Hi"}], [])
    assert error.value.code == "PROVIDER_TIMEOUT"
    assert "secret header" not in str(error.value)
    assert error.value.retryable is True


def test_http_status_errors_are_sanitized_and_classified():
    error = RuntimeError("sensitive provider detail")
    error.status_code = 429
    with pytest.raises(ProviderAdapterError) as captured:
        provider_with(FakeCompletions(error=error)).complete([], [])
    assert captured.value.code == "PROVIDER_REQUEST_FAILED"
    assert captured.value.retryable is True
    assert "sensitive" not in str(captured.value)


def test_malformed_tool_arguments_fail_closed():
    with pytest.raises(ProviderAdapterError) as error:
        provider_with(FakeCompletions(response(tool_calls=[tool_call(arguments="{bad")]))).complete([], [])
    assert error.value.code == "INVALID_TOOL_CALL"


def test_empty_provider_response_is_rejected():
    with pytest.raises(ProviderAdapterError) as error:
        provider_with(FakeCompletions(response(None))).complete([], [])
    assert error.value.code == "EMPTY_PROVIDER_RESPONSE"


def test_invalid_tool_schema_is_rejected_before_request():
    completions = FakeCompletions(response("unused"))
    with pytest.raises(ProviderAdapterError) as error:
        provider_with(completions).complete([], [{"name": "broken"}])
    assert error.value.code == "INVALID_TOOL_SCHEMA"
    assert completions.kwargs is None
