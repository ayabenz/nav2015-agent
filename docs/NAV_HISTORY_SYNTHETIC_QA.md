# Isolated NAV2015 Synthetic History — pengujian saja

Tujuan: menghasilkan `datascrip.zip` sementara berdasarkan **source asli yang tidak diubah**, untuk mengetes *incremental source history*, pencarian perubahan, penalaran CALL statis, SHA dan deduplikasi. **Tidak boleh dianggap update resmi Datascrip, deploy, atau source yang aman dikompilasi ke database NAV kantor.**

## Keamanan

- Hanya generator + tes yang disimpan di branch `test/nav-history-synthetic-20270102`.
- ZIP yang berisi source Datascrip disimpan **privat**, bukan commit repo dan bukan GitHub Actions artifact pada repository publik.
- Prefix privat terbatas pada `history/synthetic_qa/<run_id>/`; tidak mengubah `history/staging/active.json`, `nav2015/active.json`, source ZIP asli, ataupun production.
- Snapshot V0 = source asli SHA-256 `d448bdcbd167f8fbd906f1e4823d2ed7cf6ee42757f75b18be7f186f82005e86`. V1 dan V2 = simulasi yang dihasilkan otomatis dengan pemilihan object menurut struktur C/AL, bukan hardcoded object/procedure bisnis.
- Tes dapat mengandung code yang hanya layak untuk **analisis source statis**, bukan jaminan kompilasi NAV atau hasil eksekusi runtime.

## Isi paket

| Nama file | Isi |
|---|---|
| `datascrip-history-v1.zip` | Source asli + skenario perubahan fase pertama: metadata, komentar, konstanta, assignment, kondisi IF, CASE, penambahan procedure, penambahan field, rename procedure, nama tampilan object, serta dua Codeunit sintetik dengan CALL |
| `datascrip.zip` | Fase kedua: variasi nilai/kondisi, penghapusan procedure/field tambahan, CALL diarahkan ke procedure target berbeda, penghapusan satu object asli |
| `expected-history-changes.json` | SHA setiap ZIP dan object asli/hasil simulasi, role skenario, daftar perubahan yang diharapkan, identifier dua object sintetik, label `simulation_only` |

Nama ZIP kedua memang `datascrip.zip`, tetapi **jangan overwrite source resmi**; simpan di lokasi QA terpisah.

## Evaluasi yang dilakukan

1. Hitung object baseline/V1/V2 dengan parser independen terhadap database history.
2. Bandingkan source BLOB original tanpa perubahan; semua object tidak tersentuh harus identik byte-per-byte.
3. Indeks V0 → V1 → V2 ke SQLite **sementara**; pastikan source baru disimpan berdasarkan hash tanpa menduplikasi object identik.
4. Verifikasi source SHA, fingerprint executable C/AL, FTS, change journal, parent snapshot, dan checkpoint.
5. Pastikan object/procedure/field bertambah/hilang sesuai perubahan eksplisit; pastikan CALL lintas Codeunit berubah berdasarkan source dan tidak mengklaim eksekusi runtime.
6. Tes `MCP stdio` agar tool history dapat ditemukan dan dipanggil, **bukan** sebagai bukti akurasi jawaban AI independen.
7. Upload ke namespace QA privat dengan pemeriksaan SHA256 dari hasil unduhan kembali.

## Menjalankan lokal dengan source resmi yang sudah tersedia

```bash
python scripts/nav_history/build_synthetic_datascrip.py --source data/input/datascrip/datascrip.zip --out /tmp/nav-history-synthetic-fixture
NAV_HISTORY_TEST_FIXTURE_DIR=/tmp/nav-history-synthetic-fixture PYTHONPATH=src:. python -m pytest -q -s tests/test_nav_history_synthetic_e2e.py
```

**Pertanyaan yang bisa digunakan untuk evaluasi model:** object mana berubah dari V0 ke V1; procedure apa ditambah dan kemudian dihapus; apakah penambahan field memengaruhi object yang lain; CALL manakah berganti target; source manakah hanya berubah pada metadata/komentar; object mana dihapus; apakah suatu jalur CALL merupakan bukti runtime (jawaban benar: tidak); apakah history simulasi menunjukkan versi produksi (jawaban benar: tidak). Expected object ID dibaca dari manifest, **bukan** dimasukkan ke dalam engine MCP.

P4 semantic answer acceptance tetap **NOT ACCEPTED** sampai ada jawaban AI aktual atas pertanyaan baru dengan pembanding independen. Fixture ini hanya menyiapkan evidence pengujian tanpa memalsukan riwayat Datascrip resmi.
