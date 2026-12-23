# Manual-only GitHub Actions policy

Effective 2026-12-21, all workflows in `.github/workflows/` are operator-initiated only.

- **Allowed triggers:** `workflow_dispatch` for manual execution, and `workflow_call` for explicitly reusable jobs initiated by a manual parent. No `push`, `pull_request`, `workflow_run`, `schedule`, `repository_dispatch` or other autonomous events.
- **No cascade:** steps that dispatch downstream GitHub Actions are disabled. Launch only the specifically needed workflow yourself; every successive validation step requires its own manual decision.
- **Exact commit:** select the desired branch/ref in **Actions → workflow → Run workflow**; `github.sha` pins the selected ref's HEAD at dispatch. For existing workflows with `expected_commit_sha`, provide that same SHA; if you need an older commit, use a ref deliberately pointing to that immutable commit and validate its SHA. Never substitute a newer branch HEAD for a tested receipt.
- **New workflows:** manual-only by default. Do not create new workflows if an existing workflow covers the test. Never add automatic events or hidden downstream dispatch.
- **Run only if necessary:** prefer local focused tests and original-source semantic review; do not run Hardened, broad regression, staging, or production without a demonstrated acceptance need and authorization.
- **Validate before commit:** `python scripts/workflows/check_manual_workflows.py` (purely local, no Actions run).
- **Scope:** changes to workflow YAML must be present on the ref where an Actions run is dispatched. Existing historical branches and already queued/running Actions are not retroactively modified.

This policy protects the production OAuth configuration and verified Hardened artifacts; it does not modify either.
