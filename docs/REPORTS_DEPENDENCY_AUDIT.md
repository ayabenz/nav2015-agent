# Reports Dependency Audit

- Baseline: `datascrip`
- Working branch: `chore/reports-cleanup`
- Scope: repository-tracked files under `reports/` and statically visible producers/consumers outside that directory.
- Audit status: **initial dependency mapping complete for the high-risk report families; exhaustive per-file classification is not yet complete.**
- Safety rule: no report files are moved or deleted by this audit.

## Inventory

The `datascrip` tree contains **1,273 tracked files** under `reports/`:

| Extension | Count |
|---|---:|
| Markdown (`.md`) | 900 |
| Text (`.txt`) | 280 |
| ZIP (`.zip`) | 65 |
| JSON (`.json`) | 12 |
| CSV (`.csv`) | 12 |
| Excel (`.xlsx`) | 4 |

The inventory spans generated business-process candidate evidence, batch archives/checkpoints, runtime validation output, domain-specific analysis reports, and original-source evidence. Therefore, `reports/` is not a homogeneous collection of disposable presentation reports.

## Confirmed dependency map

| Report path / family | Producer | Consumer | Dependency / decision |
|---|---|---|---|
| `reports/datascrip/business_process/candidate_manifest.json` | `scripts/workflows/merge_candidate_results.py`; candidate-matrix workflow/scripts | `scripts/workflows/plan_candidate_matrix.py`, `scripts/workflows/build_candidate_inventory_summary.py`, `src/nav_ai/candidate_results.py`, MCP tools in `src/nav_ai/mcp_server.py` | **Operational contract. KEEP path stable.** MCP exposes list/get candidate-result tools with this results directory as the default. |
| `reports/datascrip/business_process/candidates/` | `scripts/workflows/plan_candidate_matrix.py` and candidate inventory workflow | candidate inventory summary builder and downstream candidate processing | **Generated input/evidence. KEEP pending full consumer map.** |
| `reports/datascrip/business_process/candidate_inventory_summary.{json,md}` | `scripts/workflows/build_candidate_inventory_summary.py` | Workflow artifact/commit and report readers; JSON is companion machine-readable summary | **Generated outputs.** Not safe to remove based only on being reports. |
| `reports/datascrip/business_process/batches/**/candidate_progress.json` and ZIPs | candidate inventory shard workflow/artifact merge pipeline | `scripts/workflows/merge_candidate_results.py` reads candidate progress from shard ZIP artifacts | **Pipeline intermediate/evidence. KEEP until artifact lifecycle is proven.** |
| `reports/datascrip/business_process/batch_state.json` | `.github/workflows/datascrip-global-analysis.yml` checkpoint step | resumed global-analysis workflow via checkpoint state | **Checkpoint state. KEEP path stable; not an ordinary report.** |
| `reports/datascrip/selective_regeneration_state.json` | `.github/workflows/nav-selective-report-regeneration.yml` | same workflow's subsequent run/state logic | **Workflow state. KEEP path stable.** |
| `reports/datascrip/selective_regeneration_plan.json` | selective regeneration workflow / `scripts/selective_report_regeneration.py` | selective regeneration workflow checks plan schema and source commit | **Workflow plan. KEEP path stable.** |
| `reports/datascrip/NAV_Semantic_Source_Diff_Report_v3.xlsx` | `nav-incremental-analysis.yml` and dependency analysis command | incremental analysis cache validation/publish; dependency graph generation consumes named workbook input | **Pipeline artifact with downstream dependency. KEEP name/path stable unless all references are migrated together.** |
| `reports/datascrip/NAV_Dependency_Report.xlsx` | dependency graph analysis command in selective regeneration / analysis workflow | downstream analysis/report workflow | **Pipeline artifact. KEEP pending producer/consumer trace.** |
| `reports/datascrip/NAV_Audit_Report.xlsx`, `INCREMENTAL_IMPACT_PLAN.json`, `INCREMENTAL_ANALYSIS_SUMMARY.md` | `nav-incremental-analysis.yml` | workflow cache manifests, Git commit/artifact steps, human review | **Generated outputs.** Cache manifests are adjacent operational metadata and must remain paired. |
| `reports/datascrip/runtime_validation/extended_entrypoints/**` and `extended-entrypoint-validation.zip` | `nav-extended-entrypoint-validation.yml` | cache restore/publish, summary step, `persist-validation-artifact.yml` | **Validation evidence and persisted artifact. KEEP path stable.** |
| `reports/datascrip/item_journals/`, `stocktake_entrypoints_callers/`, `purchase_post_callers/`, `item_post_callers/`, `item_batch_post_callers/` | `nav-object-extract.yml` | extraction workflow commit/output consumers; some inputs require a source manifest | **Generated domain evidence.** Keep until each output's readers and retention role are classified. |

## Confirmed architectural finding: MCP consumes candidate results

The MCP server exposes:
- `list_candidate_results(results_dir="reports/datascrip/business_process")`
- `get_candidate_result(candidate_id, results_dir="reports/datascrip/business_process")`

The implementation delegates to the corresponding `nav_ai` tool, and `src/nav_ai/candidate_results.py` uses `candidate_manifest.json` under that results directory. This confirms that at least one `reports/` subtree is a live MCP data source, not merely a human-facing report archive.

## Cleanup constraints

1. Do not rename or relocate `reports/datascrip/business_process` or `candidate_manifest.json` without updating the Python implementation, MCP tool defaults/contracts, workflows, tests, and documentation in one coordinated change.
2. Do not delete `batch_state.json`, selective-regeneration state/plan JSON, cache manifests, candidate progress, or validation artifacts as if they were disposable reports.
3. Treat ZIP files as potentially active shard artifacts or retained source evidence until their producer, consumer, and retention lifecycle is identified.
4. Preserve `reports/original/**` as evidence unless a separate provenance/retention review proves otherwise.
5. Any proposed move must include an old-path-to-new-path migration map and a complete reference update; then run focused tests and relevant GitHub Actions workflows.
6. No deletion is approved by this audit.

## Coverage and limitations

- The full Git tree for `datascrip` was enumerated and report file counts were calculated from tracked paths.
- High-risk workflows, candidate-result scripts, MCP implementation, and focused tests were inspected for literal report-path dependencies.
- GitHub code search returned no matches for several exact report path/name queries; this is treated as an indexing limitation, **not** proof that no references exist.
- This is not yet a complete reference census of all 1,273 files. Some generated report contents may contain cross-links, and dynamically composed paths may not be found by literal matching.
- Binary workbook/ZIP contents and every individual report's provenance have not yet been inspected.

## Next audit phase

1. Enumerate all producers and consumers for each report subdirectory and filename family, including dynamically composed paths.
2. Inspect report manifests, embedded links, and ZIP contents where needed.
3. Classify every tracked report file as `KEEP`, `MOVE`, `ARCHIVE`, or `DELETE` with evidence and confidence.
4. Propose a target directory layout only after the classification and reference map are complete.
5. Apply changes on `chore/reports-cleanup`, update every affected reference, and run regression checks without triggering unrelated incremental-analysis or validation rebuilds.


## Second-pass directory inventory and evidence map

A second tree walk on the working branch reconfirmed **1,273 files** (the earlier first-pass note of 1,270 was an initial count; 1,273 is the verified recursive Git tree count). The directory counts below are direct-file counts for each listed directory; nested descendants are counted separately.

| Directory | Direct files | Current classification | Evidence / confidence |
|---|---:|---|---|
| `business_process/` (root only) | 6 | KEEP — operational metadata + inventory outputs | Candidate/global-analysis workflows and MCP consumer inspected; high |
| `business_process/candidates/` | 785 | KEEP — generated candidate object evidence | Candidate matrix and inventory pipeline inspected; medium-high |
| `business_process/batches/**` | 90+ | KEEP pending retention review — shard ZIPs, progress, object/cluster reports | Shard runner and merge pipeline inspected; medium |
| `business_process/cohorts/**` | 35 | REVIEW — cohort evidence | No complete producer/consumer census yet; low |
| `business_process/clusters/`, `objects/`, `discovery/` | 15 | REVIEW — derived business-process evidence | No complete producer/consumer census yet; low |
| `business_process/archive/`, `recovery_archive/` | 2 | ARCHIVE candidate, do not delete | Names indicate historical/recovery evidence; actual retention/provenance not yet verified; low |
| `item_journals/` | 69 | KEEP — domain object evidence | Object-extract workflow and output path inspected; medium-high |
| `item_batch_post_callers/` | 6 | KEEP — generated caller evidence | Object-extract workflow explicitly writes and commits directory; high |
| `item_post_callers/` | 22 | KEEP — generated caller evidence | Object-extract workflow explicitly writes and commits directory; high |
| `purchase_post_callers/` | 31 | KEEP — generated caller evidence | Object-extract workflow explicitly writes and commits directory; high |
| `stocktake_entrypoints_callers/` | 10 | KEEP — generated caller evidence | Object-extract workflow explicitly writes and commits directory; high |
| `stocktake_callers/` | 10 | REVIEW — generated caller evidence | Likely related to extraction workflow but exact producer step not proven; medium-low |
| `stocktake_entrypoints/` | 6 | REVIEW — extracted entrypoint evidence | Exact producer/consumer not fully mapped; medium-low |
| `runtime_validation/` | 9 | KEEP — validation evidence and persisted artifact | Validation workflow and persistence workflow explicitly write/read paths; high |
| `ownership/`, `ownership_transfer/`, `p2b/`, `purchase_flow/`, `sales/`, `sales_next/`, `sales_return_warehouse/`, `stocktake/`, `stocktake_queue/`, `transfer_flow/`, `transfer_tables/`, `transfer_variants/`, `transfer_wrappers/`, `warehouse_shipment_deep/`, `warehouse_shipment_wrappers/` | 145+ combined | REVIEW — domain analysis/evidence | Content is NAV object extracts, CSV edge/usage data, and process analysis; no complete producer/consumer census yet; low-medium |
| `reports/original/ownership/` | 2 | KEEP — original-source evidence | Original-source provenance implied by path; no delete/move approval |

> Directory counts are descriptive only. The business-process nested counts overlap their parent directory counts and must not be summed as a flat total. Some directory totals above are grouped ranges because this document records families, not a file-by-file generated manifest.

## Additional confirmed producer/consumer details

### Candidate inventory pipeline

- `scripts/run_candidate_inventory_shard.py` writes per-candidate worker output, including `candidate_progress.json`, process inventory, object reports, metadata, and ZIP archives.
- `scripts/workflows/merge_candidate_results.py` extracts `candidate_progress.json` from shard ZIPs and writes `reports/datascrip/business_process/candidate_manifest.json`.
- `scripts/workflows/plan_candidate_matrix.py` reads the persisted candidate manifest and writes candidate object reports under `business_process/candidates/`.
- `scripts/workflows/build_candidate_inventory_summary.py` reads the manifest and candidate ZIP evidence, then writes `candidate_inventory_summary.json` and `.md`.
- `src/nav_ai/candidate_results.py` reads the manifest; `src/nav_ai/mcp_server.py` exposes list/get candidate-result tools using `reports/datascrip/business_process` as their default directory.
- Tests cover summary generation/reuse and MCP reading persisted candidate artifacts: `tests/test_candidate_inventory_summary.py` and `tests/test_mcp_candidate_results.py`.

### Object extraction and caller evidence

`.github/workflows/nav-object-extract.yml` has a configurable output defaulting to `reports/datascrip/item_journals`, and explicitly writes/commits:
- `stocktake_entrypoints_callers/`
- `purchase_post_callers/`
- `item_post_callers/`
- `item_batch_post_callers/`

The script family includes `scripts/export_nav_objects.py` and `scripts/export_nav_callers.py`. Do not rename these output directories without migrating workflow defaults, explicit output arguments, and any downstream references.

### Runtime validation

`.github/workflows/nav-extended-entrypoint-validation.yml` creates validation files, restores/publishes a cache copy, packages a ZIP, and uploads workflow artifacts. `.github/workflows/persist-validation-artifact.yml` later downloads the workflow artifact and commits the ZIP to `reports/datascrip/runtime_validation/`. These are durable validation outputs and must not be treated as disposable cache files.

### Analysis reports and cache manifests

`.github/workflows/nav-incremental-analysis.yml` uses stable paths for semantic diff, audit, dependency, and incremental impact outputs. It pairs semantic-diff and audit workbooks with `reports/datascrip/.cache-manifests/*.json`. A report move must move its cache manifest contract consistently and update cache validation/publish commands and artifact paths.

## Revised audit status

- **Confirmed:** high-risk state and MCP candidate-result contracts; major candidate inventory and validation workflows; object-extract workflow output paths.
- **Partially mapped:** domain evidence directories, cohorts, batch ZIP retention, recovery/archive folders.
- **Not yet proven:** all references embedded inside report contents; every dynamic path composition; all individual domain report producers; full ZIP internal manifest/link relationships; whether old batch/cohort/recovery artifacts can be pruned.
- **Action decision:** no files are currently approved for MOVE or DELETE. Existing path contracts are KEEP. Domain evidence is REVIEW until the remaining producer/consumer sweep is complete.

## Next actions required before structural cleanup

1. Complete a repository-wide reference census for every report directory, including dynamically composed output paths and references embedded in Markdown/CSV.
2. Inspect the 65 ZIP archives and binary workbook metadata/links for internal dependencies and provenance.
3. Resolve the remaining REVIEW families to explicit producer, consumer, retention, and classification records.
4. Generate a machine-readable inventory with one row per tracked file, including path, type, directory family, producer, consumer, classification, confidence, and evidence.
5. Only then implement a directory reorganization with a path migration map and targeted regression tests. Avoid invoking unrelated incremental-analysis or extended-validation rebuild workflows during cleanup verification.


## Per-file inventory artifact

Created `docs/REPORTS_FILE_INVENTORY.csv` with **one row for each of the 1,273 tracked report files**. It records the exact path, extension, directory family, provisional classification, mapping status, and evidence basis.

This is a complete path inventory, **not** a claim that every file's producer and consumer have been individually proven. Rows marked `UNVERIFIED`, `PARTIAL`, or `PROVENANCE_REVIEW_PENDING` remain open audit items. No `MOVE` or `DELETE` action is authorized by the CSV. The file is intended as the working checklist for the remaining reference/provenance sweep.


## Second-pass source inspection (workflow and script references)

Inspected all 13 tracked GitHub Actions workflow definitions and all 20 tracked Python files under `scripts/` on base branch `datascrip` (the cleanup branch contains documentation-only commits). This pass establishes the following additional contracts:

| Report path/family | Producer / writer evidence | Consumer / reader evidence | Decision |
|---|---|---|---|
| `reports/datascrip/ownership/` | `scripts/export_nav_objects.py` declares this directory as its default `--output` destination and writes exported NAV objects there | No downstream consumer established in this pass | PARTIAL — preserve; producer known, consumers unresolved |
| `reports/datascrip/business_process/candidates/` | `scripts/workflows/plan_candidate_matrix.py` writes candidate object reports below this directory | Candidate summary workflow and related inventory readers consume candidate evidence | KEEP — dynamic per-candidate output family |
| `reports/datascrip/business_process/candidate_inventory_summary.json` and `.md` | `scripts/workflows/build_candidate_inventory_summary.py` writes both files | Candidate inventory workflow publishes/uses summary outputs | KEEP — stable workflow outputs |
| `reports/datascrip/selective_regeneration_plan.json` and `selective_regeneration_state.json` | `scripts/selective_report_regeneration.py` and selective regeneration workflow write/read these files | Workflow uses plan freshness and state checkpoint | KEEP — operational state contract |
| `reports/datascrip/runtime_validation/extended_entrypoints/` | `scripts/validate_extended_entrypoints.py` and `scripts/extended_entrypoint_validation_report.py` write JSON, Markdown, parity, metrics and checksum outputs to caller-provided output directory; workflow passes this report path | Validation workflow stages outputs for cache/artifact publication; persistence workflow stores the packaged ZIP | KEEP — validation evidence contract |
| `reports/datascrip/NAV_Semantic_Source_Diff_Report_v3.xlsx`, `NAV_Audit_Report.xlsx`, `NAV_Dependency_Report.xlsx`, `INCREMENTAL_IMPACT_PLAN.json`, `INCREMENTAL_ANALYSIS_SUMMARY.md` | Incremental-analysis workflow invokes report-generation stages and writes the impact plan and summary | Same workflow validates and persists report/cache-manifest pairs; downstream global analysis consumes its artifact manifest | KEEP — path and cache-manifest coupling |
| `reports/datascrip/business_process/batch_state.json` | Global-analysis workflow writes checkpoint state | Same workflow restores/reads checkpoint state | KEEP — operational checkpoint |
| `reports/datascrip/item_journals/` and four caller directories | Object-extract workflow passes explicit output destinations to export scripts and stages all five paths in Git | Workflow commits generated outputs; no other reader mapped here | KEEP — generated evidence; avoid path changes |

### Artifact cleanup workflow distinction

The two cleanup workflows inspected here operate on **GitHub Actions artifacts**, not on files under the repository's `reports/` directory. Their deletion logic calls the Actions artifact deletion API. They do not establish that similarly named committed report files are disposable, and must not be used as justification for deleting report files.

### Remaining gaps after second pass

- The 785 files under `business_process/candidates/` are a dynamically generated family; per-file consumer mapping is not practical from static workflow paths alone. Their family contract is now established, but retention and per-candidate lifecycle still need review.
- The domain families `p2b/`, `purchase_flow/`, `sales/`, `ownership_transfer/`, `sales_return_warehouse/`, `transfer_variants/`, `stocktake/`, and related folders still lack explicit producer/consumer mappings.
- ZIP contents and workbook embedded links/metadata remain uninspected. The GitHub fetch interface returned text and did not provide a usable binary archive inspection in this pass.
- Markdown/CSV internal links and generated path composition have not been exhaustively resolved.

The inventory has been updated only where a concrete producer declaration was established for `reports/datascrip/ownership/`; its status is PARTIAL, not fully confirmed. No report files were moved or deleted, and no workflow or application code was changed.


## Focused test-reference pass

Inspected the focused test modules for candidate results, candidate inventory, MCP candidate access, candidate merge/matrix planning, runtime validation, and incremental-analysis contracts. These tests corroborate the following path relationships:

- `tests/test_candidate_inventory_summary.py` creates and validates `candidate_manifest.json`, candidate Markdown reports, and both summary formats under the business-process report directory. It also exercises reuse behavior for an existing summary.
- `tests/test_merge_candidate_results.py` asserts that the merge workflow writes `reports/datascrip/business_process/candidate_manifest.json`.
- `tests/test_plan_candidate_matrix.py` asserts candidate report generation under `reports/datascrip/business_process/candidates/` from the persisted candidate manifest.
- `tests/test_mcp_candidate_results.py` tests MCP candidate-result reads from a supplied results directory. Combined with the server default path in `src/nav_ai/mcp_server.py`, this verifies the MCP read contract is not merely an unused artifact.
- `tests/test_candidate_results.py` exercises manifest-backed candidate-result parsing independently of the MCP layer.

The focused test pass strengthens the candidate-results KEEP decision. It does not establish retention policy for individual candidate reports or prove all other domain report folders are consumed.

### Verification boundary

These were source inspections of test definitions, not test executions. No tests, workflows, or report-generation jobs were run as part of this documentation-only audit, to avoid triggering unrelated analysis/validation rebuilds.


## Domain evidence-family review (content inspection)

Inspected the domain audit Markdown and representative exported NAV object files in the following families. This establishes their role as **source/evidence packages**, but not yet a complete producer/consumer graph for every object file.

| Family | Evidence found in repository | Dependency conclusion | Safe disposition now |
|---|---|---|---|
| `p2b/` | P2B posting/stocktake audit plus NAV object exports for Pages, Tables and Codeunits used by the analysis | The audit explicitly cites the exported object set and describes downstream posting routes. The in-repository workflow that originally assembled this domain bundle was not identified | KEEP — source evidence for the P2B audit |
| `purchase_flow/` | Purchase posting/stocktake audit plus Page, Table, Report and Codeunit exports | Audit names the NAV object families and analyzes single-document, batch, warehouse and job-queue posting paths. Bundle producer remains unresolved | KEEP — source evidence for purchase posting analysis |
| `sales/` | Sales posting Markdown reports, NAV object exports, `sales_edges.csv`, `sales_objects.csv`, `sales_procedures.csv`, `sales_table_usage.csv`, and `sales.zip` | CSVs are structured analysis outputs/evidence; Markdown explicitly references exported objects and dependency edges. Exact generating command and all readers remain unresolved | KEEP — mixed source and derived analysis evidence |
| `ownership_transfer/` | Ownership transfer posting/stocktake audit and related object exports | Audit cites Page 50152, Page 50156, Table 50036/50037, Codeunit 50051 and related objects. No direct producer/consumer code contract for this directory was located | KEEP — source evidence for ownership analysis |
| `sales_return_warehouse/` | NAV object exports for sales-return and warehouse posting paths | Family aligns with the warehouse and sales-return analysis, but exact generating command and direct readers remain unresolved | KEEP — source evidence |
| `transfer_flow/`, `transfer_tables/`, `transfer_variants/`, `transfer_wrappers/` | Transfer/loan posting-flow documents and NAV object exports for transfer headers, lines, wrappers and variants | The documents cite the corresponding object IDs and describe the call graph. This confirms the bundle's analytical role, not a complete script-level consumer map | KEEP — source evidence |
| `stocktake/`, `stocktake_queue/`, `stocktake_entrypoints/` | Stocktake entry-point audit, runtime test plan/readiness, and related exported objects | These artifacts form a coherent source-audit and runtime-validation evidence set. Runtime validation itself still requires a separate NAV test environment | KEEP — audit and test-planning evidence |
| `warehouse_shipment_deep/`, `warehouse_shipment_wrappers/` | Warehouse shipment/receipt object exports used to reason about deep and wrapper posting paths | Static relationship is apparent from the adjacent transfer and purchase analyses; exact producer and independent readers remain unverified | KEEP — source evidence |

### Important distinction: exported NAV objects versus generated reports

Many `.txt` files in these domain folders are exported NAV object source (Page, Table, Codeunit, Report), not disposable rendered reports. Deleting or moving them would remove the source snapshot on which the Markdown analyses and dependency reconstructions rely. The CSV files in `sales/` are structured derived evidence. The Markdown files are human-readable analysis artifacts. These are different artifact classes and should not share a blanket cleanup rule.

### Binary package inspection (partial)

Base64 retrieval and ZIP central-directory parsing are now available for selected smaller archives. This is a structural inspection only: member payloads were not decompressed, and it does not establish content checksums or byte-for-byte equality with loose files.

| Archive | Confirmed members / structure | Dependency interpretation | Interim decision |
|---|---|---|---|
| `reports/datascrip/sales/sales.zip` | 12 members: eight NAV object exports (`Codeunit_12.txt`, `Codeunit_80.txt`, `Page_42.txt`, `Table_17.txt`, `Table_21.txt`, `Table_32.txt`, `Table_36.txt`, `Table_37.txt`) and four sales CSVs (`sales_edges.csv`, `sales_objects.csv`, `sales_procedures.csv`, `sales_table_usage.csv`) | The same named source/CSV files are also tracked loose in `reports/datascrip/sales/`. This is a bundled copy of the sales evidence family; no evidence yet proves the archive is unused or safe to remove. Historical path commit: `9657b85eaf` (2026-11-25, “test trace sales posting”) | KEEP pending consumer and distribution review |
| `reports/datascrip/business_process/cohorts/custom_wave_004.zip` | 12 members: five Markdown object traces, five JSON trace payloads, the cohort README, and the top-level cohort directory entry | `cohorts/README.md` states that full JSON trace payloads are retained inside each cohort ZIP so Markdown reports remain navigable. This is an intentional content split, not a redundant archive. | KEEP — required cohort evidence bundle |

The cohort README documents 24 static process traces across five waves and states that the full JSON trace payloads are retained inside each ZIP. Member lists were directly inspected for Waves 001 (10 entries: four Markdown traces, four JSON payloads, README and directory entry), 002 (12 entries: five Markdown traces, five JSON payloads, README and directory entry), and 004 (12 entries with the same five-Markdown/five-JSON structure). Waves 003 and 005 could not be fully retrieved because the binary responses were truncated. The runtime-validation ZIP was also not inspectable through the current response limit. In total, four of the 65 ZIPs (sales plus three cohort archives) had their central directories inspected; 61 still need member-level inspection. No archive payload was decompressed in this pass.

The 30 loose Markdown files under `cohorts/` (24 object traces, five wave READMEs and the cohort index README) are human-readable static evidence and navigation surfaces. The JSON payloads in the ZIPs preserve detailed trace data; they are complementary, not interchangeable copies. Those 30 Markdown files are now labelled `KEEP_SOURCE_EVIDENCE` in the inventory.

### Candidate-result producer/consumer contract confirmed from source

The batch artifact family has a concrete producer and reader chain:

- `scripts/run_candidate_inventory_shard.py` validates `candidate_progress.json`, `process_inventory.json`, and `process_inventory.md`; it writes object-level Markdown/JSON trace reports, compacts the process inventory, and packages the output directory into a candidate ZIP.
- `scripts/workflows/merge_candidate_results.py` reads either candidate ZIPs or candidate-result directories. For ZIP input it validates the process inventory, progress and optional candidate metadata, then copies the candidate Markdown report into the durable `business_process/candidates/` registry. It does not extract the entire ZIP.
- `scripts/workflows/build_candidate_inventory_summary.py` reads `process_inventory.json` and detailed `objects/<candidate>.json` trace payloads from candidate ZIPs, and validates candidate coverage against the Global Analysis catalog and candidate manifest.

This confirms that candidate ZIPs are not disposable packaging: the merge and summary workflows read their contents. It does not prove that every loose batch-sidecar Markdown file has an independent runtime reader. The remaining 53 loose files under `batches/` stay pending per-file retention/reader review.

The 65-file inventory label remains `KEEP_PENDING_BINARY_INSPECTION`: central-directory inspection alone is not a full archive-content, checksum, or duplicate analysis.

### Workbook package inspection (partial)

The Open Packaging Convention ZIP structure was inspected for three workbooks:

- `audit.xlsx`: 10 package entries, including two worksheet XML parts.
- `diff.xlsx`: 18 package entries, including four worksheet XML parts and three table definitions.
- `NAV_Semantic_Source_Diff_Report_v3.xlsx`: 18 package entries, including four worksheet XML parts and three table definitions.

This confirms workbook structure, not worksheet titles, cell values, formulas, external hyperlinks, or semantic equivalence. The fourth workbook, `NAV_Dependency_Report.xlsx`, remains uninspected at package-content level. All four workbooks remain KEEP pending full workbook inspection; no duplicate or deletion conclusion is made.

### Historical provenance and unresolved binary work

Path-specific commit history provides provenance that was absent from the first pass:

- `reports/datascrip/ownership/Codeunit_50035.txt` was introduced by historical extraction commit `2311f734b3` (“extract ownership”, 2026-11-26). Its contents are NAV object source, not a disposable report.
- `reports/datascrip/stocktake_callers/` was introduced by `5d8eb4f044` (“Extract NAV objects from source archive”, 2026-11-26). Its `callers_manifest.csv` maps nine exported NAV objects to `Codeunit 50107` stocktake-blocker references. This establishes provenance and analytical linkage, not a complete runtime consumer map.
- `reports/datascrip/NAV_Dependency_Report.xlsx` has historical commits `c36b64b8b0` (“generate for datascrip”) and `5b2ca17fef` (“modify depgraph.py”), consistent with a generated dependency-analysis artifact. Its workbook contents still require inspection.

Remaining binary work: inspect the other 63 ZIPs' member lists, establish checksums and loose-file overlap for candidate bundles, inspect all four workbooks' sheet/formula/link metadata, and map any external or workflow consumers before approving archive removal.

### Disposition update

No files in these domain families are approved for MOVE, ARCHIVE or DELETE. The correct interim classification is KEEP_SOURCE_EVIDENCE / KEEP_ANALYSIS_ARTIFACT, while producer/consumer details remain PARTIAL or UNVERIFIED in the CSV. Do not upgrade dependency status merely because a report references a source object; that proves analytical provenance, not an executable reader in the agent.


### Resolution of the 16 previously unclassified inventory rows

The previous `REVIEW_NO_DISPOSITION` rows have now been reviewed individually:

- Four files under `ownership/` are NAV object source snapshots. Their historical extraction commit is `2311f734b3`, and `scripts/export_nav_objects.py` declares this directory as its default output. They are now labelled `KEEP_SOURCE_EVIDENCE`; consumer mapping remains partial.
- Ten files under `stocktake_callers/` comprise the explicit caller manifest and nine NAV object exports. The manifest maps each object to references to `Codeunit 50107` stocktake-blocking procedures. They are now labelled `KEEP_SOURCE_EVIDENCE`; this is source/analysis linkage, not proof that the Navision Agent reads each file at runtime.
- The selective-regeneration plan and state JSON are operational artifacts. The plan pins base/head source commits, source archive SHA-256 and dependency-graph SHA-256; the state records the last processed commit and workflow run ID. Both are now labelled `KEEP_WORKFLOW_ARTIFACT_PENDING_REVIEW`.

No row remains with `REVIEW_NO_DISPOSITION`. This resolves interim handling only; it does not approve moving, archiving, or deleting any of these files.

## Inventory retention-label column

The CSV now includes an `interim_disposition` column for all 1,273 tracked report paths. These are conservative interim handling labels, not final deletion approvals:

| Interim disposition | Files | Meaning |
|---|---:|---|
| KEEP_WORKFLOW_ARTIFACT_PENDING_REVIEW | 809 | Business-process workflow outputs/evidence; retain while consumer and retention mapping is completed |
| KEEP_SOURCE_EVIDENCE | 332 | Exported NAV objects and domain analysis evidence; retain as source snapshots |
| KEEP_PENDING_ARCHIVE_INSPECTION | 53 | Non-ZIP batch/cohort contents; inspect provenance, manifests and retention before cleanup |
| KEEP_PENDING_BINARY_INSPECTION | 65 | ZIP archives; member lists, duplicate contents and checksums not yet inspected |
| KEEP_VALIDATION_EVIDENCE | 8 | Runtime validation reports; preserve workflow evidence |
| KEEP_PENDING_WORKBOOK_INSPECTION | 4 | XLSX reports; inspect workbook sheets, formulas, hyperlinks and metadata before disposition |
| PRESERVE_ORIGINAL_SOURCE | 2 | Original-source snapshots; preserve provenance |
| REVIEW_NO_DISPOSITION | 0 | All prior unclassified rows now have conservative interim handling labels |

These labels intentionally default to preservation. They do not assert that all files are actively consumed at runtime. No MOVE, ARCHIVE or DELETE decision is approved by this audit pass.


## Independent revalidation on 2026-12-06

The working branch was rechecked against the current `datascrip` head before continuing this audit.

- `chore/reports-cleanup` is 16 commits ahead and 0 commits behind `datascrip`.
- The complete branch diff against `datascrip` contains only this audit document and `docs/REPORTS_FILE_INVENTORY.csv`; no report payload, application source, test, or workflow has been changed.
- A fresh recursive Git tree walk confirms 1,273 tracked files under `reports/`.
- The MCP contract was independently revalidated in `src/nav_ai/candidate_results.py` and `src/nav_ai/mcp_server.py`: both list/get tools default to `reports/datascrip/business_process` and load `candidate_manifest.json`. The persisted manifest and companion summary both describe 785 candidates.
- The global-analysis checkpoint, candidate manifest, candidate inventory summary, and selective-regeneration plan/state files are present on the working branch. These are operational state/evidence, not ordinary presentation reports.
- The 13 workflow definitions and 20 Python files under `scripts/` were rechecked for report-path references. The incremental-analysis workflow pairs its XLSX outputs with runtime cache manifests under `.cache-manifests/`; those manifests are cache state and are not tracked report files in the Git tree.
- Both artifact-cleanup workflows call the GitHub Actions artifact deletion API. They do not delete files under the repository's tracked `reports/` directory. Actions artifact retention must remain a separate concern from report-file cleanup.
- The stocktake caller manifest explicitly maps nine exported NAV objects to references in Codeunit 50107. The transfer-posting manifests map callers for Codeunits 5704 and 5705. These are static source/reference relationships; they do not prove runtime invocation or identify a complete executable consumer chain.
- The cohort index explicitly documents that detailed JSON traces are retained inside ZIP bundles while Markdown traces provide navigation. The ZIP and loose Markdown members therefore cannot be treated as interchangeable duplicates.

### Inventory evidence-status correction

The content review above had already established source/manifest evidence for the domain families, while the per-file CSV still marked those rows `UNVERIFIED`. The inventory has now been aligned: rows classified `REVIEW_DOMAIN_EVIDENCE` with status `UNVERIFIED` are changed to `PARTIAL`, and their evidence basis now states that content/source evidence exists but the complete executable producer-consumer chain and retention lifecycle remain unproven.

This is an evidence-status correction only. It does not upgrade those files to confirmed runtime consumers, and it does not authorize MOVE, ARCHIVE, or DELETE.

### Verification boundary and next work

No tests or analysis workflows were executed during this revalidation. The branch diff is documentation-only, and dispatching incremental analysis or extended validation would introduce unrelated rebuilds.

Remaining audit work:
1. Inspect the remaining ZIP central directories and establish member-level overlap/checksum evidence where retrieval permits.
2. Inspect all four workbooks for sheet names, formulas, hyperlinks, and embedded metadata.
3. Resolve the remaining business-process REVIEW families and per-file producer/consumer gaps.
4. Reconcile final classifications and retention decisions before proposing any structural reorganization.

No report files have been moved, renamed, archived, or deleted.
