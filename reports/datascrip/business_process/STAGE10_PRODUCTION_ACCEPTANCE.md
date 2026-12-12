# Stage 10 — Production Acceptance Matrix

Updated: 2026-12-12. Branch: `datascrip`. This document distinguishes tests, actual production-client observations, and outstanding gates.

| Gate | Result | Evidence | Limit |
|---|---|---|---|
| 10.1 Production MCP smoke | OPEN | Authenticated local HTTP and stdio integration tests, CI 48952186159 | No independent authenticated request to deployed Railway MCP endpoint from this session |
| 10.2 Retrieval fingerprint and inventory | PASS | CI 48939162813; repeated in 48952186159 | 785/785 historical inventory; historical producer compatibility not asserted |
| 10.3 No unnecessary analysis rerun | PASS | Workflow observations recorded in EXECUTION_PLAN.md | Railway builds and billing are separate |
| 10.4 Documentation/state/log matrix | DOCUMENTED; closure OPEN | This matrix and root checkpoint files | Cannot close Stage 10 before external gates |
| 10.5 Claude client multi-source consumption | PARTIAL PASS | User-supplied Claude production output: canonical catalog, RBP, graph and source; scoped answer_gate | Some Codeunit 80 direct source reading was outside orchestration; no full answer citation audit |
| 10.6 Claude production sufficient evidence and positive trace | PARTIAL | User-supplied negative no-trace scenarios; CI positive trace regression | No actual eligible production Claude gap and no independent end-to-end latency measurement |
| 10.7.1–10.7.6, 10.7.8 | PASS | CI 48948764913, 48952186159; Railway runtime deployment ac3b7cd SUCCESS | Static evidence only, not runtime NAV verification |
| 10.7.7 Positive targeted tracing in Claude production | OPEN / NOT APPLICABLE in observed query | CI 48952186159: 69 orchestrator + 92 reader + 14 MCP integration = 175 passed | Positive regression deliberately injects a procedure reference gap in copied indexed sections and replaces generic graph lookup; actual recursive engine and indexed Datascrip graph are used, but this is not an unmodified production-client scenario |

## Required final evidence

1. Execute an authenticated production MCP `tools/list` and `tools/call` smoke from an authorized client, recording response, deployment commit, transport status and latency without exposing tokens.
2. Capture a Claude production response with source-backed citations and the complete server evidence-consumption manifest; ensure the final answer does not overstate semantic or NAV runtime verification.
3. Observe positive targeted tracing **only if** an organically eligible `procedure_correlation_missing` occurs with verified source spans and graph identity. If no eligible gap exists, record NOT APPLICABLE and consider an explicitly approved alternative acceptance rule rather than fabricating a gap in production.
4. Verify source-archive compatibility separately from the preserved historical inventory fingerprint before claiming full historical/current analyzer equivalence.

## Engineering safeguards

Do not alter source analysis fingerprint inputs, trigger full Global Analysis/Hardened, force a recursive trace on a budget-only gap, or present CI's injected-gap scenario as actual Claude production evidence. The `Codeunit 100` generic lookup root is not Sales Order reachability evidence. `answer_gate.ready` is mandatory-evidence readiness, not complete semantic or runtime coverage.
