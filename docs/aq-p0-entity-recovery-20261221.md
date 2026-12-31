# AQ P0 — Entity discovery/evidence-planning checkpoint (2026-12-21)

Status: **PARTIAL / NOT ACCEPTED**. Scope: branch `aq-universal-p0-p2-20261221` only; `datascrip` unchanged.

## Root cause identified

The old orchestrator searched natural-language questions or their trailing tokens in the NAV symbol index, then forwarded weak provider-ranked hits to CFG/CALL tools. It was able to cite a true source statement from a wrong object, yielding an irrelevant business answer. The fix is an upstream grounded-target contract, not a question-specific answer mapping.

## Implementation

- Source-backed entity anchors from quoted/multiword capitalized/CamelCase or explicit NAV identifiers. Anchored lookup is prioritized across the entire question.
- Generic record lifecycle operation recognition (Delete/Insert/Modify/Rename/Validate) with Indonesian/English inflections; this is NAV task grammar, not business-object hardcoding.
- Rank exact source object names above incidental variable/procedure matches. For lifecycle mutations, prefer actual source Table over Page (including indexed table Header/Line variants). Reject provider-only results from target-bound graph/source reads.
- When multiple equally grounded original identities exist, mark **ambiguous** and block downstream target-bound reasoning rather than arbitrarily selecting one.
- Verify the selected object's canonical identity, source-file path, SHA-256, and any declared trigger via bounded `inspect_nav_object_structure`. Report trigger declaration independently from effect/condition or runtime proof.
- Preserve existing P1+ modules untouched. P0 only changes which source targets can be sent to them. Existing manual focused workflow gains P0 coverage; no workflow created or run.

## Verification and limitations

- Local synthetic development prototype: 9/9 tests passed, then independent original NAV symbol/audit inspection found lifecycle object collisions and generic inflection gaps; both failure classes fixed without per-object mappings. These cases are now development/regression, **not untouched holdouts**.
- Original NAV source reviewed across Finance (Currency Exchange Rate, VAT), Inventory (Item Tracking Code), Manufacturing (Production BOM), Warehouse (Warehouse Employee), Sales (Customer Posting Group), Transfer (Transfer Route), Jobs (Job Planning Line), Treasury (Bank Account Posting Group), Responsibility Centers, and Purchase Price. Source audit gives identities and declared trigger names but not full business answers.
- **Not yet independently verified:** integrated branch end-to-end execution, >=90% untouched P0 entity/trigger recall+precision, multilingual unanchored query understanding, complete answer semantics and causal correctness. No Claim P0 COMPLETE until these have genuinely passed.
- No Hardened rebuild, production/staging deployment, OAuth changes or automatic workflow execution.

## Additional systemic retrieval gap: bounded MCP symbol search

The native `search_nav_source_symbols` endpoint returns only a bounded first page of mixed object/symbol rows. On genuine Datascrip evidence, a named service entity returned many Page objects while its actual source Table was absent from the first 20 rows; the Table was independently confirmed in the original NAV ZIP. This is **not** a ranking problem: the Table was missing from the candidate pool.

P0 now uses the **existing original-source SQLite symbol index** read-only, scanning object identities for contiguous source-title matches across the entire question plus exact/prefix anchored entity names. This is generic, bounded by a maximum scanned-object budget, and explicitly reports incomplete scans. No question-specific object mappings or NAV constants are added. All selections remain unverified until independent `inspect_nav_object_structure` target+file+SHA validation. If the index is unavailable, MCP retains its existing search results with explicit lower confidence.

Development test: an original-index fixture with 35 earlier Page rows and one later Table checks that P0 finds the Table despite the provider top-N cap. This is regression testing, not independent 9/10 semantic acceptance. **P0 remains NOT ACCEPTED**; integrated branch E2E and untouched multilingual/ambiguous questions must still pass independently.


## Follow-up: full-scan candidate selection (2026-12-21)

- **Root cause / failure class:** the initial index recovery still stopped at the first `max_candidates` matches in `ORDER BY object_type,object_id`. Numerous weak matching Page titles could again hide a later exact Table. This is a general **retrieval candidate cutoff** defect, not a business-answer defect.
- **Reusable repair:** inspect all object rows up to the independent `max_objects` scan budget and maintain a bounded priority heap of strongest source-title identities. Exact anchor is ranked ahead of partial prefixes; a Table tie-breaker is used only for explicit record-lifecycle requests. Preserve provider-only and original-source distinction.
- **Coverage contract:** `full_scan_complete` now reports scan-budget completeness, while `candidate_results_truncated` and `matched` independently report output pruning. All selected rows remain unverified until source audit. A limited scan is never reported as complete.
- **Regression (development, not holdout):** 90 matching Page identities precede one exact Table; a three-candidate cap must preserve the Table and still scan all 91. Separate test checks that `max_objects` truncation is disclosed.
- **Verification:** code and regression committed on the AQ branch. Focused test execution is **NOT VERIFIED** in this session (GitHub connector exposes workflow reads but no manual workflow dispatch; container has no GitHub network). No CI result or semantic quality score is claimed.
- **Acceptance:** **PARTIAL / NOT ACCEPTED** pending focused tests, authenticated source E2E, independently expected unseen questions across eight domains, and claim-by-claim semantic correctness.


## Follow-up: generic query-imperative contamination

- **Failure class:** capitalized Indonesian/English instruction verbs were extracted as part of a business-object name; `Periksa Quality Review` was parsed as the single entity title `Periksa Quality Review`. This causes false negative grounded title matching and can hide objects even when the index is complete.
- **Repair:** recognize generic query imperatives (inspect, check, analyze, trace and Indonesian equivalents) as leading syntax, not NAV business entity aliases or identifiers. This is upstream entity parsing, independent of domain and object ID.
- **Regression:** independent object-title fixtures verify both imperative stripping and subsequent Table target eligibility. All fixtures are development tests; no accepted holdout score.
- **Current checkpoint:** candidate heap/scan-budget isolation, query-imperative recognition, and associated regression sources are committed to AQ branch only. Focused CI, original-source integrated E2E, and untouched independent semantic acceptance are **NOT VERIFIED** for these commits. GitHub connector supports reading runs but not workflow_dispatch; the available container cannot resolve github.com. Do not rerun old-SHA CI or claim success.
- **Next validation:** manually dispatch `Answer Quality P0-P2 Focused` against the exact branch commit, inspect all test failures, then authenticated source E2E on the identical build and untouched gold cases (>=10, >=8 domains). Never count the fixture questions as untouched.
