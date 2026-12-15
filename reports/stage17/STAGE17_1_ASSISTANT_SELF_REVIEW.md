# Stage 17.1 — Assistant self-review of frozen native answer corpus

Date: 2026-12-15. Reviewer: ChatGPT (the same assistant involved in producing the original answers and source corrections). **This is NOT an independent review.** The user explicitly authorized assistant self-review. Historical answers and SHA256 values remain unchanged.

Scoring rubric per answer: intent /20; relevant evidence /25; claim provenance /25; completeness and uncertainty /20; usefulness /10. These are qualitative judgments against retrieved source, not automated test results.

| # | Question | Intent | Evidence | Provenance | Completeness | Usefulness | Total | Critical unsupported claims |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | Sales Order posting flow | 18 | 16 | 14 | 9 | 7 | **64** | **1 material misleading path/omission** |
| 2 | Codeunit 80 function | 20 | 24 | 25 | 19 | 9 | **97** | 0 |
| 3 | Codeunit 80 change impact | 19 | 22 | 23 | 19 | 9 | **92** | 0 |
| 4 | Codeunit 80 vs Codeunit 81 | 20 | 24 | 24 | 19 | 9 | **96** | 0 |

**Mean: 87.25/100.** This aggregate does not override the material issue in answer #1 and is not independent acceptance evidence.

## Per-answer findings

1. **Posting Sales Order:** Original answer references Page42 checks, then discusses Codeunit81 as a path without explicitly stating Page42's active action calls custom Codeunit50081. Source `datascrip.zip!/page/Page42.txt:2134-2137` comments out Codeunit81 and calls Codeunit50081. `Codeunit50081.txt:13-20,27-29,41-52,100` shows stocktake check, Released status, Ship=true/Invoice=false for Order, typed Codeunit80 dependency and actual static call. Original answer's Codeunit81 flow itself is source-correct (`Codeunit81.txt:38-71`), but its adjacency to Page42 is misleading for the asked active posting flow. **Material answer-quality failure; not a proven runtime execution.** `Codeunit5763.txt:73-114` supports conditional warehouse checks. Recommended correction is preserved separately in `reports/stage17/sales_order_corrected_answer_candidate.md`.
2. **Codeunit 80 function:** `Codeunit80.txt:100-105,132-154` supports validation and posting flag logic; `Codeunit80.txt:108-112` confirms the Completely Shipped test is commented out. Narrow scope and uncertainty appropriately stated.
3. **Codeunit 80 impact:** Authenticated `analyze_impact(company=datascrip,target=Codeunit 80)` returned **118 transitive caller graph nodes**, including both object and procedure nodes; this is graph reachability, not 118 unique NAV objects or runtime impact. Original answer correctly states the static limitation and requires a diff for specific effects. Evidence is tool-reported graph analysis, not independent recalculation of all edges.
4. **Codeunit 80 vs Codeunit 81:** `Codeunit81.txt:38-71` verifies choice/delegation; `Codeunit80.txt:100-159` verifies validation/posting responsibilities. Answer is valid for this explicit comparison; it does not assert Page42 invokes Codeunit81.

## Review limitations and disposition

- Same assistant self-review: **independence requirement not satisfied**.
- Historical corpus `reports/stage17/native_answer_corpus_generation_176d4139.json` was transcribed from authored user-visible Markdown; byte-for-byte rendered client capture remains unverified.
- Retrieval and code inspection are static; no NAV runtime posting executed.
- **Disposition:** baseline scored as self-review; answer #1 requires a corrected native answer and separate reassessment. Do not mark Stage17.1 independently accepted or production-ready solely from this review.
- MCP staging candidate/canonical retrieval was separately verified by GitHub Actions run `49509970571`; that run does not score answer quality.

## Corrected revision follow-up (2026-12-15)
A corrected source-static Sales Order answer was finalized in `reports/stage17/sales_order_corrected_answer_candidate.md` at commit `e9efada`. Assistant self-review of the **revision**: intent 20, evidence 24, provenance 24, completeness 19, usefulness 9 = **96/100**, with zero material dispatch misstatements found in the checked source ranges. This is **not** a replacement score for frozen original answer #1 (64/100). Revised-document score is not a native MCP output score, independent reviewer attestation, or proof of runtime execution. The original baseline aggregate remains 87.25/100.
