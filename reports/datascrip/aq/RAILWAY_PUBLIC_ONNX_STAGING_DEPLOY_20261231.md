# Deployment Railway Staging — Public MCP ONNX P9–P11

**Tanggal:** 31 Desember 2026  
**Environment:** staging (bukan production)  
**Service:** nav2015-agent  
**Status deployment:** SUCCESS; healthy/online  
**Status audit sumber:** scoped smoke VERIFIED; full E2E masih PARTIAL

## Source / image

- Image sebelumnya: `ghcr.io/ayabenz/nav2015-agent-mcp-public:onnx-0e4aec837633d97ae3bfb348414a7b463b8766f1`.
- Image baru **digest pinned**: `ghcr.io/ayabenz/nav2015-agent-mcp-public@sha256:c219f2b8a2d832822d9fbc482b6f8872313f8dde73daeb3776db768bcb77afeb`.
- Sumber verified public build: [GitHub Actions #52871673808](https://github.com/ayabenz/nav2015-agent/actions/runs/52871673808). Image public 640801888 bytes uncompressed, source/SQLite tidak disertakan, ONNX 512MiB lulus.
- Railway project `aef54bff-13b8-4e79-a3f2-71d13557010c`, environment `8ed95478-c85a-4a7e-8665-2538d72eda3b`, service `63f5fbb7-b0e0-4398-9e09-a98854a8ed21`.
- Deploy Railway `7f885daf-b51c-4d04-8511-266f0901b76c`: **SUCCESS**, 1 replica running, 0 crashed, 0 warning/critical.
- Auth/OAuth, environment variables, domain, private bucket, volume `nav2015-staging-knowledge` mount `/mnt/nav-knowledge-archive`, production tidak diubah. Staged source patch sebelum commit diverifikasi mengandung **hanya** satu perubahan field source.image; patch kemudian di-apply pada staging.

## Verifikasi pasca-deploy

- [GitHub Actions #52872495009](https://github.com/ayabenz/nav2015-agent/actions/runs/52872495009): **FAILED pada pemeriksaan optional source-bound dynamic RUN**. Assertion: `MCP did not expose any original-source dynamic RUN candidate`. Langkah-langkah sebelum pemeriksaan tersebut tidak gagal, namun hal ini tidak membuktikan seluruh rangkaian verifier lulus. Jangan menambal test dengan mapping object/procedure tertentu; analisis harus mengisolasi retrieval/call/field-origin coverage secara umum.
- [GitHub Actions #52872698084](https://github.com/ayabenz/nav2015-agent/actions/runs/52872698084): **FAILED karena runner PYTHONPATH** pada source-local audit (bukan remote MCP). 10 scoped tests passed dan 2 genuine MCP calls oleh Gemini berhasil sebelum error. Workflow PYTHONPATH diperbaiki.
- [GitHub Actions #52872818757](https://github.com/ayabenz/nav2015-agent/actions/runs/52872818757): **SUCCESS**. 10 scoped tests pass, Gemini menggunakan dua tool MCP authenticated (output source disanitasi), dan 4 pertanyaan pengembangan lintas Sales/Purchase/Inventory/Finance: 12/12 retrieved hits source-line-attested, 4/4 terpilih memiliki node CFG. Artifact [receipt](https://github.com/ayabenz/nav2015-agent/actions/runs/52872818757/artifacts/18290808168).

## Batas penafsiran

- **Railway staging public image = DEPLOYED / ONLINE**, evidence/source backend operasional dalam cakupan verified smoke.
- **Full remote functional acceptance = PARTIAL** karena dynamic RUN verification gagal. Root cause belum terverifikasi; jangan menyimpulkan fitur dynamic RUN hilang hanya dari kegagalan satu bounded sample.
- **Semantic Answer Quality P9–P11 = PARTIAL / NOT ACCEPTED**: belum ada independently reviewed untouched holdout; Gemini smoke hanya membuktikan tool interoperability dan source-backed coverage, bukan kebenaran jawaban bisnis.
- Tidak ada production deployment dan tidak ada Hardened rebuild.
