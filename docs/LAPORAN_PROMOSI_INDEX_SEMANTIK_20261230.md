# Laporan Promosi Indeks Semantik Datascrip Tanpa Rebuild di Railway

**Tanggal:** 30 Desember 2026  
**Branch:** `aq-universal-p0-p2-20261221`  
**Production, `datascrip`, OAuth, Hardened:** tidak diubah.

## Penyebab desain lama lebih berat

Dockerfile staging sebelumnya memasang PyTorch dan model lalu **membangun kembali** `source_body.db` serta `source_semantic.db` dari original source di Railway. Kedua database yang sama sudah selesai dihitung pada GitHub Actions #52636543083. Membangun ulang di Railway menggandakan CPU, disk sementara, dependensi, dan peluang gagal. Belum terbukti kegagalan lama disebabkan oleh disk penuh; diagnosis Railway tidak menunjukkan pesan disk penuh yang pasti.

## Jalur baru

1. **Producer yang telah sukses:** [GitHub Actions #52636543083](https://github.com/ayabenz/nav2015-agent/actions/runs/52636543083), commit `ad366d97db5012bc1914fd0bf3490f55ed21c8bd`, artifact `18194252805`: 39.788 procedure/trigger, 63.072 vektor, original-source SHA dan SQLite lengkap.
2. **Unduh artifact pada GitHub runner:** workflow manual `.github/workflows/aq-promote-prebuilt-semantic-staging.yml` menggunakan `actions/download-artifact` berdasarkan ID run dan nama artifact yang spesifik; tidak ada pengindeksan ulang.
3. **Verifikasi ulang:** `scripts/workflows/verify_prebuilt_semantic.py` memeriksa original source ZIP, SHA-256 FTS, SHA-256 vektor, schema SQLite, jumlah unit, panjang embedding, revisi model, dan commit producer. Jika berbeda, promosi berhenti. Jalur verifikasi read-only; tidak melakukan embeddings.
4. **Model offline:** model multibahasa pada revisi tetap diunduh di GitHub runner dan dibundel ke Docker build context. Runtime tidak perlu jaringan Hugging Face.
5. **Paket privasi:** registry `ghcr.io/ayabenz/nav2015-agent-mcp-private` wajib diverifikasi `private`. Apabila paket belum ada, dibuat image **metadata kosong saja** untuk pembentukan paket. Source/indeks tidak boleh ditransfer sebelum status private terbukti.
6. **Build image oleh GitHub Actions:** `Dockerfile.semantic.prebuilt` hanya menyalin SQLite yang sudah diverifikasi; tidak menjalankan `aq_build_full_datascrip_semantic.py` maupun `build_source_body_index`. Build menyimpan image di GHCR **private** dengan digest SHA-256.
7. **Deploy staging saja:** GitHub Actions menggunakan `RAILWAY_STAGING_TOKEN` yang project-scoped dan image `@sha256:<digest>`. Production tidak dipromosikan. Jika registry tidak dapat ditarik, deployment gagal tanpa mengubah image menjadi publik.
8. **Uji runtime terautentikasi:** `scripts/workflows/aq_verify_remote_semantic.py` memeriksa `semantic_index_status=ready`, cakupan 39.788 unit, kandidat semantik bahasa Indonesia dan original source terverifikasi; tidak menganggap ini bukti akurasi jawaban bisnis.

## Pengujian

- [Focused CI #52641974762](https://github.com/ayabenz/nav2015-agent/actions/runs/52641974762): **6/6 lulus** untuk verifikasi artefak, perlindungan perubahan SHA, dan kontrak private image.
- [Promosi percobaan #52642168981](https://github.com/ayabenz/nav2015-agent/actions/runs/52642168981): **gagal aman**, karena GHCR package belum ditemukan (404); tidak mengunggah source.
- [Promosi #52642456357](https://github.com/ayabenz/nav2015-agent/actions/runs/52642456357): **gagal aman**, karena respons JSON 404 salah diperlakukan sebagai nilai visibilitas. Implementasi diperbaiki secara generik.
- [Promosi #52642897661](https://github.com/ayabenz/nav2015-agent/actions/runs/52642897661): **gagal aman**; diagnosis mengonfirmasi respons GitHub API 404 dikembalikan dalam bentuk JSON. Verifier diperbaiki untuk mengambil field `visibility` hanya dari JSON yang valid.
- [Promosi #52643209700](https://github.com/ayabenz/nav2015-agent/actions/runs/52643209700): melewati pemeriksaan privat dan verifikasi artefak, kemudian masuk ke tahap build image privat; **hasil akhir harus dibaca dari workflow**.

## Batas keamanan dan acceptance

- **Tidak ada publikasi source NAV atau indeks milik perusahaan ke registry publik.**
- GitHub artifact, model revisi pinned, original source dan image harus mempunyai provenance yang cocok.
- Status indeks `ready` bukan bukti kebenaran semua jawaban bisnis. Pengujian untouched holdout dan expected answer independen tetap terpisah.
- Jangan menyebut staging `VERIFIED` sebelum image aktif, autentikasi bekerja dan query bahasa Indonesia menunjukkan status indeks `ready`.
