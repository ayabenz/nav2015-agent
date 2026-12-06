# Incremental NAV Source Analysis

## Default behavior

A normal Datascrip export update is processed in **incremental** mode:

```powershell
python -m nav_ai.analysis.cli ingest datascrip
```

The ingest command compares the current source files with `data/parsed/datascrip/run_manifest.json` and the prior `inventory.json`. Unchanged source files reuse their parsed objects. New and changed files are parsed again. Objects no longer present in the current export are removed from the active inventory; content-addressed snapshots are retained.

The resulting `run_manifest.json` records:
- source-file SHA-256 and parser version;
- added, changed, removed and unchanged NAV object identities;
- source files reused from cache and source files reparsed;
- removed source files and the selected analysis mode.

## Full rebuild

Use a full rebuild when intentionally replacing the cache, validating parser changes, repairing generated indexes, or reconciling a major NAV baseline change:

```powershell
python -m nav_ai.analysis.cli ingest datascrip --mode full
```

A parser-version mismatch automatically disables cache reuse even when incremental mode is selected. The previous inventory is still used to calculate the object delta.

## Current cache boundary and limitations

- TXT file is the cache unit for individual TXT exports.
- ZIP archive is currently the cache unit. If one member changes, the archive is reparsed; member hashes still allow object-level change reporting.
- Ingest snapshots are immutable and retained under `data/snapshots/<company>/`.
- Semantic diff, audit, symbol-index generation and dependency-graph generation currently remain full deterministic rebuilds after ingest. They are not yet object-level incremental database updates.
- Runtime validation is separate. Static source changes never count as NAV runtime evidence.

## Automated GitHub workflow

`.github/workflows/nav-incremental-analysis.yml` runs when Datascrip/original export inputs change and can also be started manually. It performs ingestion, tests, symbol indexing, semantic diff, audit and dependency-graph generation, then uploads generated evidence as a workflow artifact. Manual dispatch supports `incremental` and `full` modes.

The workflow restores and saves the parsed inventory, immutable snapshots, symbol index and dependency graph through GitHub Actions cache between runner executions. Cache restore uses the latest compatible cache key; a first run without cache safely performs a full parse. The workflow is deliberately separate from the Business Process Inventory batch controller. It must not reset or rewrite `reports/datascrip/business_process/batch_state.json`.

## Safe change lifecycle

1. Export the latest NAV objects to `data/input/datascrip/`.
2. Commit the updated TXT/ZIP source.
3. GitHub Actions runs incremental analysis automatically.
4. Inspect the delta summary and generated artifact.
5. Review affected-object and downstream impact evidence.
6. Run NAV runtime validation only in the matching non-production NAV environment when the change requires execution proof.

## Completion criteria for incremental analysis

Incremental ingestion is verified when tests prove unchanged-file reuse, changed/new/deleted object detection, parser-version invalidation, and full-mode reparsing. The broader incremental-analysis milestone additionally requires downstream symbol and dependency indexes to update safely and affected business-process traces to be reconciled.


## Business Process Inventory — five-worker parallel execution

The dedicated workflow `.github/workflows/datascrip-inventory-parallel.yml` processes the remaining global candidate range with a GitHub Actions matrix capped at **5 concurrent workers**. Each worker receives a unique offset and writes to an isolated output directory; workers never mutate the global checkpoint.

The prepare job requires the legacy serial inventory workflow to be idle, reads the verified global `next_offset`, pins every worker to one source revision, and generates non-overlapping batches. The aggregate job runs only after all workers succeed, validates every artifact and candidate range, rejects duplicates or catalog/source mismatches, then updates `batch_state.json` once. Per-batch Markdown and progress evidence are retained under `reports/datascrip/business_process/batches/`; the complete machine-readable worker traces remain in GitHub Actions artifacts.

The legacy serial workflow remains available for manual recovery, but automatic serial chaining is disabled by default. Its `continue_serial` input must be explicitly enabled to use that legacy path. Start the parallel workflow manually from the Actions tab. It resumes at the manifest's `next_offset`; it does not restart completed batches.

**Completion rule:** the global manifest is complete only when the union of recorded candidate ranges covers every candidate index exactly once. Static traces are not NAV runtime evidence.


## Object-level downstream impact planning

The incremental workflow now preserves the prior run manifest and dependency database before rebuilding the current graph. After the current graph is generated, `nav_ai.analysis.incremental` compares the source-object delta with both the previous and current dependency graphs.

The planner walks dependency edges in reverse (dependent/caller objects are invalidated when a referenced object changes). It unions the old and new reverse closures so that both removed relationships and newly introduced relationships are covered. Object identity matching is case-insensitive to tolerate NAV object-type casing differences. Removed objects remain in the impact evidence even when they no longer exist in the current graph. A missing prior manifest/database, incompatible manifest or previous graph schema, or parser-version change produces an explicit full-invalidation plan.

The planner is orchestration/diagnostic code, not a NAV source analyzer. `src/nav_ai/analysis/incremental.py` is therefore explicitly excluded from Global Analysis, Extended Validation and candidate-trace analyzer fingerprints; changing the invalidation planner alone must not invalidate previously verified NAV analysis or candidate traces.

The workflow publishes `reports/datascrip/INCREMENTAL_IMPACT_PLAN.json` with:
- added, changed and removed object identities;
- impacted objects and shortest dependency distance;
- whether each impacted object remains in the current graph;
- impacted current-object count and full-invalidation decision.

**Important boundary:** this is currently an invalidation/planning layer, not yet selective execution. Symbol indexing, semantic diff, audit and dependency-graph generation still run as deterministic full rebuilds. Candidate trace reuse is not yet narrowed by this plan. The next implementation step is to map affected objects to candidate roots and selectively regenerate only impacted candidate results, while retaining full-analysis equivalence as the safety oracle.


## Candidate-level invalidation mapping

`map_affected_candidates(plan, current_catalog, previous_catalog)` maps source deltas to candidate roots using the candidate catalog's own bounded trace evidence:
- candidate root identity;
- `reachable_procedures` for changed executable objects;
- `table_ids` for changed table definitions and usage;
- unresolved call targets;
- conservative invalidation for candidates whose reachability catalog is truncated.

Both old and new candidate catalogs are considered. If a changed or removed object is present in the delta but the previous catalog is unavailable, the helper marks every current candidate for invalidation rather than assume old dependencies did not exist. This is a planning API only; it is not yet wired into the Hardened workflow's reuse gate or worker matrix.

A diagnostic probe against the current Datascrip catalog illustrates why candidate-aware mapping is needed: a synthetic change to Codeunit 80 matched 25/785 candidates (22 through reachable procedures, 6 through unresolved targets, with overlap); Codeunit 50082 matched 1/785; Table 18 matched 179/785 through table dependencies. By comparison, traversing every generic object edge marked 763/785 candidate roots for Codeunit 80. Therefore generic graph closure is retained as conservative audit evidence, but must not be used as the candidate rerun list.
