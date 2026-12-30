# Pengujian awal Gemini API untuk pengembangan NAV2015 (30 Desember 2026)

**Hasil: SUCCESS untuk koneksi/provider function calling sintetis. Kualitas jawaban NAV asli: NOT MEASURED.**

## Implementasi
- `scripts/workflows/gemini_mcp_synthetic_smoke.py`: Gemini `generateContent` berbasis REST dan `functionCall`/`functionResponse` secara iteratif dengan anggaran maksimum 6 putaran; argumen divalidasi; panggilan tool ditentukan model, bukan urutan tetap.
- Dua tool fixture menggunakan nama `search_nav_source_symbols` dan `read_nav_procedure_cal_source`; keduanya **adapter sintetis, bukan panggilan ke server MCP real**.
- Jawaban yang diharapkan: kode fixture NAV tidak mengizinkan Quantity nol, dengan status runtime tidak diketahui.
- `tests/test_gemini_mcp_synthetic_smoke.py`: 3 tes offline lulus, termasuk secret fail-closed, provenance sintetis, dan dua giliran function calling.
- Hanya original source sintetis yang dikirim ke Google. **Tidak ada source Datascrip, SQLite, atau token OAuth yang dikirim ke Gemini**.
- GitHub Actions secret `GEMINI_API_KEY` hanya digunakan sebagai environment variabel workflow; nilai tidak dicatat dalam logs maupun artifact.

## Riwayat workflow
- [#52794725519](https://github.com/ayabenz/nav2015-agent/actions/runs/52794725519): offline 3/3; Gemini API gagal dengan timeout 50 detik pada model awal.
- [#52795093540](https://github.com/ayabenz/nav2015-agent/actions/runs/52795093540): metadata `gemini-3.5-flash-lite` dapat diakses dan mendukung `generateContent`; permintaan generation HTTP 503, bukan error API key lokal.
- [#52795263800](https://github.com/ayabenz/nav2015-agent/actions/runs/52795263800): SUCCESS. Metadata tersedia; 3 offline tests passed; Gemini melakukan 2 tool calls; validasi jawaban sintetis `passed=True`. Artifact: https://github.com/ayabenz/nav2015-agent/actions/runs/52795263800/artifacts/18257849895
- Perlakuan 503: retry terbatas hanya untuk status sementara 429/503, tanpa retry tanpa batas.

## Batas penafsiran
Pengujian ini membuktikan kesiapan awal autentikasi/API Gemini, tool argument + response loop, dan analisis source **sintetis**. Ini **bukan** evidence bahwa tool MCP yang nyata tersedia atau bahwa ketepatan penalaran NAV meningkat. Belum ada evaluasi semantik atas source Datascrip, A/B MCP baseline-vs-P0–P8, ataupun untouched holdout dengan jawaban pembanding independen.

## Langkah teknis berikutnya
Untuk menguji MCP asli, diperlukan client MCP authenticated pada staging/private test environment, versi source/SQLite yang identik, batas evidence yang boleh dikirim ke API eksternal, pertanyaan eksplorasi, serta expected answers independen yang ditetapkan sebelum menilai jawaban. **Tidak ada promotion production / Hardened rebuild / perubahan branch datascrip.**
