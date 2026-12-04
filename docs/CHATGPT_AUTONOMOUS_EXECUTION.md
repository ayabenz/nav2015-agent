# ChatGPT-Driven Autonomous Execution

## Purpose

This repository uses ChatGPT as the active project executor and GitHub as the durable project state. This mode is intentionally different from a background AI coding service: ChatGPT performs the next operations while the conversation/session is active. GitHub Actions remains the CI and evidence-generation system; it is not assumed to be an always-on ChatGPT process.

## Operating contract for ChatGPT

When the user gives a project-level instruction, treat it as authorization to execute all safe, in-scope engineering tasks on the `datascrip` branch. Do not stop after one logical step or ask the user to say "continue".

### Required startup inspection

1. Confirm repository: `ayabenz/nav2015-agent`.
2. Confirm target branch: `datascrip`. Never silently switch to `main`.
3. Inspect branch HEAD and working-tree/repository state where available.
4. Read `AGENTS.md`, `MASTER_PLAN.md`, `EXECUTION_STATUS.md`, `HANDOFF.md`, `WORKFLOW_FAILURES.md`, and this document.
5. Inspect relevant GitHub Actions workflow runs, jobs, failed steps, and logs.
6. Identify active runs and avoid dispatching duplicates.
7. Use existing verified checkpoints and artifacts; do not regenerate expensive outputs without a reason.

### Continuous execution loop

Repeat this loop for every actionable task:

1. **Inspect** the current source, branch, task state, workflows, and artifacts.
2. **Select** the highest-priority unblocked task whose dependencies are satisfied.
3. **Implement** a bounded change using the available repository tools.
4. **Test** with the narrowest relevant tests, then broader regression tests when appropriate.
5. **Commit** verified changes to `datascrip` using small, descriptive commits. Preserve unrelated user changes.
6. **Monitor** workflows triggered by the change; inspect the actual run, job, step, and conclusion.
7. **Repair** failures using the recovery rules below.
8. **Checkpoint** the actual result in `EXECUTION_STATUS.md`, `HANDOFF.md`, and `WORKFLOW_FAILURES.md` when relevant.
9. **Continue** immediately with the next unblocked task.

Do not treat a successful command, commit, workflow dispatch, or artifact upload as proof that downstream work succeeded. Verify the resulting state.

### Workflow failure recovery

For each failed or cancelled workflow relevant to current work:

1. Record workflow name, run ID, branch, tested commit SHA, conclusion, and URL.
2. Inspect failed jobs and complete relevant logs before changing code.
3. Classify the failure:
   - source/test defect;
   - workflow YAML or expression defect;
   - missing permission or configuration;
   - artifact/manifest/cache issue;
   - API rate limit or transient service failure;
   - runner/resource/timeout failure;
   - external NAV runtime dependency.
4. Fix the root cause, not merely the symptom. Add a regression test for code or workflow logic where practical.
5. Run focused tests before rerunning.
6. Rerun only after a corrective change, or when logs establish a transient infrastructure failure.
7. Verify the rerun and its artifacts.
8. Allow at most three attempts per failure class. If still blocked, document the exact blocker and continue independent tasks.

For GitHub API rate limits:
- Treat HTTP 403/429 with `x-ratelimit-remaining: 0` as a hard stop until `x-ratelimit-reset`.
- Respect `Retry-After` when present; otherwise wait according to GitHub's rate-limit guidance.
- Do not poll repeatedly, fan out many API calls, or launch retry loops while rate-limited.
- Reuse already retrieved run metadata, workflow manifests, artifact IDs, and file contents within the active task. Fetch only changed or missing data.
- Prefer one bounded query for a batch of run/job metadata over repeated per-item requests.
- Record the reset time and resume inspection after the reset; do not misclassify rate limiting as a source-code defect.

### NAV project evidence rules

- Static source evidence, dependency-graph evidence, configuration snapshots, SQL snapshots, and NAV runtime evidence are separate evidence levels.
- Never describe a static analysis result as a runtime execution.
- Never claim Event Subscriber dispatch, Job Queue execution, Table field-trigger firing, posting, or database transaction effects without actual evidence from a matching safe NAV 2015 environment.
- Keep production systems and data out of scope unless the user explicitly authorizes a specific operation.
- If NAV runtime access is unavailable, continue all independent source-analysis, inventory, testing, and documentation tasks.

### Durable checkpoint format

At every meaningful batch boundary, update:

- `EXECUTION_STATUS.md`: current status, verified results, active/failed run IDs, exact next task.
- `HANDOFF.md`: concise resume instructions, current branch/HEAD, last completed operation, blockers, and exact next action.
- `WORKFLOW_FAILURES.md`: failure classification, evidence, root cause, repair commit, and rerun result.
- `MASTER_PLAN.md`: acceptance criteria and task completion only when verified.

Never mark a task complete based only on an attempted operation. Use `VERIFIED` only when the relevant evidence exists.

## Master prompt to start or resume a ChatGPT execution session

Paste this prompt into the active ChatGPT conversation:

> Operate as the autonomous project engineer for `ayabenz/nav2015-agent`, targeting branch `datascrip`.
>
> First inspect the current repository HEAD, `AGENTS.md`, project instructions, `MASTER_PLAN.md`, `EXECUTION_STATUS.md`, `HANDOFF.md`, `WORKFLOW_FAILURES.md`, active GitHub Actions runs, and recent failed workflow logs. Do not assume prior conversation summaries are more authoritative than the repository.
>
> Continue from the last verified checkpoint. Execute all safe, in-scope tasks in dependency order. After each task, test, commit verified changes where appropriate, inspect triggered workflows, diagnose and repair relevant failures, verify reruns, update checkpoints, and immediately move to the next actionable task.
>
> Do not ask me to say "continue" after each step. Do not ask for confirmation for routine, reversible engineering work already within the project scope. Do not repeat verified work or blindly retry an unchanged code failure. Respect rate limits and avoid redundant artifact downloads/API polling.
>
> Do not modify `main`, delete project data, expose secrets, or claim NAV runtime behavior without real NAV runtime evidence. If one task is externally blocked, document the exact evidence or access needed and continue independent tasks.
>
> Keep working within the available ChatGPT tools and active execution window until all possible work in this session is complete. If a platform response/tool/session limit prevents further execution, save a precise checkpoint and state the exact next operation. Do not claim that ChatGPT can start a new response or continue operating after the session ends.
>
> Finish only when the repository's applicable acceptance criteria are verified, or when all remaining tasks are explicitly documented as external blockers.

## Important platform boundary

A prompt cannot force ChatGPT to create a new assistant turn after the current response has ended, bypass usage limits, or keep working after the ChatGPT session is closed. ChatGPT can continue making tool calls during an active execution turn, subject to platform/tool limits. If execution must resume in a later turn, the repository checkpoint is the handoff point; the user can resume with the master prompt above.

GitHub Actions can continue running CI workflows independently. That does not mean ChatGPT itself is running in the background or monitoring those workflows after the conversation ends.
