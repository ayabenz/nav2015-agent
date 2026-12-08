# Autonomous execution engine

Target branch: feature/incremental-source-depth-tracing. Preserve existing EXECUTION_PLAN.md, EXECUTION_STATE.json and EXECUTION_LOG.md as incremental tracing checkpoints.

## Acceptance gates
1. Audit existing agent instructions and execution state; preserve verified stages A-C.
2. Implement bounded state machine with independent validation, retry budget and durable checkpoints.
3. Integrate official Codex action with least privilege and isolated publication; never merge or write datascrip automatically.
4. Implement continuation dispatch, concurrency protection, heartbeat and watchdog recovery.
5. Test state transitions, failure recovery, stale checkpoints, branch guards and retry exhaustion without API calls.
6. Verify actual Codex execution with configured OPENAI_API_KEY and controlled integration; report workflow run IDs.

## Checkpoint
Gate 1: existing root plan/state/log inspected; A-C recorded passed, D in progress, E-F pending. AGENTS.md defaults to datascrip and must be explicitly overridden for autonomous execution. Existing tracing state must not be reset. Pending CI run 48184933738 requires verification.
Gates 2-6: pending. Next action: implement state machine and focused tests. No production workflow dispatch or merge authorized by this engine plan.
