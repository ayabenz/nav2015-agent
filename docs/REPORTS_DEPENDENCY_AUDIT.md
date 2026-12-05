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
