# Status deployment MCP NAV2015 ke Railway Free — 30 Desember 2026

**Status aktual: PARTIAL / STAGING NOT DEPLOYED.**

## Bukti keberhasilan yang sudah ada

- Model publik ONNX `ghcr.io/ayabenz/nav2015-agent-mcp-public:onnx-75e08bf88bbb50de6b09762f01806261f4c3a7ec`, digest `sha256:81b4207d20d90f1b3a1c07103ca82a80dab912c15abd3bffb7752a8c9baefdd0`, berhasil dibuat pada [workflow #52660915830](https://github.com/ayabenz/nav2015-agent/actions/runs/52660915830).
- Ukuran image tidak dikompresi **619.212.851 byte**. Model ONNX berhasil melakukan satu query di lingkungan 512 MiB RAM. Pemeriksaan image tidak menemukan original NAV source atau SQLite.
- Package GHCR `nav2015-agent-mcp-public` masih mempunyai **visibility=private**, meskipun bernama `public`. Perubahan visibility harus dilakukan melalui GitHub Packages UI oleh pemilik package. **Jangan mengubah package `nav2015-agent-mcp-private`.**
- Railway production terverifikasi **SUCCESS**, source branch `datascrip`, deployment `bf7ee253-f3e4-4210-afe2-ffadd3f8dca7`. Tidak ada perubahan production dalam pekerjaan ini.

## Indeks lengkap dan evidence privat

- Sumber indeks lengkap: [workflow #52636543083](https://github.com/ayabenz/nav2015-agent/actions/runs/52636543083) — 39.788 unit, 63.072 vektor, sekitar 223.003.067 byte untuk ZIP source dan file SQLite/manifest utama.
- Railway staging telah mempunyai volume `66ff344a-9223-413b-b1c0-392fb7b44add`, terpasang pada `/mnt/nav-knowledge-archive`.
- [Workflow #52662598041](https://github.com/ayabenz/nav2015-agent/actions/runs/52662598041) mengambil dan memverifikasi seluruh file sumber/SQLite dari artifact yang sudah sukses, tetapi **FAILED** pada pemeriksaan akses volume dengan pesan: `No SSH keys found`. Tidak ada file yang diunggah ke volume.
- Kegagalan ini adalah autentikasi SSH untuk SFTP, **bukan** bukti ruang volume penuh dan **bukan** kesalahan checksum.
- Workflow `.github/workflows/aq-staging-private-evidence-volume.yml` kini meminta credential `RAILWAY_VOLUME_SSH_PRIVATE_KEY` yang public key-nya telah terdaftar pada Railway, lalu memverifikasi file asli setelah upload. Tidak melakukan mutasi service source.
- Catatan keamanan: GitHub repository yang saat ini menjadi sumber arsip memiliki visibilitas **public**; memindahkan source dari Docker image publik tidak menjadikan source dalam git history privat. Evaluasi eksposur arsip dan kontrol akses repository harus dilakukan terpisah.

## Langkah administrasi yang diperlukan

1. **GitHub Packages:** buka `https://github.com/users/ayabenz/packages/container/package/nav2015-agent-mcp-public` → Package settings → Change visibility → Public, dan verifikasi hanya image aplikasi bebas evidence yang diubah.
2. **Railway SSH:** daftarkan public key Ed25519 khusus deployment pada Railway Account Settings → SSH. Simpan **private key** pasangannya sebagai GitHub Actions environment secret `staging` bernama `RAILWAY_VOLUME_SSH_PRIVATE_KEY`. Jangan menyalin private key ke chat atau repository. Railway project token tidak bisa mendaftarkan SSH key sendiri.
3. Jalankan ulang workflow transfer evidence **manual** menggunakan trigger file `aq-staging-volume.trigger`. Pastikan `PRIVATE_VOLUME_SOURCE_CHECKSUMS_VERIFIED` dan catat direktori generasi yang sebenarnya.
4. Setelah package benar-benar public dan evidence privat tersedia, hubungkan image ONNX tersebut di Railway **staging saja**. Karena perintah `railway service source connect` sebelumnya salah mengubah production, perintah tersebut telah dinonaktifkan dan **tidak boleh digunakan**. Gunakan perubahan konfigurasi staging yang bisa diperiksa secara eksplisit sebelum aktivasi, atau service khusus staging yang tidak berbagi global source dengan production.
5. Atur `NAV_PRIVATE_EVIDENCE_ROOT` ke path generasi privat tepat, bukan default kosong. Pastikan entrypoint `start_public_mcp.py` benar-benar dijalankan, bukan startCommand `uvicorn` lama. Uji response MCP terautentikasi dan status indeks `ready`.

**Jangan klaim selesai sampai deployment staging berhasil, semua source SHA-256 sesuai, dan pencarian bahasa Indonesia mengembalikan evidence dari indeks lengkap.** Tidak boleh mengubah status ini berdasarkan CI hijau saja.
