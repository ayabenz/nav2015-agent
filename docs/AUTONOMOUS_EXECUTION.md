# Autonomous NAV Project Execution

## Purpose and execution boundary

The repository-side Autonomous Project Runner orchestrates GitHub Actions work on the `datascrip` branch. GitHub Actions continue independently of the ChatGPT browser tab. ChatGPT itself does not keep executing after a conversation or active turn ends; it can inspect results and continue repository work when invoked again.

The runner workflow is present on both `main` and `datascrip`. The copies are kept identical:
- `main` provides the default-branch schedule and `workflow_run` event handler.
- `datascrip` is the working branch and the target for project workflows and source changes.

The runner does not edit source code. It checks current fingerprints, successful runs, artifacts and checkpoints; dispatches the next safe stage; and creates a durable issue when a failure blocks progress. ChatGPT performs diagnosis and code changes. There is no OpenCode/NVIDIA auto-repair workflow.

## Current pipeline

The full pipeline has independent tests and index generation, followed by gated validation and inventory:

1. **NAV Agent Tests** — `python-tests.yml`; full regression suite.
2. **NAV Incremental Source Analysis** — `nav-incremental-analysis.yml`; derives the current source fingerprint, builds the symbol index and dependency graph, and publishes an immutable artifact with a JSON manifest and SHA-256 hashes.
3. **NAV Extended Entry-point Runtime Validation** — `nav-extended-entrypoint-validation.yml`; downloads the index artifact whose fingerprint matches the checked-out source, validates the manifest and artifact hashes, audits Codeunit 9180, compares procedure declarations across the full Datascrip source against the graph, and runs the full source validator.
4. **NAV Datascrip Global Analysis** — `datascrip-global-analysis.yml`; consumes the same fingerprint-matched symbol index and dependency graph. It must not fall back to a stale repository database.
5. **NAV Datascrip Candidate-Level Business Process Inventory - Hardened** — `datascrip-candidate-inventory-hardened.yml`; traces all candidates in bounded parallel batches and aggregates reusable per-candidate artifacts.

The runner also uses:
- `workflow_run` events to hand off after successful stages.
- A 15-minute scheduled recovery on `main` to recover missed events or incomplete stages.
- Active-run checks to avoid duplicate dispatches.
- A bounded retry policy; an unchanged failure is not retried more than three times.

Tests and Incremental Source Analysis may run in parallel. Extended Validation is gated on a successful index artifact matching the current fingerprint. Global Analysis is gated on successful validation. Candidate Inventory is gated on a matching Global Analysis artifact.

## Fingerprint and artifact contract

The Python verifier is `scripts/verify_inventory_fingerprint.py`. The Autonomous Runner computes the same canonical fingerprint from the Git tree. Regression tests enforce configuration and required-path parity between them.

The index fingerprint includes:
- Datascrip and original NAV source archives.
- Python project configuration and all `src/nav_ai` analyzer modules.
- The fingerprint verifier itself.
- The Incremental Source Analysis and Global Analysis workflow definitions.
- The global analysis configuration, including the current 500-node limit.

The Incremental Source Analysis artifact contains:
- `search.db` (symbol index).
- `depgraph.db` (dependency graph).
- `analysis-index-manifest.json`, with the source fingerprint, artifact paths, required tables and SHA-256 hashes.

The manifest must be valid JSON. Extended Validation checks it and the artifact hashes before using either database. It does not silently use a checked-in or cached database with a different fingerprint.

Candidate trace reuse has a separate analysis fingerprint. It includes the global fingerprint, trace settings, candidate worker, instrumentation script, planner and candidate workflow code. The summary builder is intentionally excluded so that summary-only or clustering changes do not invalidate expensive candidate traces.

## Candidate inventory configuration

- Candidate trace node limit: **500**, consistent across Global Analysis, workers and reuse fingerprints.
- Worker concurrency: **6**.
- Batch size: **25 candidates per worker batch**.
- Candidate identifiers are stable object IDs, not numeric folder offsets.
- Reusable candidate results are validated against both the global source fingerprint and candidate analysis fingerprint.
- The summary uses a default connected-component threshold of **0.50** while retaining a **0.25** catalog similarity floor and sensitivity results. This avoids the very large transitive component observed at the lower threshold.
- Full inventory completion requires all 785 candidates to be accounted for by the current manifest and fingerprint. A historical 785/785 result produced with the old 150-node limit is not completion evidence for the current configuration.

## IF/CASE and field-condition scale

The C/AL control-flow parser and condition-expression/field-resolution pipeline have no fixed 20- or 128-branch cap. Regression tests exercise 130 CASE arms, 130 OR operands, 130 Record.Field comparisons resolved against Table metadata, and 130 nested ELSE IF branches.

Keep these limits distinct:
- The **500-node candidate trace limit** bounds the size of a candidate's interprocedural trace; it is not a limit on the number of IF/CASE branches parsed inside a procedure.
- The unified invocation graph has separate traversal safeguards (default max depth 6, max nodes 20,000 and max roots 2,000). Traversals report truncation rather than silently claiming complete reachability.
- Python recursion and available memory remain practical implementation limits for extremely deep nesting or very large expressions; there is no artificial 20/128 condition limit.

## Selective report regeneration

`nav-selective-report-regeneration.yml` compares the latest source-changing commit with the last successfully processed source commit recorded in `reports/datascrip/selective_regeneration_state.json`.

It rebuilds the dependency graph from the exact base/head source archives, regenerates only impacted object snapshots and caller reports, and updates `selective_regeneration_plan.json` with source commit provenance and archive fingerprints. The checkpoint advances only after successful regeneration. Process documentation that cannot be safely regenerated from object snapshots remains explicitly marked stale/manual.

## Failure behavior and operations

- A failed or cancelled stage is recorded with its run URL, commit SHA, conclusion and attempt.
- The runner does not blindly retry unchanged failures.
- On a failure, inspect the linked issue and exact job logs, identify the root cause, add a regression test, and verify the repaired run.
- Preserve successful artifacts and checkpoints. Do not repeat expensive analysis if the fingerprint and manifest already match.
- Keep workflow files on `main` and `datascrip` synchronized. Project source and reports remain on `datascrip`.

Useful Actions workflows:
- NAV Autonomous Project Runner.
- NAV Agent Tests.
- NAV Incremental Source Analysis.
- NAV Extended Entry-point Runtime Validation.
- NAV Datascrip Global Analysis.
- NAV Datascrip Candidate-Level Business Process Inventory - Hardened.
- NAV Datascrip Debug Single Candidate Tracing.
- NAV Selective Report Regeneration.
- NAV object extraction (manual utility).
- Cleanup workflows and validation-artifact persistence.

The one-time inventory archive workflow, duplicate transfer-caller workflow, and legacy OpenCode auto-repair workflow have been removed from both branches.

## Runtime validation boundary

Static source analysis, dependency graph coverage, procedure parity, and source-level entry-point validation are not NAV runtime execution.

The following remain external gates and require a safe, matching NAV 2015 environment with a non-production database and captured evidence:
- Typed Codeunit Variable execution.
- Dynamic RUN targets.
- Event Subscriber dispatch.
- Job Queue execution.
- Individual Table Field Trigger firing.
- Actual posting, transaction and database effects.

Do not claim these are runtime-verified without that environment. Continue source-only analysis and documentation while runtime access is unavailable. A passing test suite, one successful workflow, or a complete static inventory does not by itself mean the project is complete.
