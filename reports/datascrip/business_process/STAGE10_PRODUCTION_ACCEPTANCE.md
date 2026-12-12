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

## Fourth Claude production test (2026-12-12 16:32 WIB)

- Client reports `status=success` for `orchestrate_business_process(query='posting Sales Order di Datascrip', inspect_source=true, max_steps=12, max_source_reads=8)`, 7951.808 ms server elapsed, no `invalid_limit`.
- Canonical catalog, 12 RBP sections, dependency graph and 36 verified citation spans consumed; CheckDeptMAS extracted and correlated to Codeunit 5763 root. Root depth zero is **not** a verified posting call edge.
- `answer_gate.ready=true`, `complete_process_coverage=false`, `claims_semantically_verified=0`, `runtime_verified=false`; `source_reads=0` is expected citation-first behavior, not a direct source read. Five of 12 phases retain gaps.
- `targeted_trace.eligible_phase_count=0`, `attempt_count=0`, `status=not_needed`; production positive tracing is **NOT APPLICABLE to this query**, not PASS. CI positive regression remains distinct.
- Bounded graph fallback prioritizes indexed procedure roots then verified source object roots, capped at three; changed procedure extraction can change root selection without changing the analysis fingerprint. Determinism across repeated requests on one deployment is not yet verified.

## Remaining independent closure gates

- [ ] **10.1** Authenticated Railway production MCP `tools/list` and `tools/call` from an authorized client with safe redacted evidence (endpoint, deployment commit, HTTP/MCP status, tool name, latency, and request ID if available). CI local transport tests are not sufficient.
- [ ] **10.5/10.6** Capture a final client answer with source-backed citations and a clear distinction between static evidence, semantic verification, and NAV runtime verification.
- [ ] **10.7.7** Observe an organic eligible gap and positive targeted tracing if one occurs. If none exists after a bounded production test, record NOT APPLICABLE with supporting diagnostics; do not manufacture a production gap or silently mark positive tracing PASS.
- [ ] Confirm graph fallback roots are repeatable across two same-deployment identical requests, or document the varying inputs if they are not.

**Current closure:** OPEN pending authorized production-client evidence. Do not equate the Claude fourth test PASS with all Stage 10 gates PASS.

## Final production client closure evidence — 2026-12-12 17:32 WIB

**Decision: PASS — scoped Stage 10 MCP integration acceptance.** Evidence: user-supplied fresh Claude client session, two identical authenticated-connector production calls, both `status=success`, 31 exposed Nav2015 tools (client discovery equivalent, not raw JSON-RPC `tools/list`), server `Nav2015-agent-production`, contract `1.1.0`. Explicit HTTP auth status and deployment build ID were not exposed; successful calls imply client authorization but do not independently prove the exact Railway build identity.

- Both calls produced identical `graph_fallback`, `graph_correlation_diagnostics`, `targeted_trace`, `answer_gate`, `steps`, and `evidence_fusion`; only retrieval timings varied. Roots: `Codeunit 82.Code` (visited 5, truncated), `Codeunit 80.PostItemJnlLine` (visited 40, truncated), `Codeunit 5763.CheckDeptMAS` (visited 1, not truncated). These roots do not prove a cross-object call path.
- Mandatory canonical catalog, 12-section RBP, graph, and 36 verified source citation spans consumed. `CheckDeptMAS` is correctly indexed on Codeunit 5763; source statement semantic verification remains false. `source_reads=0` is expected citation-first behavior; direct source hash verification remains unavailable within orchestration.
- `targeted_trace.eligible_phase_count=0`, `attempt_count=0`, `status=not_needed`; positive organic tracing is NOT APPLICABLE in observed production calls and is **not** claimed PASS. CI positive targeted-trace regression remains separate.
- `answer_gate.ready=true` means mandatory evidence ready, not full process coverage. `complete_process_coverage=false`, `claims_semantically_verified=0`, `runtime_verified=false`, 5/12 phases with gaps, ledger 0/6 token correlations, 7 potential narrative conflicts unconfirmed. User-facing final reconstruction remains partial.
- Claude reported server elapsed values as 9.503 and 5.443 (unit ambiguity in its presentation; do not interpret these as milliseconds without raw payload), total wall time ~1 minute estimate.

### Scoped closure decisions

| Gate | Decision | Notes |
|---|---|---|
| 10.1 Production MCP client smoke | PASS (client-level) | Two successful calls, tool discovery via client; no independent raw HTTP auth handshake or build ID |
| 10.2 Historical fingerprint/inventory | PASS | Previously verified CI 785/785; no new analysis rerun |
| 10.5 Multi-source consumption | PASS (static evidence) | Four sources consumed; no runtime or semantic proof |
| 10.6 Negative trace and answer gate | PASS | No trace on budget-only gap; answer scope explicit |
| 10.7.7 Organic positive targeted trace | NOT APPLICABLE | Eligible phase count zero, no attempt; CI positive regression distinct |
| Same-deployment graph determinism | PASS (client observation) | Two identical calls, roots and graph diagnostics identical; build ID not exposed |
| Full process reconstruction | OPEN, outside scoped integration closure | 5 phase gaps, ledger correlations, call path, semantic and runtime verification |

**Stage 10 scoped integration closure: ACCEPTED.** Follow-on RBP quality and runtime verification remain open and must not be silently marked complete. Further investigation: Page 42 → custom `Sales-Post (Y/N) Ship` call path, Codeunit 12 graph correlation, ledger insert effects, 7 potential narrative conflicts, discovery noise, and nonproduction NAV runtime validation.


## Stage 10.12 — deterministic roots and citation/read distinction (2026-12-12)

**Decision: PASS for bounded local regression.** CI [48994027951](https://github.com/ayabenz/nav2015-agent/actions/runs/48994027951) passed: 72 orchestrator tests, 94 reader tests, and 15 MCP stdio/HTTP integration tests. Fingerprint and persisted inventory gates also passed; the candidate inventory is still 785/785.

Two identical local calls returned the same roots: `Codeunit 82.Code`, `Codeunit 80.PostItemJnlLine`, and `Codeunit 5763.CheckDeptMAS`. The regression compares graph-fallback shapes across calls. A root is not evidence of a cross-object call path.

The orchestrator reports `source_objects.status=span_verified` because cited report spans are verified against the selected source archive. In the same calls, `source_reads=0` and `fallback_reads_attempted=0` correctly show that no direct `get_object_source` fallback was invoked. `independent_hash_verified=false` remains accurate for direct-reader provenance, and `runtime_verified=false` remains unchanged.

This closes repository-local repeatability and read-accounting checks only. It does not independently confirm the deployed production build or complete Stage 10's remaining authenticated client/production gates.
