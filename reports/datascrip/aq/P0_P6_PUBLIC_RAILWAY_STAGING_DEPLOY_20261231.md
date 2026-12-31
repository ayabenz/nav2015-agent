# Deploy P0–P6 Public MCP ke Railway staging — 31 Desember 2026

## Identitas deployment

- **Lingkungan:** Railway staging; **bukan production**.
- **Service:** `nav2015-agent`.
- **Domain:** https://nav2015-agent-staging.up.railway.app/
- **Deployment ID:** `3d46e5c4-14b2-4289-9786-8639381e6543`; **SUCCESS**.
- **Immutable image:** `ghcr.io/ayabenz/nav2015-agent-mcp-public@sha256:eb7da2f8dd11e386f04f0d08ce462cec3b468f55bd9449d04062c7f3c10bf6b6`.
- **GitHub image build:** [#52876903887](https://github.com/ayabenz/nav2015-agent/actions/runs/52876903887), source commit `cdbe441f52d64578a73a40e2a397802e8a139342`. GHCR package visibility `public`.
- **Perubahan Railway:** hanya `service.source.image`. Volume, bucket privat, OAuth, environment variables, domain dan production **tidak diubah**.
- **Status akhir Railway:** online, satu replica running, nol crashed, nol warnings, nol critical errors.

## Pengujian dan source confidentiality

- **Source-free image:** `tests/test_public_mcp_source_free.py` **8 passed**, context `SOURCE_FREE_CONTEXT_VERIFIED`, tidak berisi Datascrip original source, Native SQLite, ZIP atau BPR. Encoder ONNX numerically verified (cosine `0.988843`) dan mampu berjalan pada RAM 512 MiB.
- **Ukuran image:** `640812747` bytes, uncompressed.
- **Fail closed:** tanpa private evidence, startup mengembalikan `PRIVATE_EVIDENCE_NOT_READY`, bukan jalan memakai data fiktif.
- **Authenticated Gemini staging smoke:** [#52877483667](https://github.com/ayabenz/nav2015-agent/actions/runs/52877483667) **SUCCESS**: 10 scoped tests, 2 genuine Gemini-to-MCP tool calls, tanpa mengirim original source Datascrip ke Gemini; empat domain development (Sales/Purchase/Inventory/Finance), 12/12 source-attested hits dan 4/4 CFG.
- **Dynamic RUN & Record field original source:** [#52877518369](https://github.com/ayabenz/nav2015-agent/actions/runs/52877518369) **SUCCESS**: 7 scoped tests, satu source object ditemukan secara generik, candidate dynamic dispatch memiliki original Table Record field origin, `runtime_verified=false`, tidak ada klaim eksekusi. Ini mengatasi kegagalan pemeriksaan origin yang terjadi pada image lama dalam cakupan uji ini.

## Non-regression dari sebelum build

- [#52875835285](https://github.com/ayabenz/nav2015-agent/actions/runs/52875835285): **150 scoped regressions passed** dan perbandingan dengan kode image sebelumnya `9fbb45f496c519745dfe8b221c3444cfaae250db`: 19/19 field lama dan nilainya terjaga dalam dua kasus source.
- [#52876057327](https://github.com/ayabenz/nav2015-agent/actions/runs/52876057327): **4 tests passed** pada Gemini + actual local MCP stdio, model memanggil 3 tools dan memeriksa dua procedure C/AL sintetis.

## Batasan penerimaan

Status **Railway staging deployment = VERIFIED / ONLINE**; P0 original-source dynamic dispatch dengan Record field source pada sampel staging = VERIFIED.

Status **Answer Quality keseluruhan = PARTIAL / NOT ACCEPTED**: belum ada independently expected, untouched-holdout, cross-domain semantic answer correctness serta benchmark performa A/B yang membuktikan non-regression semantik umum. Tidak ada klaim sukses production/semantic accuracy atas dasar smoke CI.
