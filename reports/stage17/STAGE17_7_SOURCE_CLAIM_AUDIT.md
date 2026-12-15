# Stage17.7 — Focused source-claim verification (2026-12-15)

**Scope:** one exact NAV object, Codeunit 81 (`Sales-Post (Yes/No)`), read-only source evidence. This is a manually source-verified static claim set, not a claim that the orchestrator's `claims_semantically_verified` counter has become nonzero.

| Claim | Exact source | Static verification | Runtime |
| --- | --- | --- | --- |
| For Sales Order, a menu choice of 0 exits before posting | `datascrip.zip!/codeunit/Codeunit81.txt:38-43` | Direct active `CASE`, `STRMENU`, `IF Selection = 0 THEN EXIT` | Not executed |
| For Sales Order, menu choice controls Ship and Invoice flags | `datascrip.zip!/codeunit/Codeunit81.txt:44-46` | Active `Ship := Selection IN [1,3]`; `Invoice := Selection IN [2,3]` | Not executed |
| With Post with Job Queue, document is enqueued via Codeunit 88 | `datascrip.zip!/codeunit/Codeunit81.txt:68-69` | Active conditional dispatch | Not executed |
| Otherwise, Sales-Post Codeunit is invoked | `datascrip.zip!/codeunit/Codeunit81.txt:70-71` | Active `ELSE CODEUNIT.RUN` | Not executed |
| Codeunit 80 partial invoice Completely Shipped check is not active | `datascrip.zip!/codeunit/Codeunit80.txt:107-112` | `IF` and `TESTFIELD` enclosed in brace comment | Not executed |

All claims were checked against authenticated `get_object_source` for Codeunit81 lines 30-78 and Codeunit80 lines 98-140. These are **source-level syntax/branch/dispatch assertions only**. Do not infer that a particular choice was selected, a job was enqueued, or any posting occurred. The general orchestrator returned `claims_semantically_verified=0` on an impact query, so general Stage17.7 acceptance remains OPEN pending claim-specific integration, not a broad semantic engine rebuild.
