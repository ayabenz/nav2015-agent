# Provider-neutral AI orchestration

## Purpose

`nav_ai.orchestration` connects a conversational model adapter to the existing
NAV Agent Tool Contract. It has no OpenAI, Anthropic, or other provider SDK
dependency and does not read provider credentials.

```text
Chat client / application
        |
Provider adapter (provider API and credentials)
        |
        | normalized AssistantTurn
        v
nav_ai.orchestration
        |
        | allowlisted calls only
        v
nav_ai.agent_contract v1.1.0
        |
        v
Deterministic NAV Agent Core / persisted Candidate Results
        |
        v
Evidence-grounded response assembler
        |
        +--> cited source/index references
        +--> uncertainty and static/runtime boundary
```

The orchestration layer sequences tool calls requested by the model. Every
execution passes through `agent_contract.call_tool`; arbitrary Python
functions, shell commands, and write operations are not exposed.

## Provider adapter contract

Implement `ChatProvider.complete(messages, tools) -> AssistantTurn`.

- `messages` is a sequence of provider-neutral dictionaries containing
  `system`, `user`, `assistant`, and `tool` messages.
- `tools` is the versioned catalog returned by
  `agent_contract.list_tools()`, including JSON input schemas.
- Return `AssistantTurn(content=...)` for a user-facing answer.
- Return `AssistantTurn(tool_calls=(ToolCall(...), ...))` for tool requests.
- Translate provider-native messages and tool calls to/from this neutral
  representation inside the adapter. Provider-specific IDs and payloads stay
  inside the adapter.

Example adapter skeleton:

```python
from nav_ai.orchestration import AssistantTurn, ToolCall

class MyProviderAdapter:
    def complete(self, messages, tools) -> AssistantTurn:
        # Convert neutral messages and JSON schemas to the provider API.
        # Make the authenticated provider request.
        # Convert the response to AssistantTurn / ToolCall.
        ...
```

## OpenAI-compatible provider adapter

The optional adapter in `nav_ai.openai_compatible` implements the provider
protocol using Chat Completions function tools. It does not change the
deterministic Agent Core or the MCP server.

Install the SDK separately in the application environment:

```shell
pip install openai
```

Configure credentials and model selection outside source control:

```shell
export OPENAI_API_KEY="..."
export NAV_AI_MODEL="your-model-id"
# Optional for an OpenAI-compatible endpoint:
export NAV_AI_BASE_URL="https://provider.example/v1"
export NAV_AI_TIMEOUT="30"
```

Use it with the existing orchestrator:

```python
from nav_ai.openai_compatible import (
    OpenAICompatibleConfig,
    OpenAICompatibleProvider,
)
from nav_ai.orchestration import run_turn

provider = OpenAICompatibleProvider(OpenAICompatibleConfig.from_env())
result = run_turn(
    provider,
    [{"role": "user", "content": "Who calls Codeunit 80?"}],
)
print(result.answer)
```

The adapter disables SDK automatic retries to avoid replaying a turn that
could request tool execution. It maps provider timeouts, connection failures,
and status errors to sanitized `ProviderAdapterError` values; it never logs
credentials or returns raw provider exception text. Inject an SDK-compatible
client in tests to avoid network access. The endpoint must support the
Chat Completions `tools` / function-calling format; arbitrary API-compatible
branding does not guarantee that feature compatibility.

## Running a turn


```python
from nav_ai.orchestration import run_turn

result = run_turn(
    provider_adapter,
    [{"role": "user", "content": "Who calls Codeunit 80?"}],
    max_tool_rounds=4,
    max_tool_calls=12,
)
if result.status == "success":
    print(result.answer)
else:
    print(result.stop_reason, result.answer)
```

The `ConversationManager` adds explicit session lifecycle and context
isolation on top of the same orchestrator:

```python
from nav_ai.conversation import ConversationManager

conversations = ConversationManager()  # process-local in-memory store
session_id = conversations.create_session(system_prompt="Answer from NAV evidence.")
result = conversations.send_message(
    provider_adapter,
    session_id,
    "Who calls Codeunit 80?",
)
# Follow-up in this session retains its prior transcript.
follow_up = conversations.send_message(
    provider_adapter,
    session_id,
    "Which of those callers write to Table 36?",
)
conversations.reset_session(session_id)  # clears turns, preserves system prompt
conversations.close_session(session_id)
```

Each session has a separate transcript. Session operations are serialized per
session, returned messages are defensive copies, and reset clears prior turns.
The default store is process-local and non-durable; deployments requiring
cross-process persistence must supply an implementation of
`ConversationStore`. Context compaction and token-budget management remain
separate follow-up work.

## Evidence-grounded final responses

After one or more NAV tools execute, orchestration passes their normalized
envelopes to `nav_ai.grounded_response.build_grounded_response`. The returned
`OrchestrationResult.grounded_response` contains a status, deterministic
summary, evidence references (`E1`, `E2`, ...), provenance where available,
and explicit limitations. The user-facing `answer` is assembled from those
tool results; the model's unverified final draft is not returned as a NAV
conclusion.

- Source citations use the indexed source file and exact line/range when the
  deterministic tool resolved them.
- Dependency-graph evidence is cited as a static index node; no source line is
  invented when the graph does not provide one.
- Candidate Result responses cite the persisted manifest/report and retain
  source and analysis fingerprints.
- Empty evidence, tool errors, missing reports, incomplete candidates, and
  truncated traces fail closed or are marked with gaps.
- Every grounded NAV response explicitly distinguishes static/indexed evidence
  from runtime execution. Static evidence never proves that NAV executed a path.

This is deterministic evidence packaging, not semantic verification of an
arbitrary model-written paragraph. A future provider-facing answer composer
must preserve the supplied references and limitations; citation presence alone
must not be treated as proof that every generated sentence is correct.

## Safety and limits

- Only tools declared by the stable Agent Tool Contract can execute.
- Contract validation and normalized execution-error envelopes are retained.
- Tool execution inherits the contract's current read-only behavior.
- Defaults: four tool-call rounds and twelve tool calls per user turn.
- Reaching a limit returns an explicit `incomplete` result, not a completed
  answer.
- The input transcript is copied and not mutated.
- The provider adapter owns authentication, API retries, provider-specific
  schema conversion, timeout policy, and secure credential handling.
- Model output is untrusted; tool names and arguments are validated at the
  Agent Tool Contract boundary before dispatch.

## Current scope and next work

This is the provider integration seam and bounded tool-loop engine, not a
ready-made connection to a hosted model. Multi-turn sessions and deterministic
evidence-grounded response assembly are implemented. Next Stage 4 work is to
implement at least one concrete provider adapter, then evaluate semantic
claim-to-evidence support and end-to-end conversations. Provider SDKs must stay
optional and must not become dependencies of the deterministic core.
