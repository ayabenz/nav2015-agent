# Pengujian Gemini → MCP staging asli dan coverage evidence source — 30 Desember 2026

## Status dan batas
**VERIFIED untuk konektivitas Gemini, authenticated MCP tools, interoperabilitas dua tool, dan audit source-backed pada empat pertanyaan development. Answer Quality: PARTIAL / NOT ACCEPTED.**

Tidak mengirim source Datascrip, SQLite, source excerpts, path internal, SHA-256 source, atau nama object hasil retrieval ke Google. Script memberikan Gemini hanya boolean status dan jumlah hasil MCP. Original source tetap diproses oleh staging MCP dan GitHub runner. Tidak ada deployment/promotion dan tidak mengubah `datascrip`.

## Konfigurasi dan provenance
- Branch: `aq-universal-p0-p2-20261221`.
- Run validasi akhir: [#52796272685](https://github.com/ayabenz/nav2015-agent/actions/runs/52796272685).
- Commit yang diuji: `ab176256e9d0c919e21e8c45fc2697e8f2f2036b`.
- Artifact: [Gemini & source coverage receipts](https://github.com/ayabenz/nav2015-agent/actions/runs/52796272685/artifacts/18260147008).
- Scoped tests: **10 passed / 0 failed**.
- Gemini melakukan **2 pemanggilan nyata** pada MCP staging authenticated via `tools/list` dan `tools/call`. Metadata privasi hanya mengembalikan status dan hitungan; jawaban bisnis **tidak** dinilai.
- Root cause kegagalan workflow #52796167893: string literal `\\n` masuk ke field YAML artifact path. Sudah diperbaiki; run berikutnya sukses.

## Audit source original di runner — development, bukan holdout
Pertanyaan tidak menyebut object ID dan meliputi empat domain. `retrieve_nav_source_body_evidence` menemukan masing-masing 3 hits dan semua hits melaporkan `source_line_independently_attested=true`. Satu procedure pertama yang memiliki `next_tool_arguments` selanjutnya diverifikasi dengan `analyze_nav_procedure_conditions`. Hasil:

| Domain | Original source hits (maksimal 3) | Attested source hits | CFG |
|---|---:|---:|---|
| Sales | 3 | 3 | node CFG tersedia |
| Purchase | 3 | 3 | node CFG tersedia |
| Inventory | 3 | 3 | node CFG tersedia |
| Finance | 3 | 3 | node CFG tersedia |

Cakupan pada pertanyaan dan budget ini: **12/12 returned hits source-attested**, **4/4 selected procedure mempunyai node CFG**. Tidak ada bukti exhaustive recall, hubungan sebab-akibat benar, atau bahwa jawaban AI lengkap.

## Yang masih belum diuji
- Gemini **belum menerima evidence konten NAV asli**, sehingga belum bisa menyusun penjelasan bisnis source-backed NAV berdasarkan hasil audit ini.
- Tidak ada expected answers independen, A/B baseline vs P0–P8, untouched holdout, atau semantic/causal correctness score.
- Pengujian di atas adalah **development diagnostics** dan tidak boleh dihitung sebagai bukti generalisasi.
- Status keseluruhan AQ tetap **PARTIAL / NOT ACCEPTED**.

## Next acceptance gates
1. Konfigurasi penanganan evidence sensitif yang disetujui bila Gemini kelak perlu membaca source privat, atau jalankan evaluasi semantik sepenuhnya lokal tanpa mengirim source.
2. Pisahkan evaluator sumber original dengan model yang menjawab. Tetapkan gold independen sebelum menjalankan jawaban kandidat.
3. Bandingkan versi MCP dengan dataset/snapshot identik dan free-form AI tool investigation. Gunakan untouched holdout lintas domain dengan thresholds yang ditetapkan sebelumnya.
