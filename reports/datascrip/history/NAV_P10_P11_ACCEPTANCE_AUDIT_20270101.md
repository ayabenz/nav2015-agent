## 2027-01-01 — P10/P11 lanjutan: original-source structural differential, real artifact bundle, dan auth blockers

**P11 original source 4.696 object**: [Run #53133744187](https://github.com/ayabenz/nav2015-agent/actions/runs/53133744187) **SUCCESS**. Original source 39.788 procedure/trigger units, synthetic single-comment ZIP change, full original FTS new generation, reusable semantic index producer, original consumer verification, and independent full reference comparison **exactly equal for every vector row**. 39.788 reused units, **0** re-encoded units, incremental encoder 1 query vs full encoder 63.072 chunks. This is a deliberately deterministic *test encoder* — **NOT a multilingual semantic model accuracy proof**. Original tracked ZIP unchanged, no Railway active pointer or generated ZIP publication. This is a substantial general end-to-end **structural equivalence** proof on the actual entire NAV corpus, not answer-quality acceptance.

**P11 complete physical staged generation**: `src/nav_history/current_generation_bundle.py` and CLI `scripts/workflows/stage_nav_complete_generation.py` now SHA-verify and package one original source ZIP, four actual SQLite evidence roles (native, semantic, symbol, dependency), semantic manifest, three full stage receipts and all their per-unit bytes in an **immutable GenerationStore generation**. Dependencies link every file to the exact source ZIP; semantic manifest also depends on exact semantic index; stage manifests bind their unit bytes. [Run #53134200749](https://github.com/ayabenz/nav2015-agent/actions/runs/53134200749) **SUCCESS**: two-version NAV source fixture, 19 bundled files / 9 unit files, two repeat calls yield same generation, active pointer unchanged, byte corruption rejected, 39 selected pytest plus targeted unittest. Full current generation bundle tested on synthetic source/SQLite, not yet produced from all original 4.696 NAV objects.

**P10 observed coverage**: `src/nav_history/test_runtime_coverage.py` adds reusable Python audit-hook evidence collector for real file/SQLite reads, subprocess and network uncertainty. Unlike the earlier static proof, it discovers actual accessed source paths (hashed in report, no source bytes exposed). It **never** treats observed runtime paths as proof of full branch coverage, and `safe_to_skip=false` remains mandatory. [Run #53133482203](https://github.com/ayabenz/nav2015-agent/actions/runs/53133482203) **SUCCESS**, includes original source/SQLite nested execution tracing regression. Existing 27-module NAV Test inventory still had 0 independently certified source-independent skip candidates; therefore no unsupported optimization has been activated.

**Generalization issue fixed**: `build_nav_incremental_semantic.py` previously used a hardcoded example business question as its smoke-test query. Replaced with a query discovered from the actual current original NAV source indexed procedure; regression in `tests/test_nav_p11_semantic_producer.py` verifies the query comes from the new source, not a mapped example. Test pending final CI.

**Access limitations verified, not guessed**: GitHub Actions workflow [#53124438709](https://github.com/ayabenz/nav2015-agent/actions/runs/53124438709) fails due invalid `RAILWAY_STAGING_TOKEN`; alternative GitHub Actions [#53132828308](https://github.com/ayabenz/nav2015-agent/actions/runs/53132828308) fails `gh: Bad credentials (HTTP 401)` with `github.token`, before original prior semantic artifact can be downloaded. These are **authentication blockers**, not proof that current generation is accepted. Independently downloaded prior immutable GitHub artifact from connected tool verifies old source body 39.788 units, old semantic 63.072 vectors, no orphans/wrong vector sizes, SQLite integrity `ok`, original SHA d448bdcb... Only old generation was authenticated in live Railway. No new-source current generation was installed or authenticated remotely.

**Acceptance decision**: P10 complete independent test-to-NAV source dependency coverage **NOT ACCEPTED** (all unproved tests must run); P11 structural source-to-semantic equivalent original ZIP **VERIFIED** and atomic complete evidence bundle **VERIFIED on synthetic inputs**, but all-original real semantic/native/symbol/graph new-current-generation plus authenticated Railway deployment/semantic answer correctness **NOT ACCEPTED**. Overall **PARTIAL / NOT ACCEPTED**. Protected `datascrip`, GHCR, Railway active generation, OAuth and model-billing state unchanged; no full Hardened rebuild nor paid model API.

---

## 2027-01-01 — P11 generic multilingual incremental producer and real Railway baseline checkpoint

**Implemented (feature branch only):** `src/nav_ai/source_semantic_index.py::build_incremental_semantic_index` creates a fully populated new SQLite vector generation, reusing vectors only under matching pinned model plus original NAV object source SHA and procedure identity, or independently recovered **exact identical encoder input texts** from both ZIP versions. New/changed embedding inputs are encoded selectively. Stale previous body SHA/model, corrupt SQLite/chunks, ambiguous source identities and incomplete output fail closed. Reused unit vectors are mapped to **new SQLite unit IDs**, never simply copied by old integer ID.

**New verified isolated producer:** `scripts/workflows/build_nav_incremental_semantic.py` rebuilds the new original-source FTS from its ZIP, creates selective vector index, checks vector completeness, verifies actual semantic query and the existing `verify_prebuilt_semantic` consumer with source SHA and pinned model (never Vertex/Gemini). `scripts/workflows/verify_nav_p11_original_semantic_delta.py` safely derives an ephemeral one-procedure comment revision from the original NAV source to exercise producer. No source/SQLite is published or activated.

**Regression:** [#53122944294](https://github.com/ayabenz/nav2015-agent/actions/runs/53122944294) SUCCESS 35 selected pytest + 75 selected unittest. [#53123487390](https://github.com/ayabenz/nav2015-agent/actions/runs/53123487390) SUCCESS **38 selected pytest** for source ZIP → full FTS → selective semantic → original consumer verification and full-rebuild reference parity. [#53123716834](https://github.com/ayabenz/nav2015-agent/actions/runs/53123716834) SUCCESS **39 selected pytest** including a changed-source-SHA/comment-only case with **zero new vectors encoded** and exactly matching independent full-rebuilt vectors. [#53124172321](https://github.com/ayabenz/nav2015-agent/actions/runs/53124172321) SUCCESS, P11 new-generation candidates now **must** verify physical four-role SQLite and independent original-source semantic manifest, not opt-in-only. Default source/runtime production unchanged.

**Actual prior original-source semantic artifact independent read:** downloaded exact GitHub Actions artifact `aq-datascrip-full-semantic-ad366d97db5012bc1914fd0bf3490f55ed21c8bd` (artifact ID 18194252805) and checked real SQLite read-only: body source units **39,788**, semantic vectors **63,072** mapped to exactly **39,788 distinct units**, malformed embedding lengths **0**, both SQLite `PRAGMA integrity_check=ok`, SHA-256 matches signed-index manifest, source ZIP SHA `d448bdcbd167f8fbd906f1e4823d2ed7cf6ee42757f75b18be7f186f82005e86`. These are previous **old-source** artifacts; they do not prove new-current-generation acceptance.

**Original source end-to-end attempt**: [#53124438709](https://github.com/ayabenz/nav2015-agent/actions/runs/53124438709) FAILED before running original-source semantic delta, at Railway staging bucket credentials. CI log states `Invalid RAILWAY_TOKEN` for `secrets.RAILWAY_STAGING_TOKEN`. Source/algorithm tests prior to credential step passed. A connected Railway OAuth session can inspect the existing bucket (active source and manifest), but GitHub Actions workflow secret cannot be replaced through available connector tools. Do NOT retry this workflow with the same invalid token or assert remote new-generation validation happened.

**P10:** previous independent original 27 NAV test module audit remains **0 statically proven source-independent, 27 mandatory unknown**, and no independently certified full source-to-test coverage producer has been demonstrated. Therefore P10 safe fallback continues to run all explicit test scope; NO broad selective test skip acceptance.

**FINAL ACCEPTANCE:** P10 PARTIAL / NOT ACCEPTED (independent coverage incomplete); P11 PARTIAL / NOT ACCEPTED (new original ZIP complete Native/semantic/symbol/graph generation and authenticated remote MCP staging current-generation E2E not completed; Railway read token invalid). Synthetic semantic producer and full-reference parity **scoped verified**. No full Hardened, GHCR/production changes, protected `datascrip` edits or paid Gemini/Vertex testing.

---

## Original NAV Test inventory audit — final measured result

[CI #53121491140](https://github.com/ayabenz/nav2015-agent/actions/runs/53121491140) **SUCCESS**: 75 selected unittest plus 29 legacy pytest = **104 tests passed**, all targeted. Real NAV Test selector `GROUPS` inventory contains **27 unique tests**. Independently reproducible source-independent AST proofs eligible **0/27**, mandatory unknown **27/27**. This is conclusive evidence that the current P10 conservative producer does **not** accelerate any existing selected NAV tests under the strict proof policy. Claiming "P10 ACCEPTED" would be false. A complete, independently measured test-to-original-NAV-object dependency/branch coverage producer must be implemented and verified on unseen source changes before meaningful source-based skipping can be enabled.

P11 verified concrete original-source and synthetic physical-SQLite generation contracts, plus two authenticated live Railway staging tool verifiers, but remote staging still serves the unchanged baseline generation. No source-updated complete Native/semantic/graph/symbol generation has been activated or verified remotely. **P11 likewise NOT ACCEPTED end-to-end.**

---

# NAV2015 — P10/P11 Acceptance Audit (1 Januari 2027)

## Keputusan

**P10: PARTIAL / NOT ACCEPTED untuk kemampuan mengurangi keseluruhan test terdampak.**
**P11: PARTIAL / NOT ACCEPTED untuk source baru ke current remote MCP.**

Kedua tahap memiliki implementasi yang lebih ketat dan telah lolos regression yang dipilih, tetapi tidak ada bukti yang cukup untuk menyatakan seluruh acceptance lengkap. **Jangan mengganti status menjadi ACCEPTED hanya karena CI sukses atau Railway HTTP MCP existing berhasil.**

## P10 — Implementasi nyata

1. `src/nav_history/test_coverage_producer.py`: produser konservatif bukti bahwa Python test **tidak memiliki ketergantungan NAV source**, hanya bila AST tertutup tidak memiliki import, panggilan fungsi, decorator, fixture, atribut atau akses dinamis. Tidak membuat mapping object ID, keyword, atau pertanyaan khusus; semua kasus yang tidak terbukti tetap mandatory.
2. `src/nav_history/test_impact.py`: memverifikasi ulang bukti statis dari bytes test (bukan percaya metadata yang ditandatangani saja). Test hanya boleh dilewati apabila autentikasi HMAC, SHA source/test, bukti independensi AST, dan runner isolation semuanya cocok. Test dengan dependency dinamis atau sumber yang tidak pasti tetap dijalankan.
3. Test pada sparse checkout dibaca dari Git blob `HEAD:tests/test_*.py` bila file belum dimaterialisasikan, dengan pengamanan path, batas ukuran, dan validation source hash.
4. `scripts/select_nav_test_batch.py`: `coverage_strategy=certified_static` merupakan opsi manual pada config original source/graph/SQLite. Tidak memaksakan pilihan baru pada jalur default. Tanpa key atau bukti tepercaya tetap menjalankan seluruh test dalam scope eksplisit.
5. `.github/workflows/python-tests.yml`: `nav_static_isolated` boolean default false. Hanya input manual eksplisit yang menonaktifkan autoload pytest plugins untuk source-independence proof; launcher dan selector menggunakan kondisi isolasi yang sama.

**Batas P10:** Bukti AST hanya dapat melewati test yang sungguh tidak membaca source pada runner terisolasi. Belum ada producer independen untuk seluruh test-to-object runtime/branch coverage; tidak benar menyatakan semua test terdampak dipilih dengan efisien pada setiap update NAV. Tanpa bukti tersebut, fallback lengkap adalah perilaku yang benar.

## P11 — Implementasi nyata

1. `src/nav_history/runtime_evidence_gate.py`: sebelum menerima kandidat evidence baru, memeriksa empat SQLite roles (`native_sqlite`, `semantic_index`, `dependency_graph`, `symbol_index`) pada file aktual: header SQLite, SHA-256, `PRAGMA integrity_check`, ketersediaan schema, serta original source SHA. Semantic manifest mengikat source ZIP SHA, semantic DB SHA, dan jumlah unit.
2. `scripts/workflows/verify_nav_incremental_generation.py`: opsi `verify_runtime_sqlite_integrity=true` menautkan receipt integritas file fisik ke canonical SHA candidate; receipt tetap `activation_authorized=false`.
3. `scripts/workflows/knowledge_generation.py`: bila P9 unit producer digunakan, keempat physical SQLite SHA dan semantic manifest **wajib** terdapat di P11 candidate. File unit P9 disalin masuk ke staged knowledge immutable generation; tidak cukup ID/path eksternal.
4. `tests/test_nav_p12_incremental_e2e.py` memakai empat SQLite sungguhan dan semantic manifest yang terikat original source, bukan placeholder text; negative tests mendeteksi missing roles, corrupt DB, beda SHA source, stale semantic manifest. Generation aktif tidak berubah.

**Batas P11:** validitas struktur/SHA **bukan** bukti isi graph/semantic source benar secara semantik. Artifact runtime baru untuk seluruh Native/semantic/graph/symbol masih belum dibangun/dipromosikan dari ZIP source versi pengguna selanjutnya; belum ada authenticated remote staging E2E dengan source generation BARU.

## Bukti terverifikasi

- [Focused CI #53121179087](https://github.com/ayabenz/nav2015-agent/actions/runs/53121179087): SUCCESS, termasuk physical SQLite source-bound evidence, P9/P11 staged unit generation dan regresi legacy.
- [Railway staging authenticated source verifier](https://railway.com/): verifier `630232eb-42a5-4290-8925-0214485ce3ae` **VERIFIED** pada deployment `dc2fbe84-84e3-4c48-bdc6-d9e20414faa6`. MCP HTTP menerima autentikasi, `tools/list` mengembalikan 25 tools, inventaris original source berhasil dibaca.
- [Railway staging source/graph verifier](https://railway.com/): verifier `e2a3bca6-a01c-46f5-bc41-5b64363eca06` **VERIFIED**. Live source symbol search, metadata dan CALL graph bekerja melalui HTTP. Pemeriksaan read-only dan bukan pembuktian source generation baru.
- Bucket staging `nav2015-private-evidence` active `2e40cd42122c07b22b87e86d285dc99fe317ce0ffaf99bb4c2e9513bb399e849`, original source SHA-256 `d448bdcbd167f8fbd906f1e4823d2ed7cf6ee42757f75b18be7f186f82005e86`, berisi `sealed-active.zip`, `source_body.db`, `source_semantic.db` dan `source_semantic_manifest.json`. Ini generation LAMA. Tidak ada perubahan bucket/runtime aktif oleh audit ini.

## Gerbang yang belum terpenuhi

- P10: independent complete source-to-test coverage untuk seluruh test relevan dan pengukuran false-negative pada perubahan lintas domain yang belum dilatih. Static negative proof hanya subset sempit, tanpa klaim full selector accepted.
- P11: produksi evidence aktual satu generation baru setelah source berubah; verify graph/semantic/native/symbol bytes serta semantik source; authenticated remote staging retrieval pada generation tersebut dengan QA expected answers independen.
- Kedua tahap: tidak mengubah protected branch `datascrip` atau production, tidak mengaktifkan automatic Hardened rebuild, tidak menjalankan model berbayar.

**Hasil yang belum dapat diverifikasi tidak boleh dicatat sebagai diterima.**
