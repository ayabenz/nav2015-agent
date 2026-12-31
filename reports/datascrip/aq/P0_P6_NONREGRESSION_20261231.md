# P0–P6 — Perbaikan lintas domain dan pemeriksaan non-regresi

**Tanggal:** 31 Desember 2026  
**Repository:** `ayabenz/nav2015-agent`  
**Branch kerja saja:** `aq-universal-p0-p2-20261221`  
**Status teknis:** implemented, source-scoped/regression VERIFIED  
**Status kualitas jawaban end-to-end:** **PARTIAL / NOT ACCEPTED**

## Prinsip yang dijaga

Tidak ada hardcode pertanyaan bisnis, object ID/procedure produksi, jawaban, atau jalur khusus WMS. Model AI tetap investigation controller yang bebas memilih tools. Original source dan SHA-256 sebagai provenance. Data C/AL Datascrip tidak dikirim ke Gemini. Tidak mengubah branch `datascrip`, OAuth, produksi Railway, image yang sedang aktif, atau Hardened pipeline. Semua workflow dijalankan melalui trigger manual.

## Root causes dan solusi umum

| Prioritas | Failure class | Perbaikan reusable |
|---|---|---|
| P0 — Dynamic RUN | Pemeriksa staging hanya mengambil sembilan source matches, mensyaratkan format origin tertentu, dan mencoba request `max_chars=32000` padahal tool membatasi 16000. Pada 15 object uji terjadi error validasi argument; setelah diperbaiki, engine menemukan static dispatch tetapi banyak field origins tidak terselesaikan. | `aq_dynamic_dispatch_probe.py` memperluas pencarian bertahap memakai `candidate_offset`, mencoba object lain saat tool error, mencatat semua gap dan tetap menolak acceptance tanpa field origin. `analysis/dynamic_dispatch.py` menambah source-backed resolver untuk `Rec.Field`, `XRec.Field`, variabel Record yang bertipe sesuai procedure, dan quoted field `TableNo`; target/field diverifikasi dari original Table. `mcp_recursive.py` memakai resolver bersama. |
| P1 — Variable Origin | Daftar assignment tidak selalu merupakan reaching definition runtime; invalidasi, loop dan branch dapat mengubah asal nilai. | `source_lineage_explanation.py` menjelaskan kategori asal nilai dan menyajikan status invalidasi/kompaksi jalur. Semua klaim tetap kandidat statis, tidak mempromosikan nilai runtime. |
| P2 — Multi-procedure | Parameter `VAR` diketahui terikat, tetapi assignment di callee belum selalu ditampilkan bersama guard ke caller. | Evidence `callee_var_mutation_candidates` mengikat source callee, kondisi path dan formal VAR yang tepat, dengan `joint_path_feasibility_verified=false`. |
| P3 — Completeness | Respons CALL besar pernah menghapus seluruh kandidat saat melebihi budget; AI dapat berhenti tanpa mengetahui coverage hilang. | `mcp_recursive._bounded_trace` mencoba mempertahankan receipt SHA/source ringkas sebelum membuang kandidat, lalu menandai respons dikompakkan dan recovery diperlukan. Penjelasan P10 kini melaporkan CALL tertangani, unresolved, path compaction, truncation dan continuation. |
| P4 — Answer Verification | Rata-rata nilai klaim dapat menutupi satu jawaban yang salah/incomplete. | Independent scorer menambahkan `fully_correct_question_rate`, `unsupported_claim_rate`, `abstention_accuracy`; seluruh obligasi suatu pertanyaan harus lulus agar pertanyaannya dihitung benar. Tidak menilai diri sendiri dan tidak otomatis mengklaim acceptance. |
| P5 — Retrieval | Hasil source awal tidak mencakup semua kandidat, kesalahan tool mengakhiri investigasi, dan pagination memakai parameter yang keliru. | Retrieval bertahap menggunakan parameter MCP sebenarnya; jumlah hasil, duplicate, unresolved, candidate omitted, dan tool errors dilaporkan dengan budget. Original source rank bukan bukti business semantic correctness. |
| P6 — Performance | CALL berulang ke callee sama sebelumnya mengulang parse, CFG, assignment dan causal analysis. | Cache `resolved_sources` dan `callee_analyses` hanya hidup di satu request, kunci callee ditambah SHA; tidak ada cache lintas source generation atau reuse tidak terverifikasi. |

## Pengujian dan bukti non-regresi

1. [Focused P0–P6 #52873876022](https://github.com/ayabenz/nav2015-agent/actions/runs/52873876022): **114/114 passed**, termasuk tes lama P9–P11, source original dan MCP stdio.
2. [Focused + immutable P9–P11 differential #52874132685](https://github.com/ayabenz/nav2015-agent/actions/runs/52874132685): **114/114 passed**; dua kasus source sintetis membandingkan output lama vs baru, **19/19 field lama dan nilainya terjaga**, tanpa menghapus/mengubah field lama.
3. [Focused #52874983100](https://github.com/ayabenz/nav2015-agent/actions/runs/52874983100): **123/123 passed**, termasuk dokumentasi kontrak `MCP_TOOLS.md` yang diselaraskan ke docstring.
4. **[Focused terbaru #52875835285](https://github.com/ayabenz/nav2015-agent/actions/runs/52875835285): SUCCESS — 150/150 passed**, termasuk kondisi asal field Record, response compaction dan regresi recursive tracing; pembanding 19/19 field lama identik terhadap source pada immutable commit `9fbb45f496c519745dfe8b221c3444cfaae250db`. Source-baseline dan evaluasi dilakukan pada kode yang identik selama perbandingan.
5. [Staging dynamic diagnosis #52874399812](https://github.com/ayabenz/nav2015-agent/actions/runs/52874399812): FAILED sebagai acceptance (bukan deployment error). Sebelum perbaikan argumen, 15/15 trace errors karena melanggar budget max_chars. Setelah validasi diperbaiki, [#52874892401](https://github.com/ayabenz/nav2015-agent/actions/runs/52874892401) menemukan static original-source dynamic RUN pada hasil pencarian, tetapi **tidak ada original Table Record-field origin yang memenuhi syarat** pada sampel tersebut. Diagnosis terakhir: 15 object unik, 72 retrieval hits, 6 retrieval requests, 8 source dispatch tanpa Record origin, 4 compacted omissions, 3 source tanpa dispatch; engine perbaikan source P0 belum di-deploy dalam image staging yang lama.

Pengujian tersebut membuktikan tidak adanya penurunan **pada kontrak yang diuji**, bukan peningkatan semantic-answer accuracy pada pertanyaan NAV baru.

## Pengujian Gemini terhadap versi kode baru

[Gemini real MCP local stdio #52876057327](https://github.com/ayabenz/nav2015-agent/actions/runs/52876057327) **SUCCESS: 4/4 integration/security tests**, Gemini memanggil tiga tool asli dan membaca kedua procedure sintetik, sama seperti tes sebelumnya. Artifact [jawaban sumber sintetik](https://github.com/ayabenz/nav2015-agent/actions/runs/52876057327/artifacts/18292903478). Pemeriksaan isi artifact menunjukkan enam fakta utama source tercakup: asal `Amount := Input`, guard `Amount > 0`, parameter formal `VAR`, guard `Amount = 0` menuju `ERROR`, assignment `Amount := Amount + 1`, dan pembeda source statis/runtimenya. Ada risiko perumusan klaim runtime yang terlalu kuat; ini bukan independent source-reviewed semantic accuracy. Original Datascrip tidak dikirim ke Gemini.

## Batasan saat ini dan acceptance

- **P0 live acceptance BELUM terpenuhi**: perbaikan typed Record field dan output compaction baru diuji dengan synthetic source/integrasi lokal, belum dipromosikan dan diuji melawan seluruh staging asli. Nilai runtime Record tetap **Unknown**, bukan diprediksi.
- P1/P2 belum membuktikan penuh reaching definition lintas CFG arbitrary loop/CASE, dynamic dispatch, dan transitive VAR di semua jalur. Ini harus dibatasi eksplisit dalam jawaban.
- P4 sudah mempunyai evaluator, tetapi **belum ada untouched holdout independen** yang membuktikan ketepatan jawaban sebelum/sesudah perubahan. Unit test scorer tidak termasuk sebagai bukti generalisasi.
- P5 false negatives, recall lintas domain dan retrieval precision belum diukur terhadap gold independen.
- P6 perlu benchmark representatif yang dibandingkan pada snapshot dan runner identik; cache-reuse test tidak otomatis membuktikan kecepatan lebih tinggi.
- Acceptance gate: **PARTIAL / NOT ACCEPTED**. Tidak boleh mempromosikan image/deploy baru atau menyimpulkan Answer Quality membaik hanya dari 150 test hijau.

## Langkah verifikasi selanjutnya

1. Uji live source-backed dynamic field origin dengan kandidat yang **ditemukan oleh retrieval generik**, bukan nomor object yang dipilih manual; bandingkan result checksum dengan original Table source.
2. Jalankan P9–P11 Gemini end-to-end regression pada kode baru (source synthetic only), cek apakah penjelasan tetap lengkap.
3. Bentuk untouched multi-domain questions dan gold jawaban independen sebelum AI melihat jawabannya, ukur complete-question semantic/causal correctness, abstention, unsupported claims dan retrieval recall pada baseline vs candidate.
4. Jika semua acceptance terkait lulus, build dua image terpisah dengan GHCR public source-free ONNX dan private complete. Uji staging baru, pastikan tidak ada penurunan sebelum mengganti service. Production tetap tidak diubah.
