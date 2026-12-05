from __future__ import annotations

import pytest

from nav_ai.conversation import (
    ConversationError,
    ConversationManager,
    InMemoryConversationStore,
    SessionAlreadyExistsError,
    SessionNotFoundError,
)
from nav_ai.orchestration import AssistantTurn


class FakeProvider:
    def __init__(self, *turns):
        self.turns = list(turns)
        self.seen_messages = []

    def complete(self, messages, tools):
        self.seen_messages.append([dict(item) for item in messages])
        return self.turns.pop(0)


def test_create_session_generates_distinct_ids_and_keeps_system_prompt():
    manager = ConversationManager()
    first = manager.create_session(system_prompt="Answer with NAV evidence.")
    second = manager.create_session(system_prompt="Use a different context.")

    assert first != second
    assert manager.get_messages(first) == [
        {"role": "system", "content": "Answer with NAV evidence."}
    ]
    assert manager.get_messages(second) == [
        {"role": "system", "content": "Use a different context."}
    ]


def test_send_message_runs_orchestrator_and_persists_only_that_session():
    manager = ConversationManager()
    session_id = manager.create_session(system_prompt="NAV only.")
    provider = FakeProvider(AssistantTurn(content="The object is indexed."))

    result = manager.send_message(provider, session_id, "Show Codeunit 80")

    assert result.status == "success"
    assert provider.seen_messages[0] == [
        {"role": "system", "content": "NAV only."},
        {"role": "user", "content": "Show Codeunit 80"},
    ]
    assert manager.get_messages(session_id)[-2:] == [
        {"role": "user", "content": "Show Codeunit 80"},
        {"role": "assistant", "content": "The object is indexed."},
    ]


def test_sessions_do_not_share_history_or_system_context():
    manager = ConversationManager()
    first = manager.create_session(session_id="session-one", system_prompt="Company A.")
    second = manager.create_session(session_id="session-two", system_prompt="Company B.")
    provider_a = FakeProvider(AssistantTurn(content="A"))
    provider_b = FakeProvider(AssistantTurn(content="B"))

    manager.send_message(provider_a, first, "Question A")
    manager.send_message(provider_b, second, "Question B")

    assert all("Question B" not in str(m) for m in manager.get_messages(first))
    assert all("Question A" not in str(m) for m in manager.get_messages(second))
    assert provider_a.seen_messages[0][0]["content"] == "Company A."
    assert provider_b.seen_messages[0][0]["content"] == "Company B."


def test_reset_clears_turn_history_and_preserves_or_replaces_system_prompt():
    manager = ConversationManager()
    session_id = manager.create_session(system_prompt="Original rules.")
    manager.send_message(FakeProvider(AssistantTurn(content="Answer")), session_id, "Old question")

    manager.reset_session(session_id)
    assert manager.get_messages(session_id) == [
        {"role": "system", "content": "Original rules."}
    ]

    manager.send_message(FakeProvider(AssistantTurn(content="New answer")), session_id, "New question")
    manager.reset_session(session_id, system_prompt="New rules.")
    assert manager.get_messages(session_id) == [
        {"role": "system", "content": "New rules."}
    ]


def test_store_returns_defensive_copies():
    store = InMemoryConversationStore()
    manager = ConversationManager(store)
    session_id = manager.create_session()
    exposed = manager.get_messages(session_id)
    exposed.append({"role": "user", "content": "not persisted"})

    assert manager.get_messages(session_id) == []


def test_missing_duplicate_and_invalid_sessions_are_rejected():
    manager = ConversationManager()
    manager.create_session(session_id="existing")
    with pytest.raises(SessionAlreadyExistsError):
        manager.create_session(session_id="existing")
    with pytest.raises(SessionNotFoundError):
        manager.get_messages("missing")
    with pytest.raises(ConversationError, match="session_id"):
        manager.create_session(session_id="../unsafe")
    with pytest.raises(ConversationError, match="session_id"):
        manager.create_session(session_id="")
    with pytest.raises(ConversationError, match="must not be empty"):
        manager.send_message(FakeProvider(AssistantTurn(content="unused")), "existing", " ")


def test_failed_provider_turn_does_not_mutate_persisted_session():
    manager = ConversationManager()
    session_id = manager.create_session(system_prompt="Keep this.")
    before = manager.get_messages(session_id)
    provider = FakeProvider({"content": "not normalized"})

    with pytest.raises(TypeError, match="AssistantTurn"):
        manager.send_message(provider, session_id, "This must not persist")

    assert manager.get_messages(session_id) == before


def test_close_session_removes_only_selected_session():
    manager = ConversationManager()
    first = manager.create_session()
    second = manager.create_session()

    assert manager.close_session(first) is True
    assert manager.close_session(first) is False
    assert manager.get_messages(second) == []
    with pytest.raises(SessionNotFoundError):
        manager.get_messages(first)
