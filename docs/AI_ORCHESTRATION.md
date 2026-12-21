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
        +--> Agent 1 — Code Intelligence
        |        |
        |        +--> stable Agent Tool Contract
        |
        +--> Agent 3 — Debugging Agent
        |        |
        |        +--> Code Intelligence evidence
        |
        +--> persisted Candidate Result read tools
                 |
                 v
        Shared NAV Knowledge Base
        |
        v
Evidence-grounded response assembler
        |
        +--> cited source/index references
        +--> uncertainty and static/runtime boundary
```

The orchestration layer exposes two specialist-selection tools to the model:
`delegate_nav_source_analysis` and `delegate_nav_issue_diagnosis`. The selected task is
validated and dispatched through the deterministic Agent Registry and
Multi-Agent Orchestrator. Agent 1 delegates to the stable
`agent_contract.call_tool`; Agent 3 delegates its investigation evidence to
Agent 1. Persisted Candidate Result read tools remain separately available.
Arbitrary Python functions, shell commands, and write operations are not exposed.
The low-level NAV tools remain available through the versioned contract and MCP,
but are no longer the default provider-facing selection surface.

## Provider adapter contract

Implement `ChatProvider.complete(messages, tools) -> AssistantTurn`.

- `messages` is a sequence of provider-neutral dictionaries containing
  `system`, `user`, `assistant`, and `tool` messages.
- `tools` is the provider-facing catalog from
  `agent_tools.list_agent_tools()` plus the two read-only Candidate Result
  tools. It includes JSON input schemas for the two registered specialists.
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

## Multi-Agent specialist selection

The model selects one of the two registered specialists using provider-facing
function tools:

- `delegate_nav_source_analysis`: requires `company` and a supported `intent`.
  `symbol_search` additionally requires `query`; other intents require a
  canonical NAV `target`. Supported intents are symbol search, object details,
  procedure details, callers, callees, impact, table usage, condition
  explanation, and static process tracing.
- `delegate_nav_issue_diagnosis`: requires `company`, a concise `issue`, and a
  canonical NAV object/procedure `target`. Agent 3 collects object details,
  impact, process-path, procedure, and condition evidence as applicable by
  delegating to Agent 1.

The model chooses the specialist and supplies a structured task. The
Multi-Agent Core validates the task, resolves the registered capability,
executes the agent, and returns a structured result with an execution trace.
Agent 3 findings are investigation leads only: static/indexed evidence cannot
confirm a NAV runtime root cause or claim that a fix was applied.

MCP clients can call `list_nav_specialist_capabilities` to discover the active registry
and each agent's declared capabilities. Each specialist invocation returns
the selected agent ID, nested evidence, limitations, and the Multi-Agent
execution trace. The MCP server does not expose a separate HTTP API in this
increment; its supported transport remains stdio.

The provider-facing catalog intentionally does not advertise low-level source
analyzer functions as separate model choices. Those functions remain in the
stable Agent Tool Contract and are called internally by Code Intelligence.
The persisted Candidate Result list/detail tools remain directly available
because they are read-only artifact retrieval operations.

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

- The model can request only the two registered specialist capabilities and
  the two read-only Candidate Result tools through the provider-facing catalog.
- Specialist arguments are validated before deterministic registry dispatch;
  Agent 1 validates each internal operation again at the stable Agent Tool
  Contract boundary.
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
ready-made connection to a hosted model. Multi-turn sessions, the OpenAI-
compatible provider adapter, deterministic Multi-Agent specialist selection,
and evidence-grounded response assembly are implemented. Next Stage 4 work is
to expose the two specialist tools through MCP, add agent routing/handoff/
partial-failure evaluation, and evaluate semantic claim-to-evidence support
and end-to-end conversations. Provider SDKs must stay
optional and must not become dependencies of the deterministic core.
