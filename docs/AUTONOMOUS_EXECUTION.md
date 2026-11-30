# Autonomous GitHub Execution

## Purpose

The `.github/workflows/autonomous-project-runner.yml` workflow provides repository-side orchestration that continues after the ChatGPT browser tab or conversation is closed.

The workflow is installed on the default branch (`main`) for scheduled and `workflow_run` events, and on `datascrip` for immediate activation when the runner definition changes. It always targets the `datascrip` branch for project workflows.

## Pipeline

1. NAV Agent Tests (`python-tests.yml`)
2. Extended entry-point full-source validation (`nav-extended-entrypoint-validation.yml`)
3. Business-process inventory (`datascrip-inventory.yml`)

The runner dispatches only the next stage after the preceding workflow succeeds. It checks for active runs before dispatching to avoid duplicate overlapping work. A 15-minute schedule on the default branch recovers a missed/incomplete stage by comparing successful run SHAs with the current `datascrip` HEAD.

## Failure behavior

A failed, cancelled, or timed-out stage pauses the pipeline and creates an issue containing the exact workflow run URL, commit SHA, conclusion and attempt. It does not blindly retry identical code failures.

This is intentional: a GitHub Actions workflow can run tests and inspect its own status, but it cannot safely diagnose and modify arbitrary source code as an AI coding agent. A maintainer or separately configured coding agent must inspect the logs, fix the cause, commit the correction, and close the issue. The runner then resumes on the next scheduled check or workflow event.

## Permissions

The workflow uses the repository-scoped `GITHUB_TOKEN` with:
- `actions: write` to dispatch the existing workflows.
- `issues: write` to create a durable failure handoff.
- `contents: read` to inspect the current branch.

The token is not exposed to source scripts or artifacts.

## Current limitations / gates

- Legacy inventory runs used `--limit 3`. The current workflow defaults to batches of 10 and the runner continues sequentially using a committed batch manifest. A successful batch is not full company-wide coverage.
- The pipeline is sequential and bounded to the three configured workflows. Further inventory batching needs an explicit resumable cursor/offset in the inventory implementation before it can safely advance batches.
- Static source validation is not NAV runtime execution. Event dispatch, Job Queue execution, Table field trigger firing, posting and database effects require a safe matching NAV 2015 environment and runtime evidence.
- The runner does not claim that ChatGPT remains active in the background. GitHub Actions executes the repository workflows independently; ChatGPT-based diagnosis or source repair still requires an active agent/session or a separately configured coding agent.

## Operations

- View the runner: Actions → NAV Autonomous Project Runner.
- Start manually: run `NAV Autonomous Project Runner` with `workflow_dispatch`.
- If blocked: open the issue titled `Autonomous runner blocked: ...`, inspect its linked workflow logs, commit a fix, and verify the new run.
- The scheduled trigger is defined on the repository default branch. Keep this workflow present on `main` for schedule and `workflow_run` events to operate.


## Candidate inventory batching

The discovery, mapping, and inventory commands now accept `--offset` in addition to `--limit`:
- `nav-intel --company datascrip discover --offset 0 --limit 25`
- `nav-intel --company datascrip map-processes --offset 0 --limit 25`
- `nav-intel --company datascrip inventory --source-root data/input/datascrip/datascrip.zip --offset 0 --limit 25 --output-dir reports/datascrip/business_process/batches/batch_000`

Use a distinct `--output-dir` for each batch so a later batch does not overwrite the previous batch's inventory summary or progress checkpoint. The progress file distinguishes `batch_complete` from global `complete`; global completion is true only when `offset + completed_count` reaches the total ranked candidate count.

The current inventory workflow defaults to a 10-candidate batch. Sequential batch progression is implemented through `batch_state.json`; a merged global process-inventory report is not yet generated. Do not mark inventory complete based on one successful batch.


### Automatic batch progression

The inventory workflow now accepts `workflow_dispatch` inputs `offset` and `limit` (default batch size 10). It writes a global `batch_state.json` manifest with per-batch run links, attempted candidate counts, and aggregate trace success/failure counts. The compact per-batch `candidate_progress.json` and global manifest are committed to Git; large per-object JSON remains in the Actions artifact.

After a successful inventory batch, the autonomous runner reads the manifest and dispatches the next sequential offset. It stops and opens an issue if the checkpoint is missing, blocked, or non-sequential. The 15-minute scheduled recovery can resume from the last committed checkpoint if a workflow-run event is missed.

The batch controller has been committed and the runner workflow itself has passed on both branches. The first live inventory run using the new manifest/automatic chain is still pending; do not claim all 785 candidates are covered until `batch_state.json` reports `complete: true`. A single merged process-inventory document across all batch folders is not yet generated.


### Validation artifact retention

The extended entry-point validation workflow uploads its machine-readable evidence as an Actions artifact. The companion `NAV Persist Extended Validation Artifact` workflow automatically copies the inner validation ZIP into `reports/datascrip/runtime_validation/extended-entrypoint-validation.zip` after successful validation, so the compact ZIP remains versioned in Git as well as in Actions artifact retention.
