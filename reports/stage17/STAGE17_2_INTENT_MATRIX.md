# Stage 17.2 — Intelligent Query Planning: live intent/evidence matrix

Status: **IN PROGRESS** — routing verified in authenticated staging, focused CI and new deployed behavior pending.

## Contract and live baseline (2026-12-15)
Authenticated native MCP `orchestrate_business_process`, company `datascrip`, `inspect_source=true`, `max_steps=3`, `max_source_reads=2`:

| Query | Routed evidence observed | Result |
|---|---|---|
| Jelaskan alur posting Sales Order | Canonical process + discovery/graph, 0 direct reads | Success; partial process, not runtime |
| Apa fungsi Codeunit 80? | Direct source Codeunit80, 1 read | Success |
| Apa dampak perubahan Codeunit 80? | Graph + direct Codeunit80 source, 1 read | Success; impact is static |
| Bandingkan Codeunit 80 vs Codeunit 81 | Both exact sources, 2 reads | `two_sided_source_retrieved=true`; `semantically_verified=false` |
| Mengapa posting Sales Order gagal error? | Generic canonical/graph, no actual error log | **Defect:** previously `answer_gate.ready=true` despite missing failure context |
| Apa yang diubah Codeunit 80? | Static graph/source but no source diff | **Defect:** previously `answer_gate.ready=true` despite missing diff |

**Negative comparison budget check:** with `max_source_reads=1`, `answer_gate.ready=false` and `comparison_source_incomplete`, correctly fail-closed. The comparison's source excerpts do not by themselves prove every semantic difference, hence `semantically_verified=false` is appropriate.

## Correction
Code commit `8de0854038ff5067ee1d42bb466ae47d59c90e90` adds explicit fail-closed answer readiness when a specific error diagnosis has no observed error context (`specific_error_context_missing`) or a changed-lines question lacks diff context (`source_diff_missing`). Generic impact queries remain distinct from specific change identification. Regression commit `3c08f50925d3c6b356b4addf7fb9fb36858b7dcd`. Focused workflow selector updated in `b66d0d18ab4083cd457dbb6a3de4c5732fde4bfa` to run relevant existing Stage17.2 tests and one new focused test rather than full suite.

## Remaining acceptance
- Focused CI must pass actual Stage17.2 selector; previous cursor-only CI `49519239627` succeeded but **did not run** the new Stage17.2 test and is not evidence of its acceptance.
- Railway staging must deploy corrected implementation and authenticated native MCP must return both new unresolved reasons and preserve two-sided comparison with sufficient budget.
- Check branch state and documentation, then update acceptance. No Hardened/full suite/production.
