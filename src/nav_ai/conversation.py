"""Isolated conversation sessions for NAV Agent clients.

The default store is process-local and in-memory. Deployments that need durable
sessions can implement ConversationStore without changing orchestration or the
deterministic NAV Agent core.
"""
from __future__ import annotations

import copy
import re
import threading
import uuid
from typing import Any, Protocol

from .orchestration import ChatProvider, OrchestrationResult, run_turn


_SESSION_ID = re.compile(r"^[A-Za-z0-9_-]{1,128}$")


class ConversationError(ValueError):
    """Base exception for conversation/session operations."""


class SessionNotFoundError(ConversationError):
    """Raised when a requested session does not exist."""


class SessionAlreadyExistsError(ConversationError):
    """Raised when a caller attempts to reuse an existing session ID."""


class ConversationStore(Protocol):
    """Storage interface; implementations must isolate returned message data."""

    def create(self, session_id: str, messages: list[dict[str, Any]]) -> None: ...
    def read(self, session_id: str) -> list[dict[str, Any]] | None: ...
    def replace(self, session_id: str, messages: list[dict[str, Any]]) -> None: ...
    def delete(self, session_id: str) -> bool: ...


class InMemoryConversationStore:
    """Thread-safe process-local store suitable for development and tests."""

    def __init__(self) -> None:
        self._sessions: dict[str, list[dict[str, Any]]] = {}
        self._lock = threading.RLock()

    def create(self, session_id: str, messages: list[dict[str, Any]]) -> None:
        with self._lock:
            if session_id in self._sessions:
                raise SessionAlreadyExistsError(f"Session already exists: {session_id}")
            self._sessions[session_id] = copy.deepcopy(messages)

    def read(self, session_id: str) -> list[dict[str, Any]] | None:
        with self._lock:
            messages = self._sessions.get(session_id)
            return copy.deepcopy(messages) if messages is not None else None

    def replace(self, session_id: str, messages: list[dict[str, Any]]) -> None:
        with self._lock:
            if session_id not in self._sessions:
                raise SessionNotFoundError(f"Session not found: {session_id}")
            self._sessions[session_id] = copy.deepcopy(messages)

    def delete(self, session_id: str) -> bool:
        with self._lock:
            return self._sessions.pop(session_id, None) is not None


class ConversationManager:
    """Manage isolated sessions and execute turns through the shared orchestrator."""

    def __init__(self, store: ConversationStore | None = None) -> None:
        self.store = store or InMemoryConversationStore()
        self._locks_guard = threading.Lock()
        self._session_locks: dict[str, threading.RLock] = {}

    def _session_lock(self, session_id: str) -> threading.RLock:
        with self._locks_guard:
            return self._session_locks.setdefault(session_id, threading.RLock())

    @staticmethod
    def _validate_session_id(session_id: str) -> str:
        if not isinstance(session_id, str) or not _SESSION_ID.fullmatch(session_id):
            raise ConversationError(
                "session_id must contain 1-128 letters, digits, underscores, or hyphens."
            )
        return session_id

    def create_session(
        self,
        *,
        session_id: str | None = None,
        system_prompt: str | None = None,
    ) -> str:
        selected_id = self._validate_session_id(
            session_id if session_id is not None else uuid.uuid4().hex
        )
        messages: list[dict[str, Any]] = []
        if system_prompt is not None:
            if not system_prompt.strip():
                raise ConversationError("system_prompt must not be empty.")
            messages.append({"role": "system", "content": system_prompt.strip()})
        self.store.create(selected_id, messages)
        return selected_id

    def get_messages(self, session_id: str) -> list[dict[str, Any]]:
        selected_id = self._validate_session_id(session_id)
        messages = self.store.read(selected_id)
        if messages is None:
            raise SessionNotFoundError(f"Session not found: {selected_id}")
        return messages

    def reset_session(
        self,
        session_id: str,
        *,
        system_prompt: str | None = None,
    ) -> None:
        selected_id = self._validate_session_id(session_id)
        with self._session_lock(selected_id):
            current = self.get_messages(selected_id)
            if system_prompt is None:
                system = next((item for item in current if item.get("role") == "system"), None)
            else:
                if not system_prompt.strip():
                    raise ConversationError("system_prompt must not be empty.")
                system = {"role": "system", "content": system_prompt.strip()}
            self.store.replace(selected_id, [copy.deepcopy(system)] if system else [])

    def close_session(self, session_id: str) -> bool:
        selected_id = self._validate_session_id(session_id)
        with self._session_lock(selected_id):
            deleted = self.store.delete(selected_id)
            if deleted:
                with self._locks_guard:
                    self._session_locks.pop(selected_id, None)
            return deleted

    def send_message(
        self,
        provider: ChatProvider,
        session_id: str,
        content: str,
        *,
        max_tool_rounds: int = 4,
        max_tool_calls: int = 12,
    ) -> OrchestrationResult:
        selected_id = self._validate_session_id(session_id)
        if not isinstance(content, str) or not content.strip():
            raise ConversationError("Message content must not be empty.")
        with self._session_lock(selected_id):
            messages = self.get_messages(selected_id)
            messages.append({"role": "user", "content": content.strip()})
            result = run_turn(
                provider,
                messages,
                max_tool_rounds=max_tool_rounds,
                max_tool_calls=max_tool_calls,
            )
            self.store.replace(selected_id, result.messages)
            return result
