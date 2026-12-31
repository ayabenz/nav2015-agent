# Deploy perbaikan penalaran source-backed ke Railway staging

**Tanggal:** 31 Desember 2026  
**Status deployment:** **VERIFIED / ONLINE**  
**Status Answer Quality Datascrip:** **PARTIAL / NOT ACCEPTED** (belum ada akurasi semantic untouched real NAV).

## Identitas

- Branch build: `aq-universal-p0-p2-20261221`.
- Commit immutable yang dibangun: `c3785a7d1acce6b676da0efcd4823f17c3ebbca6`.
- Build GHCR public source-free ONNX: [#52891778201](https://github.com/ayabenz/nav2015-agent/actions/runs/52891778201) — **SUCCESS**.
- Image: `ghcr.io/ayabenz/nav2015-agent-mcp-public@sha256:b008f163a6824bdb7409a186774b79e4bd5569ba1ffb08bcc3581d8af47a9db3`.
- Railway service: `nav2015-agent` pada `staging`.
- Deployment: `dc2fbe84-84e3-4c48-bdc6-d9e20414faa6` — **SUCCESS**, satu replica running, zero crashed, zero warnings/critical errors.
- Endpoint: https://nav2015-agent-staging.up.railway.app/
- Diff Railway sebelum deploy: **satu perubahan `service.source.image` saja**. Tidak mengubah OAuth, variabel secrets, Bucket, volume privat, koneksi database, image private ataupun production.

## Build dan isolasi data

- `tests/test_public_mcp_source_free.py`: **8 passed**.
- Image public 640,826,103 bytes uncompressed; tidak berisi original NAV source/SQLite/ZIP/BPR.
- Verifikasi `PUBLIC_ONNX_NO_NAV_SOURCE_OR_SQLITE_VERIFIED`.
- Encoder ONNX lulus `RAILWAY_FREE_512MB_ONNX_READY`, model parity 0.988843.
- Tanpa private evidence, startup **fail closed** (`PRIVATE_EVIDENCE_NOT_READY`).
- Paket GHCR public (terpisah dari image private).

## Pengujian pasca-deploy

1. [#52892422150](https://github.com/ayabenz/nav2015-agent/actions/runs/52892422150): **SUCCESS**, 10 focused privacy tests pass, Gemini membaca metadata yang disanitasi dari MCP staging yang sudah diautentikasi melalui 2 panggilan; source original Datascrip tidak dikirim kepada Gemini. Local original-source evidence: empat domain, masing-masing tiga source-attested matches dan CFG source nodes.
2. [#52892663113](https://github.com/ayabenz/nav2015-agent/actions/runs/52892663113): **SUCCESS**. Probe authenticated read-only menemukan sepuluh candidate procedure melalui retrieval source NAV dan memilih satu tanpa hardcode identifier. Tool `analyze_nav_procedure_conditions(source_claims=[...])` pada server terbaru merespons `original_source_claim_review`. Negative control assignment yang tidak didukung source mendapat `Unknown`, `verified_original_statements=0`, `runtime_verified=false` dan `causal_path_feasibility_verified=false`; tidak mengekspos source/path/identitas privat. Ini verifikasi proof-boundary, bukan independent semantic question score.
3. [#52888723956](https://github.com/ayabenz/nav2015-agent/actions/runs/52888723956): kode sebelum build melewati 38 regression focused tests; MCP stdio dan inventaris 42 tool tetap sesuai.
4. [#52887748486](https://github.com/ayabenz/nav2015-agent/actions/runs/52887748486): 12/12 **sealed synthetic holdout v2** correct (72/72 facts), bukan real NAV Datascrip holdout dan tidak membuktikan kemampuan runtime/CFG arbitrary.

## Batasan

- Source statement `VerifiedSourceStatement` hanya membuktikan assignment/IF/VAR literal ditemukan pada original procedure, **bukan** bahwa branch aktif, CALL runtime dieksekusi, atau efek downstream benar.
- Tidak mengklaim peningkatan semantic-answer correctness pada seluruh NAV Datascrip. Untouched real NAV questions dan independently reviewed expected answers belum diuji.
- Deployment ini **staging saja**. Production tetap tidak berubah, image private tetap terpisah, branch `datascrip` tidak disentuh.
