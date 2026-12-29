# Laporan P0–P1: Pencarian dan kesinambungan tools MCP NAV2015

**Tanggal:** 29 Desember 2026. **Branch pengembangan:** `aq-universal-p0-p2-20261221`. **Status:** P0/P1 implementasi teruji secara unit; penerimaan mutu jawaban keseluruhan **PARTIAL / NOT ACCEPTED**.

## Masalah yang diperbaiki

1. Native Candidate Catalog sebelumnya menggunakan FTS5 dengan seluruh kata dihubungkan `AND`. Jika satu kata tidak terdapat dalam indeks, seluruh hasil bisa kosong walaupun ada kandidat relevan.
2. Hasil pencarian hanya berisi identitas kandidat, section dan ordinal tanpa prosedur NAV yang eksplisit atau parameter lanjut ke tools lain. AI dapat salah menggunakan `Codeunit<N>.Procedure` sebagai `candidate_id`, padahal keduanya berbeda.
3. Untuk mengetahui nama section, runtime sebelumnya membuka/mengekstrak SQLite kandidat dari ZIP tersegel, meskipun section serta jumlah member sudah disimpan di katalog kecil.
4. Deskripsi tools harus menjaga perbedaan antara kandidat analisis yang tersimpan dan object/procedure asli NAV. Petunjuk itu harus bisa dibaca AI dan tidak boleh mewajibkan orchestrator.

## Perubahan

- `src/nav_ai/native_candidate_catalog.py`: pencarian **exact-first**. Jika jumlah hasil yang cocok seluruh istilah kurang dari batas yang diminta, pencarian diperluas dengan kecocokan sebagian istilah menggunakan FTS5 terparameterisasi dan batas maksimal 600 baris per tahap. Hasil diurutkan dengan prioritas kecocokan penuh, jumlah istilah yang cocok, skor indeks, dan identitas baris stabil.
- Output setiap hit memiliki `candidate_id`, `section`, `ordinal`, `matched_terms`, `match_kind`, `referenced_source_targets`, serta `procedure_target` **hanya jika tepat satu identitas procedure yang eksplisit ditemukan** di metadata. Jika terdapat beberapa procedure, target tetap kosong dan referensi dikembalikan sebagai daftar; tidak ada tebakan.
- `next_tool_arguments` memuat argumen siap pakai untuk `list_native_candidate_sections`, `list_native_candidate_records`, `read_native_candidate_evidence_by_ordinal`, dan pembaca original source **hanya jika target sumber tak ambigu**.
- Daftar section dibaca langsung dari katalog: `candidate_file_verified=false` menunjukkan bahwa isi file belum diverifikasi. Pembacaan record/evidence tetap melakukan verifikasi SHA-256 file dan payload. Tidak ada cache bercampur generasi, perubahan source NAV, atau Hardened rebuild.
- Deskripsi tools `mcp_server.py` dan `MCP_TOOLS.md` disinkronkan. AI tetap pengendali urutan investigasi; catalog adalah alat pencarian, bukan pengendali bisnis tunggal.

## Pengujian yang sudah selesai

- [GitHub Actions #52568781446](https://github.com/ayabenz/nav2015-agent/actions/runs/52568781446) **SUCCESS, 24/24 tes terfokus lulus**. Meliputi pencarian penuh/sebagian istilah, identitas tanpa tebakan, argumen chaining, keamanan permintaan, kontrak deskripsi tools, pembacaan catalog, dan penolakan payload kandidat yang rusak.
- [GitHub Actions #52567153955](https://github.com/ayabenz/nav2015-agent/actions/runs/52567153955) **SUCCESS, 11/11 tes** pada perubahan pencarian pertama.
- Tes integrasi source-only sebelumnya gagal karena container E2E tidak mempunyai arsip native kandidat. Penyebab lingkungan telah dipisahkan: jika katalog tidak tersedia, pemeriksaan native dinyatakan `NOT_TESTED`, bukan lulus palsu.
- [Workflow E2E terbaru](https://github.com/ayabenz/nav2015-agent/actions/workflows/answer-quality-isolated-e2e.yml): hasil final dicatat setelah workflow terbaru selesai. Pemeriksaan Native Catalog asli harus dilakukan pada Railway staging yang memiliki ZIP tersegel.

## Pembuktian performa

- Jalur lama yang terhubung ke ChatGPT diuji pada satu kandidat: pencarian, daftar section, daftar record, dan pembacaan evidence berhasil, dengan SHA-256 konsisten. Pengamatan awal melalui konektor: pencarian 1171 ms, daftar section 1050 ms, daftar record 693 ms, evidence 1096 ms. Angka tersebut mengandung overhead jaringan, **bukan benchmark server**.
- Kode baru menghindari ekstraksi SQLite saat hanya meminta daftar section. Belum ada perbandingan benchmark apples-to-apples yang membenarkan klaim peningkatan persentase tertentu.

## Batas penerimaan

Perubahan mekanisme pencarian terbukti melalui fixture generik dan pengujian kontrak. **Akurasi semantik pertanyaan baru** masih perlu diukur terpisah pada pertanyaan yang belum dipakai dalam pengembangan, dengan expected answer independen dan original source, lintas domain NAV. Lulusnya tools, SHA-256, dan CI tidak berarti jawaban bisnis sudah benar.

**Perlindungan:** branch `datascrip`, production, OAuth, dan Hardened tidak diubah. Hanya Railway staging yang boleh memakai commit terverifikasi; tidak ada deployment production otomatis.
