# EXECUTION_LOG — Datascrip Complete Business Process Reconstruction

## 2026-12-10 — Workstream separation and initialization
- User explicitly separated MCP development from complete business process reconstruction.
- Verified root MCP PLAN/STATE/LOG matched their destination files before deleting root copies.
- MCP canonical tracking now lives at `docs/workstreams/unified-knowledge-retrieval/`, with original content preserved.
- MCP copy/update commits: PLAN `35dee41e258956a6b4dc8694c845e2f103eb9c3f`; LOG `7a67d3fe76c826fe36bca59159a124103dba2c49`; STATE was already identical.
- MCP root removal commits: PLAN `9e5510d07ead4446b294446554e6deaff733ca93`; STATE `f90b380fa29ad2846ec340f672863b1a4d7d7da1`; LOG `a6c3cfe45d4d72345928532fce2bf4ceb586224b`.
- Created new root `EXECUTION_PLAN.md` for complete Datascrip business-process reconstruction: commit `a0e5f24dfc3d0f6b0ebd7aa02b4b4f87c60b6b69`.
- Created new root `EXECUTION_STATE.json` with Stage 0 active, 10 stages and 51 checklist items: commit `c6884548eec3e0af152875493d132671c3b4f691`.
- Existing reports retained: sales-order, warehouse/WMS, process family, P2B partial static reconstruction and INDEX. None counted as verified stage completion without source/evidence checks.
- Tests: not run (tracking-file-only changes). Workflow run IDs: none. Source analyzer, fingerprint logic, caches and candidate artifacts unchanged.
- Next checkpoint: Stage 0.1 — validate live source/archive, fingerprints, report provenance and registry before source-level process reconstruction.

## Logging protocol
For every future implementation append date, stage/subtask, baseline SHA, modified paths, commit SHA, focused test command and observed result, workflow run ID/status, fingerprint/cache impact, blockers and next checkpoint. Never mark acceptance criteria passed solely from documentation presence.

## 2026-12-10 — Stage 1 Sales Order to Cash evidence consolidation
- Read sales_order_posting_reconstruction.md and warehouse_wms_process_reconstruction.md. Combined Page 42, Codeunit 82/80/5763/7307/12/22 paths, branch and commit evidence into reports/datascrip/business_process/sales_order_stage1_evidence_matrix.md.
- Artifact commit: 54a2b5664f87c439f701293a22033cd276e4a767. State checkpoint commit: 2700ea95b1a6a51550aeedf55b4fd2261ba9f75f.
- Acceptance: Stage 1 0/6 fully verified; source archive direct verification and focused tests pending. Stage 0 remains 0/5. No workflow dispatched, no candidate retrace, no fingerprint changes.
- Blockers: complete Codeunit 80 OnRun source and ledger correlation not independently verified. Next: acquire archived source and run focused checks; do not claim completion.

## 2026-12-10 — Stage 0 baseline audit
- Inspected complete repository tree (1088 paths): source archive data/input/datascrip/datascrip.zip exists; current candidate inventory, manifest, batch state, candidate reports and historical reconstruction reports exist.
- Current candidate summary/manifest identity: source_sha 5845d2897ba41e8cda5c230eb9d2ee1014e4aa0d; global fingerprint 9fe850b617324e1c45a9a997f1acaff553c0acfee077e0494468344452582607; analysis fingerprint dac7f527305ac3b9542ccd71e3508a8c250af5bce15000c19d147b87d6fb697f; 785/785 candidates completed.
- Historical sales-order/process-family reports use DIFFERENT source/fingerprints (2290720..., 3d940f..., f226e2...). Treat as stale/unverified against current manifest; do not claim current source compatibility.
- batch_state.json complete=false conflicts with 785/785 manifest completion; requires reconciliation, not forced rebuild.
- Created reports/datascrip/business_process/stage0_provenance_audit.md, commit 8bc18db5bd0d7df84451de78bd3f9bf94b618f77.
- Tests: metadata inspection only, no automated tests. Archive decompression/hash not verified. No workflow dispatched, no fingerprint code changed, no retrace.
- Stage 0 active; Stage 1 returned to pending because Stage 0 baseline is prerequisite. Next: verify source archive, candidate report digests and create process registry.

## 2026-12-10 — User-directed clean restart
- User requested deleting all old business-process reports and restarting from scratch.
- Removed 798 tracked files under reports/datascrip/business_process/ (including 785 candidate markdown reports and manifest/summary/cache outputs). The deletion is recoverable through Git history.
- Preserved data/input/datascrip/datascrip.zip, source code, MCP workstream tracking, workflows and all other directories.
- Reset Stage 0–9 acceptance checkmarks and source/fingerprint claims to unverified; all prior evidence artifacts must be regenerated and validated from original source.
- No source/analyzer fingerprint algorithms changed; no workflows dispatched or tests run for this repository-only cleanup.
- Next: Stage 0.1 fresh inventory from original source archive, followed by source-level validation and regeneration of process reports.

## 2026-12-10 — Correction: preserve candidate tracing
- Clarification: only business-process narrative reconstructions were intended for deletion, not candidate traces.
- Restored 785 candidate markdown reports and 6 candidate inventory/manifest/cache/state files exactly from prior Git tree; commit 6a4e3960729190abb627941efc1aaec1da67df60.
- Seven historical narrative/index/audit reports remain deleted; new reconstruction starts from scratch using preserved candidate analysis as reusable input.
- No tracing rerun, fingerprint algorithm change or workflow dispatch. Prior log entry describing 798 removed files is superseded by this correction.

## 2026-12-10 — Stage 0 fresh inventory and process registry
- Inspected current candidate manifest/summary and repository tree. Focused metadata assertions: manifest-summary identity PASS; 785/785 completed PASS; all 785 manifest entries match source/global/analysis fingerprints PASS; all 785 report paths present PASS.
- ZIP Git blob 7264aa4b9c93a48d8a076349be4081e6f3ba4a60, 13,974,879 bytes; source contents not decompressed and SHA256 not checked.
- Created stage0_candidate_baseline.md (6eebbddf1068ab3f9aef0ffb59e4a746e27d3c1e) and PROCESS_REGISTRY.md (82b78052779658ac9c8abc12ced83da4d25f49c8).
- Stage 0: 2/5 criteria checked (old report classification and process registry); 0.1/0.3/0.5 pending. Overall 2/51 (3.92%).
- batch_state complete=false remains an open discrepancy; no workflow run, no candidate retrace, no fingerprint changes.
- Next: archive and candidate digest verification plus focused automated tests.

## 2026-12-10 — Stage 0 source commit provenance check
- GitHub commit lookup confirmed candidate manifest source_sha 5845d2897ba41e8cda5c230eb9d2ee1014e4aa0d resolves to an existing commit (2026-12-09).
- Updated stage0_candidate_baseline.md to distinguish Git commit existence from archive-content checksum verification.
- No ZIP extraction, SHA-256 rehash or automated tests performed; 0.1, 0.3 and 0.5 remain incomplete. Stage 0 remains 2/5.

## 2026-12-10 — Stage 0 source archive identity verification
- Compared original archive at manifest source commit 5845d2897ba41e8cda5c230eb9d2ee1014e4aa0d against current branch Git tree: both Git blob SHA 7264aa4b9c93a48d8a076349be4081e6f3ba4a60, size 13,974,879 bytes; batch_state source_archive_sha also identical. PASS: original ZIP bytes are identical at the Git object level.
- Verified all 785 candidate report paths and manifest-summary/source/global/analysis fingerprint consistency previously; no retrace required.
- Updated Stage 0 checklist to 0.1/0.2/0.4 complete (3/5 = 60%). Corrected per-stage subtask totals in execution state to agree with execution plan (51 overall).
- Tests: Git metadata/integrity assertions PASS; ZIP extraction, candidate SHA256 rehash, C/AL source-line inspection and focused Python tests NOT RUN (GitHub connector does not expose ZIP binary to local runner; local container cannot resolve github.com).
- No GitHub workflow dispatched and no analyzer code/fingerprint modified. Stage 0.3 and 0.5 remain open.

## 2026-12-10 — Isolated BPR reconstruction workflow implemented
- Added scripts/workflows/reconstruct_business_process.py: incremental/selected/full mode, ZIP path safety, per-candidate SHA256 verification, provenance fingerprint validation, per-process deterministic fingerprint/checkpoint, atomic output, partial static evidence reports.
- Added .github/workflows/datascrip-business-process-reconstruction.yml: manual dispatch, focused unittest, report generation, atomic commit/rebase/push, artifacts, concurrency; no candidate retrace.
- Added tests/test_bpr_reconstruction_workflow.py: incremental skip, full rebuild, checksum tampering rejection, fingerprint rejection, ZIP path traversal rejection.
- Commits: 2374b47f5245b67b84a23dc12bf7711914739dc9, 90c427af4bbdc0367e73663fc60c5a878cb1b07e, 489aa412d3315ffbc6647e7532559d3973d145cd.
- Validation: implementation created and test file added; workflow NOT dispatched, unit tests NOT run, generated process reports NOT yet verified. Connector lacks workflow_dispatch action. No claims of completion.

## 2026-12-10 — Source-level reconstruction implementation and first CI run
- Added scripts/workflows/bpr_source_reconstruction.py: read original C/AL object members from ZIP, collect numbered source statements for branches, data mutations, transaction boundaries and field assignments, resolve bounded local and numeric Codeunit calls; unresolved symbolic targets explicitly recorded.
- Integrated source traversal and coverage metrics into per-process reconstructed reports; fingerprint version advanced only for BPR reconstruction (candidate analysis fingerprint unchanged).
- Updated focused regression tests for source-level status; workflow now auto-triggers on its own implementation/test changes, not on generated reports.
- First triggered workflow: 48479849730 (queued then in_progress), commit f3cbad3ad1131eacd8b3abbe3b2fa858c7ecf058. NAV Agent Tests also triggered as 48479849801 by existing repo configuration.
- Runtime verification remains out of scope. Source reconstruction is bounded and does not yet prove complete branch/variable-dispatch coverage. CI outcome pending; do not mark validation complete.

## 2026-12-10 — First BPR workflow succeeded, eight reports generated
- Workflow 48479849730 completed SUCCESS; focused unittest gate passed because the workflow progressed through report publication.
- Eight generated files under reports/datascrip/business_process/reconstructed/ and reconstruction_state.json confirmed in Git branch; initial reports showed only 2-6 source nodes each, so complete business-process coverage is NOT achieved.
- Fixed C/AL PROCEDURE declarations with @number identifiers; corrected status to partial_source_traced so bounded traversal cannot be mistaken for fully verified reconstruction. Follow-up commit f963f29886a242759f5e02b5693ab949c8cc68ae; rerun not yet confirmed.
- No candidate retracing; runtime deferred. Remaining work: full entrypoint/procedure graph coverage, variable-based dispatch, branch conditions, state/ledger semantics, source-line validation and publication gate.

## 2026-12-10 — Fix shadowed procedure parser; expand source traversal
- Confirmed workflow 48479956741 SUCCESS (NAV Agent Tests 48479956749 SUCCESS) for previous source-level implementation.
- Discovered duplicate PROC regex declarations: corrected regex was immediately overwritten by old expression, silently disabling @number parsing. Removed shadowing definition.
- Removed first-12-procedures restriction; all discovered procedures are queued subject to 350-node per-process cap, with source evidence and bounded local-call traversal.
- BPR reconstruction fingerprint version incremented to 3; candidate tracing/global analysis fingerprints unchanged.
- New GitHub Actions run 48480924689 triggered at commit 2ff448f199fd50503b1dc32f005f7df6421cfb4c, pending at last check. Do not claim new coverage metrics until run completes.

## 2026-12-10 — Isolate BPR-only CI changes from NAV full suite
- Updated .github/workflows/python-tests.yml push and pull_request path filters with explicit negations for BPR runner, BPR source reconstruction, BPR unit tests, and BPR workflow YAML.
- Updated NAV test scope classifier to ignore BPR-only paths in mixed commits; if only BPR paths remain it selects skip rather than full regression. BPR workflow continues to own focused unittest gate.
- NAV Agent Tests run 48482399025 triggered by the CI workflow modification itself; this is expected and should use CI-only validation, not full pytest.
- Full suite remains available by explicit manual full_suite=true, schedule, or broad/unclassified shared-code changes.

## 2026-12-10 — CI isolation validated and BPR node cap raised
- NAV Agent Tests run 48482399025 completed SUCCESS for CI workflow changes.
- BPR-only commit 02e633947c17339f5d7d0be37c65f8c75a923065 triggered only Datascrip Business Process Reconstruction run 48482561178; no NAV Agent Tests run observed for that commit, confirming path exclusion.
- Previous source coverage: sales_order 344/482 discovered procedures (216 queued), purchase_order 346/407 (135 queued); both truncated by 350-node cap.
- Raised BPR traversal cap to 1200 and incremented BPR-only fingerprint version 4 to 5. Candidate source/global/analysis fingerprints unchanged. New run in_progress at last check.

## 2026-12-10 — Full discovered-procedure coverage and source-line evidence gate
- BPR run 48482561178 SUCCESS; sales_order 482/482 procedures, purchase_order 407/407 procedures; all eight processes pending_nodes=0.
- These metrics cover procedures in loaded source objects only, not all possible runtime dispatch targets; status remains partial.
- Added verification of every emitted C/AL statement against exact line number and text in ZIP source. Publication fails on mismatch; source_lines_verified included in report and state.
- BPR-only fingerprint advanced to version 6. Focused workflow 48482673668 triggered; result pending at last check. NAV full suite not triggered for BPR-only code.

## 2026-12-10 — Typed Codeunit dispatch completed and verified
- BPR run 48482673668 SUCCESS: 20,610 source statements line-verified across eight processes.
- Implemented typed Codeunit variable RUN/RUNMODAL dispatch based on C/AL variable declarations; BPR fingerprint version 7, candidate/global/analysis fingerprints unchanged.
- BPR run 48482938779 SUCCESS. Sales Order nodes 488→687, Purchase Order 411→685, Warehouse 118→547, Sales Return 174→414, Purchase Return 148→381, General Journal 271→287; pending_nodes=0 across all eight.
- Static coverage remains partial: variable declaration syntax variants, conditional control-flow semantics, indirect dispatch and runtime behavior not fully proven. Do not mark end-to-end reconstruction complete.

## 2026-12-10 — Source-anchored semantic evidence classification
- Added static evidence categories validation, transaction boundary, record insert/update/delete, state transition, conditional branch, and ledger reference to BPR source statements.
- Generated per-category source-line summaries in reconstructed process reports; these are observations, not proof of runtime ordering or branch reachability.
- BPR-only fingerprint version 8; source/candidate/global analysis fingerprints unchanged.
- Focused BPR workflow 48483269605 completed SUCCESS; NAV full test suite was not required.
- Remaining: semantic control-flow reachability, record-type binding, cross-object invocation accuracy, and complete business narrative.

## 2026-12-10 — BPR parser regression tests
- Added synthetic C/AL ZIP regression test covering numbered PROCEDURE declarations, typed Codeunit variable RUN dispatch, and exact source-line evidence verification.
- Focused BPR workflow 48483562786 completed SUCCESS on commit dee180480cd180b1ed5ac6cd4cb7a938e966f8d2. NAV full suite not required.
- No changes to candidate tracing or analysis fingerprints.
- Semantic reconstruction remains partial; tests verify scanner behavior, not end-to-end posting semantics.

## 2026-12-10 — Procedure-local semantic source ordering
- Added ordered semantic evidence section per procedure in BPR reports; ordering is by C/AL source line, explicitly not runtime execution order.
- Added focused regression assertion on TESTFIELD preceding COMMIT in a synthetic C/AL procedure.
- Workflow 48483949890 FAILED because bare NAV C/AL COMMIT; statement was not captured by parenthesized COMMIT regex.
- Fixed bare COMMIT; recognition in semantic classification and statement capture (commit c912dfa85ebf4f19329a87c5a4d3576bc57bcdaa).
- Workflow 48484021629 completed SUCCESS. BPR-only fingerprint version 9; candidate/global/analysis fingerprints unchanged.
- Remaining: branch-aware CFG and record-specific ledger posting relationships.

## 2026-12-10 — Source-order evidence links separated from dispatch edges
- Added source_order_only edges between adjacent semantic source observations in a procedure, explicitly not CFG/runtime reachability edges; omitted from call-edge report section and counted separately.
- Added regression test verifying source-order edge classification and report caveat.
- BPR-only fingerprint version 10, candidate/global/analysis fingerprints unchanged.
- Focused BPR workflow 48484315821 completed SUCCESS on commit b872430ccfc131c1a8cb106aba6dcbe75c9b3ad6.
- Remaining: actual branch-aware CFG, source-scope accuracy, record-type lineage and posting semantics. No full NAV suite required.

## 2026-12-10 — Reuse NAV control-flow AST in BPR
- BPR procedure nodes now include conservative IF/CASE structural counts and parser diagnostics from existing src/nav_ai/analysis/control_flow.py.
- Source-order edges remain non-executable; AST is not runtime path evaluation.
- Added focused synthetic IF regression test. Workflow 48484633537 FAILED (incorrect escaped BEGIN regex and newline delimiter), corrected in commit 1350ec7da6d76574275730069a20a31c41e746cf.
- Focused workflow 48484724895 completed SUCCESS. BPR-only fingerprint version 11, candidate/global/analysis fingerprints unchanged.
- Remaining: branch-to-effect associations, record-type lineage, complete ledger semantics and MCP retrieval of evidence-backed narratives.

## 2026-12-10 — Branch-associated semantic effects
- Reused NAV IF/CASE AST source spans to attach innermost branch_context to BPR semantic source statements.
- Branch context records decision line, raw predicate, branch type and source span; no runtime branch reachability claimed.
- Added branch-associated source effects report section and focused synthetic regression asserting COMMIT under IF true branch.
- BPR-only fingerprint version 12, candidate/global/analysis fingerprints unchanged.
- Focused BPR workflow 48484928213 completed SUCCESS at commit 02b1342ea82d8a4e802f60ac55e46c50302ef744.
- Remaining: record/table lineage, ledger posting causality, unresolved dispatch, source-scope precision, evidence-backed MCP business narratives.

## 2026-12-10 — Explicit typed Record/table lineage
- Added Record variable declaration resolution and explicit receiver INSERT/MODIFY/DELETE/VALIDATE/TESTFIELD table associations, with unresolved receivers labeled rather than guessed.
- Added focused synthetic regression for GLEntry@1 : Record 17; and unresolved UnknownRec.MODIFY(TRUE).
- BPR-only fingerprint version 13. Workflow 48485354299 completed SUCCESS at commit 03e4c9216128286b642bc59271ee0f4d237f9ed6.
- No candidate tracing fingerprint changes or full NAV test run. Remaining: local variable scope, implicit Rec, cross-procedure record lineage and ledger posting causality.

## 2026-12-10 — Record scope and implicit Table Rec
- Separated global Record declarations from procedure-local declarations; local declarations shadow globals and do not leak to other procedures.
- Resolved explicit Rec receiver to owning Table only for Table objects; no inference for Page/Codeunit Rec.
- Added focused regression with Table 17, local Record 21 and unresolved receiver in sibling procedure.
- BPR-only fingerprint version 14. Focused workflow 48485898916 completed SUCCESS on commit ab5f4161a3debd0ff3d841df7e02ae7cb39deaaa.
- Candidate tracing fingerprints unchanged; full NAV suite not run. Remaining: cross-procedure lineage, page source table, ledger causality.

## 2026-12-10 — Local-call record effects and object-scope deduplication
- Added source-only local callsite to callee Record operation provenance with table and source line; no executed-path or committed ledger claim.
- Restricted object_scope scan to lines preceding the first PROCEDURE, preventing duplicate procedure evidence.
- Added focused synthetic regression for local PostLedger() -> GLEntry.INSERT(TRUE), Table 17 and no duplicate object-scope INSERT.
- BPR-only fingerprint version 15; workflow 48486153818 completed SUCCESS for commit 821db763cadb86ed834e570e0dd04fad96d695b8.
- Remaining acceptance incomplete: cross-object ledger causality, runtime uncertainty, full process-specific reconstruction and MCP canonical report retrieval.

## 2026-12-10 — Cross-object Codeunit target Record inventory
- Numeric/typed Codeunit dispatch edges now include source-verified target object Record operations, explicitly static inventory rather than proven execution.
- Added focused synthetic regression for Codeunit 80 -> Codeunit 90 -> Record 17 INSERT.
- BPR-only fingerprint v16, focused workflow 48486402179 SUCCESS for efa25e7ad0b1dd3b6afa067701d30655b354aad4.
- Verified canonical sales_order.md contains cross-object dispatch, branch-associated and typed record sections; status remains PARTIAL SOURCE-LEVEL RECONSTRUCTION.
- Still pending: path-aware posting semantics, ledger causality, process-specific acceptance, MCP retrieval. Do not mark complete.

## 2026-12-10 — Guarded callsite path context
- Annotated source-verified callsite edges with enclosing static IF/CASE branch spans, and conservatively marked same-line/overlapping ambiguity.
- Added synthetic regression for IF Ready THEN PostLedger() guarded local callsite.
- BPR-only fingerprint v17; focused workflow 48486973489 SUCCESS for commit fb589ba9a74c276781f38a8222c9a61e5aa74944.
- Still pending: nested path satisfiability, true cross-object execution path, ledger causality, process-specific acceptance and MCP retrieval. Candidate tracing fingerprints unchanged.

## 2026-12-10 — Nested static branch guard chains
- Callsite edges now retain all enclosing branch spans, sorted outer-to-inner, rather than only the innermost span; ambiguous decision-line or overlapping spans remain flagged.
- Added focused nested IF Ready / IF HasStock -> PostLedger() regression.
- BPR-only fingerprint v18, focused workflow 48487742132 SUCCESS on ea404960c7736d895acc8b8fe9259ed2e42d8c89.
- No claim of runtime path satisfiability or committed ledger outcomes. MCP retrieval and end-to-end acceptance remain pending.

## 2026-12-10 — Guarded callsite-to-callee Record effects
- Correlated callsite branch guard chains with target Record operations on local, numeric, and typed-variable Codeunit dispatch edges.
- Each effect preserves table, operation, target source line, guard status and explicit static-only provenance; no runtime/commit claim.
- Focused regression for IF Ready THEN PostLedger() -> GLEntry.INSERT(TRUE), Table 17.
- BPR-only fingerprint v19; workflow 48488045033 SUCCESS on commit 498011221b14f9387e930f282227a425fbf6720f.
- Remaining: MCP canonical report retrieval, end-to-end path and ledger causality validation, process-specific acceptance.

## 2026-12-10 — Cross-object guard propagation regression
- Added focused regression for IF Ready THEN typed Codeunit 90 RUN -> Table 17 INSERT inventory.
- Verified guard chain and static-only provenance; workflow 48488531971 SUCCESS for 0ac2d179df5b4d747cce6e8a44f2042c96998428.
- No engine change or fingerprint bump; no full NAV suite or candidate retrace.
- Confirmed MCP unified-knowledge-retrieval plan/state is separate and currently planned, not verified; BPR reports exist but MCP consumption not established.

## 2026-12-10 — CASE branch label type safety
- Normalized CASE arm labels to a string for static branch predicate rendering; avoids TypeError when analyzer returns a list.
- Added focused synthetic AST regression for multiple CASE labels.
- BPR fingerprint v20; workflow 48488912266 SUCCESS on commit 445eb21d8084dc8c14a42b26818cef9d2335587a.
- Candidate fingerprints untouched. End-to-end Sales Order acceptance and MCP retrieval remain pending.

## 2026-12-10 — Procedure-local Codeunit dispatch
- Parse Codeunit declarations in procedure VAR scope, with local names shadowing object-wide Codeunit variables.
- Regression proves Post() resolves local Posting.RUN to Codeunit 22 while Other() resolves global Posting.RUN to Codeunit 90.
- BPR-only fingerprint v21; focused workflow 48489319133 SUCCESS for commit 0c3ca03fcfb9b3ad1b8aec8832061d8215e481ce.
- Candidate tracing fingerprints untouched. End-to-end Sales Order evidence acceptance still pending.

## 2026-12-10 — Cross-object effect evidence tiers
- Corrected guarded effect provenance: local callee source is distinct from cross-object target object inventory.
- Explicitly label cross-object effects as not verified entrypoint or execution; include provenance in generated Markdown.
- Focused local and cross-object regression updated and passed; BPR-only fingerprint v22, workflow 48489841741 SUCCESS on 87ec5d7f92add93189f41d43d8c5ec86feee2514.
- Candidate fingerprints unchanged. Next: source-verified Codeunit entrypoint and reachable procedure chain.

## 2026-12-10 — Codeunit.RUN OnRun entrypoint source evidence
- Identify target Codeunit OnRun procedure separately from full object procedure inventory.
- Expose direct OnRun record effects with explicit non-transitive, non-execution provenance and report section.
- Regression verifies Table 17 effect in OnRun does not include unrelated Table 21 effect from Other().
- BPR-only fingerprint v23; workflow 48490408146 SUCCESS for commit 17df3e8442e9899dced6fb03e1f3d091f85834fe.
- Next: bounded transitive local procedure reachability and real Sales Order evidence validation.

## 2026-12-10 — Bounded OnRun local-call reachability
- Added bounded static local-call traversal from Codeunit.OnRun, separate from direct OnRun effects and object-wide inventory; explicit incomplete status for missing/capped nodes.
- Regression excludes unrelated procedure Table 21 while preserving reachable Table 17 effect.
- First workflow 48490658025 FAILED: old cross-object depth cutoff prevented traversal of OnRun's local call. Fixed local traversal bound; workflow 48490793001 SUCCESS for f3a888c1a03d950a7833cd7d665f5b7e78045d76.
- BPR-only fingerprint v24. No candidate retrace or candidate fingerprint changes.
- Next: real Datascrip Sales Order source acceptance and bounded coverage diagnostics.

## 2026-12-10 — Entrypoint-scoped traversal coverage diagnostics
- Added OnRun local traversal gaps: procedure_source_not_visited and local_depth_cap_reached, surfaced in BPR report.
- Coverage status is scoped to the entrypoint rather than automatically inheriting global traversal truncation.
- Added regression for max_nodes-limited source procedure; BPR-only fingerprint v25, workflow 48491665202 SUCCESS on 66508a3218aa1b85c0c6b3cf57e2d2ea8169eae5.
- Candidate fingerprints unchanged. Real Sales Order source evidence acceptance and MCP canonical artifact access remain pending.

## 2026-12-10 — NAV OnRun trigger syntax
- Found that source parser only recognized PROCEDURE declarations; NAV Codeunit OnRun=BEGIN trigger was not treated as an entrypoint.
- Added OnRun trigger detection and regression verifying Codeunit.RUN -> OnRun -> local procedure Table 17 source effect.
- First workflow 48492224410 FAILED due to over-escaped regex; corrected and reran workflow 48492310054 SUCCESS at fa2d2319db02af44314aafee7880ccfde9202e34.
- BPR-only fingerprint v26; candidate tracing fingerprints unchanged.
- Outstanding: validate actual Datascrip Sales Order C/AL artifact and entrypoint evidence, not only synthetic fixtures.

## 2026-12-10 — Actual Sales Order BPR artifact inspection and unresolved record evidence fix
- Downloaded run 48492310054 artifact 16375447132 and audited reconstructed/sales_order.md: 6 candidates, 679 nodes, 666 procedures, 6116 edges, 5673 source lines; partial_source_traced only.
- Found 98 None.* record effects in OnRun bounded local-call report; no incomplete entrypoints. This overstated source evidence completeness.
- Changed unresolved receivers to explicit unresolved_record_receiver coverage gaps, omitted None.* effects from bounded OnRun evidence; added regression.
- First workflow 48492730809 FAILED due to test treating markdown list as string; fixed test and workflow 48492860713 SUCCESS at 1f91cb19e7fb77216cea9a6af39ee698647d4494.
- Downloaded run 48492860713 artifact 16375737346 and verified Sales Order report: 0 None.* in bounded OnRun section; 5 incomplete entrypoints with unresolved_record_receiver gaps, 7 bounded-static entries.
- BPR-only fingerprint v27. Candidate tracing fingerprints unchanged. Canonical MCP sales_order_posting_reconstruction.md retrieval still unverified.

## 2026-12-10 — Corrected execution authority to root BPR plan
- User clarified root EXECUTION_PLAN.md / EXECUTION_STATE.json / EXECUTION_LOG.md are authoritative for complete Datascrip BPR; docs/workstreams/unified-knowledge-retrieval tracks a separate MCP workstream only.
- Audited root state: Stage 0 3/5, Stage 1 0/6, overall 3/51 (5.88%). Earlier 20% figure refers ONLY to MCP workstream, not BPR.
- Restored active root checkpoint to Stage 0.3/0.5 provenance and focused validation; did not mark source or candidate digest checks verified.
- Existing BPR reconstruction workflow performs focused unittest and incremental artifact generation; no workflow dispatched by tracking-only correction, no candidate retrace or fingerprint changes.

## 2026-12-10 — Stage 0 complete, source and candidate integrity gate
- Added RealDatascripStageZeroTests to tests/test_bpr_reconstruction_workflow.py at fae74103f35eef9b5981e57d57006401a38cf99b: real ZIP CRC, safe/unique source members, Page42/Codeunit80 source access, SHA256 of all 785 candidate reports, manifest/summary fingerprint matching, and positive source-line verification receipts for all 8 reconstructed processes.
- Focused GitHub workflow 48531179280 SUCCESS. Job reconstruct: Focused unit tests SUCCESS; Reconstruct candidate-backed process reports SUCCESS; Publish verified outputs only SUCCESS; Archive diagnostics SUCCESS.
- Root Stage 0 now 5/5 complete; overall 5/51 (9.80%); Stage 1 Sales Order to Cash active. Static source verification does not establish NAV runtime execution or full business flow coverage.
- No candidate/global analysis fingerprint change or candidate retrace; BPR incremental workflow reused artifacts where compatible.

## 2026-12-10 — Stage 1 Sales Order source-anchored investigation
- Created reports/datascrip/business_process/sales_order_stage1_evidence.md with source-anchored Page42 entry/validation, Codeunit80 posting date/item branches, Codeunit82 posting selection/COMMIT and Codeunit5763 warehouse validation; explicit unknown approval, cross-object dispatch, ledger and runtime outcomes.
- Added focused test verifying source anchors in reconstructed/sales_order.md and explicit uncertainty; workflow 48531649798 SUCCESS at 9161cf87ac61717d0d67eba33c6e0b025db4c1f2.
- Stage 1 remains 0/6 checked: 1.1 cannot be closed without approval/release callsite evidence; Stage 0 remains 5/5. No candidate retracing or fingerprint modifications.

## 2026-12-10 — Stage 1 expanded source verification
- Expanded sales_order_stage1_evidence.md with Page42 ActionPostShipClick prepost approval gate and symbolic Sales-Post (Y/N) Ship dispatch, Codeunit80 Order/Return Order invoice/ship branches, Codeunit82 job queue vs direct Sales-Post and COMMIT, Codeunit5763 pick/bin/ownership checks and two COMMIT sites.
- Added test_sales_order_stage1_static_evidence_against_original_zip, comparing 30 exact statement lines from published report against real C/AL members in datascrip.zip (Page42, Codeunit80/82/5763).
- Focused BPR workflow 48532357767 SUCCESS at 5b3d31818774d6d3ed64d5823ac4689c21054dfe. Source content and line numbers are now independently checked for those anchors.
- Stage 1 remains 0/6: complete action/release state machine, cross-object reachability, ledger writes, error/rollback and full branch coverage are not verified. No source/analysis fingerprint changes or candidate retracing.

## 2026-12-10 — Stage 1 full verification continuation: WMS to ledger
- Expanded source-cited sales_order_stage1_evidence.md with Codeunit5763 PostSourceDocument SalesPost.RUN(SalesHeader) at line 385, alternative source types, Codeunit80 PostItemJnlLine sign and quantity branches, Codeunit22 item/value number initialization and Codeunit12 journal checks.
- Extended real ZIP line verification tests to Codeunit12 and Codeunit22, plus WMS and item journal callsites. Focused workflow 48532710583 SUCCESS at a8b43e7b213244f378174b8f67be9d5b69572ce4.
- Stage 1 remains 0/6: source-line assertions do not establish full typed graph, all ledger inserts, release/reopen state transitions or transaction safety. Next checkpoint requires typed receiver and end-to-end ledger proof.
- No candidate fingerprint changes or candidate retrace.

## 2026-12-10 — Stage 1 exhaustive published source-citation integrity
- Added test_sales_order_all_report_source_statements_against_zip to compare every emitted Sales Order source excerpt to original C/AL archive member, exact line and excerpt; replaces sampled-only confidence with exhaustive citation integrity validation.
- Focused BPR workflow 48533016341 SUCCESS at 4f9455312c54c093bdc0512936381e3515161b9f. No source fingerprint or candidate tracing changes.
- Stage 1 still 0/6: exhaustive citation accuracy does not establish complete call graph, business lifecycle, ledger side effects or transaction semantics. No unsupported completion claims.

## 2026-12-10 — Stage 1 Codeunit80 ship/receive, tax and transaction branch mapping
- Expanded reports/datascrip/business_process/sales_order_stage1_evidence.md with direct vs WMS Ship/Receive predicates, posted numbering, custom tax series, linked Purchase Release, Codeunit80 COMMIT at 440/459, ArchiveUnpostedOrder, and temporary item tracking operations.
- Added focused source-assertion test for critical Codeunit80/5763 transaction and tracking lines; workflow 48535400221 SUCCESS at 7d65b326d94f71f5d3ac71f2c8cc098a369ea3bb.
- Stage 1 remains 0/6 because permanent ledger write chain, full approval/release state machine, typed receiver proof and path-sensitive rollback are not yet verified. No candidate retrace or source/analysis fingerprint change.

## 2026-12-10 — Stage 1 invoice-specific controls
- Expanded Stage 1 evidence register with Page42 ActionPostInvoiceClick BUMN VAT threshold, Code Transaction 03/04, item/resource missing number, additional incentive, quantity invoiced vs shipped, approval/prepayment/payment and invoice dispatch.
- Added Codeunit80 CheckDim header/line Shortcut Dimension 1 mismatch and CheckWarehouse Directed Put-away and Pick checks.
- Added focused regression against original C/AL source ZIP; workflow 48537946597 SUCCESS at 1a996f98e0e3f8a68506b2c1f9417526a70714b2.
- Remaining Stage 1 gates: release/reopen state transitions, typed ledger writes, posted document updates, warehouse pick lifecycle and path-sensitive COMMIT/rollback. Stage 1 0/6; no candidate retrace.

## 2026-12-10 — Stage 1 release/reopen evidence continuation
- Inspected reconstructed/sales_order.md and located Codeunit 414 PerformManualRelease, Reopen, PerformManualReopen, approval and ATO branch source references.
- Updated sales_order_stage1_evidence.md, commit e8ca078e2e196229be08fdba854cb69306751a84. Notable potential COMMIT-before-ERROR in pending prepayment path at Codeunit414 lines 253-257.
- No new focused CI workflow was dispatched: report-only changes do not trigger the BPR workflow, and the connected GitHub tool has no workflow-dispatch operation. No candidate tracing or fingerprint changes.
- Stage 1 remains 0/6 fully accepted. Next: original ZIP Page42->Codeunit414 callsite proof, typed ledger writes, WMS pick lifecycle, transaction-path analysis and focused tests.

## 2026-12-10 — Stage 1 ledger and warehouse evidence continuation
- Recorded source-register evidence for Codeunit 22 Item Ledger/Value Entry guards, Codeunit 12 Customer/G/L posting checks and Codeunit 5763 warehouse pick, tracking and posted warehouse shipment routines.
- Evidence commit: 4e9dc0ed4035bc90fdef8190a32a2dbc0d65ebf4.
- Typed persistent INSERT and full pick registration remain unverified; no focused workflow run performed and no runtime NAV execution claimed.
- Stage 1 remains 0/6 accepted; candidate fingerprint and existing tracing untouched.

## 2026-12-10 — Stage 1 focused ZIP regression added
- Commit af0c5656eddab3d0491d3895b0bb8842494eff70 adds a focused original-ZIP source witness regression for Codeunit 414/22/12/5763, checking exact source line predicates and transitions.
- All new source witnesses matched existing generated Sales Order report excerpts on manual static comparison.
- Push-event workflow lookup immediately after commit returned no runs; CI success not claimed. No 785-candidate retrace or fingerprint changes.
- Stage 1 acceptance remains 0/6 pending CI and full source-level paths.

## 2026-12-10 — Focused Stage 1 regression verified
- Workflow: https://github.com/ayabenz/nav2015-agent/actions/runs/48543189948; job 149140360508; conclusion SUCCESS.
- Job log: `Ran 28 tests in 1.505s`; new `test_sales_order_release_and_warehouse_source_witnesses` returned `ok` against the original Datascrip ZIP.
- Reconstruction step and verified-output publish step succeeded; no generated changes to publish.
- Stage 1 remains 0/6 because test verifies source anchors, not complete transaction and WMS/ledger control-flow coverage or NAV runtime.

## 2026-12-10 — Stage 1 typed ledger INSERT inventory
- Added focused original-ZIP regression at commit f0c2b2a11cc3acb0413641bdec47450075c8c705. Test inventories typed INSERT receiver candidates for Item Ledger Entry (32), Value Entry (5802), G/L Entry (17), Customer Ledger Entry (21), without asserting runtime reachability.
- Push workflow had not appeared in commit-run lookup at checkpoint. CI result pending; do not mark Stage 1 accepted until successful test and full control-flow verification.

## 2026-12-10 — Typed ledger INSERT test failure and repair
- Workflow run 48545579024 FAILED: `re.error: missing ), unterminated subpattern at position 52`; 29 tests, 1 error. Root cause: doubled backslashes in Python raw regex added at f0c2b2a; not a source/ledger mismatch.
- Fixed regex escapes at commit dbc03d812455b1947912de35c2e55d1d0637f10b; rerun pending. No full tracing or fingerprint change.

## 2026-12-10 — Typed ledger INSERT CI verified
- Workflow run 48545677472 SUCCESS, job 149149062707, `Ran 29 tests in 1.281s`.
- Source ZIP typed record INSERT candidates: Codeunit22 Table32 lines 1982,3822; Table5802 lines 906,2608,3887; Codeunit12 Table17 line1248; Table21 line845.
- Evidence commit 3fd122b3841fa9c4eeecb3a083604482f8b350b3. Object-level inventory only, not proof of path execution; Stage 1 remains 0/6.

## 2026-12-10 — Stage 1.1 release/reopen state-machine regression
- Added 24 exact original-C/AL Codeunit414 release/reopen/approval/prepayment witness assertions, commit b147a8a.
- Run 48548088118 failed 1/30 tests because line 236 is `IF "End User Information" = '' THEN`, not `MAS JKT`; source anchor assertion corrected in commit 2ce79ab.
- Workflow 48548173116 queued at checkpoint; Stage 1.1 acceptance remains open pending UI action->414 callsite verification and successful CI.

## 2026-12-10 — Stage 1.1 actual release business-flow reconstruction
- Focused CI run 48548173116 succeeded, 30/30 tests in 0.709s, job 149157767739.
- Added source-cited release decision table to sales_order_stage1_evidence.md, commit febcc3d: Page42 approval request/cancel, Codeunit414 header/dimension/line validation, approval-entry gates, Pending Prepayment COMMIT+ERROR, persisted Released/Open state transitions.
- Remaining blocker: Page42 release/reopen action -> Codeunit414 manual routine typed callsite, ApprovalMgt internals. Keep 1.1 unchecked until edge verified.

## 2026-12-10 — Stage 1.1 completed (source-static)
- Original ZIP CI run 48549880920 exposed typed Page42 ReleaseSalesDoc Codeunit414 declarations at 331/523 and direct PerformManualRelease/PerformManualReopen calls at 512/525.
- Added durable typed call-chain regression; run 48549971253 SUCCESS, 32/32 tests in 1.290s, job 149164043680.
- Updated evidence 7b92d18 and checked off root plan Stage1.1 b0b99a8; stage now 1/6, project 6/51 (11.8%).
- Approval-management internal transitions remain explicit cross-cutting Stage8.1 gap, not a runtime-success claim. Next 1.2 direct posting.

## 2026-12-10 — Stage 1.2 direct posting branch matrix
- Reconstructed document-type/flag decision matrix in sales_order_stage1_evidence.md, commit fdb5d5065413cd149e0271ed5a0cb2b7d4263e24: Order Ship/Invoice/Both, Return Receive/Invoice, Credit Memo, custom tax/number series, warehouse bypass, COMMIT sites.
- Focused original-ZIP regression added at ec3262d0e46ee8492ab6cbd4df74f0a22c60ec63; workflow 48550316952 SUCCESS, 33/33 tests in 1.154s, job 149165255940.
- Stage 1.2 remains open: typed posted document INSERT and named wrapper dispatch are not verified. Stage 1 remains 1/6; do not claim full reconstruction.

## 2026-12-10 — Stage 1.2 posted-document writes and wrapper identity
- CI 48550665510 SUCCESS 34/34 tests, job 149166481451, source ZIP inventory Codeunit80 posted Sales Shipment/Invoice/Credit Memo/Return Receipt header and line INSERT locations.
- Resolved custom posting wrapper source headers: Codeunit50081 Ship, Codeunit50082 Invoice, Codeunit50084 Print Invoice; standard Codeunit81/82 distinct.
- Evidence db51ccc7 documents typed INSERT lines and limits; 1.2 remains open pending actual wrapper→Codeunit80 OnRun callsites.

## 2026-12-10 — Stage 1.2 completed; Stage 1.3 started
- CI 48551144296 SUCCESS, 35/35 tests in 1.475s, job 149168180855. Original source confirms Page42 custom wrappers Codeunit50081/50082/50084 assign Ship/Invoice/Receive and call SalesPost.RUN(SalesHeader).
- Stage1.2 full source-static matrix + persistent posted-document writes accepted, evidence e7138ba, plan 5963f0f. Stage1 2/6, project 7/51 (13.7%).
- Stage1.3 WMS Codeunit5763 warehouse shipment validation, tracking-picked, COMMIT, PostSourceDocument->SalesPost.RUN documented 88a2257. Upstream registered pick remains open.

## 2026-12-10 — Stage 1.3 Warehouse Activity Register discovery
- Focused original ZIP workflow 48551368460 SUCCESS, 36/36 tests in 1.563s, job 149168982317.
- Identified Codeunit7307 Whse.-Activity-Register, registered activity records 5772/5773, RegisterWhseJnlLine and journal posting callsites; Codeunit5765 -> Codeunit5763 -> SalesPost. Documented at 9155176.
- Remaining: prove registered pick to shipment line linkage by key and quantity; 1.3 not accepted yet. Stage1 2/6.

## 2026-12-10 — Stage 1.3 completed, Stage 1.4 active
- CI 48552036476 SUCCESS, 37/37 tests in 1.480s, job 149171309885.
- Codeunit7307 registered activity INSERT 383, warehouse shipment compound GET key 549, Qty Picked/Qty to Ship derivation and MODIFY 550-568; Codeunit5763 posted warehouse shipment and SalesPost handoff. Evidence 389b12f.
- Root plan Stage1.3 checked off at d0dfaaf; Stage1 3/6, project 8/51 (15.7%). Next 1.4 tracking/reservation/ledger/numbering.

## 2026-12-10 — Stage 1.4 typed ledgers and tracking persistence
- CI 48552259955 SUCCESS 38/38; Codeunit80 typed Codeunit22/12 RunWithCheck dispatch and downstream persistent item/value/customer/GL ledger INSERTs.
- CI 48552402407 SUCCESS 39/39; Codeunit80:2734-2736 serial/lot journal propagation and non-temporary TrackingSpecification MODIFY/INSERT 5151/5153 confirmed.
- Source-static evidence 77f6f92 and 45ca515; reservation creation not yet established, so Stage1.4 remains open. Stage1 3/6.

## 2026-12-10 — Stage 1.5 failure/partial posting matrix
- Focused original source CI 48552994649 SUCCESS 40/40, job 149174656667. Codeunit80 COMMIT 440/459/2292/2443, Codeunit5763 COMMIT 114/129, Codeunit414 COMMIT 255 then ERROR 257; additional dimension/return reference errors inventoried.
- Documented source-static failure, partial posting and transaction segmentation matrix in evidence commit 116121f. Do not infer full rollback after COMMIT.
- Stage1.4 persistent Reservation Entry ownership and Stage1.5 wrapper-specific post-commit outcomes remain unaccepted; stage still 3/6. No analyzer/source/fingerprint changes.

## 2026-12-10 — Stage1.4 accepted; Stage1.5 source-static boundary regression
- CI 48553930433 SUCCESS 41/41 tests; identified non-temporary Table337 Reservation Entry writer ownership CU6502, CU5706, CU6500 and other reservation managers. Conditional nature explicitly documented in evidence 9d12f2f.
- Stage1.4 checked in root plan at 221d607. Stage1 now 4/6, project 9/51 (17.6%).
- CI 48554090830 SUCCESS 42/42 tests; explicit COMMIT-before-ERROR and Sales-Post/Whse transaction sites protected by source-static regression, evidence dfdcb38.
- Stage1.5 remains open until integrated complete source-cited process narrative and branch-specific post-COMMIT failure outcomes. Stage1.6 final consistency still pending.

## 2026-12-10 — Stage1 Sales Order 6/6 completed (source-static); Stage2 active
- Created integrated source-cited business narrative at reports/datascrip/business_process/reconstructed/sales_order_process_narrative.md (be5d12b) and linked it from canonical reconstructed/sales_order.md (c8485d1).
- Original ZIP source anchor and canonical narrative/link consistency test CI 48556139516 SUCCESS 43/43, job 149185762996.
- Root plan 1.5 and 1.6 accepted at e463f40; Stage1 6/6, project 11/51 (21.6%). Source-static only; no NAV runtime execution claim.
- Next Stage2.1 Purchase Order entry, release/approval, vendor/dimension validations. No source/analyzer/fingerprint changes.

## 2026-12-10 — Stage2.1 Purchase Order started; canonical regeneration regression repaired
- CI 48556336988 failed: generated reconstructed/sales_order.md no longer retained manually inserted narrative link after workflow regeneration. Root cause: generated report is not a stable place for manually maintained content.
- Fixed regression to verify standalone source-cited narrative and stable evidence-register link (commits 6fb9b11, cfe8556, 447a215); CI 48556537305 SUCCESS 44/44, job 149187188405.
- Stage2.1 source inventory identifies Page50 release Codeunit415 at 190/195, reopen 241/243, custom approval and Codeunit439 approval paths, vendor/RC/dimension fields. Evidence 7bd5268. Stage2.1 not yet accepted.

## 2026-12-10 — Stage2.1 release/vendor/dimension gates
- Original ZIP focused CI 48557005579 SUCCESS 45/45 tests, job 149188843416.
- Codeunit415 release/reopen statuses, approval-entry gates, prepayment COMMIT then ERROR; Table38 vendor posting groups/RC/shortcut dimensions; Table39 Location/Owner, negative quantity and custom CU_CWM.CekQuantity documented c07539b.
- Stage2.1 remains open for custom approval state writes and Dept restriction reachability. Stage1 complete 6/6; Stage2 0/5; overall 11/51 (21.6%). No analyzer/source/fingerprint changes.

## 2026-12-10 — Stage2.1 completed; Stage2.2 active
- CI 48557377264 SUCCESS 46/46 and CI 48557492177 SUCCESS 47/47, job 149190572816.
- Codeunit50104 custom approval state persisted via PurchHdr.MODIFY at 90/115/305/335; Page50 dispatch and Codeunit415 release/reopen/CheckDept, Table38/39 guards documented 1023c12.
- Stage2.1 checked off in root plan 3516fc5. Stage2 1/5, project 12/51 (23.5%).
- Stage2.2 source-static CU5761/5762→CU5760→CU90 receipt and conditional put-away initiated; posted warehouse receipt keys and put-away lifecycle outstanding. No source/analyzer/fingerprint changes.

## 2026-12-10 — Stage2.2 inbound WMS receipt and custom receive+invoice coupling
- CI 48557900959 SUCCESS 48/48, CI 48558015272 SUCCESS 49/49, CI 48558204701 SUCCESS 50/50.
- CU5760 posted warehouse receipt header INSERT 500, receipt source keys 493/515-550, put-away creation CU7313.RUN 765, CU7307 registered put-away posted receipt Qty Put Away MODIFY 588 documented cbfb9f9.
- Critical Datascrip custom CU5760:341 Receive TRUE and :346 Invoice TRUE (commented out FALSE :345) before CU90 PurchPost.RUN; CU90 posted purchase receipt/invoice headers/lines and ledger dispatch inventoried, evidence 6fd7c19.
- Stage2.2 still open for exact PostedWhseRcptLine INSERT owner and guarded invoice outcomes. Stage2 remains 1/5, project 12/51. No source/analyzer/fingerprint changes.

## 2026-12-10 — Stage2.2 accepted, Stage2.3 active
- CI 48558463713 SUCCESS 51/51. Discovered WITH PostedWhseRcptLine DO BEGIN at CU5760:518 and unqualified INSERT at :547; this persists non-temp Table7319 and resolves prior false-negative search.
- CU5760:340-346 Purchase Order Receive TRUE, Invoice TRUE, and WhseSetup Receipt Posting Policy guarded success/error paths :355-365. Documented 60525ae; root plan 32234e6.
- Stage2 now 2/5, project 13/51 (25.5%). Stage2.3 invoice and item/value/vendor/G/L ledger lineage next. No source/analyzer/fingerprint changes.

## 2026-12-10 — Stage2.3 invoice and ledger lineage
- CI 48558687255 SUCCESS 52/52, job 149194803926.
- CU90 receipt and invoice posted headers/lines, receipt-to-invoice matching, CU12 vendor/G-L ledger and CU22 item/value ledger paths documented 616a25c.
- Stage2.3 remains open for branch-specific source assertions, direct-vs-WMS transaction boundary and complete invoice narrative. Stage2 2/5, overall 13/51 (25.5%).

## 2026-12-10 — Stage2.3 accepted, Stage2.4 active
- CI 48559286680 SUCCESS 53/53 source-anchor assertions, CI 48559410669 SUCCESS 54/54, job 149197361811.
- CU91/92 direct Receive/Invoice combinations; CU5760 custom WMS Receive+Invoice; CU90 posted receipt/invoice and receipt matching; CU12 vendor/G-L and CU22 item/value ledger; CU90/CU5760 explicit COMMIT and error gates. Evidence 4e8ae8f; plan 2b324df.
- Stage2 3/5; project 14/51 (27.5%). Next Stage2.4 vendor payments/application/settlement/reversals. No source/analyzer/fingerprint changes.

## 2026-12-10 — Stage2.4 vendor payment, application and reversal
- CI 48559668047 SUCCESS 55/55, job 149198281098.
- Page256 Payment Journal and CU225 journal application, CU13 batch→CU12 PostVend; CU227 posted application/unapply; CU367 void and CU17 reversal source-static evidence f12a7e2.
- Detailed Vendor Ledger Entry Table380 persistence, bank ledger and partial/full application remain active. Stage2 3/5, project 14/51 (27.5%). No source/analyzer/fingerprint changes.

## 2026-12-10 — Stage2.4 accepted, Stage2.5 active
- CI 48559974210 SUCCESS 56/56; CI 48560092307 SUCCESS 57/57; CI 48560224242 SUCCESS 58/58, job 149200248869.
- Verified Page256 custom Dept434 AreaCode guard, Page256→CU225→CU13→CU12 payment/application, persisted vendor Table25, bank Table271, detailed vendor Table380 via CU12:2310-2322 and 3099-3123, partial/full conditions, CU227 unapply CU12:4092-4111, CU17 reversal. Evidence 28b6b3a; plan af498625.
- Stage2 4/5, project 15/51 (29.4%). Next Stage2.5 focused regression/evidence consistency. Source/analyzer/fingerprints unchanged.

## 2026-12-10 — Stage2.5 accepted; Stage2 5/5 complete; Stage3.1 active
- CI 48560458056 FAILED due to test-only regex escaping in new evidence consistency check. Fixed via commit 85e37651. CI 48560571392 SUCCESS 59/59, job 149201476311.
- Stage2 evidence register status verified source-static (28b4e56), root checklist 2.5 checked (fddeac9). Stage2 5/5; project 16/51 (31.4%).
- Active Stage3.1 Warehouse setup/location/bins, pick/shipment/receipt/put-away. No NAV runtime posting proof; no source/analyzer/fingerprint modifications.

## 2026-12-10 — Stage3.1 initial warehouse inventory
- CI 48560831253 SUCCESS 60/60, job 149202394037. Table14 location settings, Table7354 bin/zone, Table5766/5767 activity types, CU5760 receipt, CU5763 shipment, CU7307 pick, CU7313 put-away, CU50051 custom WMS; evidence 6a26741.
- Table7355 not in source ZIP; do not assume object. Stage3.1 remains active for focused assertions and error/COMMIT boundaries. Stage2 complete; project 16/51 (31.4%).

## 2026-12-10 — Stage3.1 accepted; Stage3.2 Transfer Orders active
- CI 48561272323 SUCCESS 61/61 source context; CI 48561408094 SUCCESS 62/62 source assertions, job 149204449171.
- Table14 location settings, Table7354 Bin Zone/Bin Type, Table5766 access, CU5760/5763 warehouse source posting, CU7307 pick and put-away registration, CU7313 activity creation verified source-static. Corrected Cross-Docking vs Directed Put-away and Pick predicate in evidence 5081cfa. Plan d3b7b8a.
- Stage3 1/5, project 17/51 (33.3%). Next Stage3.2 Transfer Orders. Source/analyzer/fingerprint unchanged.

## 2026-12-10 — Stage3.2 Transfer Orders initial inventory
- CI 48561660334 SUCCESS 63/63, job 149205341313. Page5740 Transfer Order warehouse creation actions, Table5740 location/loan/ownership, CU5704 shipment and CU5705 receipt, WMS CU5760/5763 declarations, early COMMIT. Evidence 071c46a.
- Stage3.2 remains active pending persistent posted writes, CU22 in-transit ledger and actual WMS transfer CASE assertions. Stage3 1/5; project 17/51 (33.3%).

## 2026-12-10 — Stage3.2 accepted, Stage3.3 Item Journals active
- CI 48562121537 SUCCESS 64/64, CI 48562257378 SUCCESS 65/65, job 149207480724. CU5704/5705 persisted posted transfer 5744-5747 and Codeunit22 transfer Item Journal from→in-transit→to; WMS CU5763/5760 dispatch; early COMMIT and partial quantity. Evidence 3431b85, plan 511e61d.
- Stage3 2/5, project 18/51 (35.3%). Stage3.3 Item Journals next; source/analyzer/fingerprint unchanged.

## 2026-12-10 — Stage3.3 Item Journals initial inventory
- CI 48562477876 SUCCESS 66/66, job 149208280294. Page40 adjustment-only UI, Table83 types, CU21 owner guard, CU23→CU22 posting, Report790 physical count adjustment, CU22 value writer. Evidence a38cfde.
- Stage3.3 active pending Item Ledger Entry persistent writer and focused source assertions; project 18/51 (35.3%).

## 2026-12-10 — Stage3.3 accepted, Stage3.4 reservations active
- CI 48562953299 67/67, 48563088702 68/68, 48563218453 SUCCESS 69/69, job 149210860456. CU22 actual ItemLedgEntry.INSERT, ValueEntry.INSERT, Ownership.INSERT with source/qty/location gates, Report790 physical count and CU21 checks. Evidence f557855, plan 7efc0fe.
- Stage3 3/5; project 19/51 (37.3%). Next Stage3.4 reservations, item tracking, ownership and ledger consistency. Source/analyzer/fingerprint unchanged.

## 2026-12-10 — Stage3.4 reservation/tracking inventory
- CI 48563466876 SUCCESS 70/70, job 149211754249. Table337 Reservation Entry, Table336 Tracking Specification, CU99000845 Reservation Management, CU6500 Item Tracking Management, Table50035 Ownership Ledger. Evidence 6738b6d.
- Stage3.4 remains active pending reservation persistence/consumption and focused assertions. Stage3 3/5; project 19/51 (37.3%).

## Stage 3.4/3.5 — reservation and WMS context extraction
- Added focused original-ZIP source inventory test at dfac5aa1b004bd1338351b1191a873d013e87116. CI not yet observed; no acceptance changes. Candidate fingerprints unchanged.

- Stage3.4/3.5 run 48565620669 succeeded; run 48567946218 executed 72 tests, three failures due to procedure names asserted against assignment lines 787/792/797. Fixed actual assignment anchors and expanded WMS callsite extraction in 1e6c5df490ef6c5d7e7d9cda64e979547a1647d3. Acceptance pending CI.

Stage3.4 accepted: CI 48568973917 passed 72/72 after corrected assignment anchors. Stage3.5 remains open; static source evidence only.

- Stage3.5 accepted CI 48569755041 (73/73, 8.721s), commit 9f71c77. Stage3 complete 5/5; next Stage4. No fingerprint change or retracing. Static evidence only.

- Stage4 started; original ZIP sales return inventory test b5382727083842e724d26dbe02baf604b5b2a8ef. Corrected stale aggregate progress/checkpoint to 21/51 (41.18%), active Stage4.1. CI pending.

- Stage4 inventory 74/74 CI 48573564760; entry contract 75/75 CI 48575240336. Combined posting/ledger/reversal test ad2bd788; acceptance pending.

- Stage4 static reconstruction completed 4/4; CI 48575816144 76/76 (7.909s); corrected failed anchor in 80507069. Report 8ffa7808. Static limitations documented; no fingerprint change. Next Stage5.

- Stage5 started combined P2B source discovery 37ef986; CI pending, no fingerprint changes.

- Stage5 completed 7/7 static reconstruction; CI 48579426587 78/78, report 12d62fc. P2B acronym expansion unverified; Close is not ledger completion; no runtime validation or fingerprint changes. Next Stage6.

- Stage6 completed 3/3 static reconstruction; CI 48581562736 80/80, report 00157f4. CU5814 undo return shipment source discovered; no runtime validation or fingerprint changes. Next Stage7.

- Stage7 completed 5/5 static reconstruction; CI 48582259562 82/82, report 9bb363c. No runtime validation or fingerprint changes. Next Stage8.

- Stage8 partial 3/5; 84/84 tests CI 48603547414; evidence 6cef840. Remaining 8.3 inventory period close and 8.4 full inventory triage.

- Stage8 completed 5/5 static scope; CI 48604211033 85/85; 527 custom objects triaged, CU5820 closing traced. Runtime and indirect-call gaps retained. Next Stage9.

- Stage9 completed 6/6; RBP 51/51 static acceptance criteria. CI 48606100047 87/87, incremental integration success. Canonical registry and final coverage/handoff published at a648c38 and 072a162. No fingerprint change/retracing. Runtime, batch lifecycle, indirect calls and end-to-end MCP gaps retained.
