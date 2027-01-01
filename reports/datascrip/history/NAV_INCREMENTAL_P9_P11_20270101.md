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
