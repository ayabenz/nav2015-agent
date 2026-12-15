# Stage 17.3 — Hybrid Knowledge Retrieval audit (2026-12-15)

Status: **PARTIAL; NOT ACCEPTED**. This is an authenticated live staging audit, not a new index or rebuild.

## Live read-only checks
- `search_business_knowledge("posting Sales Order")` returned exact canonical `datascrip:bpr:sales_order`, `status=success`, `freshness=manifest_state_identity_matched`, source-static coverage, knowledge generation `7765ed9a579ca2acf136e09d2a8cae4e3fbd52d8fda9a56c462f1db511d7c0c5`.
- `search_symbols("Codeunit 80")` returned 20 symbol candidates, including references *to* Codeunit80 in other objects (example Codeunit57 SalesPost variable). **Do not equate token/symbol hits with an exact object identity.** Exact object requests should resolve `Codeunit 80` by type+ID via `get_object_source`, not the first symbol hit.
- `list_candidate_results(limit=3)` reports 785 completed candidate records, no remaining candidates, with candidate `analysis_fingerprint=f7699042...`, `global_analysis_fingerprint=2cc545b4...`, and `source_sha=1fbf0e4b...`. The canonical knowledge snapshot reports `historical_analysis_fingerprint=dac7f527...` and `lifecycle_compatibility=unproved`. Candidate availability alone **does not establish compatibility** for blending into canonical process evidence.
- `orchestrate_business_process("Apa fungsi Codeunit 80 dan kaitannya dengan posting Sales Order?",inspect_source=true,max_steps=4,max_source_reads=2)` returned canonical sections (4), exact direct Codeunit80 source (`status=success`), `direct_source_provenance.status=reader_attested`, `independent_hash_verified=false`, `runtime_verified=false`. Thus canonical+exact source hybrid retrieval works, but independent source hash proof is absent.

## Existing safety
`retrieve_business_evidence` verifies artifact digest and optionally source SHA/ZIP/analysis fingerprint; rejects stale or cross-artifact provenance conflicts, and never triggers a trace automatically. Relevant focused tests exist in `tests/test_reconstruction_retrieval.py`.

## Outstanding Stage17.3 acceptance
1. Establish exact source/analysis/generation equivalence for candidate results before using them in fused evidence; currently **unproved**, so candidate evidence must remain a separate diagnostic channel.
2. Verify graph and exact symbol results are joined by normalized type+ID and source identity, not fuzzy search rank.
3. Run focused retrieval compatibility regression and authenticated staging E2E for all allowed channels. No semantic/vector index is justified by current evidence; do not create one by default.
4. Preserve immutable accepted artifacts, avoid Hardened/full regression and production deployment.

No claims of Stage17.3 acceptance or candidate equivalence are made.

## Provenance reconciliation — explicit correction

Further live lookup confirmed `knowledge_snapshot.historical_candidate_lineage` **exactly matches** the candidate manifest triple: `analysis_fingerprint=f76990420981b20b2324ee5dbb3dea2b1bf173597c018d4d322472875376ba06`, `global_analysis_fingerprint=2cc545b47931e3194c1328447a5b629e531a462976b0e082aa4482c37eb2f1f6`, and `source_sha=1fbf0e4b4c25b0a3dc01b0dfcce6f882d7bf20cd`. The distinct `historical_analysis_fingerprint=dac7f527...` and `historical_global_fingerprint=9fe850b6...` refer to **other fingerprint scopes**, so their difference alone is *not* proof of candidate mismatch. Earlier shorthand saying candidate fingerprints differ from the canonical historical analysis fingerprint was misleading. The decisive remaining gate is still `lifecycle_compatibility=unproved` and absent verified generation-to-candidate equivalence; a historical lineage match is not permission for automatic evidence fusion.

## Implemented compatibility gate and focused verification

- `src/nav_ai/candidate_results.py::assess_candidate_lineage_compatibility` commit `89c2f9a3df4165604454313ec7b8e01ed642a260`: compares exact historical candidate lineage triple and distinguishes `historical_lineage_matched`, `incompatible`, and `unproved`. All cases return `fusion_allowed=false` until independently verified immutable generation equivalence exists. This does **not** add automatic candidate fusion.
- Focused regression commit `0d6cc69f33188eded490c62040b1872515a866e8`; workflow selector commit `7500af97f5608003ca76f2b9fff16e6d16c7fd01`. GitHub Actions run `49520492674` **SUCCESS**, including focused Stage17.3 candidate lineage gate. No full suite or Hardened.
- This closes the **historical lineage matching subtask**, not the Stage17.3 generation-equivalence acceptance gate. Need a verified generation compatibility manifest or equivalence evidence before authorizing candidate fusion. Existing canonical+exact source retrieval continues unchanged.

## Active-generation identity comparison (2026-12-15)

Authenticated `get_reconstruction_artifact(datascrip:bpr:sales_order)` attests canonical `source_sha=5845d2897ba41e8cda5c230eb9d2ee1014e4aa0d`, `source_zip_sha256=d448bdcbd167f8fbd906f1e4823d2ed7cf6ee42757f75b18be7f186f82005e86`, `analysis_fingerprint=dac7f527305ac3b9542ccd71e3508a8c250af5bce15000c19d147b87d6fb697f`, `producer=canonical_evidence_manifest.json`, `freshness=manifest_state_identity_matched`. Live candidate manifest reports `source_sha=1fbf0e4b4c25b0a3dc01b0dfcce6f882d7bf20cd`, `analysis_fingerprint=f76990420981b20b2324ee5dbb3dea2b1bf173597c018d4d322472875376ba06`, and `global_analysis_fingerprint=2cc545b47931e3194c1328447a5b629e531a462976b0e082aa4482c37eb2f1f6`. These are **different values** and may have different producer/scope semantics; no candidate `source_zip_sha256` equivalence attestation was returned. Therefore direct candidate/canonical generation compatibility remains **UNPROVED**, not categorically incompatible. No candidate fusion permitted. The matched historical candidate lineage does not override the active canonical generation identity.

## Normalized exact object/graph correlation (2026-12-15)

Authenticated native checks for `Codeunit 80`:
- `get_object_details`: canonical `type=Codeunit`, `id=80`, `name=Sales-Post`; graph metadata 150 procedures, 256 outgoing edges and 60 incoming edges (metadata counts, not executed calls).
- `get_object_source`: exact `datascrip.zip!/codeunit/Codeunit80.txt:1-15`, object `Codeunit 80 Sales-Post`, source SHA256 `5b84b4169f16b0fb84f55e46cb6f0c317b199efd3f4e4ae6b42b03addd4bf198`, runtime false.
- `analyze_impact`: 118 **transitive graph nodes**, including `Codeunit 50081` and `Codeunit 50081.Code`; not 118 distinct NAV objects or runtime calls.
- `search_symbols("Codeunit 80")`: 20 symbol hits, first from `Codeunit 57` variable reference. This is not the canonical object identity; exact type+numeric ID must take precedence.
- `orchestrate_business_process("Jelaskan alur posting Sales Order dan dampak perubahan Codeunit 80")`: verified graph provenance, `correlation_method=nav_type_numeric_id_or_casefolded_object_identity`, `hint_only=true`. Before correction, diagnostics counted `Codeunit80` and `Codeunit 80` as two matching objects. Added backward-compatible **unique normalized identity counts** in commit `0d2173acea1a955fbf824197a85b24d7a7c8d3a8`. Railway staging deployment `ede9d8df-5f95-4f63-b4cb-2c87e79edd2e` SUCCESS. Live result: canonical aliases 8 → 4 unique; matching aliases 2 → 1 unique; root aliases 2 → 1 unique. Existing fields remain for compatibility; graph correlation remains a hint, not reachability proof.

CI: run `49521092117` FAILED because the selected pre-existing graph fixture imports `pandas` not installed in the lightweight workflow (8 passed, 1 failed). The pandas-heavy fixture was removed from this focused selector without adding dependencies; existing test assertions retained. Follow-up focused run `49521191742` SUCCESS. Direct authenticated staging E2E verifies the new counts. This does **not** establish generation-level candidate fusion equivalence. No Hardened/full regression.


### 2026-12-15 — Stage17.3 candidate active generation gate verified in staging
- Code: `eff87d3` added active canonical-vs-candidate manifest diagnostics; `6ee2f51` wired it into `list_candidate_results` and `get_candidate_result`; focused test `1793166`; workflow selector `aef4d04`. Focused CI run `49523061484` SUCCESS (including active manifest test). Railway staging deployment `626d4f3f-fae9-44b0-8cff-fd4efcb1d8f1` SUCCESS for code `6ee2f51`.
- Authenticated native MCP E2E list candidate (limit 1) and detail Codeunit 103: both status success and expose `active_generation_compatibility.status=unproved`, `fusion_allowed=false`, `source_identity_match=false`, canonical SHA `5845d289…`, candidate SHA `1fbf0e4b…`, missing candidate source ZIP SHA, `fingerprint_scopes_comparable=false`. Existing candidate reading remains available independently. No immutable cross-generation equivalence proof; **do not mark Stage17.3 fusion accepted**. No Hardened/full regression/production.


### 2026-12-15 — Stage17.3 candidate historical proof coverage audit
- Audited all 785 candidate manifest records. Each has a unique per-candidate `zip_sha256`, `report_sha256`, and `source_compatibility_proof` with `proof=unchanged_candidate_source_dependencies`, `source_equivalence=all_archive_members_identical`, empty `changed_source_labels`, semantic fingerprint and dependency snapshot hash. These are historical per-candidate claims, not independently rehashed active canonical generation proofs; per-candidate ZIP SHA must not be compared to whole canonical ZIP SHA.
- Implemented diagnostic coverage in `assess_active_candidate_generation` (`07e5762`) with explicit `independently_rehashed=false` and cross-generation fusion still denied; focused regression `1737139`. CI and staging E2E pending. Next: verify focused CI, staging native MCP, then determine exact source-object hash equivalence bridge without rebuilding all candidates. No Hardened/full suite/production.

### 2026-12-15 — Stage17.3 independent source archive comparison checkpoint
- Implemented read-only `scripts/verify_candidate_canonical_source.py` in commit `a52634a0526dbcd192c52dbf008f46001c03d8ec`: streams SHA256 per ZIP member, rejects duplicate/unsafe paths, reports missing/extra/changed members, and fails closed if either archive is unavailable. Even identical source archives do NOT authorize fusion without analysis/report/generation provenance. No rebuild or production change.
- Verified Railway staging deployment `f37cbaa2-9388-4720-a671-a038682c48df` SUCCESS for `07e5762`; focused CI `49523542033` SUCCESS; authenticated native MCP candidate listing reports 785 historical attestations, zero independent rehashes and `fusion_allowed=false`.
- Existing Git source tree contains canonical `data/input/datascrip/datascrip.zip` and canonical manifest with full archive SHA256 `d448bdcbd167f8fbd906f1e4823d2ed7cf6ee42757f75b18be7f186f82005e86`, but candidate manifest has only per-candidate subset ZIP hashes, no original complete historical source archive identity. Comparing a subset ZIP to canonical full ZIP would be invalid. Therefore actual cross-generation equivalence remains UNPROVED; verifier requires independently available full historical candidate source ZIP. Next: locate immutable historical full ZIP and run verifier, then attest analysis/report generation identities; run focused validation, not Hardened/full suite.

### 2026-12-15 — Stage17.3 historical vs canonical source ZIP Git blob identity verified
- Independent GitHub Git Trees API read of commit `1fbf0e4b4c25b0a3dc01b0dfcce6f882d7bf20cd` (candidate manifest `source_sha`) and commit `5845d2897ba41e8cda5c230eb9d2ee1014e4aa0d` (canonical manifest `source_sha`) returned **the same exact Git blob SHA** `7264aa4b9c93a48d8a076349be4081e6f3ba4a60` at `data/input/datascrip/datascrip.zip`, size `13974879` bytes on both trees, neither tree truncated. Git object identity proves identical stored ZIP bytes at these two source commits (subject to Git object hash trust); different source commit IDs are not evidence of different ZIP content. This supersedes the earlier statement that the historical complete archive could not be identified: it is addressable through the Git tree at the candidate source commit.
- This is **source ZIP identity only**, not proof that historical candidate analysis/global fingerprints, 785 per-candidate reports, dependencies, or canonical evidence generation were generated with compatible settings. `fusion_allowed=false` and Stage17.3 remains OPEN pending generation/analysis/report equivalence. Read-only verification; no Hardened/full suite/production.

### 2026-12-15 — Stage17.3 persisted candidate report independent SHA256 verification
- Implemented read-only streaming SHA256 verification of every persisted candidate report against `candidate_manifest.json` record `report_sha256` in `src/nav_ai/candidate_results.py` (`458381fd1797d6117beef3733c9a9248343791c8`). Diagnostics `historical_report_integrity` report total, independently_rehashed, digest_mismatches, unavailable, verified. This is historical report integrity, not active generation equivalence; fusion remains denied.
- Added focused tamper regression `tests/test_candidate_results.py` (`4565736ea0e894711a7de4eb79ab9caf37b7e4c7`) and selected only this test in existing lightweight workflow (`9463c387593cd17b428d268f27930a1878d74bb6`). At inspection latest Actions run `49525562251` for earlier commit `458381f` was in_progress; new test CI not yet verified. Do not claim CI or staging E2E success for this revision until observed. No Hardened/full regression/production.
