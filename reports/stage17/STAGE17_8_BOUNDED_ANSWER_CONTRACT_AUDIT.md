# Stage17.8 — Bounded answer contract E2E audit (2026-12-15)

Authenticated native MCP `orchestrate_business_process` was called twice for the same query `Bandingkan Codeunit 80 vs Codeunit 81` (`company=datascrip`, `inspect_source=true`, `max_steps=2`).

| Source-read budget | Result | Evidence | User-facing interpretation |
| --- | --- | --- | --- |
| 1 | `answer_ready=false`; `answer_gate.ready=false`; `comparison_source_incomplete` | Only one source can fit; explicit target identities preserved | Must not answer as a complete comparison |
| 2 | `answer_ready=true`; `answer_gate.ready=true`; `comparison_evidence.two_sided_source_retrieved=true` | Exact Codeunit80 source `datascrip.zip!/codeunit/Codeunit80.txt:1-96` and Codeunit81 `:1-81` | Can give bounded **static source comparison**, not semantic or runtime proof |

In the budget-2 result `comparison_evidence.semantically_verified=false`, `runtime_verified=false`, `answer_contract.claims_semantically_verified=0`. Codeunit80 source excerpt is truncated at line 96; Codeunit81 source contains direct dispatch `Codeunit81.txt:68-71`. `answer_contract.readiness_scope=mandatory_source_presence_not_full_semantic_or_runtime_proof`. This is a **verified bounded evidence/answer-gate contract**, not a server-produced concise prose answer. Stage17.8 final acceptance remains OPEN for the answer-generation/output-format requirement.

## Safe bounded example answer (assistant authored)
`Codeunit 81 (Sales-Post (Yes/No))` handles user posting choices for Sales Orders: it exits when no option is selected, sets `Ship`/`Invoice` flags, then either queues posting via Codeunit 88 or invokes `Sales-Post` directly. Source: `Codeunit81.txt:38-46,68-71`. `Codeunit 80 (Sales-Post)` is the posting implementation invoked by that direct path; its visible header declares `TableNo=36` and posting-related table permissions. Source: `Codeunit80.txt:1-31`. These are source-level facts only; actual runtime branch, ledger effects and full execution coverage were not verified.

No production change, Hardened rerun, or broad test suite.
