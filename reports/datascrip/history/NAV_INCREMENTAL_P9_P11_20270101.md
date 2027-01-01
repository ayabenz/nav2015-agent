## 2027-01-01 — P9/P10/P11 actual immutable unit payload dan security gates

**[Final combined CI #53106971833](https://github.com/ayabenz/nav2015-agent/actions/runs/53106971833) SUCCESS:** 62 targeted unittest (18 storage + 22 impact + 3 real symbol producer + 1 original-source comment injection + 2 P11 builder + 4 P9/P12 full unit E2E + 2 Extended + 3 Global + 3 producer parity + 4 workflow contracts) ditambah **29 pytest** yang dipilih eksplisit (`tests/test_knowledge_generation.py` dan `tests/test_nav_test_batch_selector.py`). Tidak ada full Hardened rebuild atau model berbayar.

**P9 — artifact producer complete pada fixture lintas perubahan ZIP:** `src/nav_history/knowledge_delta.py::stage_verified_unit_generation` sekarang mematerialisasikan file unit lama/baru dengan SHA valid ke `GenerationStore`, menolak duplicate file/path, active-store write, stale source/analyzer/graph, incomplete dependency attestation, dan replay idempotent. `build_nav_incremental_units.py` menyediakan CLI dengan receipt terpisah. Pada source asli 4.696 object, symbol-index delta producer telah teruji independen terhadap full reference pada #53106552582 (original source comment-only; satu object diproses ulang).

**P11 — benar-benar bundling source-backed file:** `scripts/workflows/knowledge_generation.py` menautkan generation P9 ke candidate P11 dan memasukkan bytes seluruh P9 unit artifact ke canonical immutable generation melalui transient overlay, lalu membersihkan overlay. `build_knowledge_generation.py` memeriksa stage snapshot dan seluruh SHA required evidence benar-benar terdapat dalam packaged generation; absence fail sebelum authenticated local MCP. `src/nav_history/current_generation_gate.py` menolak konfigurasi yang menghilangkan salah satu technical evidence roles: `native_sqlite`, `semantic_index`, `symbol_index`, `dependency_graph`. Workflow `datascrip-candidate-inventory-hardened.yml` menyediakan `incremental_unit_config` yang **harus disertai** `incremental_gate_config` untuk manual staging-only. Tidak mengubah active pointer.

**P10 — mencegah unauthorized test skips:** `python-tests.yml` sudah memakai manual `nav_impact_config`. Test selection mensyaratkan full source/graph verification dan authenticated independent coverage via `NAV_TEST_COVERAGE_ATTESTATION_KEY` secret/HMAC; self-hashed coverage tidak lagi dianggap provenance. Bila secret atau independently complete coverage belum tersedia, **semua test dalam scope eksplisit tetap dijalankan**. Coverage producer independen untuk seluruh test suite belum ada; jangan klaim test selection sudah benar-benar memangkas NAV Test.

**Batas acceptance:** P9 per-object Stage Knowledge packaging berhasil pada synthesized two-ZIP fixture, P9 symbol-index original-source selective delta berhasil; P10 full actual independently certified test coverage OPEN; P11 complete source-changed current Native/semantic/dependency graph generation pada remote authenticated Railway staging belum diterima. Source real ZIP kedua belum di-upload. **Overall P9–P11 tetap PARTIAL / NOT ACCEPTED** walaupun seluruh pengujian scoped baru PASS; hindari klaim peningkatan ketepatan jawaban unseen tanpa independent semantic QA.

---

## Original 4.696 object source P9 acceptance — 1 Januari 2027

[Run #53106552582](https://github.com/ayabenz/nav2015-agent/actions/runs/53106552582) **SUCCESS**, original source SHA `d448bdcbd167f8fbd906f1e4823d2ed7cf6ee42757f75b18be7f186f82005e86`, 4.696 object. Synthetic edit comments only, preserves Windows CRLF/line offsets; requires one per-object reparse and zero removed. Result symbols SHA `d713548e2c3cca5807e48d91d9d79dc336df4029fa5d9e54e00db03bcc4186de` **identik** dengan independent full `build_index` pada ZIP synthetic yang sama.

| Metrik | Detik |
|---|---:|
| Initial full seed with per-object provenance | 11,733 |
| Incremental one-object update | **1,531** |
| Full reference rebuild | 11,224 |

Incremental vs full per-update ~**7,33×** lebih cepat. Initial seed ~4,5% lebih lambat dari ordinary full (dua run berbeda pada mesin yang sama; bukan benchmark statistik). Tidak ada source asli atau sintetik yang dipublikasikan; hanya metrik, SHA dan count.

[Initial #53106349131](https://github.com/ayabenz/nav2015-agent/actions/runs/53106349131) gagal akibat pembuat fixture awal tidak mengenali CRLF `BEGIN`; root cause umum diperbaiki lewat `\r?` dan [`test_nav_p9_original_comment_injection.py`](../../../../tests/test_nav_p9_original_comment_injection.py) lulus pada run final.

P9 **symbol-index producer VERIFIED** untuk satu perubahan non-executable original 4.696 object (bukan universal semantic index/Hardened unit delta). P10 selector / P11 source-backed gate telah berhasil pada 31 tes terpilih, tetapi acceptance penuh current Native+semantic+graph+authenticated MCP staging pada ZIP baru belum terbukti. **Overall P9–P11 PARTIAL / NOT ACCEPTED.**

---

# NAV2015 MCP — P9–P11 Producer Integration (1 Januari 2027)

**Status keseluruhan: PARTIAL / NOT ACCEPTED.** Fungsionalitas dan kontrak baru berjalan pada staging/fixture, tetapi belum ada pembuktian penerimaan seluruh current knowledge generation dari ZIP pengguna yang baru.

## P9 — Indeks simbol NAV Stage Knowledge sekarang benar-benar incremental

- `scripts/workflows/build_knowledge_generation.py::refresh_search` memakai `nav_ai.analysis.search.update_index_incremental` ketika source ZIP berubah dan indeks lama tepat cocok dengan SHA-256 manifest serta versi producer.
- Indeks lama tidak diubah langsung: copy ke `search.staging.db`, apply perubahan per object, verifikasi `PRAGMA integrity_check`, jumlah object dan `discovery_source_state`, lalu atomic replace. Source metadata/Git/analyzer mismatch -> full safe rebuild.
- `nav_ai.analysis.search.build_index(...,seed_source_state=True)` menyimpan per-object SHA receipt pada **parsing pertama**; tidak membutuhkan parsing 4.696 object dua kali untuk initial cache. `update_index_incremental` menggunakan helper digest yang sama.
- `tests/test_nav_p9_symbol_producer.py`: initial full, unchanged reuse, satu perubahan kode, tambahan object, penghapusan, indeks lama rusak, exact SQLite symbol row parity dibanding independen full build, penghitungan pemanggilan parser satu kali per object initial dan hanya satu object update. **3 tes SUCCESS** pada run final.
- Mekanisme unit-level staging terpisah `build_nav_incremental_units.py` dan `knowledge_delta.py` menyediakan staged immutable receipt sebelum P11, tetapi Native candidate SQLite/semantic-index graph differential producers belum sepenuhnya berjalan melalui jalur baru.

## P10 — NAV Test source impact terhubung (aman dengan fallback)

- `scripts/select_nav_test_batch.py --source-impact-config` menerima config source/history/paired graph/test coverage, dan `python-tests.yml` menggunakan config bila operator memilihnya secara eksplisit.
- `src/nav_history/test_impact.py` tetap mensyaratkan SHA dan cakupan lengkap; jika coverage belum ada/ambigu/dynamic unresolved, jalankan semua test eksplisit dalam scope. Tidak membuat nama object/pertanyaan/tes khusus bisnis.
- **Belum ada produser cakupan test yang secara independen membuktikan semua ketergantungan dinamis**. Karena itu belum aman mengklaim pemangkasan otomatis seluruh NAV Test atau peningkatan coverage accuracy. 22 tes sumber/manifest/selector lulus.

## P11 — Staged current MCP source-evidence gate mengikat generation nyata

- `build_knowledge_generation.py` memakai `verify_staging_config`, meneruskan attestation ke `stage_repository(..., incremental_attestation=candidate)` dan memverifikasi candidate SHA di immutable manifest setelah `store.validate`.
- Tambahan check menolak role evidence yang sudah terverifikasi sebagai file di staging root tetapi **tidak disertakan** ke immutable generation `manifest.files`. Gagal sebelum memanggil local MCP, tanpa mengubah pointer active.
- `tests/test_nav_p11_stage_builder.py`: dua tes menjalankan actual builder control flow; lengkap -> lanjut ke local MCP verifier; missing semantic evidence -> fail sebelum local MCP. Tersedia pula P11/P12 original source synthetic dual-ZIP candidate tests.

## CI aktual

- [#53105154284](https://github.com/ayabenz/nav2015-agent/actions/runs/53105154284): SUCCESS, 56 tes terpilih termasuk builder P11 dan private bucket read-only.
- [#53105491998](https://github.com/ayabenz/nav2015-agent/actions/runs/53105491998): FAILED karena impor `knowledge_generation` tidak ditemukan pada workflow khusus; diperbaiki dengan menambah root workflow pada `PYTHONPATH`.
- [#53105605039](https://github.com/ayabenz/nav2015-agent/actions/runs/53105605039): P9 2 / P10 22 / P11 builder 2 lulus; P11/P12 gagal akibat variabel direktori unit tidak terdefinisi, bukan kesalahan source. `verify_incremental_unit_link` memakai `folder,manifest = unit_store.validate(...)` setelah koreksi.
- [#53105747569](https://github.com/ayabenz/nav2015-agent/actions/runs/53105747569): SUCCESS 30 tes (2+22+2+4) seluruh P9–P11/P12.
- [#53106050565](https://github.com/ayabenz/nav2015-agent/actions/runs/53106050565): SUCCESS **31 tes** (3+22+2+4) termasuk parser initial satu kali, changed-object-only, full-reference symbol row parity, P10 test selection, P11 complete source/semantic stage gate.

## Batas penerimaan

Masih OPEN: proof producer Native SQLite / semantic index / dependency graph differential pada source ZIP baru, bukti cakupan test NAV lengkap dari instrumentation independen, complete authenticated staging current generation MCP (bukan hanya CLI candidate / unit tests), perbandingan jawaban NAV baru terhadap expected answers independen. Jangan otomatis menyalakan cache baru atau mengubah production; `datascrip` protected; tidak ada paid Gemini/Vertex atau full Hardened rebuild.

**Keputusan: P9 symbol producer verified; P10 operational manual selector verified tetapi auto coverage PARTIAL; P11 immutable gate verified pada fixture tetapi full current staging PARTIAL; P9–P11 keseluruhan PARTIAL / NOT ACCEPTED.**
