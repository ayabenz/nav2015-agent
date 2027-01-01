# NAV2015 MCP — Universal Incremental Pipeline P0–P6 (1 Januari 2027)

**Status keseluruhan: PARTIAL / NOT ACCEPTED.** P0 dan mesin perencanaan reuse
source-backed sudah diimplementasikan serta diuji. Implementasi producer
per-object di Extended Validation / Global Analysis / Stage Knowledge, pemilihan
NAV Test berdasarkan dependency test aktual, pembaruan seluruh current evidence,
dan acceptance hasil baru vs referensi independen belum selesai. Dilarang
mengklaim pipeline P0–P6 telah selesai end-to-end.

## Temuan audit pipeline aktual

- NAV Test (`.github/workflows/python-tests.yml`): selector test berdasarkan
  scope/perubahan file tersedia, belum berdasarkan mapping lengkap object C/AL
  ke test. Runtime cache tidak membuktikan selective semantic testing.
- Extended Validation (`nav-extended-entrypoint-validation.yml`): full result
  cache v9 berdasarkan source/analyzer/graph/validator; cache ekstraksi shard
  dipakai ketika result cache miss, tetapi repartition/context change masih
  dapat menyebabkan ekstraksi ulang luas.
- Global Analysis (`datascrip-global-analysis.yml`): verified cache dengan
  global fingerprint, tetapi source-changing cache miss tetap membangun
  ulang global analysis luas.
- Hardened Stage Knowledge:
  reuse immutable Incremental indexes dan verified Aggregate sudah ada,
  tetapi unit-level delta merge current knowledge belum terbukti.
- ZIP History staging: satu baseline 4.696 object; tidak ada ZIP baru.
  Source-to-current-MCP automatic evidence promotion belum terintegrasi.

## Implementasi yang telah dilakukan

**P0 — Universal Change Impact Manifest: IMPLEMENTED / SCOPED VERIFIED.**
`src/nav_history/incremental_pipeline.py` membaca immutable snapshot mappings
dan original source dari SQLite, memverifikasi SHA-256 tiap source object serta
SQLite integrity, ancestry Git, old/new graph SHA, dan analyzer fingerprints.
Menurunkan object addition/modification/deletion dan conservative reverse
dependency closure dari kedua graph. Merilis checksum canonical manifest.
Graph tidak ada/invalid atau analyzer tidak kompatibel -> `revalidate_all`.
Tidak mengasumsikan static graph = runtime effects.

**P1–P3 — Shared reuse preflight: IMPLEMENTED AS PLANNER / NOT LIVE PRODUCER.**
`src/nav_history/stage_reuse.py` memverifikasi original-source SHA, analyzer
fingerprint, manifest digest, file checksum, path containment dan batas ukuran.
Menerbitkan reusable/rebuild candidates untuk Extended Validation, Global
Analysis dan Hardened Stage Knowledge. Kandidat selective tidak mengizinkan
stage skip penuh; `requires_global_attestation=true`,
`activation_permitted=false`. Producer lama **belum mengonsumsi** unit plan
untuk memperbarui hanya bagian yang berubah, jadi belum ada klaim speedup.

**P4 — NAV Test: PLANNER ONLY.**
Impact manifest memuat kebijakan `nav_test`; test-source coverage mapping
terverifikasi belum ada. Jangan lewati test berdasarkan object ID atau
keyword tanpa independent test-coverage evidence.

**P5 — Source History → current MCP: PARTIAL.**
History staging workflow sekarang membangun dan memverifikasi manifest dari
original SQLite; menguji seluruh lima stage consumer tanpa historical receipts
(semua wajib reprocess). Tidak ada current Native/semantic/graph generation
baru atau Railway HTTP promotion.

**P6 — Focused regressions: SCOPED VERIFIED.**
`tests/test_nav_universal_pipeline.py` mencakup no-change reuse, complete
old/new graph closure, missing graph, analyzer mismatch, path traversal,
artifact corruption, manifest tampering, reversed ancestry, graph digest
mutation, and original source SHA tampering. Semua tests dipilih secara eksplisit
tanpa full NAV test suite atau rebuild Hardened.

## CI dan data aktual

- [Staging integration #53094829228](https://github.com/ayabenz/nav2015-agent/actions/runs/53094829228):
  **SUCCESS**, original NAV baseline manifest built + verified, private
  SQLite readback, four MCP stdio tools, retensi.
- [Staging integration #53095024561](https://github.com/ayabenz/nav2015-agent/actions/runs/53095024561):
  **SUCCESS**, checks all five consumer stages fail-closed without receipts,
  source/SQLite/MCP/S3 integrity.
- [Read-only focused #53095195639](https://github.com/ayabenz/nav2015-agent/actions/runs/53095195639):
  **SUCCESS**, 18 private-storage + 13 universal pipeline tests, private bucket
  read-only. Tidak ada upload Source ZIP ke bucket pada run ini.
- Tidak menggunakan Gemini/Vertex AI, tidak mengubah branch `datascrip`,
  Railway production, OAuth maupun private GHCR.

## Acceptance yang belum terbukti

1. Per-object/per-procedure producer output nyata dari Extended Validation dan
   Global Analysis dapat dibandingkan terhadap full reference secara independen.
2. Transitive dynamic dependencies, Record VAR lineage dan perubahan shared
   catalog harus tercakup atau otomatis membatalkan selective reuse.
3. Stage Knowledge dapat menggabungkan delta evidence dan memverifikasi seluruh
   current generation tanpa kehilangan Native SQLite, depgraph, semantic FTS
   atau provenance.
4. NAV Test memilih test berdasarkan coverage/impact aktual, bukan asumsi.
5. ZIP versi pasca-baseline belum tersedia; multi-version updates dan runtime
   Railway authenticated HTTP belum bisa diterima.
6. Tidak ada pengukuran akurasi jawaban NAV baru dengan expected answers
   independen dan batas threshold yang disepakati sebelum evaluasi.

**Keputusan:** jangan aktifkan otomatis source-to-production, jangan promote
ke `datascrip`, jangan klaim P0–P6 COMPLETE. Prioritas lanjutan: producer
unit-level incremental di Extended Validation → Global Analysis → Knowledge
reconciliation, lalu test-source impact selection, full source-current
activation, dan independent paired verification.
