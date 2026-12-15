# Stage 17.1 — Live staging orchestration diagnostic (2026-12-15)

Question: `Jelaskan alur posting Sales Order di Datascrip beserta bukti source dan jalur aktif Page 42`.

Connected authenticated staging MCP `orchestrate_business_process` invoked with `company=datascrip, inspect_source=true, max_steps=8, max_source_reads=3`. Returned `status=success`, `answer_gate.ready=true`, `response_partial=true`, `unresolved_reasons=[step_budget_reached]`, `claims_semantically_verified=0`, `runtime_verified=false`. The canonical reconstruction consumed was `datascrip:bpr:sales_order`, SHA256 `5ebbb636dc1dfcfffc01bd62be50bf575a90a48ecaf15e76f016368dc22a1c7e`; pinned knowledge generation `936c8602cec28aee8c716b6c7b2b1bc4c6754e1ec00c28b7f4370d642071c0d2`.

Observed first process source spans: Page42:29-32,339-361,403-425,2247-2248 and Codeunit80:7772-7775. They **do not demonstrate** the Page42 active dispatch at Page42:2137 or custom Codeunit50081:100. Returned `answer_contract.readiness_scope=mandatory_source_presence_not_full_semantic_or_runtime_proof`, `complete_process_coverage=false`.

Source ground truth: Page42:2134-2137 comments out Codeunit81 and invokes Codeunit50081; Codeunit50081:27-29,100 delegates to Codeunit80. These are confirmed by separate `get_object_source` calls. Canonical graph correlation reports canonical objects Page42/Codeunit80/Codeunit82/Codeunit5763, **not Codeunit50081**. Do not conflate this canonical artifact with Stage17 candidate report (distinct source lineage and hashes).

**Finding:** transport and mandatory-evidence readiness PASS, but source-specific active dispatch selection **FAIL/NOT PROVEN** in this live query. A narrative document correction does not establish native answer behavior.

**Required targeted fix:** route posting-order queries through immutable Stage17 candidate evidence where explicitly authorized, or source-resolve active Page42 dispatch and Codeunit50081 wrapper with precise cited lines; do not silently replace canonical artifacts or bypass generation pins. Require explicit chain evidence before treating active Page42 dispatch as semantically established. Re-run this exact focused query and verify citations; no Hardened/full suite required. The original four-answer corpus remains frozen.

## Follow-up: deployed staging probe PASS (2026-12-15)

Railway staging deployment `8a32f3dc-a893-4237-b340-230645587abd` **SUCCESS**, source commit `d19d2b008d3805f97efeeab2c94d1abe37a34b75`. Focused GitHub Actions run `49512513165` **SUCCESS** (syntax and static contract only, not full suite).

Authenticated native MCP `orchestrate_business_process` was invoked again with the **same** question, `company=datascrip`, `inspect_source=true`, `max_steps=8`, `max_source_reads=3`. Observed `status=success`, `answer_gate.ready=true`, `active_posting_dispatch.status=source_static_verified`, `source_static_verified=true`, `runtime_verified=false`.

Three returned source citations:
- `datascrip.zip!/page/Page42.txt:2134-2137` — Codeunit81 call commented out, active call to custom Sales-Post (Y/N) Ship.
- `datascrip.zip!/codeunit/Codeunit50081.txt:27-29` — SalesPost declared as Codeunit80.
- `datascrip.zip!/codeunit/Codeunit50081.txt:95-101` — `SalesPost.RUN(SalesHeader)` at line 100.

`answer_gate.response_partial=true` and `unresolved_reasons=[source_read_budget_reached,step_budget_reached]`. These do not negate the narrow verified active-dispatch chain; they **do** prohibit a complete-process-coverage claim. This is live MCP evidence contract validation, not proof that a separately authored native prose answer was rendered or that NAV posting executed. Historical corpus unchanged; same-assistant self-review is not independent acceptance.
