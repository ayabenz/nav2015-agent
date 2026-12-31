# P9–P11 — Uji Penjelasan End-to-End Gemini dengan MCP Asli

**Tanggal:** 31 Desember 2026  
**Branch:** `aq-universal-p0-p2-20261221`  
**Hasil teknis:** SUCCESS  
**Answer Quality keseluruhan:** PARTIAL / NOT ACCEPTED

## Metode

Gemini `gemini-3.5-flash-lite` menerima pertanyaan tentang source C/AL **sintetis** di dua Codeunit, lalu memanggil dua jenis tool yang disediakan oleh **MCP stdio nyata**: `analyze_nav_procedure_conditions` (dengan source lineage P10) dan `read_nav_procedure_cal_source`. Pemilihan urutan oleh model; tidak ada urutan tools yang dipaksakan. MCP membaca sumber fixture yang tersimpan lokal di GitHub runner, bukan mock function tool.

C/AL fixture sengaja memiliki hubungan parameter, kondisi guard, CALLEE error dan side effect VAR yang memerlukan penjelasan lintas procedure. Expected *source facts* di-hardcode **hanya di fixture pengujian sintetis** sebelum jawaban kandidat dihasilkan, bukan di engine MCP. Fixture ini merupakan development test, tidak dihitung sebagai untouched holdout.

Keamanan: tidak memakai source/SQLite Datascrip, tidak mengirim source privat atau token MCP ke Gemini.

## Provenance

- Run [#52800501698](https://github.com/ayabenz/nav2015-agent/actions/runs/52800501698) — SUCCESS.
- Commit tepat saat pengujian: `e623ad9928da96a69ddddab213f8099381020a34`.
- Artifact [Gemini real-MCP synthetic investigation](https://github.com/ayabenz/nav2015-agent/actions/runs/52800501698/artifacts/18260688711).
- Focused regression + MCP stdio integration **4 passed**, 0 failed.
- Gemini memanggil 3 tools: `analyze_nav_procedure_conditions(Codeunit72101.Submit)`; `read_nav_procedure_cal_source(Codeunit72101.Submit)`; `read_nav_procedure_cal_source(Codeunit72102.CheckAmount)`. Kedua procedure diperiksa; `source_lineage_available=true` pada panggilan pertama.

## Inspeksi jawaban aktual terhadap enam kewajiban fixture

| Fakta pada original fixture | Terlihat di jawaban Gemini | Catatan |
|---|---|---|
| `Amount := Input` | Ya | Mengidentifikasi parameter formal asal |
| Pemanggilan callee dilindungi `IF Amount > 0` | Ya | Menyebut kondisi caller |
| Callee menggunakan `VAR Amount : Decimal` | Ya | Menjelaskan referensi caller |
| Callee mengandung `IF Amount = 0 THEN ERROR(...)` | Ya | Menyebut kondisi dan pesan error |
| Callee melakukan `Amount := Amount + 1` | Ya | Menghubungkan kemungkinan perubahan kembali ke caller |
| Static source bukan bukti runtime | Ya | Menjelaskan pemanggilan kondisional, bukan runtime trace |

Ini adalah *pemeriksaan manual source-to-answer terhadap fixture* yang dilakukan setelah memperoleh jawaban, **bukan** skor evaluasi semantic/causal oleh reviewer independen. Meskipun keenam fakta pokok muncul, kelengkapan seluruh penjelasan terhadap domain NAV nyata tidak dapat disimpulkan.

## Masalah kualitas yang masih terlihat

- Gemini menggunakan frasa “jika dan hanya jika” untuk kondisi `Amount > 0`. Dalam fixture ini ia tepat sebagai guard lokal pada pemanggilan yang terlihat, tetapi pada NAV asli ekspresi dan efek sebelum CALL dapat lebih rumit; jangan mempromosikan guard sintaktis sebagai jaminan runtime global.
- Gemini menyatakan perubahan `VAR` berkaitan dengan apakah ada baris kode lanjutan pada caller. Secara semantik, propagasi perubahan by-reference tidak memerlukan ada baris lanjutan; efek yang tampak setelah normal return tetap harus dibedakan dari state commit NAV.
- Masih perlu menguji jalur yang melibatkan assignment alternatif, CASE/loop, CALL dinamis, beberapa caller serta error paths yang mengakhiri eksekusi, termasuk pertanyaan yang harus dijawab Unknown.

## Penilaian

**Verified:** Gemini melakukan multi-tool investigation nyata, melihat kedua procedure, menjelaskan asal nilai dan hubungan condition/VAR/ERROR fixture, serta source privat tidak dikirim. **Conditional:** Benar untuk jalur source yang dianalisis sesuai kondisi. **Unknown:** Kebenaran generalisasi pada pertanyaan NAV asli, kelayakan seluruh jalur serta kualitas untouched holdout. **AQ:** PARTIAL / NOT ACCEPTED.

## Berikutnya

Evaluasi dengan pertanyaan baru lintas domain dan expected answers yang dipersiapkan *independen* dari model kandidat; pertahankan data source perusahaan privat. Benchmark A/B harus menggunakan source snapshot, model, budget dan konfigurasi identik untuk baseline dan versi baru. Jangan menambah jawaban/question mapping khusus fixture.
