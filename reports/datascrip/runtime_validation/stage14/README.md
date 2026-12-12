# Stage14 current-source closure — 2026-12-13

## Verified locally; independent CI pending

- Current ZIP: 4,696 objects; 20,293 procedures; zero missing/extra against the promoted graph.
- Every one of 12,540 typed/dynamic callsite records matches its actual original-source line. Repaired newline counting, multiline comment preservation and apostrophes inside comments. This recovered 14 previously masked calls.
- Actual NAV Query column layout now resolves 14 explicit references. Nine implicit compiler-generated names remain unverified.
- 193 dynamic targets remain non-unique from source: 173 configuration fields, 14 expressions/functions, six variables. Exact source witnesses are in coverage-audit.json; none is silently discarded.
- All 785 historical candidate reports exist, match their digests and have terminal status. Historical fingerprints are preserved, not relabeled as a current-analyzer retrace.
- Of 206 candidates with no reachable procedures, six reports (50054, 50055, 50065, 50068, 50321, 50322) contain source calls outside the indexed procedure trace; their exact calls are attached to the audit. The other 200 have no explicit call observed in this extractor; this does not imply absence of business logic. 43 candidates remain metadata-only.
- Same-artifact opposite Boolean quotations on the exact same source line now generate conservative review findings. Conditional prose, different lines and multiline spans are excluded. General semantic contradictions remain unproven.
- Nine differential incremental/full cases cover real-parser traces, change/deletion, cycles, root retargeting and procedure rename, plus original Datascrip exports. Existing planner/manifest/merge integration remains fail-closed for unproved changes.
- Complete local suite: 1,069 passed, 2 skipped, 6,931 subtests passed. The two previously skipped Datascrip tests were then repaired to use available original ZIP source and the supported optional symbol index; both passed separately. CI explicitly enables the full ZIP trace.
- A historical Purchase checklist regression now reads its archived plan rather than the unrelated current MCP plan.

## Identity and reproduction

`coverage-audit.json` records exact source ZIP, graph and generated evidence digests, every unresolved witness, and all 785 report digests. Run the Static Coverage Closure Validation workflow to reproduce the entire source evidence, compare the audit byte-for-byte and verify the accepted analyzer fingerprint in ci/analysis-baseline.json. The CI artifact retains full generated evidence and JUnit results. No full 785-candidate retrace was performed.

## Remaining boundaries

NAV/SQL runtime and actual configuration values are unavailable. PAGE.RUN(0, Record) platform selection is not treated as an explicit unique page target. Implicit Query members require authoritative compiler metadata before claiming resolution. General semantic completeness, all-branch equivalence and downstream index selective reuse are not proved by these tests. Runtime and complete-process-coverage flags remain false. Remote deployed evidence is independently probed only with the already-configured credential; missing credentials are recorded BLOCKED, never PASS.
