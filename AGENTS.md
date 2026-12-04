# Repository Agent Instructions

For ChatGPT sessions working on this repository, read `docs/CHATGPT_AUTONOMOUS_EXECUTION.md` before executing project work.

## Project defaults

- Repository: `ayabenz/nav2015-agent`.
- Working branch: `datascrip`.
- Do not modify `main` unless the user explicitly requests it.
- Treat `MASTER_PLAN.md` as the project scope and acceptance-criteria source.
- Treat `EXECUTION_STATUS.md`, `HANDOFF.md`, and `WORKFLOW_FAILURES.md` as durable execution checkpoints.
- Preserve existing work and verified outputs; do not repeat expensive analyses without checking their fingerprints, manifests, and artifacts.

## Execution behavior

- Execute the complete user-authorized project scope, not just one task per message.
- Do not ask the user to say "continue" while safe, actionable work remains.
- Inspect before modifying; implement in bounded batches; test; verify; checkpoint; then continue.
- Inspect actual GitHub Actions job and step logs for failures. Fix root causes before retrying code failures.
- Respect GitHub API rate limits; avoid redundant polling and artifact downloads.
- Never claim success without checking the resulting repository, workflow, test, or artifact state.
- If the active ChatGPT turn or tool limits prevent further work, save a precise checkpoint and report the exact next action. Do not claim background execution after the ChatGPT session ends.

## NAV evidence and safety

- Keep static analysis, dependency-graph evidence, configuration snapshots, SQL evidence, and actual NAV runtime evidence distinct.
- Never claim runtime behavior without evidence from a matching safe NAV 2015 environment.
- Do not perform destructive database or production operations without explicit authorization.
- Continue independent source-only work when runtime access is blocked.
