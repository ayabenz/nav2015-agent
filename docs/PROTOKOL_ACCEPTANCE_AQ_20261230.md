# Protokol Acceptance Answer Quality NAV2015

**Status aktual 30 Desember 2026: PARTIAL / NOT ACCEPTED.**

Dokumen ini menjelaskan bukti yang masih diperlukan agar MCP dapat dinyatakan memenuhi syarat, tanpa mengubah atau menggunakan kembali pertanyaan yang sudah terpakai. Seluruh status dan laporan disampaikan dalam bahasa Indonesia.

## Yang sudah terbukti

- Pencarian Global Candidate Catalog dan parameter lanjutan antartools berhasil diperiksa pada Railway staging.
- Pembacaan Native SQLite kandidat memakai SHA-256 dan cache terbatas yang menolak kerusakan bukti.
- Audit original source menerima identitas `Object.Procedure`, memeriksa baris berada dalam procedure, dan menolak referensi palsu. Delapan lokasi source lintas domain berhasil diperiksa; itu **bukan** delapan jawaban bisnis yang sudah disahkan.
- [CI terkini untuk penguncian acceptance](https://github.com/ayabenz/nav2015-agent/actions/runs/52633705736): **19/19 pengujian lulus**. Tes sebelumnya untuk kontrak MCP: [65/65](https://github.com/ayabenz/nav2015-agent/actions/runs/52629596204).
- [Pengujian model semantik multibahasa](https://github.com/ayabenz/nav2015-agent/actions/runs/52632799486): **SUCCESS** pada subset source NAV (282 unit, 516 vektor). Ini membuktikan mekanisme model dapat berjalan, tetapi **bukan** indeks penuh Datascrip atau bukti akurasi jawaban.

## Data evaluasi baru harus benar-benar independen

Satu kumpulan pertanyaan baru disimpan di:
`reports/datascrip/aq/holdout/YYYYMMDD-nama-kumpulan/`.

Isi minimum:
- `gold.jsonl`: minimal 20 pertanyaan beserta fakta dan intent yang sudah diperiksa oleh pihak/penilai yang berbeda dari AI yang menjawab. Semua delapan domain NAV harus terwakili; minimal dua pertanyaan tidak bisa dijawab dari source dan minimal empat memerlukan penalaran sebab-akibat.
- `engine-commit.txt`, `source-generation.txt`, `source-archive.sha256`: identitas kode AI, generasi source, dan arsip asli yang dipakai.
- `sealed-gold-commit.txt`: Git SHA untuk commit tempat gold pertama dikunci, **sebelum jawaban AI tersedia**.
- `observed.jsonl`: keluaran AI sebenarnya, termasuk jawaban dan evidence pada commit yang diuji; `sealed-answers-commit.txt` menyatakan SHA commit tempat jawaban dikunci.
- `reviews.jsonl`: penilaian terpisah terhadap jawaban yang benar-benar dikembalikan AI, termasuk identitas penilai berbeda, verifikasi original source, kebenaran sebab-akibat, kelengkapan, dan unsupported claims.
- `sealed-reviews.sha256` dan `sealed-reviews-commit.txt`: checksum dan commit yang mengunci penilaian sesudah jawaban AI dikunci.

**Urutan yang harus berlaku:** commit mesin → commit gold → commit jawaban → commit penilaian → pengujian final. Gold, jawaban, dan review tidak boleh berubah setelah dikunci. Kode yang dipakai memperbaiki suatu kesalahan tidak boleh dinilai lagi dengan pertanyaan tersebut.

## Menjalankan evaluasi

Jalur manual:
`python scripts/workflows/run_aq_holdout_evaluation.py --cohort YYYYMMDD-nama-kumpulan`.

Atau gunakan `workflow_dispatch` untuk `.github/workflows/answer-quality-isolated-e2e.yml` dengan input `acceptance_cohort` yang diisi nama kumpulan tersebut. Ketika input kosong, workflow hanya memeriksa original source dan MCP; **tidak** menjalankan atau menyatakan lolos acceptance.

Kumpulan lama `holdout-20261229.jsonl` berisi 26 pertanyaan yang pernah digunakan untuk pengembangan dan hanya sah sebagai pengujian regresi. Tidak ada default yang memilih kumpulan tersebut. Nama cohort divalidasi agar tidak dapat mengakses file di luar folder yang diizinkan.

## Syarat kelulusan

- Minimal 20 kasus belum terpakai, delapan domain, dua pertanyaan tidak bisa dijawab, dan empat kasus sebab-akibat.
- Semua fakta jawaban acuan berasal dari original source/rekaman yang sesuai dan telah ditentukan sebelum AI menjawab.
- Penilaian independen terhadap **jawaban yang benar-benar diproduksi**: akurasi semantik minimal 90%, kelengkapan minimal 90%, kebenaran sebab-akibat minimal 90%, klaim tanpa dukungan nol, serta jawaban `unknown` yang benar pada kasus tak terjawab.
- Kesesuaian parameter, source SHA-256, langkah antartools, pengujian terfokus dan keamanan, E2E MCP terautentikasi pada commit yang tepat.
- Kinerja diukur pada pertanyaan yang sama secara reproducible; waktu tunggal satu kandidat bukan perbandingan performa keseluruhan.
- Konfirmasi independensi gold/reviewer dan verifikasi byte asli tetap penting; checksum Git saja **tidak membuktikan** penilai telah memahami bisnis NAV.

**Larangan:** tidak boleh mengarang hasil penilaian, membuat expected answers dari keluaran AI itu sendiri, memakai ulang kasus setelah dipakai perbaikan, menganggap citation = jawaban benar, atau mempromosikan staging ke production sebelum acceptance dan otorisasi.

## Penghambat yang masih ada

1. Belum tersedia kumpulan pertanyaan baru dengan jawaban acuan yang dibuat dan disegel secara independen.
2. Belum tersedia penilai terpisah yang memeriksa semua jawaban aktual dan mengunci hasil review.
3. Indeks semantik multibahasa untuk keseluruhan source Datascrip belum diaktifkan pada staging. Tes model pada subset hanya menunjukkan kapabilitas dasarnya.
4. Benchmark dan hasil pengujian jawaban yang diperlukan untuk ambang 90% belum tersedia.

Dengan demikian **AQ belum diterima** sampai bukti tersebut benar-benar ada. Branch `datascrip`, OAuth, Hardened dan production tetap tidak diubah.
