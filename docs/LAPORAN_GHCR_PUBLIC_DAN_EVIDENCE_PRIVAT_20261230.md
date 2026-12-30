# Laporan GHCR Public Aplikasi MCP dan Evidence NAV Privat

**Tanggal:** 30 Desember 2026  
**Branch:** `aq-universal-p0-p2-20261221`  
**Status:** Image aplikasi saja **TERBANGUN DAN TERVERIFIKASI**, package baru **MASIH PRIVATE**, penyimpanan evidence privat dan staging **BELUM AKTIF/VERIFIED**.

## Implementasi image aplikasi yang aman

- Image lama `ghcr.io/ayabenz/nav2015-agent-mcp-private` **tidak diubah** dan tidak dipublikasikan; image itu mengandung original source Datascrip dan database internal.
- Image **terpisah** `ghcr.io/ayabenz/nav2015-agent-mcp-public:onnx-75e08bf88bbb50de6b09762f01806261f4c3a7ec`, digest `sha256:81b4207d20d90f1b3a1c07103ca82a80dab912c15abd3bffb7752a8c9baefdd0`, dibuat pada [GitHub Actions #52660915830](https://github.com/ayabenz/nav2015-agent/actions/runs/52660915830), hasil **SUCCESS**.
- **Ukuran image tanpa kompresi 619.212.851 byte (sekitar 619,2 MB)**. Image pertama dengan PyTorch dan full cache Hugging Face berukuran 6.015.927.176 byte dan gagal RAM 512 MiB; tidak dipakai di Railway.
- Image baru memuat aplikasi MCP dan encoder ONNX int8 hasil kuantisasi model multibahasa umum, **tanpa original source NAV, ZIP Datascrip, SQLite, BPR, kandidat Native, atau secret perusahaan**. Docker context disusun dari allowlist aplikasi saja; image hasil build juga dipindai.
- ONNX: `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`, revisi `e8f8c211226b894fcb81acc59f3b34ba3efd5f42`, model sekitar 118.375.393 byte, metode `qint8-channel`. Dibandingkan dengan model referensi asli pada 12 kalimat umum Indonesia/Inggris: cosine minimum **0,990734** (ambang minimal 0,985) dan 11/12 tetangga terdekat cocok.
- Encoder ONNX dengan tokenizer langsung **LULUS** satu query dalam Docker `--memory 512m --memory-swap 512m` pada CPU; hasil `(1,384)`. **Ini belum menguji seluruh layanan MCP + SQLite + volume dalam RAM 512 MiB**.
- Tanpa volume source, proses gagal aman dengan status `PRIVATE_EVIDENCE_NOT_READY` dan petunjuk aktivasi, bukannya mengarang jawaban.
- GHCR package baru berhasil dibuat tetapi visibilitas akhirnya **`private`**, belum boleh disebut GHCR Public. Pengguna/pemilik package perlu mengubah **hanya** `nav2015-agent-mcp-public` melalui GitHub Packages → Package Settings → Change Visibility → Public. Tidak pernah mengubah package `nav2015-agent-mcp-private`.

## Evidence NAV dipisahkan

- Kode `scripts/workflows/start_public_mcp.py` mewajibkan `NAV_PRIVATE_EVIDENCE_ROOT` dari volume privat dan `verify_prebuilt_semantic.py` yang memeriksa SHA-256 original source ZIP, `source_body.db`, `source_semantic.db`, generasi, dimensi serta jumlah unit vektor.
- `scripts/workflows/install_private_nav_evidence.py` menyediakan proses copy dan aktivasi *generasi evidence* pada volume privat, dengan verifikasi checksum serta pengecekan ruang kosong; belum dijalankan pada volume Railway staging sungguhan.
- Indeks penuh yang sudah disiapkan sebelumnya tetap **39.788 unit NAV dan 63.072 vektor**, tetapi kedua database **belum diverifikasi terpasang di volume Railway staging**. Jangan menganggap hasil build aplikasi sebagai bukti penelusuran bisnis.
- Keamanan: GitHub repository `ayabenz/nav2015-agent` saat pemeriksaan **berstatus public**, dan branch berisi `data/input/datascrip/datascrip.zip`. Artinya original source sudah berada di repository publik; pemisahan image **tidak menghapus akses publik melalui repository dan riwayat Git**. Perlu penanganan keamanan repository/riwayat secara terpisah dengan otorisasi, bukan menyembunyikannya lewat GHCR saja.
- Workflow pembuatan artifact evidence `.github/workflows/aq-private-nav-evidence-bundle.yml` **ditolak secara aman** pada [#52655763720](https://github.com/ayabenz/nav2015-agent/actions/runs/52655763720) karena repository ternyata public. Tidak ada artifact baru berisi NAV yang diunggah dari workflow itu.

## Bukti pengujian

| Pengujian | Hasil |
|---|---|
| [CI kontrak source-free #52658367228](https://github.com/ayabenz/nav2015-agent/actions/runs/52658367228) | 25/25 tes lulus |
| [Build final ONNX #52660915830](https://github.com/ayabenz/nav2015-agent/actions/runs/52660915830) | SUCCESS, image terbit |
| Leak scan image dan startup tanpa evidence | PASS dan fail-closed |
| Model parity independen lintas 12 teks | minimum cosine 0,990734 |
| Memori query encoder dengan pembatas 512 MiB | PASS |
| Indeks NAV lengkap pada volume staging | NOT VERIFIED |
| Deployment Railway Free dengan image ONNX baru | NOT DEPLOYED |
| Kebenaran jawaban bisnis pada untouched holdout | NOT SCORED |

## Batasan dan langkah yang masih dibutuhkan

1. **Ubah visibilitas package baru menjadi Public melalui GitHub UI** setelah memeriksa image; konektor GitHub saat ini tidak memiliki izin mutasi package visibility.
2. **Sediakan original source ZIP + kedua SQLite yang cocok pada penyimpanan privat** di Railway staging. Jangan menjadikan data perusahaan bagian dari image publik.
3. Validasi kembali 500 MB volume staging yang sebelumnya berisi arsip kandidat; jangan menimpa arsip tanpa audit ruang dan provenance. Penambahan volume/perubahan data perlu akses sesuai.
4. Baru setelah evidence benar-benar terpasang, deploy image public versi digest tetap ke **staging**, lalu jalankan pengujian OAuth, pencarian bahasa Indonesia, provenance source, dan memori proses MCP menyeluruh.
5. Jangan merusak konfigurasi `datascrip` atau production. Workflow CLI `service source connect` terdahulu pernah salah mengubah production dan sudah dinonaktifkan.

**Kesimpulan:** komponen aplikasi untuk GHCR Public berhasil dipisahkan, diperkecil dan diuji. Perubahan visibility package, pemasangan evidence privat dan deployment staging belum selesai; acceptance keseluruhan **PARTIAL / NOT ACCEPTED**.
