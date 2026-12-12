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

## Reproduced production-equivalent seven records — 2026-12-12

Focused GitHub Actions run **48968889051 SUCCESS** reproduced **7/7** conflict records with `query="posting Sales Order di Datascrip"`, `company="datascrip"`, `inspect_source=true`, `max_steps=12`, `max_source_reads=8`; same run with a report-only alternative query had zero. All seven records reference only **one canonical artifact** (`datascrip:bpr:sales_order`), so they are not independent cross-report contradictions:

| # | Source span | Claim | Observed reason and classification |
|---|---|---|---|
| 1 | `Codeunit5763:105-114` | transaction | Different bullets describe first COMMIT, second COMMIT, and their combined transaction risk. **Complementary**, not contradictory. |
| 2 | `Codeunit5763:117-129` | transaction | First/second COMMIT bullets share an overlapping report observation group. **Complementary**, not contradictory. |
| 3 | `Codeunit80:2738-2766` | mutation | One report bullet group mentions CU80 journal sign, CU22 item/value setup, and CU12 journal setup. **Cross-object observation attribution**, not contradictory. |
| 4 | `Codeunit80:2775` | mutation | Same three mixed-object bullets correlated to a CU80 assignment. **Cross-object observation attribution**, not contradictory. |
| 5 | `Codeunit22:137-141` | mutation | Same mixed-object bullet group correlated to CU22 RunWithCheck. **Cross-object observation attribution**, not contradictory. |
| 6 | `Codeunit22:163-205` | mutation | Same mixed-object bullet group correlated to CU22 Code initialization. **Cross-object observation attribution**, not contradictory. |
| 7 | `Codeunit12:124-170` | mutation | Same mixed-object bullet group correlated to CU12 journal validation. **Cross-object observation attribution**, not contradictory. |

No semantic contradiction was demonstrated in these seven records. Their observations and exact source/report provenance were extracted from GitHub Actions job `150614939125` (run 48968889051), not inferred from the Claude summary. The original source-static ledger and warehouse witnesses remain separately documented in `sales_order_stage1_evidence.md`.

**Fix:** require observations from **distinct artifact IDs** before generating a cross-report `potential_narrative_disagreement`; preserve within-artifact observations in `deduplicated[].provenance` without a false conflict flag. This prevents these seven false positives while preserving the ability to flag potential cross-artifact disagreements. A focused regression now asserts zero conflicts for the production-equivalent query; test result must be verified before marking Stage 11.5 complete.
