# P1 — Per-tool Investigation Trace and Provenance

## Architectural boundary

**The AI client is the investigation controller.** MCP never selects the next
tool on the AI's behalf, invents decision rationale, or assumes all calls in
the same server process belong to one user. This P1 iteration adds a trace
event to each successful MCP tool response, not a mandatory orchestrator.

## Trace contract `nav-mcp-tool-trace-v1`

For a **verified immutable knowledge-generation deployment**, all 39 registered
MCP tools share the existing `KnowledgeSnapshot.tool` wrapper, which now
attaches an observed event from `src/nav_ai/investigation_trace.py` **inside**
the established SDK-compatible callback. The registration in
`src/nav_ai/mcp_server.py` stays unchanged, preserving public signatures,
top-level structured content and source-evidence payloads. Legacy servers
without configured knowledge snapshots do not yet expose this per-call trace:
no claim of universal instrumentation across unbound deployments is made.

`investigation_trace` fields:

- `event_id`: random unique 128-bit hexadecimal identifier, scoped to a
  single tool call. The AI client may collect and order these IDs in its own
  conversation; MCP does **not** invent a shared session ID.
- `tool`: actual tool name.
- `observed_parameters`: only validated numeric budgets, boolean flags,
  safe dataset label, canonical target *format*, and names of redacted fields.
  The actual question/query, issue, target names, paths, tokens, file contents
  and candidate IDs are **never** copied into the trace.
- `elapsed_ms`: elapsed wall time measured by MCP for the tool invocation;
  not a runtime NAV execution duration.
- `observed_result`: bounded status, source/knowledge SHA-256 identifiers
  when returned, counts of returned evidence lists, pagination/partial flags,
  and the proof contract's explicit semantic verification result.
- `model_decision_rationale: not_observed_by_mcp`: MCP cannot know why a
  model chose a tool.
- `session_correlation: client_managed`: AI can correlate results, but MCP
  does not merge separate clients' conversations.
- `trace_scope: single_tool_call`, `trace_persisted: false`: no global trace
  buffer, persisted log, background worker or cross-user data leakage.

Exceptions keep their original type and content, with a safe
`NAV_MCP_TRACE_ID=<event_id>` Python exception note where supported.
This may not be visible to every transport/client; it does not claim to be
durable error telemetry.

This trace is **not** evidence that a source statement was executed or that
the AI's final answer is semantically correct. Source metadata and source
content remain separate; no new business-answer shortcuts were introduced.

## Generalization and verification

- Unit: `tests/test_investigation_trace.py` checks signature preservation,
  redaction, unique events, failure semantics, provenance and the conservative
  default for semantic claims. This test is independent of NAV objects.
- Existing focused CI adds only this specific file to the established
  P0 tests; no full suite or Hardened rebuild.
- E2E: `scripts/workflows/aq_isolated_authenticated_smoke.py` verifies the
  trace through an authenticated MCP `tools/call` boundary and asserts the
  returned knowledge generation. It independently calls
  `describe_datascrip_source_inventory` and `search_nav_source_symbols` without the orchestrator,
  then five diagnostic composite probes. All seven event IDs must be unique
  and correlated client-side without exposing raw questions.
- Staging/production/plugin release is **not** updated. Hosted ChatGPT
  sessions may still see the old deployed server until independently
  authorized promotion.
- P2 will use client-side event collection for actual model-driven
  investigations; P1 does not claim to reproduce hidden model thoughts.

## Acceptance boundaries

**P1 verified-knowledge local integration gate: VERIFIED.** Focused contract
tests and two authenticated original-source E2E validations passed.
[Focused #50837359352](https://github.com/ayabenz/nav2015-agent/actions/runs/50837359352):
67 selected tests PASS (2 immutable-wrapper + 5 generic-trace + 5 description +
49 P0 + 3 cache + 3 selected legacy).
[First successful integration #50837514215](https://github.com/ayabenz/nav2015-agent/actions/runs/50837514215):
SUCCESS; generation `482a191d19411f3efaad8c6c440ab6b614de605d2d5c970b6f4d53dec4796e44`.
[Cached seven-event E2E #50838089236](https://github.com/ayabenz/nav2015-agent/actions/runs/50838089236):
SUCCESS, `image_reused=true`; **2 independent tools and 7 unique events**
across two independent and five composite calls, all generation-bound.
Source coverage remained 2/5 selected targets, 2/5 procedure reads, 1/5
conditional findings, `semantic_answer_accuracy=not_scored`.

SDK compatibility failure resolved systemically: the first attempt registered
an extra decorated function that caused MCP v2 to return `{"result": ...}`
instead of top-level source/generation data, breaking generation verification
in [#50835849115](https://github.com/ayabenz/nav2015-agent/actions/runs/50835849115)
and [#50836235954](https://github.com/ayabenz/nav2015-agent/actions/runs/50836235954).
Explicit output-schema metadata alone did not resolve it. Moving tracing
*inside* the established immutable snapshot callback preserves the original
registered function shape and source-generation contract. A sanitized
generation mismatch diagnostic was retained, without logging source text.

P1 does **not** prove cross-session semantic consistency, untouched holdout
quality >=9/10, or that client tool selection is identical. These remain
**PARTIAL / NOT ACCEPTED** until the corresponding P2/P4/P5 tests.

## Guardrails

All changes restricted to `aq-universal-p0-p2-20261221`. No `datascrip`
branch change, deployment, new workflows, OAuth modification or public
original-source image. Workflow triggering remains dedicated-file opt-in or
`workflow_dispatch`; testing uses the verified encrypted image cache.
