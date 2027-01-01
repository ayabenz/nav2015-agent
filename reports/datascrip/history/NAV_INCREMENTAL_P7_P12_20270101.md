## Final 2027-01-01 original-source P12 verification

[Run #53100999064](https://github.com/ayabenz/nav2015-agent/actions/runs/53100999064) **SUCCESS**, 72 focused tests (28 source history +22 universal/source impact +18 private store +4 runtime), four real MCP stdio tools, private S3 source SHA readback, `storage_reused=true`, cleanup `reclaim_bytes=0`, no new active historical SQLite generation.

Original ZIP `datascrip.zip` 4.696 object NAV; one ephemeral synthetic modification was injected into a source-discovered procedure comment; exactly **1 new object version**, **1 changed object** and **1 affected object**. Previous baseline strategy had 4.166 affected objects from the same type of change, so generalized lexical/source-change filtering reduced unnecessary invalidation by **4.165 objects** in this *comment-only* scenario. This does **not** imply a comparable reduction for actual executable changes, which still use conservative full dependency closure. Synthetic source and SQLite clone never published, tracked `datascrip.zip` unchanged; Railway production untouched.

Full-source P7/P8 correctness verified in #53099394161. P9/P10/P11 opt-in verifier and selective planner tested, but actual canonical producer wiring/independent test-coverage provenance and new user ZIP remain incomplete. **P7/P8 VERIFIED; P9/P10/P11 PARTIAL; P12 synthetic original-source verified, real user ZIP E2E open; overall PARTIAL / NOT ACCEPTED.**

---

## 2027-01-01 — Hasil terukur pada seluruh original NAV source dan root cause P12

**P7–P8 source-backed producer parity VERIFIED (scoped)** — [workflow #53099394161](https://github.com/ayabenz/nav2015-agent/actions/runs/53099394161) SUCCESS; artifact `nav-original-source-p7p8-parity-53099394161` SHA-256 ZIP artifact `ddcbb7f6bcf70de651d24d18da6e9171f86612b82624ded4b0e735f40bee6e21`.
Kedua parser/analyzer menggunakan ZIP source SHA `d448bdcbd167f8fbd906f1e4823d2ed7cf6ee42757f75b18be7f186f82005e86`, original depgraph SHA `ec2133579b21e3153974d202c17f96d45b775c8b51733967a5555ac19d4c54d6`, 4.696 object, verified exact canonical JSON output legacy == opt-in cold == opt-in warm:

| Tahap | Legacy seconds | Unit cold seconds | Unit warm seconds | Full-result SHA-256 |
|---|---:|---:|---:|---|
| Extended Validation | 34.654 | 228.147 | 7.308 | `dc4631e2b9002ef49cfe82bc1707e13f24d2fb410df3870af46b9bcb68078631` |
| Global Analysis | 32.678 | 314.602 | 10.587 | `a643bd10a582444c70df3d3c022075c5c0d63adfcf7ca4fcc72839f23e91da7c` |

Extended menyamai 11.035 typed variable calls, 1.505 dynamic run targets, 4.157 triggers, 21 job queue evidence. Global menyamai 25.114 entrypoints, 703 bodies dan seluruh hasil extended. **Cold run 6.6×/9.6× lebih lambat dari legacy: JANGAN aktifkan unit-cache sebagai default tanpa optimasi cold; warm cache 4.7×/3.1× lebih cepat.** Hasil identik tidak membuktikan peningkatan akurasi semantic answer karena generator pembanding masih producer legacy, bukan expected answer NAV independen.

**P12 original-source trial #53100383298 SUCCESS:** simulasi transient terhadap original ZIP menambah **1 object source version** dan tepat **1 changed object**, tidak mengupload ZIP simulasi atau merubah current MCP. Hasil awal transitive graph affected objects **4.166** untuk satu perubahan komentar; ini secara teknis aman tetapi boros. Akar masalah umum: dependency closure diterapkan tanpa membedakan edit executable vs non-executable.

Perbaikan generik: `incremental_pipeline.py` mengklasifikasi perubahan lexical C/AL (`lexical_tokens(...,strip_braces=False)`) dengan original SHA evidence, `impact_plan.py` menahan propagasi lintas object hanya jika source syntax token tetap identik (whitespace / `//` comments), tetapi selalu mewajibkan changed object diindeks ulang. `knowledge_delta.py` dapat reuse artifact object lain jika source/graph/analyzer identik dan masing-masing artifact SHA cocok. Perubahan literal string, field, procedure atau executable tetap memakai reverse dependency graph. Tidak ada special-case object, process, WMS atau question mapping.

[Focused #53100906100](https://github.com/ayabenz/nav2015-agent/actions/runs/53100906100) SUCCESS 53 tests (18+22+3+2+3+3+2), termasuk comment-only no propagation dan string-literal changes retain propagation. [Original source retest #53100999064](https://github.com/ayabenz/nav2015-agent/actions/runs/53100999064) dijalankan untuk memverifikasi affected objects turun menjadi 1 pada source asli, result harus diperiksa di log sebelum acceptance.

**Acceptance masih PARTIAL**: opt-in cold regression belum diatasi; P9–P11 live canonical producer/promotion wiring belum lengkap; real ZIP baru dari pengguna belum tersedia; untouched new-question accuracy dan authenticated remote Railway staged E2E belum diuji. Production, `datascrip`, OAuth, GHCR tidak berubah; Gemini/Vertex tidak digunakan; no full Hardened rebuild.

---

# NAV2015 MCP — P7–P12 incremental producer & evidence acceptance (1 Januari 2027)

**Keseluruhan: PARTIAL / NOT ACCEPTED sampai semua gerbang benar-benar terbukti.**

## P7 — Extended Validation original-source parity
- `scripts/workflows/verify_incremental_producer_parity.py`: tiga output source-backed dibandingkan secara exact canonical JSON, bukan jumlah record: metode legacy, cache unit cold, cache unit warm.
- Source ZIP dan depgraph byte hash harus cocok dengan `data/depgraph/datascrip/depgraph_manifest.json`; perbedaan digagalkan.
- [GitHub Actions #53099394161](https://github.com/ayabenz/nav2015-agent/actions/runs/53099394161): tahap P7 **SUCCESS** pada original source, P8 menyusul sesuai urutan pada workflow yang sama. Laporan waktu dan SHA dari artifact baru dianggap final setelah run berakhir.

## P8 — Global Analysis original-source parity
- Metode legacy, unit-cold, unit-warm dipanggil menggunakan archive, depgraph dan source fingerprint identik.
- Dibandingkan `source_entrypoints`, `entrypoint_bodies`, seluruh `extended_entrypoints`, termasuk publisher/subscriber setelah relink antar shard. Metadata durasi eksekusi tidak ikut dibandingkan.
- [Workflow #53099394161](https://github.com/ayabenz/nav2015-agent/actions/runs/53099394161) merupakan satu jalur P7→P8; P8 belum boleh dianggap passed sebelum hasil aktual tersedia.

## P9 — Stage Knowledge selective reconciliation
- `src/nav_history/knowledge_delta.py`: optional SHA-pinned `nav-dependency-completeness-v1` attestation untuk reuse bagian yang **tidak terdampak** setelah perubahan source.
- Receipt harus mengikat impact SHA, kedua graph SHA, analyzer fingerprint, complete object inventory, dan unresolved=0. Semua perubahan yang tidak memiliki attestation wajib menggunakan fresh verified receipts, bukan diam-diam memakai evidence lama.
- Semua staged generation tetap `activation_authorized=false`; belum menggunakan cache produksi.

## P10 — NAV Test impact selection
- `scripts/select_nav_test_batch.py --source-impact ...`: membaca original snapshot + old/current graph; `src/nav_history/test_impact.py` mengharuskan external SHA-pinned complete test coverage receipt.
- Tanpa source coverage yang terverifikasi, tetap menguji seluruh daftar test yang secara eksplisit dipilih. Tidak ada hardcode object/procedure/kasus NAV.
- Tetap opt-in dan belum dipakai selector canonical karena independent coverage catalog belum tersedia.

## P11 — Source History ke Current MCP verification gate
- `scripts/workflows/verify_nav_incremental_generation.py` memeriksa history DB/snapshot/graph, ketiga full stage receipts, dan lengkapnya role evidence (native, semantic, dependency dan sebagainya) melalui SHA.
- `scripts/workflows/build_knowledge_generation.py --incremental-gate-config` telah dibuat opsional sebelum staging; tidak memodifikasi active pointer.
- Tidak ada automatic current MCP publish/promotion; versi ZIP pengguna selanjutnya belum tersedia.

## P12 — Synthetic end-to-end source revision
- `tests/test_nav_p12_incremental_e2e.py`: dua ZIP sintetis dengan modification/addition/deletion dari source fixture, reverse dependency, seleksi unit, pembentukan inactive evidence; expected answers berupa operasi yang ditentukan fixture secara independen.
- `scripts/workflows/verify_nav_original_zip_delta.py`: membuat perubahan komentar pada **procedure yang ditemukan secara otomatis dari original ZIP** dalam TemporaryDirectory, menggunakan copy SQLite privat, tidak memodifikasi ZIP Git maupun pointer Railway. Mengukur pertambahan object version dan source impact manifest generik; mengharuskan tepat satu revisi.
- [Focused #53099933959](https://github.com/ayabenz/nav2015-agent/actions/runs/53099933959) SUCCESS 51 tests setelah perbaikan normalisasi identity.
- [Focused #53100132534](https://github.com/ayabenz/nav2015-agent/actions/runs/53100132534) SUCCESS 51 tests, termasuk CLI NAV Test dan P11 config/CLI.
- [Private original-source #53100383298](https://github.com/ayabenz/nav2015-agent/actions/runs/53100383298) adalah gerbang percobaan ZIP original; status tunggu hasil CI aktual sebelum klaim.

## Isolasi dan acceptance
- Tidak menggunakan Gemini/Vertex AI berbayar; full Hardened tidak dibangun; `datascrip` tidak diubah; Railway production/OAuth/GHCR tidak diubah.
- Mode `verified-unit` hanya manual opt-in di branch feature, `legacy` tetap default; experimental caches/artifacts tidak boleh menyamar sebagai canonical, dan experiment tidak boleh memicu Hardened.
- Full semantic answer correctness pada pertanyaan unseen, authenticated remote Railway staging, original user-uploaded second ZIP, dan end-to-end Native/semantic/graph generation belum terbukti.
- Keputusan keseluruhan: **PARTIAL / NOT ACCEPTED** sampai semua approval gate lengkap.
