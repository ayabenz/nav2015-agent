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
