# Dua jalur GHCR untuk MCP NAV2015 — 31 Desember 2026

## Keputusan arsitektur

Dua image diproduksi dari branch kerja AQ (tanpa perubahan `datascrip`) dan **tidak boleh disatukan ataupun ditukar visibilitasnya**:

| Aspek | PRIVATE lengkap | PUBLIC aplikasi |
|---|---|---|
| Package GHCR | `ghcr.io/ayabenz/nav2015-agent-mcp-private` | `ghcr.io/ayabenz/nav2015-agent-mcp-public` |
| Dockerfile | `Dockerfile.semantic.prebuilt` | `Dockerfile.public.onnx` |
| Kode MCP termasuk P9–P11 | Ya | Ya |
| Original Datascrip ZIP, source FTS/semantic SQLite, depgraph | **Disertakan**, harus SHA-verified | **Dilarang** dimasukkan |
| Native Candidate SQLite, report internal/BPR, generation receipt | **Disertakan** dan diverifikasi | **Dilarang** dimasukkan |
| Public pretrained model | Disertakan pada image lengkap | ONNX quantized, bukan torch berat |
| Model access | package GHCR harus PRIVATE | hanya kode app+public encoder, package boleh PUBLIC |
| Evidence runtime | siap dari image dengan generation receipt | volume/bucket privat dengan SHA+provenance check melalui `start_public_mcp.py` |
| Penggunaan | Server lokal privat/internal | Railway staging/service tanpa data dalam image |

Tidak ada auto-promote, service source mutation, atau deployment production dalam dua workflow build. P9–P11 di Railway lama **tidak otomatis diperbarui** oleh build image.

## Build manual saat ini

1. Public ONNX source-free: [GitHub Actions #52871673808](https://github.com/ayabenz/nav2015-agent/actions/runs/52871673808), trigger commit `9fbb45f496c519745dfe8b221c3444cfaae250db`, target tag `onnx-9fbb45f496c519745dfe8b221c3444cfaae250db`.
2. Private complete: [GitHub Actions #52871687087](https://github.com/ayabenz/nav2015-agent/actions/runs/52871687087), trigger commit `db837acffb9041be923ff9aafd5ab7b550285d7c`, target tag `aq-semantic-db837acffb9041be923ff9aafd5ab7b550285d7c`.

Perbedaan trigger SHA hanya karena perubahan file pemicu kedua; kode MCP/ Dockerfile sama. **Jangan menganggap image berhasil dipush hanya berdasarkan status job berjalan.** Pastikan kedua workflow sukses, digest immutable `sha256:`, paket private masih private, scan public tidak memiliki source/DB, image public gagal tertutup bila private evidence tidak tersedia.

## Hasil build yang telah terverifikasi

- **Public ONNX GHCR: SUCCESS**, run #52871673808. Tag `ghcr.io/ayabenz/nav2015-agent-mcp-public:onnx-9fbb45f496c519745dfe8b221c3444cfaae250db`, immutable digest `sha256:c219f2b8a2d832822d9fbc482b6f8872313f8dde73daeb3776db768bcb77afeb`. Public image size **640801888 bytes** (uncompressed), package `public`. **8/8** source-free tests pass, no C/AL source/SQLite, 512MiB ONNX inference pass, SHA-verified private evidence still mandatory at runtime.
- **Private GHCR:** workflow #52871687087 menjalankan verifikasi image lengkap dan build; status akhir wajib dilihat di GitHub Actions sebelum dianggap tersedia. Tag target `ghcr.io/ayabenz/nav2015-agent-mcp-private:aq-semantic-db837acffb9041be923ff9aafd5ab7b550285d7c`. Jangan menyatakan sukses/pullable sebelum run dan digest lulus.

## Isolasi dan validasi

- Public ONNX workflow menjalankan `tests/test_public_mcp_source_free.py` sebelum proses build; fix fixture menyelaraskan allowlist `load_bucket_evidence.py` dengan implementasi aktual.
- Public context dibuat dengan allowlist `prepare_public_mcp_context.py`, bukan repository Docker context langsung. Source privat, SQLite, knowledge, report, dan secret tidak masuk.
- Public ONNX workflow harus membuktikan quantized model parity, memory 512 MiB, scan filesystem dan fail-closed `PRIVATE_EVIDENCE_NOT_READY`, lalu push ke package public yang berbeda dari private.
- Private workflow wajib memeriksa visibilitas PRIVATE **sebelum mengunduh data privat**, mengambil receipt artifact sumber/SQLite tanpa rebuild, memverifikasi source SHA dan Native SQLite, melakukan preflight runtime, baru push ke package private.
- Dua hasil tidak mengubah autentikasi OAuth Railway dan tidak menyentuh branch `datascrip`.

## Status acceptance

Build image hanya diterima jika kedua workflow menunjukkan push GHCR sukses dan digest immutable, bukan status green parsial. Acceptance kualitas jawaban P9–P11 tetap **PARTIAL / NOT ACCEPTED**, menunggu penilaian source-backed independen pada pertanyaan baru.
