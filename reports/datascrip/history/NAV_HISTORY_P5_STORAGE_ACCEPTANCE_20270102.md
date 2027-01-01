# P5 — Konsistensi Penyimpanan Source History (ACCEPTED)

**Tanggal pemeriksaan:** 2 Januari 2027 (Asia/Jakarta)  
**Branch:** `feature/nav-source-history-20261231`  
**Cakupan penerimaan:** mekanisme penyimpanan, deduplikasi, provenance, integritas source SQLite, publish/restore bucket privat, dan gerbang aktivasi MCP. **Bukan** penerimaan kualitas jawaban AI (P4) ataupun deployment staging (P6).

## Akar masalah dan solusi umum

Sebelumnya, `PRAGMA integrity_check` memeriksa halaman SQLite tetapi tidak membuktikan bahwa setiap source BLOB sesuai SHA asli, object/commit lineage benar, FTS lengkap, jurnal perubahan akurat, atau fingerprint executable cocok dengan status perubahan. Selain itu, publish bisa menimpa key S3 yang sudah ada tetapi belum dirujuk manifest, dan penggunaan flag opsional memungkinkan history aktif ketika source evidence belum diverifikasi.

Solusi `src/nav_history/history_integrity.py`: audit read-only seluruh source BLOB, fingerprint kode C/AL, identitas object, seluruh mapping snapshot, hubungan parent, jurnal perubahan/status semantik, FTS, serta checkpoint. Validator dijalankan oleh `private_store.verify_source_database`, `runtime_install.install_history`, dan jalur replay no-op `zip_history.index_history`. Tidak ada nama object, kode gudang, atau pertanyaan bisnis yang di-hardcode.

`private_store.publish` kini tidak menimpa objek immutable S3 yang sudah ada: konten diunduh, checksum dan history diverifikasi lalu dipakai ulang; jika rusak, operasi ditolak. Aktivasi `history/active.json` wajib cocok dengan `nav2015/active.json` berstatus VERIFIED; checkpoint boleh tetap tersimpan bila generasi aktif belum kompatibel.

## Bukti independen dan hasil

- [GitHub Actions #53173975382](https://github.com/ayabenz/nav2015-agent/actions/runs/53173975382) **SUCCESS: 69/69** tes dipilih secara eksplisit (14 integritas, 21 immutable private storage, 6 runtime install, 28 ZIP history).
- [GitHub Actions #53174107228](https://github.com/ayabenz/nav2015-agent/actions/runs/53174107228) **SUCCESS:** membangun history dari `datascrip.zip` asli yang SHA-256-nya `d448bdcbd167f8fbd906f1e4823d2ed7cf6ee42757f75b18be7f186f82005e86`; audit penuh **4.696 object, 4.696 source versions, 4.696 mapping, 1 snapshot**; fingerprint executable diverifikasi; replay identik tidak mengubah SHA SQLite.
- Uji perubahan sintetis multi-versi: **3 snapshot, 12 mapping, 7 versi source unik, 8 catatan perubahan**; bukti deduplikasi (bukan tiga salinan lengkap tiap object).
- Uji rusak meskipun `PRAGMA integrity_check=ok`: BLOB source, SHA executable, metadata procedure, mapping snapshot, checksum ZIP internal, FTS postings, perubahan kind/status/lineage, checkpoint, orphan changes, dan S3 immutable key; semuanya fail-closed.
- Pembacaan read-only Railway staging: `history/staging/active.json` dan `checkpoint.json` merujuk key/sha database identik (195.256.320 bytes; commit `9eadb760223298fd619a389d4ef7b165328026da`; 4.696 object), source SHA sama dengan `nav2015/active.json` VERIFIED. **Bukan audit ulang penuh binary SQLite aktif di bucket**; pemeriksaan runtime jauh berada pada P6.
- Tidak ada publikasi snapshot sintetis, perubahan `datascrip` branch, staging active pointer, produksi, atau rebuild Hardened.

## Pembatasan penerimaan

P5 **ACCEPTED** untuk kebenaran dan keamanan mekanisme penyimpanan/pemulihan serta pengindeksan source asli yang tersedia. Hanya **satu snapshot Datascrip resmi** tersedia; dua revisi *resmi* belum bisa dibandingkan tanpa ZIP baru. P4 tetap PARTIAL / NOT ACCEPTED (semantic answers AI belum diverifikasi independen). P6 terpisah: image baru dan SQLite di Railway staging perlu verifikasi authenticated end-to-end; keadaan deployment terbaru belum dinyatakan lulus.

Workflow tetap manual. NAV Test, Extended Validation, dan Global Analysis memakai legacy sesuai keputusan pengguna. Evaluasi tool MCP tidak diubah menjadi hardcoded answer mapping.
