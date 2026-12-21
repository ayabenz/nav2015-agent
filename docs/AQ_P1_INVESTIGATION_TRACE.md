# P1 — Per-tool Investigation Trace and Provenance

## Architectural boundary

**The AI client is the investigation controller.** MCP never selects the next
tool on the AI's behalf, invents decision rationale, or assumes all calls in
the same server process belong to one user. This P1 iteration adds a trace
event to each successful MCP tool response, not a mandatory orchestrator.

## Trace contract `nav-mcp-tool-trace-v1`

Every registered MCP tool (including existing source, symbol, CALL, and
composite tools) is wrapped at registration in
`src/nav_ai/mcp_server.py` using `src/nav_ai/investigation_trace.py`.
The wrapper preserves the public Python signature and the returned source
evidence; it records the *observed* call only.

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
  returned knowledge generation. A second revision independently calls
  `get_datascrip_context` and `search_symbols` without routing through
  `orchestrate_business_process`, verifying distinct event IDs.
- Staging/production/plugin release is **not** updated. Hosted ChatGPT
  sessions may still see the old deployed server until independently
  authorized promotion.
- P2 will use client-side event collection for actual model-driven
  investigations; P1 does not claim to reproduce hidden model thoughts.

## Acceptance boundaries

P1's local integration gate: focused contract tests PASS and authenticated
original-source MCP `tools/call` returns trace events with valid source
generation and sanitized metadata. A second independent-tool E2E must pass
before declaring the multi-tool trace bridge verified.

P1 does **not** prove cross-session semantic consistency, untouched holdout
quality >=9/10, or that client tool selection is identical. These remain
**PARTIAL / NOT ACCEPTED** until the corresponding P2/P4/P5 tests.

## Guardrails

All changes restricted to `aq-universal-p0-p2-20261221`. No `datascrip`
branch change, deployment, new workflows, OAuth modification or public
original-source image. Workflow triggering remains dedicated-file opt-in or
`workflow_dispatch`; testing uses the verified encrypted image cache.
