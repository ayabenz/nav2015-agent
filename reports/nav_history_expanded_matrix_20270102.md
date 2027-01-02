# Matriks Pengujian NAV2015 Source History — Perluasan 2027-01-02

## Hasil aktual — VERIFIED untuk mekanisme matriks (bukan kualitas jawaban AI)

- [CI #53269727972](https://github.com/ayabenz/nav2015-agent/actions/runs/53269727972): **15/15** pengujian fixture awal lulus.
- [CI #53269882429](https://github.com/ayabenz/nav2015-agent/actions/runs/53269882429): GAGAL saat generator memakai ID terbesar + 100; beberapa ID NAV asli berada mendekati batas. Root cause diperbaiki dengan alokasi ID kosong yang aman, tanpa special-case ID bisnis. Regresi ID besar ditambahkan.
- [CI #53270069468](https://github.com/ayabenz/nav2015-agent/actions/runs/53270069468): **SUCCESS 1 full E2E asli**. Object per snapshot **4.696 → 4.736 → 4.735 → 4.736**. Jumlah object yang berubah **40 → 39 → 7**. Database memuat **18.903 mapping source**, tetapi hanya **4.777 versi source SHA-distinct**. Original source 4.696 object tidak berubah byte-per-byte, checkpoint no-op mempertahankan SHA SQLite, rollback, procedure, field, deletion dan readdition dapat diperiksa melalui MCP.
- [CI #53270621856](https://github.com/ayabenz/nav2015-agent/actions/runs/53270621856): **SUCCESS 16/16** tes generator/matriks termasuk regresi object ID besar, serta **3/3** pengujian 48 pertanyaan development.
- [CI #53270762458](https://github.com/ayabenz/nav2015-agent/actions/runs/53270762458): **SUCCESS** regenerasi deterministik, pemeriksaan SHA-256 dan upload privat dengan readback; manifest `never_activate_history=true`.

### Paket ZIP privat reusable (verified read-only pada Railway)

Prefix: `history/synthetic_qa/53270762458/expanded/`.

| File | Ukuran bytes | SHA-256 |
|---|---:|---|
| `datascrip-expanded-v1.zip` | 14.208.290 | `6944114aa247b96de429058a15de41bbe3f23f8315c3b4631d95ed7174fc10a2` |
| `datascrip-expanded-v2.zip` | 14.208.022 | `ca34586fa3242f5000cf573e3e5e717be74b3ac00b3d214ba73102768c84d38f` |
| `datascrip-expanded-v3.zip` | 14.208.377 | `e972b0ae461ef59b05f144406faa8ea4c3347c4f30ef8ab1202bf7cd4e185138` |
| `expanded-history-matrix.json` | 27.167 | `6a37d784e5735e4ed2f9a157224b1960c57c220dafd3c665a6877b251d0b3a88` |

Source asli resmi baseline tidak disimpan ulang ke namespace QA. Snapshot sintetik tidak dipromosikan menjadi source aktif, history resmi, atau produksi. Unduh dari Railway bucket file browser; file tidak ditempatkan di GitHub public artifact.

**Status matriks pengujian: ACCEPTED untuk generator/fixture dan integritas incremental history yang diuji.** Status **akurasi jawaban AI: PARTIAL / NOT ACCEPTED** karena 48 soal merupakan development corpus tanpa jawaban model aktual dan penilai independen.

---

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
