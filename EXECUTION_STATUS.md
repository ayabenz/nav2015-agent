## 2026-12-08 — Current pipeline verification after documentation update

- Current documentation branch HEAD at the time of this checkpoint: `f952517afb198eb1bc18912c6395df9544b2b3a1` (`datascrip`). The latest pipeline source export analyzed by this cycle is pinned separately as `87521441b867f7748d1f43a23b23cadf0b75d222`; do not confuse the documentation HEAD with the NAV source SHA used by analysis artifacts.
- NAV Agent Tests [47981808005](https://github.com/ayabenz/nav2015-agent/actions/runs/47981808005): **473 passed, 1 skipped**; run conclusion success.
- Source Object Cache [47981895107](https://github.com/ayabenz/nav2015-agent/actions/runs/47981895107), Incremental Source Analysis [47981980585](https://github.com/ayabenz/nav2015-agent/actions/runs/47981980585), Extended Entry-point Validation [47982131585](https://github.com/ayabenz/nav2015-agent/actions/runs/47982131585), and Global Business Process Analysis [47982307408](https://github.com/ayabenz/nav2015-agent/actions/runs/47982307408): all succeeded for source SHA `87521441b867f7748d1f43a23b23cadf0b75d222`.
- Hardened Candidate Inventory [47982402505](https://github.com/ayabenz/nav2015-agent/actions/runs/47982402505): **success**. Prepare, bootstrap, all 32 worker shards (31 shards × 25 candidates and final shard × 10), aggregate, and finalization succeeded. The aggregate committed refreshed candidate outputs at commit `335b310c2add5b4ec4a6f8fc13645167ce16c137`; later documentation commits advanced branch HEAD.
- Consolidated inventory currently records **785/785 generated**, 0 remaining: 579 call-graph, 181 object-structure, and 25 UI-navigation analyses. Evidence classes: 579 source-dependency, 138 structural-source, 25 UI-navigation, and 43 metadata-only. This is candidate inventory coverage, not proof that all 785 objects have complete executable business-process traces.
- Quality limitations remain visible in the summary: 332 candidates have zero indexed procedures, 206 have zero reachable procedures / zero procedures in their candidate trace, 272 unresolved CALL targets across candidates, and zero truncated traversals. Conditional logic is unevaluated static evidence: 10,911 of 10,913 analyzed procedures have condition analysis, with 27,608 IF nodes and 1,427 CASE nodes; 11,785 field references resolved and 841 unresolved; 1,975 Option members resolved and 307 unverified. No runtime evaluation was performed.
- Two older runs [47900308904](https://github.com/ayabenz/nav2015-agent/actions/runs/47900308904) and [47899889933](https://github.com/ayabenz/nav2015-agent/actions/runs/47899889933) remain Queued on obsolete source commit `bf26895df9a149501d699703f95933c69e33e45a`, with no jobs created. Newer source-pinned stages completed successfully. They should be cancelled by an operator with Actions write access if still queued; the connected GitHub operations available during this checkpoint did not expose a cancel-run action.
- Repository Actions artifact listing reported **20,694 artifacts** at the time of inspection (first page inspected; API total_count). Do not run repository-wide deletion as routine cleanup: current and historical candidate artifacts support reuse and diagnostics. Use dry-run selective cleanup and retention policy after confirming the durable registry/reports are committed.
- Next engineering priority: improve candidate trace quality and incremental correctness, especially resolving the 272 unresolved CALL targets, explaining the 206 candidates with no reachable trace, classifying the 43 metadata-only results, and testing candidate-specific dependency fingerprints plus full-vs-incremental equivalence. Keep NAV runtime validation blocked until an isolated matching NAV 2015 environment is available.
- This is a GitHub Actions observation checkpoint, not a new local test execution. Historical run evidence remains tied to its recorded source SHA and run IDs.

---

## 2026-12-05 — Candidate aggregation recovery verified

- Fix commit: `9bfd5ba6` (mixed ZIP/registry aggregation logic) plus `2166cd9a` (regression tests); recovery runner trigger commit: `b11ad17f`.
- NAV Agent Tests [47493433823](https://github.com/ayabenz/nav2015-agent/actions/runs/47493433823): **309 passed, 1 skipped**.
- Hardened candidate inventory [47493625221](https://github.com/ayabenz/nav2015-agent/actions/runs/47493625221): **success**. Prepare selected exact Global Analysis fingerprint `421507523ab52f5f505cfcc5108c89b544f29b5f2b8de96d9562342e7004d255`, validated 648 reusable ZIP artifacts (147,850,476 bytes), scheduled zero new candidates, and ran the zero-work aggregate path.
- Summary builder safely reused the previous consolidated summary because 137 candidate ZIPs were absent. It verified both fingerprints, exact 785/785 candidate coverage, completed registry status, each report path/file, and every ZIP that was present against its registry trace status. Summary generation and registry/report commit both succeeded.
- Published registry: 785 total / 785 completed / 0 remaining. Published summary: 785 rows; analysis kinds call_graph=579, object_structure=181, ui_navigation=25; trace/manifest mismatch count=0. Summary JSON blob `ff548297e85b1837a8f98a8ac3760f5f09db69d0`.
- Incremental Source Analysis [47493551209](https://github.com/ayabenz/nav2015-agent/actions/runs/47493551209): **success**. Warm path: 4,696 active objects, 4,696 reused, zero reparsed, zero added/changed/removed, zero affected. Published graph: 20,293 procedures, 77,482 edges, 49,546 table-usage rows, 5,031 custom-to-standard mappings. Fingerprint remains `421507523a...`.
- Final autonomous runner [47493918550](https://github.com/ayabenz/nav2015-agent/actions/runs/47493918550): **success**. It verified the candidate manifest is 785/785 complete with the current fingerprint and skipped duplicate candidate dispatch.
- The aggregate failure caused by 137 registry-backed candidates without ZIP artifacts is closed. Candidate-level selective execution and full-vs-incremental equivalence remain separate unfinished engineering milestones; do not mark the entire Incremental Analysis Engine production-ready until those pass.

## Candidate artifact recovery — 2026-12-05 14:15 +0700

- Stale candidate run [47492057564](https://github.com/ayabenz/nav2015-agent/actions/runs/47492057564) was cancelled after replacement dispatch. Six shards had already completed before cancellation; their manifests carry the stale `db19dd5e...` fingerprint and are rejected by the replacement.
- Replacement candidate run [47492686957](https://github.com/ayabenz/nav2015-agent/actions/runs/47492686957) selected the exact fingerprint-matched Global Analysis artifact `421507523a...` and candidate analysis fingerprint `182f72dcd...`.
- Prepare validated 648 reusable candidate artifacts and scheduled **0 pending candidates / 0 shards**. The committed registry already marks all 785 candidates complete; 137 entries were satisfied by the durable registry rather than a reusable ZIP artifact.
- Prepare and bootstrap completed successfully; the zero-work aggregate job is currently downloading the 648 reusable ZIPs. Final 785-candidate aggregate/commit status is not yet verified.
- The stale-run replacement guard was exercised successfully: runner [47492664962](https://github.com/ayabenz/nav2015-agent/actions/runs/47492664962) detected the stale workflow contract and dispatched the replacement; the old run was then cancelled.

## 2026-12-05 — Incremental Analysis Engine validation checkpoint

- Branch: `datascrip`; source implementation commit for the current engine: `9d19c89183667a72d0aeb8bcb72a2d9948769f18`; current regression coverage commit: `81bbab96435ea83710f3d8175b367db7dcb08b23`.
- NAV Agent Tests [47492417965](https://github.com/ayabenz/nav2015-agent/actions/runs/47492417965): **307 passed, 1 skipped**.
- Incremental Source Analysis [47491040492](https://github.com/ayabenz/nav2015-agent/actions/runs/47491040492): **success**. Full Datascrip graph contained 4,696 objects, 20,293 procedures, 77,482 edges, 49,546 table-usage rows and 5,031 custom-to-standard mappings. Warm/no-change run reused all 4,696 object files, reparsed zero, and reported zero added/changed/removed/affected objects.
- Impact plan artifact: `INCREMENTAL_IMPACT_PLAN.json`, mode `incremental`, `requires_full_analysis=false`, `affected_count=0`. Evidence artifact [15920193620](https://github.com/ayabenz/nav2015-agent/actions/runs/47491040492) and fingerprinted index artifact [15920567831](https://github.com/ayabenz/nav2015-agent/actions/runs/47491040492). Index manifest fingerprint: `db19dd5e3f3ebe9010cee974a81b37ea1e50c3f882a38712b448bcf1c8b5a942`; symbol and dependency DB SHA-256 checks passed.
- `src/nav_ai/incremental.py` now provides both object-level old/new dependency closure and `map_affected_candidates(plan, current_catalog, previous_catalog)`. Candidate mapping checks candidate roots, reachable procedures, table IDs, unresolved targets and truncated reachability. Changed/removed deltas without a previous catalog conservatively invalidate all candidates.
- Candidate-catalog diagnostic on the existing 785-candidate catalog: Codeunit 80 → 25 candidates; Codeunit 50082 → 1; Table 18 → 179. Generic all-edge reverse closure would mark 763/785 for Codeunit 80, so it must remain audit evidence and must not be the candidate rerun selector.
- Fingerprint scope corrected: `src/nav_ai/incremental.py` is excluded from Global Analysis, Extended Validation and candidate-trace analyzer fingerprints. The stable published Global Analysis fingerprint recomputes to `421507523ab52f5f505cfcc5108c89b544f29b5f2b8de96d9562342e7004d255`; candidate analysis fingerprint compatibility returns to `182f72dcdcb6ac1d72bb4cf5153a5a0cd27689636595751142c7dae7d90af775`. This prevents planner-only changes from invalidating NAV analysis outputs.
- Candidate workflow now requires an exact Global Analysis fingerprint match. The autonomous runner detects an active candidate run using a stale workflow/fingerprint contract and dispatches a replacement; candidate workflow concurrency permits the replacement to cancel the stale run.
- Stale run incident: candidate inventory [47492057564](https://github.com/ayabenz/nav2015-agent/actions/runs/47492057564) selected the newer, stale Global Analysis fingerprint `db19dd5e...`, rejected all 785 old candidate manifests, and began 32 shards. Replacement guard is committed and tests pass; verify that a replacement run starts with fingerprint `421507523a...`, reuses the 785 existing results, and cancels the stale run.
- Remaining boundary: candidate mapping is a tested helper but is not yet wired into Hardened artifact reuse. Selective candidate execution and full-vs-incremental equivalence tests remain open.

## 2026-12-05 — Incremental Analysis Engine implementation checkpoint

- Branch: `datascrip`; current HEAD at checkpoint: `03256869d7860c610b72b61336223163427e0fdf`.
- Added `src/nav_ai/incremental.py`: conservative object-level invalidation planner. It normalizes manifest identities (for example `Codeunit:10` → `Codeunit 10`), computes reverse dependency closure over both old and new graphs, retains removed nodes in the audit plan, and records dependency distance.
- Full invalidation is required when prior manifest/graph state is missing, manifest schema changes, parser version changes, or the previous dependency graph schema is incompatible.
- Added `tests/test_incremental_impact_plan.py` covering old/new graph closure, deleted dependents, cold start, parser-version invalidation, manifest-schema invalidation and incompatible prior graph schema.
- Updated `.github/workflows/nav-incremental-analysis.yml` to snapshot the previous manifest and dependency DB before ingestion/rebuild, run the planner after the current dependency graph is built, and upload `INCREMENTAL_IMPACT_PLAN.json` with the evidence artifact.
- Updated `docs/INCREMENTAL_ANALYSIS.md` and `MASTER_PLAN.md` with the current capability boundary. Downstream indexes and candidate traces are still full rebuilds; selective candidate execution is not yet enabled.
- NAV Agent Tests run [47490824207](https://github.com/ayabenz/nav2015-agent/actions/runs/47490824207) on commit `03256869`: **299 passed, 1 skipped**.
- An earlier test run [47490540755](https://github.com/ayabenz/nav2015-agent/actions/runs/47490540755) failed on an outdated assertion in the newly added test; the assertion and fixture were corrected, and the later 299/1 run passes.
- Incremental Source Analysis run [47490511520](https://github.com/ayabenz/nav2015-agent/actions/runs/47490511520) is still running on older commit `7710ae87` and is at dependency-graph generation. It does not include the final planner integration and is not authoritative for this implementation.
- Current planner-enabled Incremental Source Analysis run [47490774329](https://github.com/ayabenz/nav2015-agent/actions/runs/47490774329) is queued behind that older run. It is pinned to `93c27a74`, which includes the planner and workflow integration. Verify its impact-plan artifact and fingerprint before treating this milestone as validated.
- Next engineering step after planner validation: map impacted object IDs to the candidate catalog, then design candidate-specific input fingerprints and selective candidate reruns. Do not bypass existing global-fingerprint checks until candidate equivalence tests prove unaffected traces are safe to reuse.

# Execution Status

**Repository:** ayabenz/nav2015-agent  
**Branch:** datascrip  
**Checkpoint created:** 2026-11-30  
**Last known verified test commit:** 77412268  
**Current execution:** Full Datascrip static validation of extended entry points.

## Current status
- Latest verified test result before this batch: 231 passed, 1 skipped (Actions run 46454905628, commit 77412268).
- New validation runner and workflow committed:
  - 0862ca08 — add full-source extended entry-point validation runner.
  - befb07ba — add GitHub Actions workflow.
  - de59d5b0 — include validation-summary regression test in workflow.
  - ee34f7d9 — add validation-summary regression test.
- New workflow run observed: 46457553084 (in progress at commit befb07ba).
- Test runs observed: 46457546648 and 46457552767 (in progress at last inspection); a further test run is expected after the test fixture commit.
- Legacy inventory run 46454439338 is still in progress on stale commit 77663a4e; its generation step began before later fixes. Do not treat it as verification of the latest code.
- Latest known inventory failure 46454124171 was a Python SyntaxError in business_inventory.py caused by literal escaped newline sequences. The source was subsequently corrected; the old run is historical.
- Last successful inventory run 46446452320 generated an earlier candidate inventory, not a complete 4,696-object business-process inventory.
- Latest verified test run is a regression baseline only; the full Datascrip feature scan is not yet verified.

## Extended entry-point work
| Feature | Implementation / fixture coverage | Full Datascrip scan |
|---|---|---|
| Typed Codeunit/object variables | Implemented; scope/shadowing tests | Pending |
| Dynamic RUN | Implemented; numeric/named/alias/conflict tests | Pending |
| Event Subscriber/Publisher | Implemented; source declaration matching tests | Pending |
| Job Queue | Source candidates and explicit snapshot mapper; redaction tests | Pending; no live NAV Job Queue snapshot |
| Individual Table field triggers | Per-field body, control flow, metadata and branch call mapping; fixture tests | Pending |

## Workflow audit (history snapshot: 888 runs)
- NAV Agent Tests: 441 success, 327 failure. The most recent failure (46454765250) was a NameError in invocation_graph.py; fixed and superseded by successful run 46454905628 (231 passed, 1 skipped). Other recent failures were transient development revisions, including SyntaxError in business_inventory.py, and are superseded by the later passing revision.
- NAV Datascrip Business Process Inventory: 3 success, 7 failure, 12 cancelled, 1 in progress. Latest failure 46454124171 had the same SyntaxError in business_inventory.py. Run 46454439338 is still on an older commit and must be inspected to terminal status.
- Custom Process Wave 002: one historical push/rebase failure; a later run succeeded.
- Custom Process Wave 004: one historical trace failure; a later run succeeded.
- Custom Process Wave 005: two failures; a dedicated retry workflow later succeeded. Its success must be checked against artifact content before treating the cohort as verified.
- Archive Datascrip Inventory Artifact: one historical commit failure; a later archive run succeeded.
- NAV object extraction: seven historical failures; later successful runs exist.
- NAV transfer posting caller audit: two historical failures; later successful runs exist.
- Historical failed attempts are not blindly rerun when a later successful run verifies the same intended workflow/output. Detailed classes and evidence are in WORKFLOW_FAILURES.md.

## Next actions
1. Wait for and inspect run 46457553084; verify full archive scan and artifact.
2. Inspect test run(s) after commit ee34f7d9; require a clean final result.
3. Inspect terminal status/logs of stale run 46454439338.
4. If full scan succeeds, review unresolved entries and real source patterns; add targeted fixtures and rerun.
5. Update checkpoints with exact counts, artifact ID, digest and final verification commit.
6. Continue full inventory batches and stocktake evidence readiness without redoing verified source work.

## Runtime boundary
No NAV runtime transaction, event dispatch, Job Queue execution, or Table field trigger firing has been executed by GitHub Actions. Those require the matching NAV 2015 application/server and safe company data. Static CI must not be represented as NAV runtime execution.


## Autonomous GitHub runner (2026-11-30)
- Added `.github/workflows/autonomous-project-runner.yml` to `datascrip` and the repository default branch `main`.
- Commits: `528b3bef` (initial runner on datascrip), `c18cae8c` (runner on default branch), `86874e90` (immediate push activation), `d4babf4b` (stop blind retries for failed current-HEAD stages), `fc40578a` (same failure gate on default branch).
- Added `docs/AUTONOMOUS_EXECUTION.md` (`90de97dc`).
- Pipeline: NAV Agent Tests → Extended Entry-point Validation → Business Process Inventory.
- Triggers: push/manual dispatch on datascrip; 15-minute schedule and workflow_run chaining from default branch main.
- Duplicate active stages are avoided. A failed current-HEAD stage creates a durable issue and blocks blind retry until a corrective commit changes HEAD.
- Important: this is repository-side workflow orchestration, not an autonomous AI code-repair agent. It cannot inspect arbitrary logs and safely modify code without an external coding agent or active ChatGPT session.
- Important: legacy inventory runs used `--limit 3`. The current workflow supports `--offset`/`--limit`, defaults to 10, persists a global batch manifest, and the autonomous runner chains sequential batches. The first new batch is still running; full 785-candidate completion is not yet verified.
- Actual NAV runtime tests remain externally gated by a matching safe NAV 2015 environment.


## Autonomous runner verification update
- Added `workflow_dispatch` to `.github/workflows/python-tests.yml` so the runner can start the test stage through the GitHub Actions API (commit `2de07b84`).
- Fixed the runner's first failure, run `46460911071`: GitHub returned HTTP 422 because NAV Agent Tests did not yet declare `workflow_dispatch`. The missing trigger is now present.
- Added relevant-path comparison against the latest successful run so checkpoint/documentation-only commits do not cause endless test/validation loops.
- Added `pending` to active workflow states to avoid duplicate dispatch while a workflow is waiting for a runner.
- Latest full test run: `46528341166`, **241 passed, 1 skipped**, commit `d7bb2168`.
- Latest runner execution: `46461474075`, success, commit `ef5240bc`.
- Extended validation run `46461012841` is still in progress (job `validate`); it is not yet verified. On success, the default-branch runner will dispatch the inventory stage.
- Runner now stops on an unsuperseded failed/cancelled current-HEAD stage and opens a GitHub issue instead of blindly retrying. It resumes after a corrective commit or scheduled recovery.


## Latest checkpoint — 2026-12-01

### Verified current results
- Extended Entry-point Static Validation succeeded: [run 46461012841](https://github.com/ayabenz/nav2015-agent/actions/runs/46461012841), validated source revision `c09d2e0166c556033a3c4d54136841f2e1833236`.
- Full source/graph reconciliation: **4,696 source objects = 4,696 graph objects**, with zero missing on either side.
- Extracted counts: 11,022 typed object-variable calls; 1,504 dynamic RUN expressions; 0 EventSubscriber/publisher attributes; 21 Job Queue source evidence records; 4,157 individual Table field triggers.
- Typed calls: 9,564 procedure resolutions, 1,419 built-in methods, 39 unresolved custom procedure resolutions.
- Dynamic RUN: 810 non-zero indexed targets, 221 unresolved expressions, and 473 object-ID-0 results (not indexed targets).
- Table triggers: 3,609 OnValidate and 548 OnLookup; 2,353 have branch/control-flow call mappings. CUSTOM scope: 280 triggers across 24 Tables, 157 with branch-call mappings; zero VAR-only bodies.
- Detailed durable report: `reports/datascrip/runtime_validation/EXTENDED_ENTRYPOINT_STATIC_VALIDATION.md`.
- Artifact ID `15398269633`; SHA-256 `dcb0fadd3e0d1acf38ebc87bba1b7f76226e1076451c8d71cb5ae774e97adffe`.

### Autonomous runner repair
- Fixed invalid JavaScript regular-expression escaping in the runner's validation-path patterns.
- Synchronized the runner workflow between `main` and `datascrip`; added push activation for both branches.
- Latest runner checks succeeded on both branches: main run `46522995140`; datascrip run `46523001660`.
- Earlier runner syntax failures `46462395222` and `46461822637` are superseded by successful runner executions.
- Earlier validation/test failures were inspected and superseded by later passing results. Issue #5, which tracked a cancelled validation run, was closed after successful replacement validation.

### Inventory scope — still incomplete
- Candidate discovery catalog contains **785 ranked candidates**.
- Legacy successful inventory run `46462367894` used `--limit 3`; the current batch workflow defaults to 10 and is tracked by `batch_state.json`.
- The artifact contains three main inventory traces (Page 46, Page 47, Page 50000) plus 24 separate cohort traces across five waves: **27 distinct candidate reports**, not 785.
- Object entry-point evidence: 4,073/4,696 objects (86.7%); 623 objects have no mapped static entry-point evidence. This does not establish that they are unused.
- Do not describe the inventory as complete until all candidate batches have been traced and reconciled.

### Runtime boundary and next work
1. Expand the 785-candidate inventory in bounded batches without overwriting prior completed traces.
2. Investigate the 39 unresolved typed procedure calls and 221 unresolved dynamic RUN expressions; preserve unresolved status where source evidence is insufficient.
3. Use an explicit, redacted Job Queue Entry snapshot to verify configuration; source references alone are not configuration evidence.
4. Execute actual Job Queue, dynamic RUN and individual field-trigger scenarios only in the safe NAV 2015 test environment described by open issue #4.
5. No NAV transaction, event dispatch, Job Queue execution, or Table field trigger firing has been proven by GitHub CI.


## Batch-offset implementation and latest CI — 2026-12-01

- Added `--offset` to `discover`, `map-processes`, and `inventory`; mapping and progress output now distinguish the selected batch from the total ranked candidate count.
- Progress checkpoints distinguish `batch_complete` from global `complete`. Each offset batch must use its own output directory to preserve prior reports.
- Added regression coverage for disjoint discovery/mapping/inventory batches.
- Latest full test suite: **241 passed, 1 skipped**, run `46528341166`, commit `d7bb2168`.
- Latest full-source extended validation: **success**, run `46523815035`, commit `b40215fd`, artifact `15428742124`, digest `92b274bbba8235748296b0bb44d7301fa652741e7e61b0e78dd8888fb19ce5d4`.
- The corrected validation scan reconciled all 4,696 source objects with all 4,696 graph objects. Counts: 11,022 typed calls, 1,504 Dynamic RUN expressions, 0 event attributes, 21 Job Queue evidence records, 4,157 individual field triggers.
- Added unresolved target audits:
  - `reports/datascrip/runtime_validation/DYNAMIC_RUN_UNRESOLVED_CUSTOM_AUDIT.md`
  - `reports/datascrip/runtime_validation/TYPED_OBJECT_CALL_UNRESOLVED_AUDIT.md`
- Inventory run `46523802988` was still running on an older revision at last check; run `46523814978` was queued for the newer offset-capable inventory code. Do not treat the older run as verification of the latest code.
- `.github/workflows/datascrip-inventory.yml` now exposes manual `offset` and `limit` inputs and stores non-zero offset batches in separate directories. Its default automated batch size is 10.
- Automated execution of all 785 candidates and merging all batch outputs remain unfinished. No NAV runtime transactions or actual event/Job Queue/field-trigger executions have been verified.


## Automatic inventory batch controller — implementation checkpoint

- `.github/workflows/datascrip-inventory.yml` now accepts manual `offset` and `limit` inputs, defaults to 10 candidates, writes per-batch output to separate directories, and persists compact progress plus `batch_state.json` to Git.
- The global state tracks sequential offsets, total candidates, run URLs, aggregate generated/unavailable trace counts, and explicit blocked/complete flags.
- `.github/workflows/autonomous-project-runner.yml` now reads the committed state and dispatches the next inventory batch after a successful batch. It also resumes from the last checkpoint during scheduled recovery.
- Runner syntax/logic workflow checks succeeded after the change: datascrip run `46525741657`; main run `46525757340`.
- First live execution of the new batch-state workflow has not yet occurred. Older inventory runs `46523802988` (in progress) and `46523814978` (pending) were created with the previous workflow definition. Let them terminate; then scheduled recovery should launch the new batch workflow.
- All-785 coverage remains unverified until the global manifest says `complete: true`. Batch outputs are preserved separately; a single merged process inventory report remains future work.


### First new batch run queued
- New workflow run `46525972567` is queued with the batch-capable inventory workflow at commit `b622fb78`; it will run after the older inventory run `46523802988` releases the concurrency group.
- This is the first run configured with default batch size 10 and global batch-state generation. Automatic progression cannot be considered live-verified until this run completes, commits `batch_state.json`, and the runner dispatches the next offset.


### Inventory run transition
- Older inventory run `46523802988` completed successfully; artifact `15429392304` (about 55 MB).
- Its queued successor was cancelled after the batch-capable workflow was committed.
- New batch-capable run `46525972567` is now actively generating the first batch (offset 0, limit 10). Its setup and source archive verification steps succeeded; generation is in progress.
- The global state/next-offset handoff has not yet been observed. Verify the state commit and next dispatched run before calling the batch controller end-to-end verified.


## Table field trigger parser correction — 2026-12-01

- A deeper artifact audit found the field-section scanner treated indented `BEGIN` lines as new NAV object sections. This caused later fields in the same Table to be skipped, in addition to truncating triggers beginning with a `VAR` block.
- Corrected section recognition to the exact two-space NAV export section indentation and extended trigger extraction through local `VAR` declarations into the matching `BEGIN/CASE ... END` body.
- Added a regression test proving both OnValidate and OnLookup bodies are extracted separately and the first field does not absorb the second.
- Current full tests: **241 passed, 1 skipped**, run `46528341166`.
- Full-source validation after this parser correction succeeded as `46528341108`; the corrected 4,157-trigger counts are recorded in `EXTENDED_ENTRYPOINT_STATIC_VALIDATION.md` and `TABLE_FIELD_TRIGGER_EXTRACTION_AUDIT.md`.


- Audit of the previous 1,512-trigger artifact found **361 trigger bodies containing only `VAR`**, including 26 CUSTOM triggers. The corrected scan now extracts 4,157 triggers and has zero VAR-only bodies.


## Historical workflow failure audit

- Inventory run `46454124171`: Python SyntaxError from an accidentally literalized newline escape in `business_inventory.py`; corrected. Later inventory run `46462367894` succeeded.
- Validation/test runs `46459835129` and `46460046221`: invocation-graph test expected `typed_object_run`, but the edge was emitted as a generic typed procedure call; corrected. Later tests passed.
- Recent Table-trigger validation failures `46528136680` / `46528160586`: new regression test exposed that indented BEGIN lines changed the parser's section state; fixed with exact section indentation and VAR-block parsing. Latest focused/full unit suite passed 241 tests (1 skipped).
- Runner failures caused by invalid regular-expression escaping and downstream stale failed workflow completions have been superseded by successful runner runs `46529027694` (datascrip) and `46529036070` (main).
- Issues #8 and #9 created for the superseded test/validation failures were closed after the corrective test run. No open runner-blocked issue remains; issue #4 is the external NAV runtime environment prerequisite.


## Inventory batch checkpoint 0

- First batch run `46525972567` completed successfully.
- Committed `reports/datascrip/business_process/batch_state.json` records 785 total candidates, offset 0, 10 completed, 10 trace successes, 0 trace failures, next offset 10, `complete=false`.
- A second run `46527085793` (queued by the old push trigger before it was removed) is currently running. It is expected to refresh the initial batch state with a source revision and then the runner should continue at offset 10. This is a one-time duplicate of batch 0, not a second batch of unique candidates.
- Do not count all 785 as complete until the manifest reaches `complete=true`.


## Validation ZIP persisted to Git

- Added `.github/workflows/persist-validation-artifact.yml` on both branches. It persists the successful extended-validation ZIP after a validation run, and can select the latest successful run after a report update.
- Persistence workflow run `46530667240` succeeded and committed `reports/datascrip/runtime_validation/extended-entrypoint-validation.zip`.
- ZIP SHA-256: `7d49b5ff24829bb5b061a547f9259de16f23b685d8b0b8b17e36b03a8d2a937d`; Git commit `d4a8916`.
- Future successful extended-validation runs will persist their ZIP automatically.


## Current extended source-validation checkpoint — 2026-12-01

The corrected full-source validation completed successfully at run [46528341108](https://github.com/ayabenz/nav2015-agent/actions/runs/46528341108), commit `d7bb2168411ab2e8f91d4c0b107206c329db722f`, artifact `15430049064`.

- Source / graph reconciliation: **4,696 / 4,696**, with zero objects missing on either side.
- Individual Table field triggers: **4,157** (3,609 OnValidate; 548 OnLookup); all 4,157 have control-flow and field identity; 2,353 have branch-call mappings; no body contains only VAR.
- CUSTOM Table subset: **280 triggers across 24 CUSTOM Tables**, with 157 branch mappings.
- Typed object-variable calls: 11,022; 9,564 indexed procedures; 1,419 built-in/platform methods; 39 previously classified unresolved. A follow-up parser now checks Query member names against Query ELEMENTS metadata, separating verified Query column references from the remaining unresolved Codeunit members.
- Dynamic RUN: 1,504; 810 non-zero indexed targets; 221 unresolved expressions; 473 PAGE.RUN(0) special default-page dispatch expressions, not missing object IDs.
- EventSubscriber and publisher attributes: zero in the complete source export.
- Job Queue evidence: 21 records, including standard Table 472 and 20 source-consumer candidates. No configured Job Queue Entry or execution is proven.
- Latest full unit suite: **242 passed, 1 skipped**, run `46530745281`.
- Follow-up validation run `46530460207` succeeded with artifact `15432796390`; it confirms 473 `PAGE.RUN(0)` special page-selection markers and 221 unresolved expressions. Query-ELEMENTS-aware validation run `46531214704` is now running on commit `f4f84bcd`.
- Inventory batch run `46527085793` completed successfully: 10/785 candidates, 10 successful traces, 0 failures; artifact size 103,931,263 bytes. Its batch_state source_sha is `5d7c35f0`, stale against current source (including the latest entrypoint parser changes). The checkpoint still points to offset 10, but it must restart at offset 0 after current-source validation succeeds.
- Artifact ZIP is persisted in Git at `reports/datascrip/runtime_validation/extended-entrypoint-validation.zip`; persistence workflow run `46530667240` succeeded.
- Real NAV runtime execution remains blocked on the non-production NAV 2015 environment in issue #4. Static CI does not prove invocation, event dispatch, Job Queue execution, trigger firing, commit, or execution order.


## Inventory workflow YAML repair — 2026-12-01

- After synchronizing stage workflows to the default branch, GitHub reported `.github/workflows/datascrip-inventory.yml` as a failed workflow with no jobs.
- Root cause: a duplicated trailing YAML/shell block remained after the `Upload inventory artifact` step. This made the workflow file invalid.
- Removed the trailing duplicate block and synchronized the corrected inventory workflow to both `datascrip` and `main` (commit `33fc7f7a` / `a091e27f`).
- The workflow now exists on the default branch, has `workflow_dispatch`, and can be dispatched by the autonomous runner. The currently running initial duplicate batch was started before this repair and remains separate.


## Recovery orchestration update — 2026-12-01

- Runner now treats an active Actions run as stale only after its last update exceeds a stage-specific grace period: tests 30 minutes, extended validation 2 hours, inventory 4 hours. This prevents genuinely long-running jobs from being duplicated while allowing recovery from orphaned runs.
- Inventory and validation concurrency groups were versioned to `v2`, so a stale run in the previous group cannot indefinitely block a recovery run.
- Inventory publication now compares the checked-out source revision with current `origin/datascrip` and refuses to publish stale checkpoints/reports if any inventory-relevant source or graph input changed during the run.
- Runner recovery workflow passed on datascrip run `46531789961`; the synchronized main copy also passed run `46531308964`.
- A malformed duplicated trailing shell fragment in the inventory workflow briefly caused GitHub to register the workflow filename as the run name with no jobs (`46531798072`, `46531803738`, `46531884536`). The duplicate tail was removed in commit `8d944e3e`; next dispatch must verify that GitHub now parses and runs the workflow normally.
- Inventory run `46527085793` completed on the previous concurrency group. Its output is stale-source evidence only; do not count it as current inventory progress.


## Dynamic RUN parser hardening — 2026-12-01

- Replaced the regex-only first-argument scan with balanced argument parsing. Nested function commas and parentheses inside quoted object names no longer truncate the RUN target.
- Named object targets resolve by exact graph name when quoted, or when an unquoted identifier is explicitly qualified with CODEUNIT::, PAGE::, REPORT::, or XMLPORT::. Bare unqualified identifiers remain UNKNOWN unless they resolve as typed variables or numeric aliases.
- Dynamic RUN records now include the complete argument list, argument count, caller object/scope, and source line.
- PAGE.RUN(0) is now split into markers with and without a second/record argument; this avoids assuming every zero-ID call has a Record context.
- Added regression coverage for object names containing parentheses, nested helper calls with commas, explicit unquoted object names, and rejection of a bare identifier that happens to match an object name.
- Full tests: **243 passed, 1 skipped**, run 46534217497.
- Full-source validation run 46531214704 (commit f4f84bcd) is still scanning. It predates this Dynamic RUN parser hardening. Runner now immediately dispatches a fresh validation when that older run completes and is detected as stale.


- Inventory workflow YAML repair is complete on both datascrip and main: removed the duplicated trailing shell fragment, restored upload-artifact if-no-files-found: warn and retention-days: 30, and synchronized the same valid workflow content. The six no-job parse failures were runs 46531798072, 46531803738, 46531884536 (datascrip) and 46531807576, 46531811539, 46531866623 (main). They are superseded by the corrected files at datascrip ad45eef2 and main 276df494; the next inventory dispatch is the live parse/behavior verification.


## OpenCode automated repair integration (2026-12-01)
- Added `.github/workflows/opencode-auto-repair.yml` on `datascrip` (commit `970b1e22`) and `main` (commit `0aaff294`).
- Uses Marketplace action `dceoy/opencode-action@0ff64486494c3134c46df6ce0e51eda4a64e349f` (v0.7.3, SHA pinned).
- Model configured: `openai/gpt-5.6-sol`; required secret: `OPENAI_API_KEY`.
- Automatically starts when NAV Agent Tests, Extended Entry-point Runtime Validation, or Datascrip Business Process Inventory completes unsuccessfully. Also supports manual task dispatch.
- Agent prompt requires workflow log diagnosis, checkpoint awareness, regression tests, bounded retries (max 3 for unchanged failure), durable status/handoff updates, and focused PRs rather than direct pushes to main/datascrip.
- Workflow timeout: 70 minutes; OpenCode timeout: 60 minutes.
- Required setup remains: repository secret `OPENAI_API_KEY` must be added by a repository administrator. Secret presence cannot be verified through repository file access.
- Not yet end-to-end verified: first execution must confirm API authentication, OpenCode GitHub App/OIDC exchange, provider quota, and successful PR creation.
- NAV runtime verification remains impossible without matching NAV 2015 server/database access and captured runtime evidence.


## OpenCode auto-repair security hardening — 2026-12-01

- Reworked .github/workflows/opencode-auto-repair.yml into separate repair and publish jobs.
- The OpenCode model job now receives read-only Actions/contents/issues/PR permissions and uses the action's use-github-token mode. It cannot push or create PRs directly.
- The model produces a patch artifact only. A separate publisher job, without OPENAI_API_KEY, applies the patch on a dedicated opencode/repair-* branch, opens a PR to the requested target branch, then dispatches NAV Agent Tests and Extended Entry-point Validation on that repair branch.
- The publisher scans the patch for the exact OPENAI_API_KEY before uploading it. The PR is not auto-merged.
- The workflow file is SHA-pinned to dceoy/opencode-action v0.7.3. Its model and use-github-token inputs match the action documentation. Workflow syntax was validated by no-op push runs 46535538211 and 46535551187 (datascrip), and 46535543465 / 46535235549 (main); all correctly skipped the repair job.
- End-to-end model execution is **not yet verified**. Repository secret OPENAI_API_KEY is required; secret presence/value cannot be read through the repository file API. Do not claim automatic AI repair is active until the first failure/manual run authenticates and creates a PR successfully.


## Latest CI checkpoint — 2026-12-01 23:19 UTC

- Query-metadata baseline scan 46531214704 completed successfully; artifact 15433945405. It reported 11,022 typed calls, 9,564 procedure resolutions, 1,419 built-in/platform methods, and 39 unresolved members; the initial Query ELEMENTS parser verified zero columns.
- The Query fallback correction in commit acbc2735 now classifies non-matched Query members as unverified Query-member references, not procedure misses. This should separate 23 Query references from the 16 unresolved Codeunit 9180 procedure members in the next scan.
- Balanced Dynamic RUN scan 46534768699 is in progress on commit 5fc585a8; it includes nested argument parsing, quoted names with parentheses, explicit unquoted object qualifiers, argument counts and line numbers, but predates the Query fallback.
- Latest tests after the Query fallback: **243 passed, 1 skipped**, run 46535154780.
- The runner has been updated so a stale successful validation completion immediately dispatches a fresh scan. After 46534768699 completes, the next scan should include acbc2735.
- Inventory batch 46527085793 succeeded but is stale-source (source_sha 5d7c35f0); after current-source validation succeeds, inventory must restart at offset 0 using the repaired v2 workflow.


## NVIDIA NIM OpenCode provider update — 2026-12-01

- OpenCode model provider changed to NVIDIA NIM: `https://integrate.api.nvidia.com/v1`.
- Selected model: `nvidia/nemotron-3.5-super-vl-120b-a12b`.
- Repository-root `opencode.json` defines the `nvidia` custom provider with `@ai-sdk/openai-compatible` and `{env:NVIDIA_API_KEY}`.
- `.github/workflows/opencode-auto-repair.yml` now selects `nvidia/nemotron-3.5-super-vl-120b-a12b`, checks `NVIDIA_API_KEY`, and scans repair patches for accidental leakage of that secret.
- Required setup: add repository Actions secret `NVIDIA_API_KEY`. Secret presence cannot be verified through repository file access.
- Configuration is committed, but actual NVIDIA inference, OpenCode execution, and PR publication remain unverified until the first workflow run succeeds.


## Codeunit 9180 audit and runner recovery — 2026-12-01 23:25 UTC

- Added src/nav_ai/codeunit_audit.py and scripts/audit_codeunit_9180.py. The validation workflow now compares Codeunit 9180 procedure declarations from Datascrip and original NAV archives against the dependency-graph procedures table, and includes JSON/Markdown evidence in the validation artifact.
- Added tests/test_codeunit_audit.py and included it in focused validation. Full suite: **244 passed, 1 skipped**, run 46536289054.
- The runner briefly failed in run 46536289292 due malformed escaping in newly added validation path regexes. Fixed on datascrip commit ff96a474 and main commit 0a4dc5df; runner run 46536392353 passed.
- Current validation 46534768699 predates the Codeunit 9180 audit and Query fallback. Runner confirms it is active and will leave it undisturbed; after completion it should dispatch a fresh validation for the latest source.


## OpenCode provider migration note — 2026-12-01

- Historical auto-repair run 46536209368 failed before producing a patch. The old configuration called NVIDIA endpoint https://integrate.api.nvidia.com/v1/chat/completions with model nvidia/nemotron-3.5-super-vl-120b-a12b and received HTTP 404. The NVIDIA secret preflight passed, but the model endpoint did not.
- The workflow has since been replaced with OpenAI model openai/gpt-5.6-sol, requiring OPENAI_API_KEY. Model job is read-only; patch publication is isolated to a separate write-enabled job.
- No successful OpenAI model execution or PR creation has yet been observed. The next real auto-repair run must verify API authentication, patch artifact creation, PR publication, and dispatched tests.


- The same malformed validation-path regex also caused main-branch runner failures 46536314434 and 46536376304. Corrected in main commit 0a4dc5df; main runner run 46536401921 passed. Datascrip runner run 46536392353 also passed after ff96a474.


## Autonomous continuation hardening — 2026-12-01

- Updated `.github/workflows/opencode-auto-repair.yml` (commit `e4718829`) so unsuccessful NAV Agent Tests, Autonomous Project Runner, Extended Entry-point Validation, and Business Process Inventory runs invoke OpenCode with the NVIDIA NIM Nemotron model.
- OpenCode instructions now explicitly keep all work on `datascrip`, inspect linked downstream failure logs when the orchestrator fails, preserve verified checkpoints, continue independent source-only tasks, and record external NAV runtime blockers without stopping unrelated work.
- Publisher now applies the patch to the latest `datascrip` HEAD, runs `python -m pytest -q` and the full Datascrip extended-entrypoint scan, then pushes only validated non-workflow changes to `datascrip`.
- Publisher explicitly dispatches NAV Agent Tests and Extended Entry-point Validation after the push because pushes made using `GITHUB_TOKEN` do not automatically trigger downstream workflow events.
- AI-generated `.github/workflows/**` changes remain excluded from patches and require separately authorized workflow edits.
- Updated `docs/AUTONOMOUS_EXECUTION.md` in commit `d3d3d306`.
- This is a configuration change, not yet end-to-end proof. Verify the next real repair workflow run, patch application, local verification, push to `datascrip`, and dispatched workflows.
- External blockers remain: matching NAV 2015 Server, safe SQL Server/database, runtime credentials and test company for real NAV execution. These must remain explicitly unverified until evidence is supplied.
- Do not merge to `main` until all source-only acceptance criteria, all inventory batches, current-HEAD validations and final handoff are complete.


## Manual repair investigation — 2026-12-01 (datascrip HEAD 7a6afab)

- Investigated via `gh run list` for branch `datascrip`: no failing workflow runs found. Recent datascrip runs are all `success` or `skipped`; the only `failure`/`in_progress` runs are on `main` (out of scope) or historical and already superseded.
- All `.github/workflows/*.yml` files parse as valid YAML.
- Local `python -m pytest -q`: **244 passed, 1 skipped**.
- Focused entry-point validation tests (`test_entrypoint_extended.py`, `test_entrypoint_call_mapping.py`, `test_invocation_graph.py`, `test_runtime_validation_runner.py`, `test_codeunit_audit.py`): **27 passed**.
- `scripts/audit_codeunit_9180.py` runs successfully against `data/input/datascrip/datascrip.zip`, `data/input/original/original.zip`, and `data/depgraph/datascrip/depgraph.db`.
- Conclusion: **there is no failing GitHub Actions workflow on `datascrip` to repair in this session.** No source change was required.
- External blocker unchanged: real NAV runtime execution (Typed Codeunit Variable, Dynamic RUN, Event Subscriber, Job Queue, Table field triggers) requires the non-production NAV 2015 environment tracked in issue #4; static CI is not runtime verification.

## NAV Autonomous Project Runner failure repair — run 46565759416

- Failed workflow: NAV Autonomous Project Runner, run 46565759416, commit `13839589a12a08e1324ad3ec6c4f0980575c89df`, conclusion `failure`, event `push` on `datascrip`.
- Root cause: the `sync-project-docs` job's "Publish deterministic execution snapshot" step failed with HTTP 409 on `HANDOFF.md`: `is at 99e9ff9... but expected d54da1e...`. The `orchestrate` job succeeded. The job reads each doc's blob `sha` and writes with `createOrUpdateFileContents(sha=...)`. Because prior doc-sync runs (and concurrent scheduled/workflow_run runs) commit updates to the same `datascrip` branch, the `sha` read for `HANDOFF.md` was stale by write time. `ROADMAP_TRACKER.md` and `EXECUTION_STATUS.md` updated successfully; only `HANDOFF.md` hit the conflict, failing the job and thus the workflow.
- No open issue tracks this CI failure (open issues #3 and #4 are unrelated NAV runtime/environment blockers); the orchestrator job succeeded so there is no downstream failed run to inspect.
- Fix: refactored the doc-update loop in `.github/workflows/autonomous-project-runner.yml` into an `updateDoc(path)` helper that retries on HTTP 409 (up to 5 attempts), re-reading the latest content and SHA on each conflict. The transformation is idempotent, so if a concurrent run already applied the snapshot the step detects `text === original` and skips.
- Verification: workflow YAML parses; local `python -m pytest -q`: 249 passed, 1 skipped. Real NAV runtime execution remains blocked on issue #4.

## NAV Autonomous Project Runner failure repair — run 46614871219

- Failed workflow: NAV Autonomous Project Runner, run 46614871219, commit `20642f34de12397f2373dea7106cf548c31c5adb`, conclusion `failure`, event `workflow_run` on `main`.
- Root cause: the `sync-project-docs` job's "Publish deterministic execution snapshot" step failed with HTTP 409 on `EXECUTION_STATUS.md`: `is at 0e9ebfe... but expected a6b4d71...`. The job reads each doc's blob `sha` and writes with `sha=...`. Concurrent doc-sync runs (scheduled/workflow_run/push) commit updates to `datascrip`, so the SHA read at the start of the step is stale by write time. `ROADMAP_TRACKER.md` updated successfully; only `EXECUTION_STATUS.md` hit the conflict, failing the job and thus the workflow. A second failure in `dispatch-runner-repair` was caused by a missing `actions/checkout` step: `gh workflow run` failed with `fatal: not a git repository`.
- No open issue tracks this CI failure; the `orchestrate` job succeeded so there is no downstream failed run to inspect. Open issues #3 and #4 are unrelated NAV runtime/environment blockers.
- Fix 1: refactored the doc-update loop in `.github/workflows/autonomous-project-runner.yml` into an `updateDoc(path)` helper that retries on HTTP 409 (up to 5 attempts), re-reading the latest content and SHA on each conflict. The transformation is idempotent, so if a concurrent run already applied the snapshot the step detects `text === original` and skips.
- Fix 2: added `actions/checkout@v4` as the first step of `dispatch-runner-repair` so `gh workflow run` can resolve the repository context.
- Workflow files are synchronized between `datascrip` and `main` (infrastructure only); the fix is committed on `datascrip`.
- Verification: workflow YAML parses; local `python -m pytest -q`: 249 passed, 1 skipped. Real NAV runtime execution remains blocked on issue #4.

<!-- AUTO-EXECUTION-SNAPSHOT:START -->
## Automated execution snapshot

- Snapshot branch: datascrip.
- Current source HEAD: 7447d12e07ad ([commit](https://github.com/ayabenz/nav2015-agent/commit/7447d12e07ad51f9d0ebeb937a5df985973e91e6)).
- Runner execution ID: 47526522492.
- Legacy sequential batch checkpoint: SUPERSEDED by Hardened Inventory run #47139467286; 785 candidates; next offset 0; batch size 10; source 479e97137e2f.
- The table reports the latest GitHub Actions run for each workflow; a successful run is not proof of NAV runtime execution.

| Workflow | Latest status | Run | Tested commit |
|---|---|---|---|
| Python tests | completed / success | [#1248](https://github.com/ayabenz/nav2015-agent/actions/runs/47526417016) | 80c4d5c0c505 |
| Extended entry-point validation | completed / success | [#137](https://github.com/ayabenz/nav2015-agent/actions/runs/47520616219) | 73541bc9194e |
| Global Business Process Analysis | completed / success | [#24](https://github.com/ayabenz/nav2015-agent/actions/runs/47491638448) | 479e97137e2f |
| Hardened Candidate-Level Business Process Inventory | completed / success | [#51](https://github.com/ayabenz/nav2015-agent/actions/runs/47519055025) | 811aae592643 |
| Autonomous runner | completed / success | [#1121](https://github.com/ayabenz/nav2015-agent/actions/runs/47520995719) | 5f264a24fd45 |
| OpenCode auto-repair | completed / cancelled | [#93](https://github.com/ayabenz/nav2015-agent/actions/runs/46688894170) | bf41cb4dbe0d |

- Runtime boundary: real NAV Server/SQL/database-dependent validation remains BLOCKED until the matching isolated NAV 2015 environment and test data are available.
- Branch policy: project work remains on datascrip; do not merge to main until source-only completion criteria and inventory reconciliation are satisfied.
<!-- AUTO-EXECUTION-SNAPSHOT:END -->

## Automatic documentation synchronization — 2026-12-01

- Added a dedicated `sync-project-docs` job to `.github/workflows/autonomous-project-runner.yml`.
- The job runs even when orchestration fails, reads the current `datascrip` HEAD, latest GitHub Actions runs, and the global Business Process Inventory batch manifest.
- It maintains a single replaceable execution snapshot in `ROADMAP_TRACKER.md`, `EXECUTION_STATUS.md`, and `HANDOFF.md`; repeated runs replace the marked section instead of appending duplicate history.
- The snapshot records workflow status/run links/tested commit, inventory completion state, source HEAD, runtime blockers, and the no-merge-before-completion branch policy.
- Documentation-only commits do not trigger the source validation pipeline because the runner compares relevant source paths and the push trigger is restricted to its own workflow file.
- The runner workflow is synchronized on `datascrip` and `main`; project source changes remain on `datascrip`.
- Configuration is committed. First end-to-end execution of the new documentation-sync job is pending verification; do not claim the generated snapshot is operational until its job succeeds.

## Extended validation duplicate-dispatch fix — 2026-12-01

- Added persistent source fingerprint checkpoint at `.github/state/extended-validation.json`.
- Successful validation for an unchanged relevant-source fingerprint is skipped; an active run is awaited; a failed fingerprint is paused rather than blindly redispatched.
- A changed relevant-source fingerprint permits a new validation run. Documentation/report-only commits do not change the fingerprint.
- The autonomous runner workflow is synchronized between `datascrip` and `main` (infrastructure only; no project source merge).
- Implementation commit on `datascrip`: `22dab9dca0018af6926d0b26ab0ac3c6a0db4dd0`.
- Main workflow mirror commit: `745c46b08f136f404bfcb66ce8f7864f15e65038`.
- First end-to-end GitHub Actions execution of the new checkpoint logic is still pending; do not mark the fix operational until that run is successful.

## Fingerprint dispatch-path hardening — 2026-12-01

- Follow-up review found two remaining duplicate-dispatch paths: the NAV Agent Tests completion handler used commit comparison instead of the persistent fingerprint, and the validation completion handler could redispatch when `compareCommits` returned `too_large` despite identical relevant source.
- Both paths now use the persistent validation fingerprint as the authoritative freshness check. A matching successful checkpoint skips validation; a matching failed checkpoint pauses automatic redispatch; an active validation run is awaited.
- `compareCommits` is no longer used to decide freshness after matching fingerprints, avoiding duplicate scans caused solely by oversized commit comparisons.
- Updated `datascrip` workflow commit: `13839589a12a08e1324ad3ec6c4f0980575c89df`.
- Synchronized default-branch workflow commit: `0ab0eb29323d3637bb895f038f9ac499ea5dd5e5`.
- Workflow content SHA on both branches: `bc3809cdac438f95a861919fd19ab4decec0cac8`.
- First end-to-end run using these guards remains unverified. The checkpoint file will be created only after a validation workflow completion is processed by the runner.

## Inventory offset-resume correction — 2026-12-01

- Audit of runner job `46552596110` logs confirmed the previous orchestrator stopped because an Extended Entry-point Validation run was active; the documentation synchronization job completed successfully.
- Found a separate chaining defect: after validation success, the runner dispatched Business Process Inventory without `offset`/`limit`, which could restart offset 0 and overwrite/repeat the first batch instead of continuing from the manifest.
- Corrected validation-to-inventory handoff to read `batch_state.json`, resume at `next_offset` with the persisted `batch_size`, stop on blocked state, and skip dispatch when global inventory is complete.
- `datascrip` workflow commit: `43f38f9dc6aec7a8e5234e08d07a1bb3a8c87058`.
- `main` infrastructure mirror commit: `d102155937ec6f5f68b2575d3cd2cc41f092942e`.
- Workflow content SHA on both branches: `a55ef715beacd827c7dda163d5b9ba8da8b10809`.
- Last confirmed global inventory manifest remains 10/785 candidate traces (offset 0 complete, next offset 10); the next batch has not yet been confirmed as started.
- End-to-end execution of the updated fingerprint and offset-resume logic remains pending.


## Continuous pipeline chaining repair — 2026-12-01

- Root cause: the pipeline relied on `workflow_run` events to advance stages. Runs dispatched by a workflow using `GITHUB_TOKEN` do not reliably generate downstream workflow events, so a successful test or inventory run could finish without starting its successor. The 15-minute scheduled runner was also not observed executing in the current run history.
- Replaced the critical path with explicit `workflow_dispatch` calls authenticated by each workflow's `GITHUB_TOKEN`:
  - NAV Agent Tests dispatches Extended Entry-point Validation only after a successful test suite and checks for an already-active validation run first.
  - Extended Validation reads the latest remote `batch_state.json`, refuses blocked/complete states, checks for an active inventory run, and dispatches the exact persisted `next_offset` and `batch_size`.
  - Each successful Inventory batch publishes its checkpoint, verifies that the offset advanced, then dispatches the next batch itself. This does not depend on the runner's `workflow_run` listener or cron schedule.
- Added explicit OpenCode failure-repair dispatch steps to Tests, Extended Validation, and Inventory. Failures invoke the existing `opencode-auto-repair.yml` workflow with the run ID and a task to diagnose, test, and repair without merging to `main`.
- Added duplicate-validation protection to the test-to-validation handoff. Inventory uses a single concurrency group with `cancel-in-progress: false`, preserving sequential batches.
- Workflow files were mirrored and verified byte-identical on `main` and `datascrip`:
  - `python-tests.yml`: blob `734bb171aa1621ffe7ce0696b26061892775cfa3`
  - `nav-extended-entrypoint-validation.yml`: blob `ee087a4e64fbb9b139065a603d73b07fc714512e`
  - `datascrip-inventory.yml`: blob `98f1eb57cc1ab3a7344331659aff0fa290250ca3`
- First live verification: NAV Agent Tests run [46580490954](https://github.com/ayabenz/nav2015-agent/actions/runs/46580490954) passed and its explicit dispatch successfully started Extended Validation run [46580549234](https://github.com/ayabenz/nav2015-agent/actions/runs/46580549234). A second test run [46580769410](https://github.com/ayabenz/nav2015-agent/actions/runs/46580769410) also passed; its duplicate validation dispatch is queued as run [46580832630](https://github.com/ayabenz/nav2015-agent/actions/runs/46580832630). A subsequent guard was added and is being verified by test run [46580909597](https://github.com/ayabenz/nav2015-agent/actions/runs/46580909597).
- At this checkpoint, the global inventory manifest is still 10/785, with `next_offset=10`. The new inventory self-chaining has not yet been confirmed end-to-end; do not mark the full inventory complete until the manifest reaches `complete=true` and all batch offsets reconcile.
- Runtime NAV execution remains externally blocked pending a matching isolated NAV 2015 environment. Static CI and inventory traces are not runtime execution evidence.
- Project source and reports remain on `datascrip`; `main` receives only mirrored workflow infrastructure. Do not merge project work before source-only completion and inventory reconciliation.


## Incremental analysis implementation checkpoint — 2026-12-01

- Added incremental ingestion to `src/nav_ai/ingest.py`; default CLI mode is incremental and `--mode full` forces a complete reparse.
- Unchanged source files reuse prior parsed objects. Added/changed/removed/unchanged object IDs and reused/reparsed files are recorded in `data/parsed/<company>/run_manifest.json`.
- Parser-version mismatch disables cache reuse automatically. Snapshots remain content-addressed and are not deleted when an object disappears from the current export.
- Added regression coverage in `tests/test_incremental_ingest.py`.
- Verified NAV Agent Tests run [46584468769](https://github.com/ayabenz/nav2015-agent/actions/runs/46584468769): success, 245 passed, 1 skipped.
- Added workflow `.github/workflows/nav-incremental-analysis.yml` to run ingest, tests, symbol index, semantic diff, audit and dependency graph when source exports change; it uploads generated evidence as an artifact.
- Important scope: ingestion uses source-file cache granularity (ZIP archive is currently one cache unit). Downstream symbol and dependency indexes are still rebuilt in full; object-level incremental graph updates and selective business-process trace refresh remain open.
- Existing NAV runtime validation remains separate and blocked by the absence of the matching non-production NAV environment. Static analysis is not runtime proof.


### Incremental pipeline verification update — 2026-12-01

- Parser version is now **0.3.1**. ZIP parsing preserves an object-level SHA-256 and stores the containing TXT member hash separately, so edits to one object do not falsely mark every object in the same ZIP member as changed.
- Latest test run [46585527467](https://github.com/ayabenz/nav2015-agent/actions/runs/46585527467): **248 passed, 1 skipped**.
- First end-to-end incremental-analysis workflow run [46584818939](https://github.com/ayabenz/nav2015-agent/actions/runs/46584818939) completed successfully: regression tests, ingestion, symbol index, semantic diff, source audit, dependency graph, delta summary and evidence artifact all passed. Artifact: `nav-incremental-analysis-46584818939`.
- Persistent GitHub Actions cache restore/save was added after that first successful run. A subsequent cache-enabled workflow run is being exercised; do not claim cross-run cache reuse verified until the cache-save step succeeds and a later run demonstrates reuse.
- Full downstream rebuild remains intentional in this first increment: symbol index, semantic diff, audit and dependency graph are refreshed completely. Object-level incremental updates and selective business-process trace refresh remain open.


## Failed 5-worker inventory run 46593379632 — diagnosis (2026-12-01)

### Failed workflow
- Workflow: NAV Datascrip Business Process Inventory (5 workers) (`datascrip-inventory-parallel.yml`)
- Run: 46593379632, commit `bc8828ed720d7d3202e4b2566d5d6a27c92a94db`, conclusion `failure`, event `workflow_dispatch` on `datascrip`.
- Ran 2026-12-01T06:49:01Z to 08:28:35Z. `prepare` succeeded; `aggregate` was skipped because workers failed.

### Root cause
Workers pin themselves to `source_sha` captured by `prepare` (`git rev-parse HEAD` at prepare time = `bc8828ed`) via `ref: ${{ needs.prepare.outputs.source_sha }}`, then verify `git rev-parse HEAD == source_sha`. The worker checkout used the default `fetch-depth: 1`, which fetches only the branch tip. While the run was in flight, `datascrip` advanced past `bc8828ed` (commits `bcdfe74`, `8e0b1cb`, `88a9369`, `8c5fec3`, `8f4d8af`), so `bc8828ed` was no longer fetchable and checkout fell back to the branch tip. The revision-mismatch check then failed.

### Per-worker outcome
- Successful (artifacts preserved): offsets 40, 50, 70, 80, 90, 100. Isolated worker artifacts downloaded to `/tmp/opencode/preserved_artifacts/offset_<n>.zip` (valid zips containing `candidate_progress.json`, `process_inventory.json`, `process_inventory.md`, `objects/`, `clusters/`).
- Worker 60 (offset 60): passed revision verification, traced all 10 candidates, but the runner shut down/canceled before artifact upload — work lost, no artifact.
- Failed at revision check: offsets 110, 120, ... 780 (each failed in ~20s at `Verify immutable source revision`). Offset 40 was also processed by the serial run 46596127081 (commit `8c5fec3`), duplicating the parallel worker's offset-40 work.

### Fix
- `.github/workflows/datascrip-inventory-parallel.yml`: workers checkout now uses `fetch-depth: 0` so the prepare-captured SHA remains fetchable regardless of branch advancement between `prepare` and worker startup.

### Verified global checkpoint and resume
- `reports/datascrip/business_process/batch_state.json`: 785 total candidates, batches 0/10/20/30/40 committed, `next_offset=50`, `complete=false`, `blocked=false`. Aggregate: 49 trace successes, 1 trace failure (offset 40 had 1 unavailable trace).
- Resume only missing offsets from `next_offset=50`; do not reset completed batches 0-40. Offsets 50-780 remain to be processed (50, 70, 80, 90, 100 have preserved parallel artifacts but are not yet in the verified checkpoint; 60 and 110-780 need to be re-run).
- Regression test: `tests/test_business_inventory.py::test_resume_from_next_offset_is_disjoint_and_contiguous` verifies a resumed batch does not repeat a prior offset and leaves no coverage gap.
- Local tests: **249 passed, 1 skipped**.
- Real NAV runtime execution remains blocked on issue #4 (matching isolated NAV 2015 environment).


## Parallel inventory performance repair — 2026-12-01

- Root cause identified in `business_inventory.py`: every 10-candidate matrix batch repeated the full-company source entrypoint scan, body extraction, extended-entrypoint scan, invocation-graph traversal, object-coverage build and entrypoint trace. These outputs were isolated per worker and were not consumed by the batch aggregator, so the same expensive company-wide work was redundantly repeated across the 74 batches.
- Added `--skip-global-analysis` for candidate-only inventory runs. The parallel workflow now uses it, while the normal inventory command retains full global analysis by default.
- Added per-candidate duration/status metrics to `candidate_progress.json` and `process_inventory.json`, plus start/finish timing log lines.
- Added a preflight step to compile all `src/nav_ai` modules and verify the new CLI option exists before a worker starts processing candidates.
- Repair commits on `datascrip`: `84edec25` (candidate-only mode), `3f77059f` (CLI), `fe7e54a4` (workflow flag), `a1d47b29` (newline serialization correction), `6a8a910b` (timing metrics), `0e9ebfe2` (preflight validation).
- Important: run `46613844912` was created at old workflow/source commit `f55fda42`; its workers are pinned to that SHA and cannot receive this optimization. The fix applies to subsequent runs created from the updated branch HEAD `0e9ebfe2`.
- Current global manifest remains at 50/785 (6.37%); no new batch is counted until the aggregator commits validated artifacts. Python test suite has not yet been executed against these commits; the next worker preflight will verify compilation and CLI wiring.


### Performance repair verification addendum
- Full Python suite passed after candidate-only mode and timing changes: **249 passed, 1 skipped**, GitHub Actions run [46614888030](https://github.com/ayabenz/nav2015-agent/actions/runs/46614888030), tested commit `6a8a910b`.
- Workflow guard was subsequently adjusted to allow only the two execution-optimization files (`business_inventory.py`, `intelligence.py`) while keeping all other `src/nav_ai` changes blocked against the existing manifest baseline. Workflow indentation was corrected in commit `496a053c`.
- Remaining verification: the next parallel run must pass worker preflight (`compileall` + CLI flag check) and complete a candidate batch. Existing run `46613844912` is pinned to `f55fda42` and still uses the pre-optimization implementation.


## NAV Extended Entry-point Runtime Validation failure repair — run 46617607110

- Failed workflow: NAV Extended Entry-point Runtime Validation, run 46617607110, commit `384cc81ae5c171d7d0c8e4067f75c3d303594a6b`, conclusion `failure`, event `workflow_dispatch` on `datascrip`.
- Root cause: step 10 "Dispatch next inventory batch" ran `gh workflow run datascrip-inventory.yml --ref datascrip ...`, but the `datascrip-inventory.yml` workflow is **disabled** on GitHub (repository settings). GitHub returned HTTP 422: "Cannot trigger a 'workflow_dispatch' on a disabled workflow". The step used `set -euo pipefail` with no error handling, so the dispatch failure exited with code 1 and failed the entire `validate` job — even though validation steps 1-9 (focused tests, Codeunit 9180 audit, full-source archive validation, summary publish, artifact upload) all succeeded.
- No open issue tracks this CI failure; the orchestrator job is not involved and there is no downstream failed run to inspect. Open issues #3 and #4 are unrelated NAV runtime/environment blockers.
- Fix: refactored the "Dispatch next inventory batch" step in `.github/workflows/nav-extended-entrypoint-validation.yml`:
  - Removed `set -e` so a dispatch transport failure does not crash the step.
  - Changed `blocked=true` from `::error::` + `exit 1` to `::warning::` + `exit 0` (blocked is a legitimate downstream state, not a validation failure).
  - Added `|| { ::warning::...; exit 0 }` around `gh workflow run` so a disabled or otherwise unreachable inventory workflow warns but does not fail the validation job.
  - Added `|| true` to the `gh api` active-run check for resilience.
- Regression: added `scripts.validate_extended_entrypoints.decide_inventory_dispatch(blocked, complete, active_runs)` encapsulating the dispatch decision ("dispatch", "skip_blocked", "skip_complete", "skip_active") with five unit tests in `tests/test_runtime_validation_runner.py`.
- Verification: workflow YAML parses; local `python -m pytest -q`: **254 passed, 1 skipped** (baseline 249 + 5 new dispatch-decision tests). Focused entry-point tests: **36 passed**.
- Blocker: the `datascrip-inventory.yml` workflow remains **disabled** on GitHub and must be re-enabled via repository Actions settings (or the GitHub UI workflow page) before automatic inventory batch progression can occur. This is a repository-settings change outside source code; static validation itself is unaffected and passes.
- Real NAV runtime execution remains blocked on issue #4 (matching isolated NAV 2015 environment).

## NAV Extended Entry-point Runtime Validation failure repair — run 46622243164

- Failed workflow: NAV Extended Entry-point Runtime Validation, run 46622243164, commit `f0be0b0ebc70d701cf50fc13e5110076e81ec738`, conclusion `failure`, event `workflow_dispatch` on `datascrip`.
- Root cause: identical to run 46617607110 — step 10 "Dispatch next inventory batch" ran `gh workflow run datascrip-inventory.yml --ref datascrip ...`, but `datascrip-inventory.yml` is **disabled** on GitHub (repository settings). HTTP 422 "Cannot trigger a 'workflow_dispatch' on a disabled workflow" exited with code 1 under `set -euo pipefail`, failing the `validate` job despite validation steps 1-9 all succeeding. Confirmed from job logs at step 10.
- Fix: applied the previously documented (but uncommitted) repair to `.github/workflows/nav-extended-entrypoint-validation.yml` step 10:
  - `set -euo pipefail` → `set -eo pipefail` (no `-e` exit-on-error for the dispatch step).
  - `blocked=true` path: `::error::` + `exit 1` → `::warning::` + `exit 0`.
  - `gh workflow run` wrapped with `|| { ::warning::...; exit 0 }` so a disabled inventory workflow warns but does not fail the validation job.
- `decide_inventory_dispatch(blocked, complete, active_runs)` and its five unit tests already exist in `scripts/validate_extended_entrypoints.py` and `tests/test_runtime_validation_runner.py`; no code change needed there.
- Verification: local `python -m pytest -q`: **254 passed, 1 skipped**; focused entry-point tests: **32 passed**.
- Blocker: `datascrip-inventory.yml` remains **disabled** on GitHub and must be re-enabled via repository Actions settings before automatic inventory batch progression can occur. Static validation itself is unaffected and passes.
- Real NAV runtime execution remains blocked on issue #4 (matching isolated NAV 2015 environment).


## NAV Extended Entry-point Runtime Validation failure repair — run 46626486533

- Failed workflow: NAV Extended Entry-point Runtime Validation, run 46626486533, commit `67f75ebfffe744a5dd8b8207e1599d2451084796` (current `datascrip` HEAD), conclusion `failure`, event `workflow_dispatch` on `datascrip`.
- Root cause: identical to runs 46617607110 and 46622243164 — step 10 "Dispatch next inventory batch" ran `gh workflow run datascrip-inventory.yml --ref datascrip -f offset=50 limit=10`, but `datascrip-inventory.yml` is **disabled** on GitHub (repository settings). GitHub returned HTTP 422 "Cannot trigger a 'workflow_dispatch' on a disabled workflow". The step used `set -euo pipefail` with no error handling, so the dispatch failure exited with code 1 and failed the entire `validate` job — even though validation steps 1-9 (focused tests, Codeunit 9180 audit, full-source archive validation, summary publish, artifact upload) all succeeded. Confirmed from job logs at step 10.
- This is the third identical failure (46617607110 → 46622243164 → 46626486533). The repair was previously documented but never committed to the workflow file; it is now applied on disk.
- Fix: refactored step 10 in `.github/workflows/nav-extended-entrypoint-validation.yml`:
  - `set -euo pipefail` → `set -eo pipefail`.
  - `blocked=true` path: `::error::` + `exit 1` → `::warning::` + `exit 0`.
  - `gh api` active-run check wrapped with `|| true`.
  - `gh workflow run` wrapped with `|| { echo "::warning::..."; exit 0 }` so a disabled/unreachable inventory workflow warns but does not fail the validation job.
- Regression: added `test_decide_inventory_dispatch_never_raises_and_returns_valid_decision` to `tests/test_runtime_validation_runner.py` (6th dispatch-decision test), covering all blocked/complete/active combinations and asserting a valid decision is always returned with the clear path dispatching.
- Verification: local `python -m pytest -q`: **255 passed, 1 skipped** (baseline 254 + 1 new). Full-source validation script `scripts/validate_extended_entrypoints.py` runs cleanly: 4,696 source objects = 4,696 graph objects; 11,022 typed calls; 1,504 dynamic RUN; 0 event attributes; 21 Job Queue evidence records; 4,157 individual field triggers — matching the verified checkpoint.
- Blocker: `datascrip-inventory.yml` remains **disabled** on GitHub and must be re-enabled via repository Actions settings (a repository-settings change outside source code) before automatic inventory batch progression can occur. Static validation itself is unaffected and passes.
- Real NAV runtime execution remains blocked on issue #4 (matching isolated NAV 2015 environment).

## 2026-12-01 — Inventory architecture change

- The legacy serial inventory workflow is no longer dispatched by Autonomous Runner and no longer auto-launches the old parallel workflow. It remains as a legacy/manual workflow only.
- New sequence: `NAV Extended Entry-point Runtime Validation` → `NAV Datascrip Global Business Process Analysis` → `NAV Datascrip Business Process Inventory (5 workers)` → Aggregator → Autonomous Runner.
- Global Analysis artifact is immutable and keyed by a deterministic source fingerprint. Fingerprint inputs include the Datascrip ZIP blob SHA, dependency-graph DB blob SHA, relevant analyzer modules, `pyproject.toml`, the Global/Parallel workflow files, the verifier script, and fixed analysis configuration.
- The artifact contains the complete candidate catalog plus global entrypoint/invocation/CALL indexes. Workers must verify the artifact and reuse these indexes; they only build candidate-specific source catalogs and traces.
- `NAV Agent Tests` run [46692335212](https://github.com/ayabenz/nav2015-agent/actions/runs/46692335212) passed. Extended validation run [46691399941](https://github.com/ayabenz/nav2015-agent/actions/runs/46691399941) was in progress. No new Global Analysis or parallel inventory batch has been confirmed successful yet.
- Real NAV runtime validation remains blocked by the unavailable matching NAV 2015 runtime environment. This pipeline remains static source/dependency analysis.
- Legacy inventory checkpoint migration is guarded by source/dependency and candidate-tracing compatibility checks. The existing 50/785 completed candidates are eligible for preservation; migration is not assumed successful until the Global Analysis checkpoint step records the new fingerprint.
- Validation handoff correction: run `46694362864` passed the focused tests, Codeunit 9180 audit, full source archive validation, and evidence upload, but its final legacy serial-workflow dispatch failed because that workflow is disabled. The dispatch was removed. Corrected validation run `46696732483` is in progress; Global Analysis has not started yet.

## Latest pipeline handoff update — 2026-12-01 22:08 UTC
- Root cause of the stalled handoff: the validation workflow's previous final step only printed an echo message; it did not actually dispatch Autonomous Runner. Downstream progression also relied on `workflow_run`, which is not a safe sole trigger for workflows dispatched by a token.
- Fixed all three successful-stage handoffs to explicitly call `workflow_dispatch` for `autonomous-project-runner.yml` on `main`: Extended Validation, Global Analysis, and successful Parallel Inventory aggregation. Added `actions: write` permission to Global Analysis. Changes are present on `datascrip` and synchronized to `main`.
- Current Global Analysis run: [46756249189](https://github.com/ayabenz/nav2015-agent/actions/runs/46756249189), in progress, analyzing immutable source commit `517aca657ca2a63154a2503117e2be1f6893a783`. Its fingerprint and archive preflight passed; company-wide analysis is running.
- Current validation rerun: [46756405313](https://github.com/ayabenz/nav2015-agent/actions/runs/46756405313), in progress. Focused tests and Codeunit 9180 audit passed; full source archive validation is running. This rerun includes the new explicit runner handoff.
- Autonomous Runner [46756388178](https://github.com/ayabenz/nav2015-agent/actions/runs/46756388178) completed successfully after detecting the active validation run. It will not start duplicate validation or Global Analysis while those runs are active.
- Official inventory manifest remains 50/785 (6.37%); no new candidate batch has been aggregated. Preserve this as the official progress until the aggregator commits and validates new offsets.
- Note: Global Analysis run 46756249189 was dispatched before the new explicit completion-handoff step was added, so after it completes the next runner invocation must verify its artifact and dispatch workers. The new validation run also has the explicit handoff; Autonomous Runner checks active Global Analysis before dispatching anything duplicate.


## 2026-12-04 — Hardened zero-pending recovery verified

- Repaired the empty-work path across planner, aggregator, and summary builder. See `WORKFLOW_FAILURES.md` for the three diagnosed failure points and repair commits.
- Regression coverage: `tests/test_plan_candidate_matrix.py`, `tests/test_merge_candidate_results.py`, and zero-ZIP summary reuse coverage in `tests/test_candidate_inventory_summary.py`.
- NAV Agent Tests [47258102973](https://github.com/ayabenz/nav2015-agent/actions/runs/47258102973): **274 passed, 1 skipped**.
- Extended Entry-point Runtime Validation [47258200434](https://github.com/ayabenz/nav2015-agent/actions/runs/47258200434): success.
- Hardened Inventory [47258327706](https://github.com/ayabenz/nav2015-agent/actions/runs/47258327706): success. Candidate catalog 785; pending 0; worker matrix skipped; zero-work merge, consolidated summary, registry commit and finalizer succeeded.
- Re-read the committed `candidate_manifest.json` and `candidate_inventory_summary.json`: both show 785 completed, 0 remaining, and fingerprint `32262408504bf1c420efa2144d146b1244c96b89581e5472bfb65db26bc3edaf`.
- The summary builder reused the prior detailed summary only after verifying fingerprint compatibility, full candidate coverage, registry trace status, report mapping, and report-file existence. This was checkpoint reconciliation, not candidate retracing.


## Workflow cleanup — 2026-12-04

- Removed 12 superseded workflow definitions from `datascrip` in commit `5ef2898b880f3e94eb7cba649dcddf1f1e3de7cb`: legacy serial/parallel/validate inventory workflows, one-off candidate catalog and artifact-restore workflow, and the five completed custom-wave workflows plus Wave 005 retry.
- The active pipeline remains: `python-tests.yml` → `nav-extended-entrypoint-validation.yml` → `datascrip-global-analysis.yml` → `datascrip-candidate-inventory-hardened.yml`, coordinated by `autonomous-project-runner.yml`.
- Retained the debug-single-candidate workflow, artifact archive/cleanup workflows, incremental analysis, NAV extraction/transfer audits, validation-artifact persistence, and OpenCode repair workflow because they serve separate maintenance or diagnostic purposes.
- Verified the `datascrip` workflow directory after deletion: 14 workflow files remain. `main` was not modified.

## 2026-12-04 — Execution checkpoint after Global Analysis cache repair

- Branch: `datascrip`.
- Repair commit: `f23618c906cd37f6e423a63c77f4a303f93d963d`.
- Latest verified test baseline: [47295388270](https://github.com/ayabenz/nav2015-agent/actions/runs/47295388270), 290 passed, 1 skipped.
- Full-source procedure parity: [47295311785](https://github.com/ayabenz/nav2015-agent/actions/runs/47295311785), 4,696/4,696 objects and 20,293/20,293 procedures, zero missing/extra.
- Extended Validation [47297335550](https://github.com/ayabenz/nav2015-agent/actions/runs/47297335550) succeeded using the matching cached validation evidence; full archive scan was restored from cache, not re-executed in that run.
- Global Analysis [47297521804](https://github.com/ayabenz/nav2015-agent/actions/runs/47297521804) failed because a restore-key cache hit was incorrectly treated as a miss. Fixed in `f23618c`.
- Existing Incremental Analysis artifact from run 47293595949 matches fingerprint `4cd4bdb8c57ee11f842e21f5dc888a7c050f3ebaac47e36d6c3f96020a51fb80`; artifact is unexpired and checksummed.
- Next action: let the Autonomous Runner (push/scheduled recovery) dispatch Global Analysis using the repaired workflow; verify its run and artifact. Then dispatch Hardened Inventory and validate all 785 candidates with 500-node tracing.
- The previous 785/785 inventory is still not final evidence because it used max_nodes=150.

## Live pipeline progress — 2026-12-04 15:31 WIB

- Global Analysis cache restore fix committed as `f23618c906cd37f6e423a63c77f4a303f93d963d`.
- Autonomous Runner [47298059680](https://github.com/ayabenz/nav2015-agent/actions/runs/47298059680) completed successfully and dispatched Incremental Source Analysis.
- Incremental Source Analysis [47298094362](https://github.com/ayabenz/nav2015-agent/actions/runs/47298094362) is currently in progress on commit `f23618c`. Regression tests, ingestion and symbol-index rebuild have passed; semantic diff was running at last inspection. Source audit, dependency graph rebuild, manifest validation and artifact upload are still pending.
- The incremental rebuild is expected because the Global Analysis workflow file is part of the canonical fingerprint; the repair changed that fingerprint. The old index artifact must not be reused for the new fingerprint.
- Next gate: wait for run 47298094362 to finish and verify its fingerprinted artifact; then Extended Validation and Global Analysis must consume the same new fingerprint.

## 2026-12-04 — Cache guard hardened and new HEAD queued

- Follow-up fix commit: `a2ccc35497d362536e7b616a7cf398e6a21dbe21`.
- Cache validation no longer relies on `cache-hit` to distinguish prefix restore from a miss. The workflow always checks the restored manifest and all database provenance/integrity conditions.
- Incremental Source Analysis run [47298094362](https://github.com/ayabenz/nav2015-agent/actions/runs/47298094362) is still running on prior workflow commit `f23618c`; its fingerprint is not the final fingerprint after `a2ccc354`.
- Autonomous Runner run [47298448864](https://github.com/ayabenz/nav2015-agent/actions/runs/47298448864) is queued on the new HEAD and should reconcile the active incremental run before dispatching the required current-fingerprint rebuild.
- Do not use either old fingerprint artifact for Global Analysis on the new HEAD.

## Pipeline status refresh — 2026-12-04 15:34 WIB

- Autonomous Runner [47298448864](https://github.com/ayabenz/nav2015-agent/actions/runs/47298448864) is now completed/success on commit `a2ccc354`.
- It correctly left the existing Incremental Source Analysis run 47298094362 undisturbed while that run remained active.
- Incremental Source Analysis 47298094362 has completed regression tests, ingestion, symbol index, semantic diff and source change audit; dependency graph rebuild is currently running.
- Because 47298094362 checked out `f23618c` and current workflow HEAD is now `a2ccc354`, its eventual artifact is an intermediate fingerprint. The workflow_run recovery must verify the current fingerprint and schedule another Incremental Analysis if no exact artifact exists.
- No current-fingerprint Global Analysis or 500-node candidate inventory is yet verified.

## 2026-12-04 — Incremental build verified; explicit handoff added

- Incremental Analysis run [47298094362](https://github.com/ayabenz/nav2015-agent/actions/runs/47298094362) completed successfully on commit `f23618c`. Regression tests: **290 passed, 1 skipped**. Generated graph: **4,696 objects, 20,293 procedures, 77,482 edges, 49,546 table-usage rows, 5,031 custom-to-standard references**. Manifest validation and both artifact uploads succeeded.
- Its index artifact fingerprint `952e66d6a3905c183e371db5a24cae3442f0ef1e4f1376359aa6517ff75216a1` is valid for that run but intermediate because the later cache-guard and handoff workflow edits changed the canonical fingerprint.
- Added explicit success handoff from Incremental Analysis to Autonomous Runner in commit `6cd3f04c036fa95964293534464f6b80ebf603a5`, with `actions: write`. This avoids depending only on delayed workflow_run/scheduled recovery.
- Final-fingerprint Incremental Analysis run [47298744049](https://github.com/ayabenz/nav2015-agent/actions/runs/47298744049) and Autonomous Runner run [47298744085](https://github.com/ayabenz/nav2015-agent/actions/runs/47298744085) are queued on commit `6cd3f04`. The final artifact must come from this or a later current-HEAD run.

## Current final-fingerprint run — 2026-12-04 15:38 WIB

- Final workflow commit: `6cd3f04c036fa95964293534464f6b80ebf603a5`.
- Incremental Source Analysis [47298744049](https://github.com/ayabenz/nav2015-agent/actions/runs/47298744049) is active on that commit. Checkout, cache restore, Python setup, project installation, regression tests, fingerprint calculation, ingestion, symbol index rebuild and semantic diff have succeeded. Source change audit is currently in progress.
- Dependency graph rebuild, manifest verification and fingerprinted artifact uploads remain pending in this run.
- On successful completion, the new explicit handoff step dispatches Autonomous Runner. It should verify current fingerprint, run Extended Validation if needed, then Global Analysis, then Hardened Inventory.
- Do not reuse candidate inventory manifest fingerprint `32262408...` or intermediate index artifact fingerprint `952e66d6...` as current-HEAD evidence.


## 2026-12-04 — Parallel benchmark live logging

- Implemented structured live progress events in `scripts/benchmark_global_analysis_parallel.py`: UTC timestamp, event, stage, process ID, elapsed time and error details where applicable.
- Long-running stages emit a heartbeat every 30 seconds. Serial and parallel phases identify the active scan; parallel worker events identify their own process IDs.
- Both copies of the standalone benchmark workflow (on `datascrip` and `main`) run the benchmark using `python -u` so output is unbuffered in GitHub Actions.
- Verified repository content contains all expected event markers and both workflow copies use unbuffered execution. No benchmark run was dispatched in this change, so actual Actions streaming and performance remain pending.
- Commits: `7c612dc9`, `25f18a90`, `f886918b` on `datascrip`; `d890a446` on `main`.


## 2026-12-04 — Standalone Global Analysis benchmark redesigned for six-way sharding

- Replaced the serial-reference/parallel-comparison experiment with a single-pass source ingestion followed by exactly six process workers. There is no serial analysis pass and no configurable worker count.
- The benchmark reads/decompresses each NAV TXT member from the source archive once, stores the in-memory source items, builds the company-wide Table/Query metadata catalog, then distributes disjoint source files to six workers. Shards are balanced by UTF-8 source payload size rather than file count.
- Each worker runs the source-entrypoint, trigger/action-body, and extended-entrypoint analyzers only against its assigned shard. Company-wide Table/Query metadata is shared so cross-table field references remain resolvable. Subscriber-to-publisher links are reconciled after shard aggregation to preserve cross-shard matches.
- Workflow preflight now checks the ZIP central directory only; it no longer runs `python -m zipfile -t`, which decompressed the entire archive before the benchmark and caused an extra full scan. Fingerprint calculation remains a separate provenance/hash operation required for matching Incremental Analysis indexes.
- Live logs identify archive-read completion, metadata-catalog completion, shard sizes/bytes, each worker's start/heartbeat/completion/failure, and total timing. The report records file count, source bytes, shard distribution, and total elapsed time.
- Production Global Analysis and inventory workflows were not modified. No production artifacts/checkpoints are written by the benchmark.
- Commits on `datascrip`: `a1cb2033`, `8e443b40`, `3962a761`, `4dc6b73f`, `8052f1ae`, `39085b31`, `d42fb61c`, `b5ec379d`.
- Regression verification: NAV Agent Tests run [47308418606](https://github.com/ayabenz/nav2015-agent/actions/runs/47308418606) passed **290 tests, 1 skipped** on commit `39085b31`. Follow-up test run [47308592815](https://github.com/ayabenz/nav2015-agent/actions/runs/47308592815) is running for the final size-balanced shard change.
- The standalone benchmark itself has **not** been dispatched after this redesign; actual six-worker runtime and benchmark artifact remain unverified. Next action: verify run `47308592815`, then manually run the standalone workflow and inspect its live logs/report. Do not infer speedup before that run completes.


### Follow-up verification — 2026-12-04
- Final size-balanced six-worker code passed NAV Agent Tests run [47308592815](https://github.com/ayabenz/nav2015-agent/actions/runs/47308592815): **290 passed, 1 skipped**.
- The standalone benchmark has not been manually dispatched, so its actual six-worker processing time and uploaded report are still pending.
- The matching workflow definition was synchronized to `main` in commit `e88988bac8780b44dcd9beec44e44dd0295a55eb`; it checks out the latest `datascrip` branch before executing.
- Changing the shared analyzer interfaces and benchmark workflow changes the canonical analysis fingerprint. Incremental Source Analysis run [47308282944](https://github.com/ayabenz/nav2015-agent/actions/runs/47308282944) is pending on the intermediate analyzer commit `3962a761`; it must not be treated as evidence for current HEAD until a matching current-fingerprint artifact is produced.


## 2026-12-04 — Six-worker Global Analysis production integration

- Integrated the standalone benchmark's single-read/object-sharding approach into the production nav-intel inventory --global-analysis-only path.
- Added src/nav_ai/global_analysis_parallel.py: reads each TXT member once, splits NAV OBJECT blocks, builds one shared Table/Query metadata catalog, balances object payload bytes across exactly six processes, emits main/worker heartbeat and stage logs, and reconciles Event Subscriber/Publisher matches across worker boundaries.
- business_inventory.py keeps the existing production post-processing and artifact contract: entrypoint CALL mapping, unified invocation graph, invocation/object coverage, entrypoint traces, CALL index, candidate catalog, summary, manifest, checkpoint, and immutable artifact.
- Added --parallel-global-analysis to nav-intel inventory; production workflow .github/workflows/datascrip-global-analysis.yml now passes this flag. The standalone benchmark remains separate and manual.
- Added integration test tests/test_global_analysis_parallel.py with a six-object ZIP fixture and six real worker processes. NAV Agent Tests run [47323284336](https://github.com/ayabenz/nav2015-agent/actions/runs/47323284336) passed **291 tests, 1 skipped** on commit 9ec1a8b7.
- Commits on datascrip: 51f0534c (parallel analyzer), d943bfa9 (production integration), e03e27ce (CLI flag), ec25a839 (production workflow), 348358f7 (JSON newline serialization correction), 9ec1a8b7 (integration test).
- The production Global Analysis workflow has not been manually dispatched. Its next automatic prerequisite is Incremental Source Analysis run [47322940634](https://github.com/ayabenz/nav2015-agent/actions/runs/47322940634), triggered because the canonical analyzer fingerprint includes all src/nav_ai/*.py files. It has completed ingestion and symbol indexing and is currently rebuilding semantic diff; dependency graph publication remains pending.
- Autonomous Runner run [47323284337](https://github.com/ayabenz/nav2015-agent/actions/runs/47323284337) is queued after the passing tests. Monitor the existing Incremental → Runner handoff; do not manually dispatch duplicate Global Analysis or rerun Incremental Analysis.
- The six-worker helper is covered by a real six-process integration test, but the full Datascrip production archive and immutable production artifact have not yet been verified with this path.
