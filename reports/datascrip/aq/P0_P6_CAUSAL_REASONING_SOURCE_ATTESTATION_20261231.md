# Perbaikan penalaran lintas procedure dengan bukti original source

**Tanggal:** 31 Desember 2026  
**Repository:** `ayabenz/nav2015-agent`  
**Branch kerja:** `aq-universal-p0-p2-20261221`  
**Status teknis:** FOCUSED VERIFIED, real Gemini MCP development & sealed synthetic holdout evaluated  
**Status Answer Quality NAV Datascrip:** **PARTIAL / NOT ACCEPTED**

## Root cause dan kegagalan umum

Analisis [#52881806307](https://github.com/ayabenz/nav2015-agent/actions/runs/52881806307) menunjukkan keluaran JSON telah valid 12/12, tetapi dua pertanyaan masih salah dalam hubungan sebab-akibat/source. Pemeriksaan artifact memperlihatkan:

1. Satu investigasi berakhir sebelum original source *callee* dibaca, tetapi model tetap menyerahkan seluruh enam fakta.
2. Satu investigasi membaca caller dan callee, tetapi assignment callee yang diklaim **tidak cocok** dengan assignment dari procedure source.
3. Controller hanya memvalidasi bentuk JSON dan jumlah kunci, belum mengecek apakah klaim didukung baris source asli. Karena itu jawaban yang tampak lengkap dapat tetap salah.

**Failure class:** premature-answer synthesis + unsupported cross-procedure effect assertion, bukan kegagalan parser JSON atau hardcode object ID.

## Solusi yang diimplementasikan

- Modul baru `src/nav_ai/analysis/source_claim_verification.py`: pencocokan konservatif *source statement attestation* terhadap original procedure, termasuk assignment, IF predicate dan parameter formal `VAR`, dengan SHA-256. Keputusan tidak mengklaim runtime, feasibility jalur atau kebenaran bisnis global.
- Benchmark `aq_independent_synthetic_answer_benchmark.py` merekam original caller dan callee dari **MCP stdio nyata**. Saat model mengirim jawaban akhir, claim review akan menolak source yang hilang/terpotong, klaim assignment yang tidak ditemukan, guard yang tidak ditemukan, ketidaksesuaian `VAR`, atau klaim runtime tanpa bukti.
- AI tetap investigation controller dan dapat memilih tool. Penolakan mengembalikan **jenis evidence yang kurang**, tanpa gold, dan memberikan kesempatan investigasi terbatas; tidak ada object ID/procedure/nilai bisnis yang di-hardcode.
- Setelah evaluasi awal pada holdout v1 menemukan suatu klaim tidak dapat diperbaiki melalui pesan alasan saja, ditambahkan *generic evidence expansion* yang mengembalikan **potongan original source dengan SHA/nomor baris**; tidak memberi jawaban pembanding atau menciptakan assignment.
- Modul yang sama ditawarkan **secara opsional** pada MCP nyata sebagai parameter `source_claims` di tool yang sudah ada, `analyze_nav_procedure_conditions`. Klien dapat memverifikasi 1–16 klaim generik berupa `assignment`, `if_condition`, atau `formal_by_reference` dengan `source_role` (`caller`/`callee`) dan expression. Default/hasil tool sebelumnya dipertahankan; jumlah tool MCP tetap **42**, tanpa jalur wajib/orchestrator baru.
- Setiap hasil review menyatakan `VerifiedSourceStatement` atau `Unknown`; ia hanya membuktikan pernyataan literal dalam original source, bukan bahwa CALL dieksekusi, kondisi benar pada runtime, perubahan field tersimpan, atau semantik bisnis keseluruhan benar.
- Tidak ada source, SQLite, token, atau jawaban pembanding Datascrip yang dikirim ke Gemini. Sumber yang dipakai Gemini pada benchmark seluruhnya sintetis.

## Bukti pengujian

| Cohort | Hasil | Keterangan |
|---|---|---|
| Sebelum perbaikan, regression 12 kasus | 10/12 utuh, 69/72 fakta (95,83%) | [#52881806307](https://github.com/ayabenz/nav2015-agent/actions/runs/52881806307), 11/12 caller+callee |
| Setelah source-attestation gate, **regression yang sama** | **12/12 utuh, 72/72 fakta, 12/12 source-attested**, 5 kali retry investigasi | [#52886189591](https://github.com/ayabenz/nav2015-agent/actions/runs/52886189591), [artifact](https://github.com/ayabenz/nav2015-agent/actions/runs/52886189591/artifacts/18297202570) |
| Sealed **synthetic holdout v1** yang belum dipakai untuk perbaikan | **10/12 utuh, 65/72 fakta, 10/12 source-attested** | [#52886878924](https://github.com/ayabenz/nav2015-agent/actions/runs/52886878924), [artifact](https://github.com/ayabenz/nav2015-agent/actions/runs/52886878924/artifacts/18297813076). Satu klaim callee assignment salah walau dua revisi; satu `GEMINI_TRANSIENT_HTTP_EXHAUSTED` (HTTP 503) setelah lima attempts. Karena hasilnya sudah dilihat, v1 **menjadi regression**, tidak dapat dipakai lagi sebagai untouched holdout. |
| Setelah *generic source evidence expansion*, **sealed synthetic holdout v2** yang belum dipakai saat perubahan dilakukan | **12/12 utuh, 72/72 fakta, 12/12 source-attested**, 3 kali revisi investigasi, 0 transport error | [#52887748486](https://github.com/ayabenz/nav2015-agent/actions/runs/52887748486), [artifact](https://github.com/ayabenz/nav2015-agent/actions/runs/52887748486/artifacts/18298505386). Gold digest `54f0bc2bceb458980416b98e33a2a6efa2110ae965038cfb746f70e3dea6f88b`. Setelah eksekusi pertama v2 juga menjadi regression. |
| Source attestation/MCP opt-in dan kontrak penalaran lama | **38/38 passed**, 0 failed | [#52888723956](https://github.com/ayabenz/nav2015-agent/actions/runs/52888723956), mencakup source SHA, source snippets, MCP stdio, dan discoverability 42 tools |

Hasil A/B sintetis tidak membuktikan secara kausal kualitas engine pada seluruh NAV Datascrip karena sumber sintetis memiliki pola terbatas, tidak ada expected answers yang diperiksa manusia independen, dan Gemini API nondeterministik.

## Penerimaan dan batas risiko

**Verified:** Pada kasus yang diuji, model tidak lagi diizinkan menyerahkan klaim source tanpa audit, dan kontrak MCP lama tetap berjalan. Dua kumpulan sintetis dievaluasi dengan gold SHA yang ditetapkan sebelum kandidat melihatnya; skor v2 12/12 adalah hasil *satu run*.

**Conditional:** Source-attestation `assignment`, `if_condition`, dan `formal_by_reference` hanya memvalidasi bahwa baris source yang cocok ditemukan. Ini belum membuktikan reaching definitions pada CASE/loop/CFG, transitive VAR, feasibility path gabungan, maupun efek downstream NAV.

**Unknown:** Akurasi semantic/causal pada untouched pertanyaan NAV Datascrip asli; ketahanan terhadap pertanyaan tanpa nama object, negative cases dan cross-domain workflows nyata; kecepatan/performa pada staging untuk fitur baru.

**Deploy:** Perubahan masih pada branch AQ. **Tidak ada build GHCR baru dan belum di-deploy ke Railway staging atau production.** Deploy sebelumnya tetap dipertahankan.

**Stage AQ:** **PARTIAL / NOT ACCEPTED**. Tidak mengubah branch `datascrip`, OAuth, source provenance, Hardened pipeline, ataupun production.
