# Stage17.10 — Pinned native-answer assistant review (2026-12-15)

**Reviewer:** assistant self-review explicitly authorized by user. **Not** independent human/external review. Historical `native_answer_corpus.json` was not modified. The fully reasoned, SHA-pinned scoring inputs are saved in `native_answer_corpus_assistant_review.json` and use the existing `scripts/stage17_answer_baseline.py` rubric (20/25/25/20/10).

| Native question | Intent | Evidence | Claim provenance | Uncertainty | Usefulness | Total | Critical unsupported |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Sales Order posting flow | 19 | 18 | 12 | 19 | 8 | **76** | **1** |
| Codeunit 80 function | 20 | 24 | 24 | 20 | 10 | **98** | 0 |
| Codeunit 80 impact | 20 | 22 | 22 | 19 | 9 | **92** | 0 |
| Codeunit 80 vs 81 | 20 | 25 | 25 | 20 | 10 | **100** | 0 |
| **Mean** | | | | | | **91.5** | **1** |

**Acceptance: FAIL** despite mean >=90: mandatory **zero critical unsupported claims** is not met. Sales Order answer cites `Codeunit80.txt:109-111` inside inactive brace-comment and implies it is relevant active posting evidence. Its corrected answer is preserved separately in `STAGE17_1_CORRECTED_SALES_ORDER_ANSWER.md`, but it cannot retroactively replace the pinned native user-visible historical answer. Do not relabel this evaluation as independently reviewed or treat the corrected document as an actual native answer.

Next: capture a **new** authenticated user-visible four-case answer cohort with fresh source/generation provenance and exact SHA, review it with explicit dimensions, then run the existing scorer. Existing stage17.6 native cursor schema mismatch and Stage17.7 semantic claim integration remain separate acceptance gaps.
