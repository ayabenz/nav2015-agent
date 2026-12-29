# NAV2015 MCP source-first tool simplification — 29 December 2026

**Branch:** `aq-universal-p0-p2-20261221`. **Stage: PARTIAL / NOT ACCEPTED** until independently checked AI answer quality on untouched questions, and branch-matched authenticated E2E/release parity. **Do not modify `datascrip`, Hardened, OAuth, or production.** All CI manual.

## Why

Previous Stage16 / 21 December audits verified naming and descriptions, but later trigger support and storage tools did not share a uniform interoperable contract. Four monolithic-index methods were visible despite `NAV_KNOWLEDGE_DB` missing. Agent-delegation methods produced enormous nested results. Real live MCP probe: `Codeunit 103.@OnRun` source read succeeded, metadata failed and condition analysis required clarification. This is a reusable target/entrypoint failure class, not an NAV business-rule regression.

## Implemented P0

- **P0.1** `src/nav_ai/agent.py` accepts canonical object identities with or without spaces, @-prefixed triggers and Page action IDs, and derives condition graph for source-attested trigger bodies (including inline `OnRun=BEGIN`). `src/nav_ai/agent_contract.py` returns metadata for original source entrypoints from the verified C/AL reader rather than requiring a stored ordinary-procedure graph row. Same source SHA and citation. `tests/test_mcp_model_owned_tool_contract.py` tests source -> metadata -> condition consistency and negative missing trigger.
- **P0.2** Keep source/native candidate functions available, but hide four known-unavailable monolithic-index tools (no `NAV_KNOWLEDGE_DB`) from external AI discovery. No change to immutable artifacts.
- **P0.3** Preserve existing response wire contract. Pagination invalid arguments use structured protocol errors; optional semantic-claim tool now returns structured source error rather than an opaque RPC failure. Native candidate results retain their historical raw `status` vocabulary, so complete cross-tool status normalization is **not** accepted.
- **P0.4** Default page size 10 for symbol matches, object metadata member arrays, object structure and Table read/write references, with `offset`, `limit`, `pagination.total`, and `pagination.next_offset`; source snippets bounded to 800 characters. All original data stays in backend. Agent delegation with 620KB result is hidden from model.
- **P0.5** This branch's MCP server advertises 25 tools; connected ChatGPT currently shows 34. Railway staging last successful deployment is SHA `66945aac66867fd3b520ddb26f83a448441877a7`; live source pin may differ. **Do not claim deployed contract parity.** Authenticated branch-matched isolated E2E is running at https://github.com/ayabenz/nav2015-agent/actions/runs/52557177514 as of checkpoint. No production deployment authorized.

## Implemented P1

- **P1.1** Public surface reduced 34 -> **25 tools**. Nine tools now model-hidden: three specialist registry/delegation, legacy bounded trace and checkpoint inspect, four unavailable indexed-candidate readers. Eight old BPR tools remain hidden. Backends preserved.
- **P1.2** Existing `Use when`/`Contrast`/`Inputs`/`Returns`/`Evidence boundary` instructions retained. Visible tool descriptions no longer refer users to the hidden bounded trace / indexed candidate section tools. `MCP_TOOLS.md` and evaluator's visible inventory updated.
- **P1.3** Added explicit source -> metadata -> condition chain regression using original C/AL fixture and stdio protocol pagination tests. The model itself still must be evaluated separately across independent unseen Sales/Purchase/Inventory/Warehouse/Transfer/Finance/Manufacturing/custom questions.

## Manual workflow verification

- First focused workflow: [52556724902](https://github.com/ayabenz/nav2015-agent/actions/runs/52556724902) **FAIL** (1 newly detected trigger condition error, 257 pass). Root: incorrect regex escape for `BEGIN`.
- Corrected focused workflow: [52557014880](https://github.com/ayabenz/nav2015-agent/actions/runs/52557014880) **SUCCESS**, 258 scoped tests on exact SHA `ae3d11d570e55811bca7c9f381f09fac98c9c1cc`. Newer optional semantic error normalization and smoke assertion require another focused run.
- Branch-matched authenticated E2E: [52557177514](https://github.com/ayabenz/nav2015-agent/actions/runs/52557177514), **IN PROGRESS at this checkpoint** (building isolated image, no production deploy). Must poll before reporting a final result.

## Acceptance still required

1. Latest code SHA must pass scoped relevant tests and authenticated isolated MCP original-source E2E.
2. Verify actually connected staging tools/list corresponds to approved deployed SHA (never assume a branch push deploys).
3. Independently authored unseen questions with source-verified expected business conclusions; AI selects tools and follows across objects/branches, correct answer and calibrated abstention. Existing examples and 258 green tests do not meet this semantic gate.
4. Record true results, failures and provenance. No unsupported answer-quality improvement claim, no automatic production rebuild/merge/deploy.

**Current status:** implementation mostly complete; **P0.5 and overall answer acceptance NOT ACCEPTED**.

## Final verified checkpoint — 29 December 2026 (later run results)

- **Focused exact-sha CI** [#52557750171](https://github.com/ayabenz/nav2015-agent/actions/runs/52557750171): **SUCCESS, 258 tests passed**, on `659574929a28697d5335ba45499a971227ea11d6`. Includes source -> metadata -> condition interoperable trigger tests, MCP stdio tool visibility/pagination and structured error test. CI is not evidence of AI answer correctness.
- **Authenticated original-source E2E** [#52557177514](https://github.com/ayabenz/nav2015-agent/actions/runs/52557177514): **SUCCESS**, build code SHA `dc2b5d0e0fa32e8f2b509a448474ad651fbab053`, immutable knowledge generation `8726e76dddf4041652e4af138348217fc1d39766510c0fd7d9f80e88b77571c6`, `contract_passed`, actual 25 tools and OAuth bearer-auth tested. Source body original index 39,788 units and original source digest/provenance checked. This E2E precedes later small semantic-error-handler test/code changes, so it does not verify byte-exact latest code SHA.
- **Truthful semantic diagnostic:** workflow reported `source_body_recall_at_20=1/3` on spent examples without English hints. With model-provided English concept terms some source targets were found, but this is **not** independent model-owned cross-domain final answer scoring. Authenticated composite diagnostic only 2/5 questions had selected targets, 2/5 procedure reads and 1/5 conditional source findings. All those cases are contaminated, not untouched acceptance. This run explicitly reports `answer_quality_acceptance=NOT_ACCEPTED`.
- **Staging/live parity:** Railway service remains at previous successful code commit `66945aac66867fd3b520ddb26f83a448441877a7` (staging deployment `34ed9467-1e89-464f-8815-36bbd88313a5`), and the connected ChatGPT MCP still advertises 34 old tools. New 25-tool release has **not been deployed**. No production changes, no datascrip changes.
- **Current stage:** tool-contract tests **VERIFIED** in isolated branch; deployment parity and independently adjudicated unseen AI source-grounded business answer correctness **NOT ACCEPTED**. Do not treat 258 green tests or CI E2E as proof of the user's complete acceptance requirement.
