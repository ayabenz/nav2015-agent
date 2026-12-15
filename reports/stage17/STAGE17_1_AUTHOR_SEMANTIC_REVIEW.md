# Stage 17.1 — Author semantic review of frozen native-answer baseline

Date: 2026-12-15. Reviewer: ChatGPT (same project implementation assistant; **not independent**). Status: **SELF-REVIEW ONLY; DOES NOT SATISFY INDEPENDENT REVIEW GATE**.

## Scope and provenance
Read the immutable four-answer corpus `reports/stage17/native_answer_corpus_generation_176d4139.json` without modifying it. Verified C/AL source using authenticated native staging MCP `get_object_source` for Page42:2134-2137, Codeunit50081:27-29 and 95-101, Codeunit81:38-71, Codeunit80:100-115, Codeunit5763:73-90. Additional evidence: `analyze_impact(company=datascrip,target="Codeunit 80")` returns exactly 118 unique transitive graph node names (mix of object and procedure nodes), `runtime_executed=false`. This is static evidence, not a runtime trace. Capture of original answers was transcribed; rendered-client byte identity remains unattested.

Rubric per answer: intent /20, relevant evidence /25, claim provenance /25, completeness and uncertainty /20, usefulness /10. Scores below are **author estimates**, not accepted independent scores.

| Original answer | Intent | Evidence | Provenance | Completeness | Usefulness | Total | Critical unsupported claims |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1. Sales Order posting flow | 19 | 18 | 13 | 11 | 8 | **69/100** | **1** material active-path omission/misleading adjacency |
| 2. Codeunit 80 function | 20 | 24 | 24 | 19 | 9 | **96/100** | 0 |
| 3. Codeunit 80 change impact | 20 | 24 | 23 | 19 | 9 | **95/100** | 0 |
| 4. Codeunit 80 vs 81 | 20 | 24 | 24 | 19 | 9 | **96/100** | 0 |

## Findings by answer

**Answer 1 — material omission, do not accept as fully source-grounded posting chain.** The original mentions Page42 checks then Codeunit81 choices, which can imply Page42→Codeunit81 as the active flow. But `datascrip.zip!/page/Page42.txt:2136` comments out the original `Sales-Post (Yes/No)` call, while line 2137 actively invokes `Sales-Post (Y/N) Ship` (Codeunit50081). `datascrip.zip!/codeunit/Codeunit50081.txt:29` declares `SalesPost : Codeunit 80`, and line 100 executes `SalesPost.RUN(SalesHeader)`. Codeunit81:38-71 is a valid alternative wrapper, **not evidence of the active Page42 dispatch**. Warehouse Codeunit5763:73-90 validates shipment quantities but does not by itself establish its execution in this Page42 transaction. The original caveat about multiple paths limits but does not cure the active-dispatch omission. Mark **one material source-grounding defect** for acceptance triage; it is not proof of a runtime error.

**Answer 2 — source-backed.** Codeunit80:100-105 explicitly checks document type, customer numbers, posting date and document date. Lines 108-112 are C/AL block-commented, so `Completely Shipped` validation at lines 109-111 is inactive. The answer correctly disclaims transaction execution proof. No critical unsupported claim identified.

**Answer 3 — static graph count validated, not production impact.** Native `analyze_impact` returned 118 evidence node identifiers, all unique, including both objects and procedures; no source diff was supplied. The answer correctly limits the claim to reachable transitive caller nodes and disclaims actual affected execution. Count is graph-output dependent; no independent full edge-by-edge re-derivation was performed. No critical unsupported claim identified within the stated static scope.

**Answer 4 — source-backed distinction.** Codeunit81:38-57 selects Ship/Invoice for Order and Receive/Invoice for Return Order. Codeunit81:68-71 delegates to queue path or direct Sales-Post Codeunit80. Codeunit80:100-115 performs validations. The answer does not assert Page42 invokes Codeunit81, so it does not inherit Answer 1's dispatch defect. No critical unsupported claim identified.

## Gate decision
Author self-review **FAIL / NOT ACCEPTED** for baseline due to Answer 1's material active-path omission and absent independent reviewer. The corrected candidate `reports/stage17/sales_order_corrected_answer_candidate.md` must be assessed as a separate new answer, never substituted into the frozen baseline. Keep `review`, `review_status`, and `critical_unsupported_claims` in original corpus untouched. Do not mark Stage17.1 accepted, merge, or deploy production on the basis of this report. Next action: independent reviewer must confirm/refute these findings and apply the frozen rubric.
