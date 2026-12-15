# Stage17.10 fresh four-answer assistant review — 2026-12-15

New corpus: `reports/stage17/native_answer_corpus_fresh_review.json` commit `f631ed6e1a32441e4725e8f9e9e96ac87809144f`. Four user-visible answers captured in `STAGE17_10_FRESH_NATIVE_ANSWER_COHORT.md`; SHA256 computed over exact UTF-8 answer text, preserved in JSON. Source generation `388313948c97a26829a12a657a569c390af87fe127a84d1eead9e9670006d2e2`, source commit `d139cfa6cb5958e5e00f5a4cf288f8f448a593c3`, Railway staging deployment `90d31fc3-2fee-4b67-b4fc-c240d528dd35` SUCCESS. Assistant self-review only; **not independent**. Historical corpus unchanged.

| Question | Intent /20 | Evidence /25 | Claim /25 | Uncertainty /20 | Usefulness /10 | Total | Critical unsupported |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Sales Order posting flow | 20 | 13 | 12 | 20 | 8 | 73 | 0 |
| Codeunit80 function | 20 | 24 | 23 | 20 | 10 | 97 | 0 |
| Codeunit80 impact | 20 | 18 | 18 | 20 | 8 | 84 | 0 |
| Codeunit80 vs81 | 20 | 25 | 25 | 20 | 10 | 100 | 0 |
| **Mean** | | | | | | **88.5** | **0** |

**Quality gate FAIL**: zero critical unsupported claims achieved in this self-review, but mean 88.5 < required 90. The Sales Order answer avoids false active Codeunit80:109–111 evidence, but lacks positive cited active source flow and cannot answer the full posting sequence within budget. Codeunit80 impact lacks a specific changed-line diff and cannot substantiate concrete impacts. No score inflation, historical corpus rewriting, or stage acceptance. Existing scorer `scripts/stage17_answer_baseline.py` has not yet been executed against this new file in CI; the table is the arithmetic sum of pinned explicit rubric dimensions. Next: add positive source-grounded bounded Sales Order flow and source-specific impact evidence, recapture new user-visible answers and rescore, then run existing scorer. Do not run broad suite or Hardened.
