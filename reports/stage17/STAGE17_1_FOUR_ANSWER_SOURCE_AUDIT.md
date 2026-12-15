# Stage 17.1 — Four-answer source audit (2026-12-15)

Review type: **assistant source audit**, not independent human/external review. The four historical answer bodies in `reports/stage17/native_answer_corpus.json` remain unchanged.

| Case | Finding | Disposition |
| --- | --- | --- |
| Sales Order posting flow | Cites `Codeunit80.txt:109-111` as source evidence without distinguishing that this conditional is inside the NAV brace-comment block at lines 108-112. The answer does not explicitly claim that condition executes, but citation is misleading for posting logic. | **Needs correction** before quality acceptance. |
| Codeunit 80 function | Source-backed role, TableNo 36, permissions and bounded coverage; explicitly excludes runtime claims. | Source-audit acceptable, not independently scored. |
| Codeunit 80 impact | Correctly frames effects as potential, not proven, and limits to cited lines. | Source-audit acceptable, not independently scored. |
| Codeunit 80 vs 81 | Distinguishes posting engine and choice/dispatch; cites bounded static source and disclaims runtime proof. | Source-audit acceptable, not independently scored. |

## Direct source verification
Authenticated `get_object_source(company=datascrip,target=Codeunit 80,start_line=100,end_line=116)` shows the conditional at lines 109-111 is enclosed by `{` on line 108 and `}` on line 112, therefore **inactive**. Do not use these lines as executable posting evidence. This finding is consistent with the prior correction to canonical sales-order evidence.

## Acceptance
- Stage17.1 independent review: **OPEN**. This self-audit cannot substitute for an independent reviewer or the stated >=90/100 Stage17.10 scoring requirement.
- No rewriting historical answers, no fabricated numeric score, no full regression/Hardened.
- Next: produce a corrected new answer variant using active source lines and evaluate it with focused source/citation checks; preserve original historical corpus unchanged.
