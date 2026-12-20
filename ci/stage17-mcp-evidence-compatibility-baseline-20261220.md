# Stage 17 MCP evidence compatibility baseline — 2026-12-20

Branch: `stage17-mcp-evidence-compatibility-20261220`
Base datascrip commit: `e156c21e45ee0d49d5cebd22ecd0e46f39e1bbc5`
Scope: Stage 17 read-only baseline and compatibility gate; **no Hardened rebuild, production promotion or automatic rebuild changes**.

## Observed live MCP evidence (not inferred from Git history)

- `get_datascrip_context`: indexed objects=4696; candidate inventory total=785, completed=785, remaining=0; generation=`b8d6b88ce17e3dbb56600c022d377cc49c59f6290615c9c473f69fbf84a78f4a`.
- `list_candidate_results(limit=3)`: manifest 785/785; active_generation_compatibility.status=`unproved`, fusion_allowed=`false`, reason=`immutable_generation_equivalence_not_attested`.
- Candidate source SHA=`1fbf0e4b4c25b0a3dc01b0dfcce6f882d7bf20cd`; canonical active source SHA=`5845d2897ba41e8cda5c230eb9d2ee1014e4aa0d`. Fingerprints also differ and their scopes are not attested comparable; **do not fuse historical candidate evidence into current active graph**.
- Historical candidate report integrity reports independently rehashed=785, mismatches=0; this **does not** prove active-generation compatibility.
- `get_candidate_result(Codeunit 80)`: report_status=`too_large`; no native SQLite retrieval fields; active-generation compatibility similarly unproved.
- `search_business_knowledge` returned individually verified static report hits for `sales order posting` -> `datascrip:bpr:sales_order`, `warehouse posting` -> `datascrip:bpr:warehouse`, `purchase order posting` -> `datascrip:bpr:purchase_order`. Three smoke queries are not a comprehensive answer-quality score.
- The checked-in `src/nav_ai/reconstruction_retrieval.py` is static report-first retrieval; `cross_candidate_evidence.py` enforces digest, source, analysis, global-fingerprint and full-coverage consistency. Existing guards must not be bypassed.

## Stage 17 executable queue

| ID | Status | Priority | Work and acceptance |
| --- | --- | --- | --- |
| 17.1.1 | VERIFIED | P0 | Baseline live 785/785 manifest and identity mismatch recorded above; no false fusion claim. |
| 17.1.2 | VERIFIED (bounded) | P0 | Three business-query routing smoke probes succeed with exact process match. |
| 17.1.3 | PENDING | P0 | Determine which newer immutable Hardened generation is actually deployed and accessible by MCP, with authenticated artifact SHA receipts; reconcile source/analysis/global fingerprints or keep fusion rejected. |
| 17.1.4 | PENDING | P0 | Verify MCP-native SQLite evidence projection presence, schema, 785 coverage, and individual SQLite integrity/checksums; do not equate historical Markdown report coverage with SQLite coverage. |
| 17.1.5 | PENDING | P1 | Run bounded quality baseline using the preselected Stage17 test scope; record relevance, citation correctness, abstention and latency. |
| 17.2 | PENDING | P1 | Evidence-aware intent routing: business report vs exact symbol vs graph vs condition; ambiguous and incompatible generation must explicitly abstain/fallback. |
| 17.3 | BLOCKED BY 17.1.3/4 | P1 | Hybrid retrieval from verified SQLite projection + compatible graph + reconstructed reports, retaining source spans/digests, bounded result size and full provenance. |
| 17.E2E | PENDING | P0 | Focused MCP test, authenticated Railway read-only smoke, regression and latency; Stage17 acceptance only after all mandatory criteria pass. |

## Safety and implementation constraints

- Preserve accepted Hardened outputs and candidate artifacts; do not rerun all 785 tracing candidates for Stage17.
- Reuse only compatible fingerprint-scoped evidence; otherwise expose `unproved` and `fusion_allowed=false`.
- Keep MCP SQLite projection separate from internal canonical SQLite. Frontier/checkpoints remain internal.
- Avoid direct use of the complete Codeunit80 Markdown report in one response; provide bounded evidence snippets and pagination.
- Only deploy after authenticating target generation/provenance and validating focused E2E.
- This file records actual observed API results and planned work, **not a Stage17-complete claim**.

## Focused implementation checkpoint

- Additive candidate reader and MCP contract changes on this branch:
  - `src/nav_ai/candidate_results.py`: opt-in `report_offset` and `report_max_bytes` with 1000–16000 byte bounded UTF-8 pages; total size / continuation metadata; legacy no-offset behavior preserved.
  - `src/nav_ai/agent_contract.py` and `src/nav_ai/mcp_server.py`: expose, validate and forward optional paging.
  - `tests/test_candidate_results.py`: focused large-report, continuation, split-UTF8 and invalid-argument cases.
- Current branch change commit: `192c28c0e2596aa719591741d2d066c304083fe1`.
- **Verification pending**: GitHub Actions has no workflow runs on this new branch at inspection; the available GitHub connector exposes workflow/read and rerun operations but no dispatch action. Local checkout network could not resolve github.com. Therefore new focused tests have **not** been executed, and this branch is not ready to merge or deploy.
- Expected focused command in an authorized checkout: `pytest -q tests/test_candidate_results.py tests/test_mcp_candidate_results.py`.
- Preserve existing safety: full candidate Markdown is not a substitute for SQLite MCP projection; old historical candidate/report fingerprints still incompatible with current canonical generation until independently attested.
