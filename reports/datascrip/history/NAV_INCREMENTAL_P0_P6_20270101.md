## 2027-01-01 — Checkpoint tambahan: produser manual opt-in + safety isolation

**P1 Extended / P2 Global sekarang dihubungkan ke workflow asli pada branch feature** sebagai opsi manual `unit_cache_mode=verified-unit` (nama mode mengacu verifikasi SHA unit, **bukan** semantic acceptance). Default tetap `legacy`, tidak ada jalur production yang diaktifkan. Perbaikan keamanan: eksperimen tidak membaca/menyimpan canonical producer-result cache; menggunakan namespace unit cache terpisah; artifact eksperimen diberi nama berbeda; Extended opt-in tidak dispatch Global; Global opt-in tidak melakukan branch checkpoint mutation ataupun dispatch Hardened. Cache eksperimen disimpan hanya setelah validasi output.

**Bug umum yang dikoreksi:** source identik dan analyzer fingerprint cocok tidak cukup untuk reuse jika old/new dependency graph tidak terverifikasi byte-identik. `incremental_pipeline.py` kini mengharuskan old/current graph SHA sama untuk `reuse_verified`; graph hilang atau berubah menyebabkan `revalidate_all`.  Legacy shard cache tidak boleh mem-bypass unit extraction saat mode eksperimen aktif.

**Bukti GitHub Actions:**
- [#53096410630](https://github.com/ayabenz/nav2015-agent/actions/runs/53096410630) SUCCESS: parity producer lama vs opt-in pada 6 original-format NAV fixture objects, cold/warm dan perubahan satu object, 2 parity tests.
- [#53096559967](https://github.com/ayabenz/nav2015-agent/actions/runs/53096559967) SUCCESS: parity Global `EventPublisher`/`EventSubscriber` lintas object serta workflow defaults, 46 focused tests.
- [#53096791037](https://github.com/ayabenz/nav2015-agent/actions/runs/53096791037) SUCCESS: canonical artifact/cache isolation dan larangan downstream dispatch pada eksperimen, 46 tests.
- [#53096912901](https://github.com/ayabenz/nav2015-agent/actions/runs/53096912901) SUCCESS: parsing YAML asli kedua workflow, cross-object parity Extended + Global, source-impact/Private S3, 46 tests (18+18+2+3+3+2).
- [#53096699894](https://github.com/ayabenz/nav2015-agent/actions/runs/53096699894) SUCCESS: original NAV 4.696 object source history + manifest check, 68 tests (28+18+18+4), 4 MCP stdio tools, SHA readback, `storage_reused=true`, retensi 0 byte, tidak ada SQLite baru karena ZIP tetap identik.

**Batas yang masih OPEN:** output old-vs-unit parity baru teruji fixture kecil dan cross-object event, belum seluruh 4.696 object dengan original production depgraph. Manual staging E2E producer Extended→Global→Stage Knowledge bukan bukti selesai; P3/P4/P5 shared gate belum dihubungkan langsung ke producer canonical. Source ZIP baru belum tersedia untuk memvalidasi real perubahan source. Tidak ada independent real-source question/answer benchmark. **P0–P6 keseluruhan tetap PARTIAL / NOT ACCEPTED.** `datascrip`/Railway production/OAuth/current MCP tidak disentuh, full Hardened rebuild dan Gemini/Vertex API tidak dijalankan.

---

## Verifikasi akhir terhadap original source — 1 Januari 2027

[Workflow #53095827993](https://github.com/ayabenz/nav2015-agent/actions/runs/53095827993)
**SUCCESS**, 67 tes terpilih (28 source history, 17 universal P0–P5,
18 private storage, 4 runtime). Source History berisi original NAV
4.696 object baseline; universal impact manifest SHA dan lima stage consumer
fail-closed lulus; semua empat tool MCP stdio berjalan pada hasil private S3
readback. `storage_reused=true`; `delete_keys=[]`,
`reclaim_bytes=0`; total history staging tetap 390.512.640 byte.
Tidak ada generation baru saat ZIP tidak berubah. Tidak ada panggilan Gemini
atau Vertex AI.

**Acceptance boundary:** P1/P2 cache unit-level masih feature-gated,
belum lolos full source cold-vs-incremental output parity/performance,
sedangkan P3/P4/P5 baru provider-agnostic consumer/generation gate dan belum
di-wire ke producer pipeline lama. P6 full independent correctness serta
real post-baseline ZIP update belum dilakukan. **P0–P6 overall PARTIAL /
NOT ACCEPTED; tidak boleh promote production atau mengaktifkan auto rebuild.**

---

## Checkpoint final — 1 Januari 2027 (scoped implementation, not full acceptance)

**[Focused CI #53095734390](https://github.com/ayabenz/nav2015-agent/actions/runs/53095734390): SUCCESS**, 40 tes terpilih (18 storage, 17 universal impact/knowledge/current/test selection, 2 Extended cache, 3 Global cache), private bucket read-only. Tidak ada Gemini/Vertex AI atau full Hardened rebuild.

| P | Pekerjaan kode | Status penerapan |
|---|---|---|
| P0 | SHA source per object, ancestor snapshot, old/new depgraph fingerprints, impact manifest deterministik, verifikasi ulang dan invalidasi saat evidence tidak lengkap | IMPLEMENTED, staging verified |
| P1 | `scripts/validate_extended_entrypoints.py`: unit-cache per object, hash source + graph lengkap + shared catalogs + validator/analyzer, readback checks | IMPLEMENTED opt-in `NAV_EXTENDED_UNIT_CACHE=1`, **belum diaktifkan pada production** dan semantic parity full belum lulus |
| P2 | `src/nav_ai/analysis/global_analysis_parallel.py`: opt-in unit-cache untuk source/body/extended evidence berdasarkan graph/catalog/analyzer/source SHA, tetap menggunakan final global relink | IMPLEMENTED opt-in `NAV_GLOBAL_UNIT_CACHE=1` dengan `NAV_GLOBAL_UNIT_CACHE_DIR`, **belum diaktifkan**; full-source output parity & performance OPEN |
| P3 | `src/nav_history/knowledge_delta.py`: verifikasi seluruh unit SHA dan source generation, no-change reuse; source changes tanpa complete dependency evidence wajib fresh receipt semua unit, candidate manifest immutable, **tidak mengaktifkan pointer** | IMPLEMENTED as offline gate, live Stage Knowledge wiring OPEN |
| P4 | `src/nav_history/test_impact.py`: source-to-test dependency selection memerlukan coverage receipt lengkap dan SHA eksternal yang sudah diautentikasi; tanpa bukti semua test eksplisit dipilih | IMPLEMENTED as safe selector, production coverage producer & NAV Test wiring OPEN |
| P5 | `src/nav_history/current_generation_gate.py`: memvalidasi seluruh Extended/Global/Knowledge unit receipts dan semua artifact current evidence berdasarkan SHA+source+analyzer, hasil candidate non-active | IMPLEMENTED offline gate, current Native/semantic/graph publisher dan Railway activation OPEN |
| P6 | Ketepatan per-objek dan source/S3/manifests fail-closed, cache hit/miss, mutation/ancestry, original byte SHA, knowledge/source generation consistency | 40 scoped regression PASS; independent full-vs-incremental semantic output, real ZIP update dan throughput belum diukur |

**P1 dan P2 tetap opt-in** demi tidak menurunkan kemampuan yang telah terverifikasi.
Keberhasilan unit test bukan bukti kesetaraan output NAV full corpus.
Source validasi belum berubah: 4.696 object baseline, satu snapshot, tidak ada ZIP baru.
Tidak ada promosi ke `datascrip`, Railway HTTP staging/production, OAuth, image, atau current evidence. Stage P0–P6 keseluruhan **PARTIAL / NOT ACCEPTED**.

---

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
