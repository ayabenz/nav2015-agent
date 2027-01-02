# Matriks Pengujian NAV2015 Source History — Perluasan 2027-01-02

## Ruang lingkup

Matriks pengujian disusun dari salinan **source Datascrip asli yang tetap immutable**, ditambah 40 objek sintetis dengan identitas yang dialokasikan dari ID kosong, mencakup empat snapshot:

1. **V0**: baseline asli (tanpa modifikasi).
2. **V1**: 40 objek QA ditambahkan.
3. **V2**: perubahan isi/signature/struktur; satu objek dihapus.
4. **V3**: rollback, perubahan berulang, dan object yang dihapus kembali dibuat.

ZIP simulasi `datascrip-expanded-v1.zip`, `-v2.zip`, dan `-v3.zip` dihasilkan **hanya di direktori sementara**, tidak di-commit atau diaktifkan sebagai source resmi. ID dipilih dari ruang kosong, tidak berdasarkan nama object/procedure NAV bisnis.

## Cakupan 40 skenario

| Kelompok | Jumlah | Kasus |
|---|---:|---|
| Procedure | 5 | Tambah, hapus, rename, perubahan VAR parameter, perubahan tipe parameter |
| Variable & lineage | 5 | Origin, compound assignment, tipe variable, scope, assignment berbeda per IF |
| CALL / interprocedural | 5 | Target, argumen, kemungkinan rekursi, WITH tidak terselesaikan, dua CALL pada baris sama |
| CFG | 6 | Nested IF, EXIT lebih awal, ERROR branch, CASE arm, WHILE, REPEAT |
| Operasi data | 5 | INSERT, MODIFY, DELETE, VALIDATE, TESTFIELD |
| Table | 5 | Field tambah/hapus, tipe field, OptionString, TableRelation |
| Non-eksekusi | 4 | Komentar, whitespace, metadata, literal MESSAGE |
| History | 5 | Rollback, hapus-buat ulang, perubahan berulang, tidak berubah, rollback procedure |
| **Total** | **40** | Cakupan skenario, bukan semua kemungkinan bahasa C/AL |

Masing-masing memiliki SHA-256 original, status keberadaan di V1/V2/V3, identitas dan kategori dalam `expanded-history-matrix.json`. Pengujian membaca ZIP kembali untuk membuktikan hasil, bukan sekadar mempercayai manifest.

## Pertanyaan pengembangan

`tests/fixtures/nav_history_expanded_questions.json` berisi **48 pertanyaan**, terdiri dari 40 pertanyaan tentang sumber perubahan dan 8 pertanyaan yang seharusnya tidak dijawab tanpa bukti yang memadai. Campuran bahasa Indonesia dan Inggris, pertanyaan reverse/forward, conditional, dan tidak dapat dipastikan.

**Bukan untouched evaluation**: pertanyaan ini dibuat untuk development dan regression. Belum ada jawaban AI model aktual, dan tidak ada review independen yang diverifikasi. Tidak boleh mengklaim peningkatan semantic answer correctness dari jumlah pertanyaan atau CI hijau.

## Prosedur validasi

- Pengujian cepat: `tests/test_nav_history_expanded_matrix.py`, `tests/test_nav_history_expanded_questions.py`.
- Pengujian integrasi autentik: `tests/test_nav_history_expanded_original_e2e.py`, memverifikasi byte-exact 4.696 source asli, hasil empat snapshot, deduplikasi BLOB, lineage, perubahan procedure/table, rollback dan reintroduction, no-op SHA stabil, serta MCP historical comparison.
- Workflow: `.github/workflows/nav-history-expanded-matrix.yml`, hanya trigger manual file khusus atau workflow dispatch.
- Bukti awal: [GitHub Actions #53269727972](https://github.com/ayabenz/nav2015-agent/actions/runs/53269727972), 15/15 lulus. Pengujian full-original memerlukan pemeriksaan hasil sebelum dinyatakan lulus.

## Pembatasan penting

- Fixture C/AL sintetis tidak otomatis terbukti dapat dikompilasi/dijalankan di NAV 2015. Analisis bersifat statis; status runtime/deployment/bisnis tetap unknown.
- Unknown dynamic/WITH resolution, kondisi ambigu, dan informasi business runtime harus abstain daripada membuat klaim tanpa bukti.
- Dataset development yang sudah dipakai debugging tidak boleh dinyatakan untouched holdout.
- `datascrip` protected branch, source ZIP resmi, private bucket active pointer, staging/production, NAV Test legacy, Extended Validation legacy, dan Global Analysis legacy tidak diubah.
