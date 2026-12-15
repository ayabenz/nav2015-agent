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

## Scoped budget and continuation validation (2026-12-15)

- Railway staging deployment `85d4b3c4-fd22-4551-a7e2-38d468bf4eb0` **SUCCESS** for `5c8d7bec0afd386cf4c457d8729617de7fd1ef47`. Authenticated MCP returned `requested_scope.source_static_verified=true`, `whole_process_complete=false`, and `unresolved_reasons=[step_budget_reached]`; the former `source_read_budget_reached` was no longer emitted for the narrow request.
- Railway staging deployment `bc5eb985-0122-42a5-b048-1069f00403a1` **SUCCESS** for `7097cafe6c7db1d0eb1eb68a5e0930f15e29c311`. Focused GitHub Actions `49515407378` **SUCCESS**. Repeated authenticated MCP query (`max_steps=8`, `max_source_reads=3`) returned `requested_scope.continuation_required=false`, `requested_scope.source_static_verified=true`, `targeted_trace.requested_scope_continuation.required=false`, `targeted_trace.coverage_continuation.required=true` with `step_budget_reached`. Runtime verification remains false.
- A second authenticated probe with `max_steps=20`, `max_source_reads=8` still returned `step_budget_reached` with 20 report sections, so merely increasing the budget does not establish complete-process coverage.

These are **scope-aware continuation decisions**, not an implemented persistent resumable cursor or cached continuation. Do not represent them as resumable whole-process traversal. Stage17.1 independent reviewer acceptance remains pending.

## Resumable canonical report cursor: authenticated staging E2E PASS (2026-12-15)

Railway staging deployment `cef606ea-f1c8-4ab5-871f-21fc854afe7b` **SUCCESS**, source commit `bbeccdd1d6dba3dc617f25d940bc5f69001f6693`; focused CI run `49516034629` **SUCCESS** after fixing shadowed `json` import.

Authenticated native MCP `orchestrate_business_process(query="jelaskan alur posting order di datascrip", company="datascrip", inspect_source=false, max_steps=3, max_source_reads=0)` returned sections `sales_order:1-8,9-20,21-26`, cursor offset `3`, identity `fab7d9803a7a9a6b6f5560a850d7e39de3bd2f34950e9786be1f4d31102d3df6`. Repeating same call with `continuation_cursor` returned sections `sales_order:27-36,37-47,50-56`, next offset `6`, zero duplicate sections. Reusing cursor with query `posting order WMS` returned `invalid_continuation_cursor` with `identity_mismatch_or_invalid_offset`.

**Scope limits:** the cursor is stateless, binds query/company/canonical artifact digest, and skips previously emitted *report sections*. Canonical retrieval and other orchestration work may still repeat; source object cache/persistent state is not implemented. Runtime NAV posting is not verified. A cursor on a full page is conservatively returned and is not yet proof that another eligible section exists. Whole-process completion and independent reviewer acceptance remain outstanding.

## Cursor EOF authenticated staging verification (2026-12-15)

Railway deployment `937646fb-2e18-4fb0-97af-340c63c47300` for commit `8870b1dfd9087eaeb3e0b5636d22e207c5eebe12` **SUCCESS**. Focused CI `49516725048` **SUCCESS**. Authenticated native MCP with query `jelaskan alur posting order di datascrip`, `inspect_source=false`, `max_steps=20`, `max_source_reads=0`: first page 20 sections (`current_offset=0`, `next_offset=20`, `eligible_total=34`, `has_more=true`); second page 14 sections (`current_offset=20`, `next_offset=null`, `eligible_total=34`, `has_more=false`); 34 unique section spans and zero duplicates.

Source-read reuse remains separate: active posting probe still executes its three source reads on each source-inspecting call; cursor currently skips prior report sections but does not cache source objects or eliminate discovery/graph work. No claim of runtime verification or Stage17.1 final acceptance.

## Source probe suppression: authenticated staging E2E PASS (2026-12-15)

Railway deployment `940940a2-1160-4734-bebe-a5f3c12e81b8` for code commit `6251619508807f285aa72f67b85bd42d8e2752d3` **SUCCESS**; focused CI run `49517396792` **SUCCESS**. Native MCP query `Jelaskan alur posting Sales Order di Datascrip beserta bukti source dan jalur aktif Page 42` with `inspect_source=true, max_steps=3, max_source_reads=3` returned first page three sections, `source_reads=3`, `active_posting_dispatch.status=source_static_verified`, cursor offset 3. Resumed call with the cursor returned the next three sections, `source_reads=0`, `active_posting_dispatch.status=not_reprobed_on_continuation`, `source_static_verified=false`, `continuation.posting_dispatch_reprobe_skipped=true`, zero duplicate section spans.

This deliberately avoids repeated source reads **without** persisting source evidence or falsely asserting dispatch verification on the resumed page. It is not a persistent source cache, and runtime NAV execution is not verified.
