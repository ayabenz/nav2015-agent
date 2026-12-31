# Analisis kegagalan deployment indeks semantik Datascrip — 30 Desember 2026

**Status:** PARTIAL / TERHAMBAT OTORISASI RAILWAY. **Bukan kegagalan kapasitas disk yang terbukti.**

## Bukti dari workflow

- [GitHub Actions #52643209700](https://github.com/ayabenz/nav2015-agent/actions/runs/52643209700): **FAILED** pada job `staging`, langkah `Deploy only digest-pinned PRIVATE image to Railway staging`.
- Job `private-image` pada run yang sama: **SUCCESS**. Docker image tersimpan di GHCR privat; image digest terverifikasi: `sha256:3304cb4c4f044c196e4de3521a7828f62720c781e51a69763d839d49988666e2`.
- Job staging: `railway status --json` **SUCCESS** dan identitas Railway project cocok.
- Perintah `railway service source connect --image ... --environment staging` gagal dengan `Unauthorized. Please check that your RAILWAY_TOKEN is valid and has access to the resource you're trying to use.`.
- **Root cause terverifikasi:** token project `RAILWAY_STAGING_TOKEN` tidak mempunyai izin yang dibutuhkan untuk perubahan sumber service (mutasi `serviceConnect`). Penyebab ini berbeda dari masalah registry pribadi yang mungkin muncul kemudian ketika container ditarik oleh Railway.
- Railway staging masih menggunakan konfigurasi source dari GitHub branch `aq-universal-p0-p2-20261221` dan image semantik baru belum dipasang. Last known successful staging deployment: `ce3d9df5-3953-4a71-9c84-fff0d3dbef25`.

## Perbaikan kode

1. Workflow promosi lama diberi pemeriksaan `RAILWAY_API_TOKEN` dan pesan error yang membedakan token project untuk membaca status versus token account/workspace untuk memperbarui source.
2. Workflow manual baru `.github/workflows/aq-deploy-existing-semantic-image-staging.yml` menggunakan **receipt image sukses #52643209700**, memverifikasi digest, producer, 39.788 unit dan 63.072 vektor, lalu menggunakan `RAILWAY_API_TOKEN` untuk operasi source-update staging saja. Tidak ada instalasi ulang encoder, build image baru, ataupun komputasi embeddings.
3. Langkah deployment eksplisit memakai project ID, environment ID staging, service ID dan image **immutable `@sha256`**. Token proyek `RAILWAY_TOKEN` sengaja dinonaktifkan pada perintah source-update.
4. Setelah berhasil terpasang, pengujian HTTP MCP terautentikasi harus memastikan status semantik `ready`, indeks seluruh 39.788 unit dan evidence original source yang sesuai.
5. [Focused CI #52648832663](https://github.com/ayabenz/nav2015-agent/actions/runs/52648832663) **SUCCESS, 8/8 pengujian terfokus** untuk pemeriksaan artefak, pemisahan autentikasi dan jalur deploy-only.

## Prasyarat eksternal yang masih wajib

**A. Token Railway untuk perubahan source.** Buat account/workspace token dengan akses ke proyek staging di Railway Account Settings → Tokens. Simpan ke **GitHub Actions environment `staging`** sebagai secret `RAILWAY_API_TOKEN`; jangan menempelkan token ke chat atau repository. `RAILWAY_STAGING_TOKEN` lama tetap berguna untuk pemeriksaan read-only.

**B. Kredensial untuk menarik image GHCR privat.** Railway → project staging → service `nav2015-agent` → Settings → Source → Private Registry Credentials. Gunakan GitHub token yang mempunyai izin `read:packages` pada paket `ghcr.io/ayabenz/nav2015-agent-mcp-private`. Jangan mengubah paket menjadi publik. Fitur private registry memerlukan dukungan plan Railway yang sesuai.

Sesudah kedua izin siap, jalankan manual workflow `AQ Deploy EXISTING Private Semantic Image to Railway Staging` pada branch kerja. Jangan jalankan ulang workflow pembuat image `AQ Promote Verified Full Semantic Index to Staging` untuk mencoba deploy: image dan indeks yang benar sudah ada.

**Batas penerimaan:** image tersimpan di GHCR tidak berarti aktif di Railway. Staging dan semantik harus dites aktual; kualitas jawaban bisnis independent holdout terpisah. Production, `datascrip`, OAuth dan Hardened tidak diubah.
