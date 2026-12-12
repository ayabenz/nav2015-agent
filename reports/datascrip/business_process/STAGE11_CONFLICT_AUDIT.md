# Stage 11.5 — Evidence-fusion conflict audit

Status: **PARTIAL — exact seven production conflict records not independently available in repository snapshot**. This is a conservative source-static audit, not NAV runtime verification.

## Mechanism verified in code

`src/nav_ai/business_process_orchestrator.py` builds a fusion key `(canonical_process, claim.kind, source_path.casefold(), span.start, span.end)`. It flags a conflict whenever two distinct `report_observation` strings are attached to the same key. The emitted reason is `different_report_observations_same_source_span`, classification `potential_narrative_disagreement`, `confirmed_semantic_contradiction=false`, and `requires_semantic_review=true`.

**Therefore seven conflict entries in the prior production client response are seven *potential* narrative disagreements, not seven demonstrated source contradictions.** The exact observation pairs are required to classify each case; counts alone are insufficient. A claim token match is not semantic proof.

## Source-backed control findings

- Direct Page42 Ship uses custom CU50081, **not** standard CU82; Page42:2137, CU50081:50-51/100, verified by original-source CI 48551144296 (35/35).
- Warehouse shipment uses CU5763:385 conditional SalesPost, while CU7307:549-568 updates warehouse shipment quantities. Original-source CI 48552036476 (37/37).
- Ledger effects have typed Codeunit80→22/12 callsites and persistent INSERT witnesses (CU22:1982/2608; CU12:845/1248). Original-source CI 48552259955 (38/38). Bounded graph-root omission of CU12 is not contradictory source evidence.
- CU80:2738-2766 is a CU80 `PostItemJnlLine` branch span; do not use it to attribute CU22 or CU12 INSERT operations to that CU80 span.
- `source_span_missing` for structural report headings is not the same as missing executable path evidence. Missing semantic verification and runtime validation remain explicit.

## Acceptance status

- [x] Inspect and document exact conflict-generation semantics and limits.
- [x] Identify and correct the major cross-object attribution ambiguity in the primary narrative.
- [ ] Obtain seven actual `evidence_fusion.conflicts` records (with `source_path`, span, kind, observations) from a saved production response or a reproducible local orchestrator run; individually classify each.
- [ ] Run focused regression tests for conflicts and object-qualified correlation, verify results, and update the coverage matrix.

Claude production corroboration is deferred due to usage limit; it is **not required** if the seven records can be reproduced from repository-backed inputs. Do not mark Stage 11.5 complete on this audit alone.
