"""OpenAI-compatible Chat Completions adapter for the NAV Agent orchestrator.

The OpenAI SDK is optional. This module only translates provider messages and
function tools; execution remains owned by nav_ai.orchestration and the stable
Agent Tool Contract.
"""
from __future__ import annotations

import json
import os
from dataclasses import dataclass
from typing import Any, Mapping, Sequence

from .orchestration import AssistantTurn, ToolCall


class ProviderAdapterError(RuntimeError):
    """Sanitized provider failure with a stable machine-readable code."""

    def __init__(self, code: str, message: str, *, retryable: bool = False):
        super().__init__(message)
        self.code = code
        self.retryable = retryable


@dataclass(frozen=True)
class OpenAICompatibleConfig:
    api_key: str
    model: str
    base_url: str | None = None
    timeout: float = 30.0

    @classmethod
    def from_env(cls) -> "OpenAICompatibleConfig":
        api_key = os.environ.get("OPENAI_API_KEY", "").strip()
        model = os.environ.get("NAV_AI_MODEL", "").strip()
        if not api_key:
            raise ProviderAdapterError(
                "MISSING_CREDENTIALS",
                "Set OPENAI_API_KEY before creating the OpenAI-compatible adapter.",
            )
        if not model:
            raise ProviderAdapterError(
                "MISSING_MODEL",
                "Set NAV_AI_MODEL to the model identifier supported by the provider.",
            )
        base_url = os.environ.get("NAV_AI_BASE_URL", "").strip() or None
        raw_timeout = os.environ.get("NAV_AI_TIMEOUT", "30").strip()
        try:
            timeout = float(raw_timeout)
        except ValueError as exc:
            raise ProviderAdapterError("INVALID_CONFIGURATION", "NAV_AI_TIMEOUT must be a positive number.") from exc
        if timeout <= 0:
            raise ProviderAdapterError("INVALID_CONFIGURATION", "NAV_AI_TIMEOUT must be a positive number.")
        return cls(api_key=api_key, model=model, base_url=base_url, timeout=timeout)


class OpenAICompatibleProvider:
    """Translate the provider-neutral ChatProvider protocol to Chat Completions.

    Pass an SDK-compatible client to enable deterministic tests or custom
    transports. If omitted, the optional 'openai' package is imported lazily.
    Automatic SDK retries are disabled to avoid repeating a turn that may
    request tool execution.
    """

    def __init__(self, config: OpenAICompatibleConfig, *, client: Any | None = None):
        self.config = config
        if client is None:
            try:
                from openai import OpenAI
            except ImportError as exc:
                raise ProviderAdapterError(
                    "MISSING_DEPENDENCY",
                    "Install the optional SDK with: pip install 'nav2015-agent[openai]'",
                ) from exc
            options: dict[str, Any] = {
                "api_key": config.api_key,
                "timeout": config.timeout,
                "max_retries": 0,
            }
            if config.base_url:
                options["base_url"] = config.base_url
            client = OpenAI(**options)
        self._client = client

    @staticmethod
    def _messages(messages: Sequence[Mapping[str, Any]]) -> list[dict[str, Any]]:
        converted: list[dict[str, Any]] = []
        for message in messages:
            role = message.get("role")
            if role not in {"system", "user", "assistant", "tool"}:
                raise ProviderAdapterError("INVALID_MESSAGE", "Message role is not supported.")
            item: dict[str, Any] = {"role": role}
            if role == "tool":
                call_id = message.get("tool_call_id")
                if not isinstance(call_id, str) or not call_id:
                    raise ProviderAdapterError("INVALID_MESSAGE", "Tool messages require a tool_call_id.")
                item["tool_call_id"] = call_id
                item["content"] = str(message.get("content") or "")
            else:
                content = message.get("content")
                if content is not None and not isinstance(content, str):
                    raise ProviderAdapterError("INVALID_MESSAGE", "Message content must be text or null.")
                item["content"] = content
                if role == "assistant" and message.get("tool_calls"):
                    calls = []
                    for call in message["tool_calls"]:
                        arguments = call.get("arguments", {})
                        if isinstance(arguments, str):
                            try:
                                json.loads(arguments)
                            except json.JSONDecodeError as exc:
                                raise ProviderAdapterError("INVALID_MESSAGE", "Assistant tool arguments must be valid JSON.") from exc
                            argument_text = arguments
                        else:
                            argument_text = json.dumps(arguments, ensure_ascii=False, separators=(",", ":"))
                        calls.append({
                            "id": call["id"],
                            "type": "function",
                            "function": {"name": call["name"], "arguments": argument_text},
                        })
                    item["tool_calls"] = calls
            converted.append(item)
        return converted

    @staticmethod
    def _tools(tools: Sequence[Mapping[str, Any]]) -> list[dict[str, Any]]:
        converted = []
        for tool in tools:
            name = tool.get("name")
            schema = tool.get("input_schema")
            if not isinstance(name, str) or not isinstance(schema, dict):
                raise ProviderAdapterError("INVALID_TOOL_SCHEMA", "Each NAV tool requires a name and input_schema.")
            converted.append({
                "type": "function",
                "function": {
                    "name": name,
                    "description": str(tool.get("description") or ""),
                    "parameters": schema,
                },
            })
        return converted

    def complete(
        self,
        messages: Sequence[Mapping[str, Any]],
        tools: Sequence[Mapping[str, Any]],
    ) -> AssistantTurn:
        request: dict[str, Any] = {
            "model": self.config.model,
            "messages": self._messages(messages),
        }
        if tools:
            request["tools"] = self._tools(tools)
            request["tool_choice"] = "auto"
        try:
            response = self._client.chat.completions.create(**request)
        except Exception as exc:
            # Avoid returning provider exception text: it may contain request
            # metadata. Never include credentials or raw headers in the error.
            name = type(exc).__name__.casefold()
            if "timeout" in name:
                raise ProviderAdapterError("PROVIDER_TIMEOUT", "The model provider request timed out.", retryable=True) from exc
            if "connection" in name:
                raise ProviderAdapterError("PROVIDER_CONNECTION", "Could not connect to the model provider.", retryable=True) from exc
            status = getattr(exc, "status_code", None)
            retryable = status == 429 or (isinstance(status, int) and status >= 500)
            raise ProviderAdapterError(
                "PROVIDER_REQUEST_FAILED",
                f"The model provider rejected or failed the request (status={status if isinstance(status, int) else 'unknown'}).",
                retryable=retryable,
            ) from exc

        try:
            choice = response.choices[0]
            message = choice.message
        except (AttributeError, IndexError, TypeError) as exc:
            raise ProviderAdapterError("INVALID_PROVIDER_RESPONSE", "The model provider returned no usable choice.") from exc

        calls = []
        for call in (getattr(message, "tool_calls", None) or []):
            try:
                raw_arguments = call.function.arguments
                arguments = json.loads(raw_arguments)
                if not isinstance(arguments, dict):
                    raise ValueError("tool arguments must be an object")
                calls.append(ToolCall(
                    id=call.id,
                    name=call.function.name,
                    arguments=arguments,
                ))
            except (AttributeError, TypeError, ValueError, json.JSONDecodeError) as exc:
                raise ProviderAdapterError("INVALID_TOOL_CALL", "The provider returned malformed function arguments.") from exc

        content = getattr(message, "content", None)
        if content is not None and not isinstance(content, str):
            raise ProviderAdapterError("INVALID_PROVIDER_RESPONSE", "The provider returned non-text message content.")
        if not calls and content is None:
            raise ProviderAdapterError("EMPTY_PROVIDER_RESPONSE", "The provider returned neither text nor tool calls.")
        return AssistantTurn(content=content, tool_calls=tuple(calls))
