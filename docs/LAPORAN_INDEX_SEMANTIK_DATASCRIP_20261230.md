# Laporan Pembangunan Indeks Semantik Multibahasa Datascrip

**Tanggal:** 30 Desember 2026  
**Branch:** `aq-universal-p0-p2-20261221`  
**Status saat checkpoint:** PEMBANGUNAN BERJALAN — **BELUM DIVERIFIKASI SEBAGAI SIAP DIGUNAKAN**.

## Tujuan

Membangun indeks semantik menggunakan model multibahasa yang revisinya dikunci, untuk **seluruh unit procedure/trigger yang ditemukan pada original source C/AL Datascrip**. Pembuatan indeks tidak menggunakan hardcode pertanyaan, jawaban, object ID, nilai bisnis, atau daftar sinonim khusus. AI tetap mengendalikan investigasi dan harus membaca source asli untuk membuktikan klaim.

## Mekanisme

1. Membaca `data/input/datascrip/datascrip.zip` asli dan membangun ulang `source_body.db` dari semua procedure serta trigger.
2. Memuat model `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` pada revisi tetap `e8f8c211226b894fcb81acc59f3b34ba3efd5f42`.
3. Membangun `source_semantic.db` sebagai indeks vektor terikat pada SHA-256 source asli, SHA-256 body index, dan identitas model. Perkiraan jumlah unit source penuh berdasarkan validasi sebelumnya: **39.788**, tetapi hasil aktual harus berasal dari manifest build, bukan angka asumsi.
4. Memverifikasi semua unit indeks leksikal ada dalam indeks semantik, jumlah record vektor cocok, dimensinya 384, SQLite `PRAGMA integrity_check` bernilai `ok`, dan pertanyaan bahasa Indonesia menghasilkan kandidat.
5. Mengunggah `source_body.db`, `source_semantic.db`, dan `source_semantic_manifest.json` sebagai satu artifact versi commit. Artifact tidak boleh dianggap sah jika salah satu syarat gagal.
6. Dockerfile khusus staging `Dockerfile.semantic` mengemas model dan membangun indeks penuh secara lokal ke filesystem image, **tanpa menulis ke volume arsip kandidat 500 MB**. Dockerfile produksi asli tidak diubah.

## Verifikasi

- Workflow manual full index: [GitHub Actions #52636543083](https://github.com/ayabenz/nav2015-agent/actions/runs/52636543083), dipicu khusus dengan `.github/manual-triggers/aq-full-semantic.trigger`.
- Deployment Railway staging pertama `d4176cd9-7e6a-48e2-9855-296eab0787c0` **FAILED** karena kesalahan sintaks pemisah baris Dockerfile. Diperbaiki secara umum; deployment ini **bukan** bukti indeks berhasil.
- Build Railway staging revisi `f3c7da9334a1d9c10fef73511d0d51353a0c7d53`: deployment `6005ecc2-aa88-4f80-8962-b8b6af571508`. Pemeriksaan runtime terautentikasi menggunakan verifier `25a85e88-5c70-4c42-b10e-f3cf7a4f0a7d`; hasil `VERIFIED` hanya boleh dicatat bila sumber telah berstatus `ready`, jumlah unit memadai dan hasil penelusuran source asli lolos checksum.

## Batas cakupan

Indeks leksikal source-body mencakup unit C/AL asli. Model semantik menggunakan potongan teks terpilih maksimal **6 potongan per unit**; unit yang lebih panjang dapat mengalami pengurangan sampel embedding. Jumlah `truncated_source_units` pada manifest wajib dilaporkan. Karena itu, **cakupan semua identitas procedure/trigger tidak boleh disamakan dengan embedding setiap baris source**. Source asli selalu tetap diperlukan untuk pembuktian fakta dan kondisi.

Belum ada penilaian independen bahwa kualitas jawaban NAV meningkat hingga 90%; pembangunan indeks adalah pekerjaan retrieval, bukan pengesahan business reasoning.

## Pembatas

Branch `datascrip`, production, konfigurasi OAuth, Hardened dan sumber NAV asli tidak diubah. Perubahan staging memakai commit terpilih dan tidak melakukan rebuild Hardened. Indeks yang tidak memenuhi integritas dan asal generasi harus ditolak.
