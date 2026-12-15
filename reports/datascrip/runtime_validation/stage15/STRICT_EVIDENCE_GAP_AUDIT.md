# Stage 15 strict migration — compatibility, selective reuse, recovery evidence audit

Audit date: 2026-12-15. Scope: existing immutable GitHub Actions evidence; no new Hardened build or full regression.

## Evidence assessment

| Requirement | Existing evidence | Verified scope | Strict acceptance disposition |
| --- | --- | --- | --- |
| Historical fingerprint and candidate integrity | Knowledge Lifecycle Validation run 49426990747, artifact 16826364683 (sha256:8c6d6e10f7360d9ae64ffa726c101bb771281c6fbb624c62628c8f23eb6c8c23); baseline audit step SUCCESS; 785 candidate integrity assertions | Historical 785 report digests, current manifest and original identities audited | PASS for baseline integrity; NOT a blanket cross-fingerprint reuse authorization |
| Exact compatibility and fail-closed selective reuse | Immutable Staging Replay run 49297917805, artifact 16757835171 (sha256:9dea775615786eb18f036d50126b86bba4d60a6135847cbf0304a2c953e6debd); 23 fail-closed tests passed, 8 deselected | Analyzer, digest, missing payload, dynamic call, frontier, table, schema, member additions/deletions, graph, policy and dependency proof reject unproved reuse | PASS for conservative compatibility decision contract |
| Real-source selective vs fresh full equivalence | Staging Replay run 49297917805: 5 passed, 26 deselected; run 49426990747 real-source differential 1 passed | Codeunit 8613/9654 source fixture; source/analyzer change, corruption, candidate addition/deletion; comparable trace fields equal | PASS for bounded real-source differential; NOT proof for all 785 production candidates |
| Selective execution and actual reuse at production scale | Prior 785-candidate manifests and candidate-level reuse receipts, plus production validation run 49436032837, artifact 16831651994 (sha256:0718388014d785e232ea9f16967ef307656da94e0e9327345b7d2dedaee8a10c) | Production validation records candidate_rebuilds=0; this is not a controlled selective/full pair at the exact production snapshot | INCOMPLETE for production-scale selective/full equivalence; user explicitly waived full-scale semantic equivalence, not proved |
| Failure recovery, stale checkpoint, immutable corruption | Run 49140604481: checkpoint recovery step SUCCESS, 196 focused tests, full suite 1162 passed/1 skipped; run 49297917805: corrupted-copy rejection SUCCESS, local-only promotion refusal SUCCESS | Isolated checkpoint resume with exact snapshot, stale snapshot rejection, corrupt immutable copy rejection, local receipt cannot promote | PASS for isolated failure recovery and fail-closed guards; NOT verified production fault-injection recovery |
| Live rollback and authenticated generation identity | Independent provenance workflow run 49453199998 SUCCESS; artifact 16839830542 (sha256:3ba6c79cd3cd63dbf3f259e7d2faeaf017ab0b1b7ad17ed135bdbe68c097eb3e) | Authenticated staging MCP generation new 383f95c0…8993a → old de27c1c4…0353b → restored new 383f95c0…8993a | PASS for real staging cross-generation rollback/recovery, not production generation-store rollback |
| Enabled dispatch | Driver run 49451344513 SUCCESS, target run 49451356349 SUCCESS | Actual isolated nonproduction workflow_dispatch and pinned commit check | PASS for sandbox enabled dispatch; NOT enabled production rebuild |
| Independent strict acceptance | .github/workflows/stage15-strict-migration-acceptance.yml | Explicitly emits blocked readiness audit and exits 1; strict receipt not produced | BLOCKED by design |

## Acceptance decision

**NOT ACCEPTED as strict production migration.** The existing evidence establishes historical baseline preservation, conservative compatibility checks, bounded selective/full equivalence, isolated failure recovery, and authenticated staging cross-generation rollback. It does **not** establish production-scale selective/full equivalence, authenticated production *cross-generation* rollback, or end-to-end enabled production dispatch. The explicit user waiver means full-scale semantic equivalence must be recorded as **waived_by_user**, never **passed**.

The current strict gate requires `operational_acceptance.full_scale_equivalence == passed`, `operational_acceptance.live_rollback is True`, and `conservative_dispatch_verified is True`; all are absent by scope or explicit waiver. Its final step intentionally fails closed and does not publish a strict receipt. The policy's `migration_acceptance_receipt` remains null, `acceptance_mode` remains `validation_only`, and `automatic_production_rebuild` remains false. No false promotion or weakening of gate is permitted.

## Next actions without full rebuild

1. Separate **user-waived full-scale equivalence** from the mandatory correctness claims in the authoritative acceptance contract. Decide explicitly whether a scoped validation-only acceptance is the terminal user-approved goal or whether production auto-rebuild requires the original strict production-scale gate. Do not mark waiver as equivalence success.
2. If production automatic rebuild is the goal, obtain exact-snapshot selective/full compatibility and failure recovery evidence with production scope, or keep automatic rebuild disabled. Existing bounded fixtures cannot be relabeled as production-scale.
3. Preserve immutable receipts, run IDs, artifact digests and source SHA checks. No need to rerun Hardened or full regression solely to repeat existing passing fixture checks.
