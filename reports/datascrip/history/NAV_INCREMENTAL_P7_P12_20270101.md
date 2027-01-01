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
