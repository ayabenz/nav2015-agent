# Handoff — Hybrid Autonomous Execution

## Repository state
- Repository: ayabenz/nav2015-agent
- Branch: datascrip
- Last verified test baseline: 77412268 — 231 passed, 1 skipped.
- Extended entry-point full-source validator added in commit 0862ca08.
- Validation workflow added in commit befb07ba.
- Validation-summary regression test added in commits de59d5b0 and ee34f7d9.

## In progress
- Workflow 46457553084: NAV Extended Entry-point Runtime Validation.
- Test workflows 46457546648 and 46457552767 were in progress at last inspection; inspect current branch HEAD and latest test run before starting another run.
- Old inventory workflow 46454439338 runs commit 77663a4e and must not be used to validate the latest source. Inspect its final logs and classify the result.

## Immediate next actions
1. Inspect all active workflow statuses.
2. Retrieve run 46457553084 job steps/logs and artifact list.
3. Verify the summary has source/graph counts and feature counts for typed calls, dynamic RUN, subscribers, Job Queue and individual field triggers.
4. Download/inspect the ZIP artifact; compare SHA256SUMS.txt and verify ZIP integrity.
5. Fix any genuine scan/parser failure with a focused fixture, targeted tests, commit, and rerun (max 3 attempts per failure class).
6. Re-run the complete test suite on final HEAD.
7. Continue with full business-process inventory in bounded, resumable batches.
8. Keep actual NAV transaction tests pending until a safe NAV test session and exact records are available.

## Safety and evidence
- Never run posting against production.
- Do not claim static references were invoked at runtime.
- Preserve the approved Codeunit 50082 invoice-only exception.
- Unknown/unresolved source values remain UNKNOWN, not FALSE.
- Do not mark Job Queue, event dispatch or field triggers as runtime-verified from static evidence.


## Autonomous runner setup
- Runner workflow: `.github/workflows/autonomous-project-runner.yml`.
- Installed on `datascrip` and default branch `main` (required because GitHub schedule/workflow_run triggers are evaluated from the default branch).
- Documentation: `docs/AUTONOMOUS_EXECUTION.md`.
- Pipeline order: tests → extended entry-point validation → inventory.
- It dispatches the next workflow only after success, avoids overlapping runs, and opens a GitHub issue on a failed current-HEAD stage. It will not blindly retry code failures.
- A corrective commit changes HEAD and lets the scheduled recovery resume the pipeline.
- This does not provide automatic AI code repair; failure diagnosis and source edits still need ChatGPT or a separately installed coding agent.
- Inventory is still configured with `--limit 3`; full company-wide inventory batching remains unfinished.
- NAV runtime execution remains blocked pending safe NAV environment and test data.


## Latest autonomous-runner checkpoint
- `python-tests.yml` now supports `workflow_dispatch` (commit `2de07b84`).
- Fixed runner failure `46460911071`: the test workflow initially lacked the dispatch trigger; the runner now starts it successfully.
- Latest tests: run `46461393602`, 235 passed, 1 skipped.
- Latest orchestrator: run `46461474075`, success.
- Full-source validation run `46461012841` remains in progress; inspect its terminal result and artifact before marking extended entry-point extraction verified.
- Relevant-path comparison prevents checkpoint-only commits from triggering redundant full test runs.
- The pipeline stops on a failed stage and creates an issue; it does not autonomously fix source code. A coding agent/ChatGPT session is still needed for source diagnosis and repair.
