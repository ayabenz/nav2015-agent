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

The runner itself does not modify source code. For configured workflow failures, the separate NAV OpenCode Auto Repair workflow can invoke OpenCode (when OPENAI_API_KEY is configured) to inspect logs, diagnose the cause, edit the workspace, and submit a patch through a separate publisher job as a reviewable PR. The runner also creates a durable issue with the failed run details. It does not blindly retry identical failures.

## Permissions

The workflow uses the repository-scoped `GITHUB_TOKEN` with:
- `actions: write` to dispatch the existing workflows.
- `issues: write` to create a durable failure handoff.
- `contents: read` to inspect the current branch.

The token is not exposed to source scripts or artifacts.

## Current limitations / gates

- Legacy inventory runs used `--limit 3`. The current workflow defaults to batches of 10 and the runner continues sequentially using a committed batch manifest. A successful batch is not full company-wide coverage.
- The pipeline runs tests, full-source validation, and inventory batching sequentially. Inventory uses a committed offset/limit manifest with a batch size of 10; the 785-candidate inventory is not complete until the global manifest says complete.
- Static source validation is not NAV runtime execution. Event dispatch, Job Queue execution, Table field trigger firing, posting and database effects require a safe matching NAV 2015 environment and runtime evidence.
- GitHub Actions and the configured OpenCode workflow continue independently of the ChatGPT browser tab. This is not ChatGPT itself continuing in the background; OpenCode requires the repository secret OPENAI_API_KEY and its own API billing.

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

The batch controller is committed and the runner has passed on both branches. Inventory run 46527085793 completed 10/785 candidates with 10 successful traces and 0 trace failures, but its source SHA 5d7c35f0 is stale against later parser changes. The runner must restart offset 0 after current-source validation succeeds. Do not claim all 785 candidates are covered until `batch_state.json` reports `complete: true`. A merged process-inventory document across all batch folders is not yet generated.


### Validation artifact retention

The extended entry-point validation workflow uploads its machine-readable evidence as an Actions artifact. The companion `NAV Persist Extended Validation Artifact` workflow automatically copies the inner validation ZIP into `reports/datascrip/runtime_validation/extended-entrypoint-validation.zip` after successful validation, so the compact ZIP remains versioned in Git as well as in Actions artifact retention.


## OpenCode AI repair integration

The `.github/workflows/opencode-auto-repair.yml` workflow runs OpenCode CLI with NVIDIA NIM.

- Model: `nvidia/nemotron-3.5-super-vl-120b-a12b`.
- Endpoint: `https://integrate.api.nvidia.com/v1`.
- Required repository Actions secret: `NVIDIA_API_KEY`.
- Automatic trigger: unsuccessful completion of NAV Agent Tests, NAV Autonomous Project Runner, Extended Entry-point Validation, or Datascrip Business Process Inventory.
- Manual trigger: Actions → NAV OpenCode Auto Repair; target branch defaults to `datascrip`.
- The model job is isolated from the publisher. It receives the NVIDIA key only for inference and patch-secret scanning. The publisher does not receive the NVIDIA key.
- The agent inspects the failing run's jobs/logs and, for orchestrator failures, follows the durable issue to the failed downstream run. It reads execution checkpoints, fixes root causes, adds regression tests, and records remaining work.
- The publisher applies the patch to the latest `datascrip` HEAD (not a stale repair branch), installs the project, runs the full pytest suite and full Datascrip entry-point source scan, then pushes the validated source changes directly to `datascrip`.
- After a successful push, the publisher explicitly dispatches NAV Agent Tests and Extended Entry-point Validation on `datascrip`. This explicit dispatch is necessary because pushes made with the repository `GITHUB_TOKEN` do not automatically trigger downstream workflow events.
- Workflow-file edits are deliberately excluded from the AI patch because the default token cannot update workflow files without the separate workflow permission. Such changes require a separately authorized workflow update.
- The agent is limited to 70 minutes per job; the same unchanged failure must not be retried more than three times. A failure to produce a safe patch or a failed verification must be recorded and investigated, not treated as repaired.

### Required one-time setup

In repository Settings → Secrets and variables → Actions, add:
- Name: `NVIDIA_API_KEY`
- Value: an NVIDIA API key with sufficient NVIDIA NIM credits/quota.

The ChatGPT subscription is separate from NVIDIA API billing.

### Safety and completion boundary

Automatic repair is limited to the `datascrip` working branch. It does not merge to `main`. Source-only tasks continue even when NAV runtime work is blocked. The following require an external, matching and safe NAV 2015 environment: NAV Server execution, SQL Server/database access, actual posting/transaction effects, Event Subscriber dispatch, Job Queue execution, and individual Table field-trigger firing. Record these as external blockers with exact evidence needed; never label static analysis as runtime verification.

A passing test suite or one successful workflow is not overall project completion. Completion requires every source-only acceptance criterion, complete inventory batches and reconciled reports, clean current-HEAD tests/validation, resolved or explicitly justified static-analysis unknowns, and a final handoff. Only then may a separate authorized completion step merge `datascrip` into `main`.



### NVIDIA NIM provider configuration

- OpenCode custom provider is defined in the repository-root `opencode.json` using `@ai-sdk/openai-compatible`.
- Base URL: `https://integrate.api.nvidia.com/v1`.
- Model: `nvidia/nemotron-3.5-super-vl-120b-a12b`.
- Required GitHub Actions repository secret: `NVIDIA_API_KEY`; it is exposed only to the OpenCode model job and secret-leak scan, never to the PR publisher job.
- The workflow checks that `NVIDIA_API_KEY` is present before invoking OpenCode. First end-to-end inference and PR publication still require a real run.
