# Tahap A / P0 — Historical Semantic Reasoning

Tanggal: 2 Januari 2027  
Branch: `feature/nav-history-reasoning-20270102`  
**Status akhir: PARTIAL / NOT ACCEPTED** untuk gerbang kemampuan penalaran jawaban AI yang ditentukan sebelumnya.

## Akar masalah

`compare_nav_historical_object_versions` sebelumnya mengembalikan daftar perubahan procedure/field, hash CFG, dan event statement, tetapi belum menghubungkannya menjadi klaim terstruktur yang menunjuk pada SHA/line source asli dan membedakan fakta source dari konsekuensi bersyarat. Sebagai akibatnya, model AI dapat tergoda menganggap kondisi yang berubah sebagai bukti proses bisnis tertentu telah terjadi.

## Implementasi reusable

- `src/nav_history/historical_reasoning.py`: klasifikasi umum perubahan guard IF, CASE, assignment, CALL, validasi/side effect, statement, serta perubahan struktur procedure/field.
- Per klaim: symbol, added/removed, klasifikasi, hash original source sebelum/sesudah, baris source dan cuplikan, konteks guard, serta perbedaan antara *verified source change*, *possible effect*, dan *unknown runtime/business outcome*.
- Mendukung status `partial`, `unknowns`, batas jumlah claim, perubahan komentar tanpa eksekusi, perubahan object tanpa snapshot pasangan, dan hasil parser yang tidak lengkap. Tidak ada mapping object ID/nama procedure bisnis.
- Menggunakan `semantic_change_evidence` pada output read-only tool `compare_nav_historical_object_versions`, tanpa mengganti field response lama.
- Tidak mengklaim path runtime reachable, CALL dinamis terselesaikan, nilai variable tersedia, update database benar-benar terjadi, ataupun bahwa revisi source sudah deploy.

## Pengujian

- [Focused CI #53240886804](https://github.com/ayabenz/nav2015-agent/actions/runs/53240886804) SUCCESS: **5** test P0 baru, **12** regression logic-delta, dan **7** regresi source-history comparison.
- [Sealed holdout #53241023956](https://github.com/ayabenz/nav2015-agent/actions/runs/53241023956) SUCCESS: **32/32** kategori evidence/abstention lintas Sales, Purchase, Inventory, Warehouse, Transfer, Finance, Manufacturing, Custom; semua expected facts disusun independen dari hasil analyzer.
- [Original-source integration #53241179117](https://github.com/ayabenz/nav2015-agent/actions/runs/53241179117) SUCCESS: **5+12+7 regresi**, **32/32 holdout**, **1 original-source E2E**. Source asli **4.696 object**, sim V1 **4.698**, sim V2 **4.697**, masing-masing **12 object berubah**, total **4.717 source versions unik** di SQLite; SHA provenance/field/procedure/CALL terverifikasi. E2E menguji klaim semantik `semantic_change_evidence` untuk procedure/field terhadap original source yang terindeks, bukan hanya unit-level snippet.
- Semua ZIP simulasi tetap QA privat; tidak masuk history resmi, `datascrip`, Railway active pointer, atau production. NAV Test, Extended, Global mode legacy tidak berubah.

## Penghalang ACCEPTED

**Belum ada 40 jawaban akhir model AI aktual atas pertanyaan historical NAV yang belum pernah dipakai memperbaiki code, dengan independent expected answers, reviewer independen, dan original-source attestation.** Pengujian source-level ini membuktikan ketepatan *evidence category*, bukan kualitas penjelasan akhir AI. Karena acceptance P0 mencakup semantic correctness, causal correctness, unsupported claim rate, abstention accuracy dan answer completeness dari output AI, status tetap **PARTIAL / NOT ACCEPTED**. Penyebabnya bukan ZIP baru; dua ZIP simulasi tersedia untuk menjalankan pengujian AI. Untuk meluluskan P0 perlu menjalankan harness penilaian independen pada jawaban model yang benar-benar memanggil MCP tools dengan source history lokal; pengujian bukan menggunakan Vertex/Gemini berbayar tanpa otorisasi.

Sesuai urutan kerja pengguna, **P1/P2/P3 tahap A belum dimulai**. B/P4–P5 dan C/P6 juga belum dimulai. Ini *prioritas baru pengembangan capability*, bukan membatalkan ACCEPTED fase lama untuk source history storage/retrieval.
