## 2026-12-20 — Sales Order posting MCP P0–P2 scoped staging acceptance VERIFIED
- **Branch:** `stage-trial-public-mcp-20261220`; production untouched, OAuth retained, no Hardened rebuild, no forced history rewrites.
- **Implementation:** deterministic Sales Order intent and verified posting root selection (custom `Codeunit50081.Code`, `Codeunit80`; no unrelated `Codeunit90`); direct `Codeunit 80.OnRun` C/AL trigger reader; native SQLite exact candidate ID `Codeunit 80`/FTS alias fallback with source/analysis/detail fingerprint checks; prevent Purchase candidate leakage without dropping legitimate Sales/Warehouse mixed-process evidence; diversified BPR evidence rank with metadata excluded from phases; separate `complete_answer_ready=false` until independently verified full-process semantic coverage.
- **Affected regression CI:** [#50601519098](https://github.com/ayabenz/nav2015-agent/actions/runs/50601519098) **SUCCESS: 88 passed, 56.06s**; commit `2ec0102b7babc30e0730b325cb77492ec6082210`.
- **Public code-only runtime:** [#50601518940](https://github.com/ayabenz/nav2015-agent/actions/runs/50601518940) SUCCESS; pinned GHCR image `ghcr.io/ayabenz/nav2015-agent-mcp@sha256:3e5e95299ffdf50c3044837fe72abea82baf7699b385cfb1388e45be8153cc2d`; no private NAV source embedded.
- **Staging deployment:** Railway `b3ecaaf7-e2c8-4a3d-a4c8-2f84d07b3976` SUCCESS with that exact digest; OAuth issuer/client/audience/resource/subjects variable names preserved; production not deployed.
- **Authenticated final remote E2E:** [#50601777587](https://github.com/ayabenz/nav2015-agent/actions/runs/50601777587) **SUCCESS**, workflow head `b3c212fe6ce81723989c48c7bfe3728c88dd466e`. Exact source/graph+785 native evidence and eight BPR reimport verified; original Page42->Codeunit50081->Codeunit80 static dispatch oracle PASS; original `get_object_source` and `get_procedure_source(Codeunit 80.OnRun)` PASS; Sales root/Native SQLite correlation PASS; BPR bounded continuation + stale cursor reject PASS. All five scenarios generated source-attested narratives **5/5 PASS**, each 12/12 source statements verified, 3 pages and 100/100 literal citation support.
- **Evidence artifact:** [#17355953668](https://github.com/ayabenz/nav2015-agent/actions/runs/50601777587/artifacts/17355953668), ZIP digest `sha256:2abe98e5408a99c9a707032c914d16be76ec83d356c7c23848cee57618b221e1`, size 4035 bytes, not expired when checked. Private source text/tokens not logged.
- **Acceptance scope:** P0/P1/P2 retrieval, answer-gating and bounded source-backed staging E2E **COMPLETE**. Still **NOT** complete semantic business-process reconstruction: independent CFG branch feasibility, complete CALL-edge ordering, actual ledger effects, transaction rollback/runtime outcomes are *not* proved. `complete_answer_ready=false` for that scope. Do not represent 100/100 literal citation fidelity as whole-process semantic accuracy.
- **Operational limitation:** Railway Trial staging storage is ephemeral and this image holds no NAV private data; after a container replacement re-run the pinned authenticated knowledge refresh. No persistent volume was attached. Stage15 production auto rebuild stays disabled.
- **Next independently scoped task:** Source-derived CFG/table write oracle and staged restart-safe storage, followed by independent full business-process semantic acceptance; neither is required for the bounded P0–P2 evidence gate and neither is claimed complete.


---

# MCP Answer Quality P1–P5 — scoped staging acceptance (2026-12-20)

## Evidence and baseline

- Branch: `stage-trial-public-mcp-20261220`
- Railway staging deployment: `748f8f16-cc28-4810-9c36-815ba8e3c9e0` (SUCCESS, online)
- Public runtime-only image: `ghcr.io/ayabenz/nav2015-agent-mcp@sha256:d0bfe7cf795f7a50399464459d82952d62b0210c5172213966faf96d19bb4bbb`; NAV knowledge is **not** embedded in GHCR.
- GitHub Actions [#50596111946](https://github.com/ayabenz/nav2015-agent/actions/runs/50596111946) SUCCESS: 8 focused tests pass, OAuth fail-closed staging checks pass, image digest published.
- GitHub Actions [#50596399581](https://github.com/ayabenz/nav2015-agent/actions/runs/50596399581) SUCCESS: authenticated reimport and live P1–P5 answer-quality gate; artifact [#17354181080](https://github.com/ayabenz/nav2015-agent/actions/runs/50596399581/artifacts/17354181080).

## Implementation and results

| Requirement | Acceptance evidence |
|---|---|
| P1 — Answer generation | `generate_business_answer` MCP tool creates Indonesian narrative containing only independently verified exact C/AL source statements with line citations. The report phase names are labeled as static report structure, **not** actual runtime sequence. |
| P2 — Automatic continuation | Bounded `max_pages` 1–8 and `max_steps_per_page` 1–20. Cursor is fingerprint-bound to report/source/graph. No prior report sections replayed, no recursive re-tracing on continuations. |
| P3 — Claim verification | Independent verifier reopens original source ZIP and compares exact statement/line and operation classification. Every page requires verified static dependency graph provenance. Report SHA receipts retained, no executed CALL-path or ledger-effect inference. |
| P4 — Answer quality scoring | `source_claims_proposed`, `source_claims_verified`, `citation_integrity_score_100`, `graph_verified_pages`, `unsupported_claims_emitted`, `duplicate_sections`, `process_coverage_complete`, `semantic_business_accuracy`, `runtime_verified`. Bad/forged citation negative controls pass. |
| P5 — Staging E2E | Five questions each generated actual narrative: 12/12 literal source claims verified, 3 pages, 24 report sections, graph provenance 3/3, zero unsupported emitted, no duplicates. |

| Scenario | Exact source claims verified | Pages | Narrative chars | Latency (ms) |
|---|---:|---:|---:|---:|
| Sales Order Posting | 12/12 | 3 | 2,105 | 9,489 |
| Purchase Order Posting | 12/12 | 3 | 2,013 | 11,811 |
| Warehouse Shipment | 12/12 | 3 | 1,997 | 11,261 |
| Sales Return Order | 12/12 | 3 | 1,982 | 10,747 |
| P2B Datascrip | 12/12 | 3 | 1,944 | 4,553 |

Every scenario still reports `pagination.has_more=true`. The 100/100 citation support score is a **literal source statement score**, not a complete reconstruction score or an independent judgment of overall business semantic accuracy. The generator deliberately avoids unsupported claims about executed CALL order, branch-path reachability, ledger effects, and runtime outcomes.

## Operational boundaries

- Verified knowledge input: 785/785 native candidate artifacts, 8/8 BPR reports, 4,696 indexed NAV objects, original source/graph identity; reused accepted evidence rather than rerunning Hardened.
- Staging authentication remains enforced (anonymous HTTP 401); original OAuth variable names preserved. Production deployment was not touched. Automatic production Hardened rebuild stays disabled.
- Trial Railway persistent volume was limited to 500 MB and could not hold both a ~301MB transfer ZIP and expanded knowledge. The volume was detached **without deleting it**; staging now uses ephemeral storage and must reimport the verified knowledge after any container replacement.
- CI avoids logging or publishing private C/AL excerpts; artifact contains only answer hashes, scores, timing, metadata, and verified receipts.
- **Further work (not P1–P5 literal-source scope):** independent semantic business-process acceptance for full control-flow, CALL-edge ordering, table/ledger effects, and exhaustive process coverage. Do not promote this scope to production or Stage17 semantic acceptance on citation scores alone.

## Exact next action

Keep the existing staging image and OAuth; for further improvements, add independent NAV semantic oracle/fixtures with proof of CALL/CFG/branch and table lineage, then run five-query end-to-end acceptance against the same immutable knowledge generation. Solve persistent staging storage within Railway plan limits or a verifiable external store before treating staging as restart-safe.
