# Pengujian independen jawaban NAV2015 — source sintetis baru v3

**Tanggal:** 31 Desember 2026  
**Branch:** `aq-universal-p0-p2-20261221`  
**Workflow:** [#52917928687](https://github.com/ayabenz/nav2015-agent/actions/runs/52917928687) — **SUCCESS**  
**Artifact:** [hasil dua versi, per pertanyaan](https://github.com/ayabenz/nav2015-agent/actions/runs/52917928687/artifacts/18310668078)

## Batas eksperimen / pemisahan gold

- Sebelum run, 12 original synthetic C/AL caller/callee pairs baru dari **8 domain** disegel dalam `scripts/workflows/aq_sealed_source_holdout_v3.py`. Initial seal commit `df9b8793e4d4a03d136de7f85edfe50a485abec6`.
- Model kandidat Gemini (`gemini-3.5-flash-lite`) memanggil **MCP stdio nyata** untuk membaca caller, callee, dan menjelaskan origin, call guard, formal parameter `VAR`, error guard, assignment callee, dan ketidakpastian runtime. Model **tidak menerima expected answers**.
- Independent deterministic oracle dibangun dari fixture original-source sintetis **sebelum panggilan model**; skor dihitung terpisah menggunakan pencocokan canonical enam field. Tidak ada question→answer hardcode dalam MCP.
- Baseline: source commit **immutable yang dipakai image staging** `c3785a7d1acce6b676da0efcd4823f17c3ebbca6`, dengan source/soal/gold/model/runner yang sama. Candidate: commit `2990a06923bcfbbf8ef5d698cca21fce32f8d04b`.
- Model eksternal hanya diberi source sintetis, **tidak** diberi original Datascrip source, SQLite atau secrets NAV.
- Gold deterministik **bukan human-reviewed independent expected answer**. Setelah satu run selesai, v3 **telah terpapar** dan tidak boleh dihitung lagi sebagai untouched pertanyaan baru.

## Hasil aktual

| Metrik | Candidate baru | Baseline staging |
|---|---:|---:|
| Jumlah pertanyaan | 12 | 12 |
| Domain | 8 | 8 |
| Jawaban sepenuhnya benar | **12/12 (100%)** | **12/12 (100%)** |
| Fakta benar | **72/72 (100%)** | **72/72 (100%)** |
| Investigator membaca caller+callee | **12/12** | **12/12** |
| Tahap compile dan independent scoring gate | **33 tests passed** | **33 tests passed** (shared gate) |
| Pernyataan runtime source-only | Tidak diklaim runtime executed | Tidak diklaim runtime executed |

Sumber ringkas adalah log workflow #52917928687 yang mencatat setiap `AQ_SEALED_CASE` untuk dua versi (12 completed dan 6/6 facts masing-masing); artifact menyimpan detail per question, source-attestation, retry dan error status.

## Interpretasi ketat

**Verified:** Pada 12 kasus **sintetis baru** yang diuji dengan pembanding deterministik terpisah, tidak ditemukan kesalahan atau penurunan kualitas answer versus baseline source staging. Semua 12 model path membaca dua procedure.

**Not demonstrated:** Tidak ada kenaikan skor versus baseline (keduanya 100%); tidak boleh mengklaim perubahan terbaru menyebabkan generalization gain. Template program sintetik masih satu kelas struktur caller/callee, tidak mewakili seluruh CFG/Option/CASE/loop/dynamic CALL/VAR transitive atau kompleksitas proses NAV nyata. Dua run model tidak sepenuhnya deterministik.

**Real Datascrip independent semantic answer quality: NOT MEASURED.** Bank 40 pertanyaan asli yang digunakan untuk uji discovery belum memiliki expected answers yang ditinjau oleh reviewer independen. Selain itu bank tersebut sudah dibuka dalam diagnosis retrieval sehingga **tidak lagi untouched**. Uji 40Q [#52913140330](https://github.com/ayabenz/nav2015-agent/actions/runs/52913140330) hanya mengukur kandidat retrieval 40/40 dan handoff 39/40, **bukan** ketepatan jawaban.

## Status acceptance dan keamanan

- **Technical independent synthetic answer evaluation: VERIFIED** pada 12/12.
- **Regression versus immutable staging: VERIFIED** pada 12/12.
- **Full independent business answer quality on real NAV: PARTIAL / NOT ACCEPTED**.
- Tidak ada deployment Railway baru, image GHCR baru, perubahan source privat, OAuth, production atau branch `datascrip`.

### Next generalization gate

Untuk acceptance real NAV, diperlukan set pertanyaan baru yang belum diperlihatkan, jawaban pembanding yang disusun/review secara independen dari original source dan SHA, lalu investigasi model yang tidak menerima expected answers. Periksa judgement sebab-akibat, abstention, completeness dan unsupported claims; pertahankan data asli hanya pada trusted runtime dan jangan kirim source privat ke Gemini.
