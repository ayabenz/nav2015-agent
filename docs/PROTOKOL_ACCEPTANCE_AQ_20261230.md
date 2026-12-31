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


## Hasil verifikasi lanjutan 30 Desember 2026

- [CI acceptance terbaru #52635169899](https://github.com/ayabenz/nav2015-agent/actions/runs/52635169899): **SUCCESS, 21/21 pengujian**, termasuk penolakan pertanyaan yang cocok dengan catatan pengujian sebelumnya. Ini adalah pengujian protokol acceptance, **bukan** penilaian jawaban bisnis.
- [CI handoff original source #52634543471](https://github.com/ayabenz/nav2015-agent/actions/runs/52634543471): **SUCCESS, 49/49 pengujian**. Hasil source-body retrieval kini memiliki `next_tool_arguments` untuk pembaca object, procedure, kondisi dan caller/callee ketika target procedure telah terverifikasi, tanpa menebak target trigger yang ambigu.
- [Authenticated E2E #52633875356](https://github.com/ayabenz/nav2015-agent/actions/runs/52633875356): **SUCCESS**, sumber NAV asli dan kontrak autentikasi diperiksa. Container source-only tetap melaporkan Native Catalog **NOT_TESTED** karena arsipnya tidak dipasang.
- **Railway staging:** deployment `ce3d9df5-3953-4a71-9c84-fff0d3dbef25` pada kode `271a3fea06d223c1faa7de7a629102f81db1996e` **SUCCESS**; verifier `744021e3-8608-4c8f-82c6-3ace5551efbd` **VERIFIED**. Dalam tiga kasus Purchase, Inventory, Manufacturing, argumen hasil pencarian dipakai langsung untuk membaca source asli dan analisis kondisi, dengan SHA-256 cocok. Pemulihan pencarian Catalog juga berhasil. **Skor jawaban independen tetap NOT_SCORED.**
- **Pengujian bahasa Indonesia lintas domain (diagnostik, tidak sah sebagai holdout):** beberapa hasil top-k masih tidak relevan untuk maksud pertanyaan, terutama Warehouse dan Finance. Status indeks semantik staging masih `not_built`. Karena itu tidak ada dasar untuk mengklaim recall/akurasi 90%.
- Kumpulan pertanyaan yang digunakan untuk pemeriksaan ini dan kumpulan sebelumnya diperlakukan sebagai data pengembangan/regresi. Validasi otomatis mendeteksi kecocokan pertanyaan historis; pemeriksaan independensi pertanyaan baru tetap diperlukan karena pertanyaan bisa diparafrasekan.

**Keputusan penerimaan setelah pemeriksaan ini: PARTIAL / NOT ACCEPTED.** Kode dan penyimpanan bukti yang terverifikasi tidak menggantikan penilaian jawaban baru oleh evaluator terpisah, pembangunan indeks multibahasa penuh, dan pengujian ambang kualitas bisnis.
