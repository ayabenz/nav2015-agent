# P0–P6: Perbaikan universal, pembuktian source dan pengujian tanpa penurunan kemampuan

**Tanggal:** 31 Desember 2026  
**Branch kerja:** `aq-universal-p0-p2-20261221`  
**Production / protected `datascrip`:** tidak diubah  
**Railway staging:** image baseline lama dipertahankan; tidak dipromosikan dalam pekerjaan ini  
**Status teknis:** FOCUSED VERIFIED; **Answer Quality: PARTIAL / NOT ACCEPTED**

## Baseline dipertahankan

Baseline source yang dipakai build staging public sebelumnya: commit immutable `c3785a7d1acce6b676da0efcd4823f17c3ebbca6`, image `ghcr.io/ayabenz/nav2015-agent-mcp-public@sha256:b008f163a6824bdb7409a186774b79e4bd5569ba1ffb08bcc3581d8af47a9db3`.

Tidak ada perubahan schema/urutan wajib tool, branch `datascrip`, OAuth, volume/bucket, source asli, hardened artifact atau production. AI tetap investigation controller; MCP hanya menyajikan evidence dan audit claim opsional.

## Perbaikan dan status per tahap

| Tahap | Perbaikan source-agnostic | Bukti dan batas |
|---|---|---|
| **P0 — Akurasi NAV asli** | Disiapkan dan dikunci bank 40 pertanyaan Indonesia yang **tidak menyebut object ID**, 5 per domain Sales, Purchase, Inventory, Warehouse, Transfer, Finance, Manufacturing, Custom. Pintu penilaian menolak bank tanpa gold yang ditinjau independen. | [40Q real-source discovery #52913140330](https://github.com/ayabenz/nav2015-agent/actions/runs/52913140330): indeks asli 40/40 verified; kandidat original-source 40/40; procedure handoff 39/40; seluruh scan `complete_corpus_coverage=false`. **Ini bukan 40 jawaban benar. Gold source-reviewed = 0; semantic accuracy NOT MEASURED**. Setelah query dievaluasi, bank ini termasuk development/diagnostic, tidak lagi untouched. |
| **P1 — Kondisi & sebab-akibat** | Original C/AL comment dan quoted string/field tidak dianggap sebagai pernyataan program. `guarded_call` memakai struktur IF true-branch CFG; numerik sederhana dapat dibuktikan **Contradicted** jika guard bertentangan, sementara jalur lain selalu `Unknown`, bukan runtime-feasible. | Regresi mencakup IF/ELSE dan false branch, `>`, `<=`, `<>`, equality, comment/quoted text. **Tidak** mengevaluasi ekspresi, Option, loop, CASE atau syarat runtime arbitrer. |
| **P2 — Penelusuran nilai/`VAR`** | Opt-in `var_assignment` menggabungkan pernyataan assignment original source dan deklarasi formal `VAR`. Status `by_reference_mutation_possible` disertai `reaching_definition_verified=false`. | Verifikasi source valid; transitive VAR, trigger/VALIDATE, dynamic CALL dan data lineage seluruh jalur **belum** dinyatakan lengkap. |
| **P3 — Evidence completeness** | Kode mempertahankan `Unknown` untuk source terpotong, source tidak ditemukan, dan jalur yang tidak dapat dibuktikan. Output opsional tetap membedakan source statement, guard contradiction, feasibility dan runtime. | Model tetap mengendalikan investigasi; pemeriksaan klaim **tidak** sama dengan bukti kausal end-to-end. Recovery dan sufficiency engine sebelumnya tidak diubah tanpa dasar. |
| **P4 — Independent answer verification** | Evaluator melarang verdict `appropriate_abstention` pada kewajiban selain `abstention`, dan melarang `correct` sebagai pengganti abstention yang sesuai. Ambang minimal 40 soal tidak boleh diturunkan melalui parameter. | Source-reviewed gold 40 NAV asli **belum tersedia**; evaluasi menjawab benar/salah belum dilaksanakan. Retrieval success tidak dihitung semantic accuracy. |
| **P5 — Retrieval** | Pengujian live staging pada 40 pertanyaan natural language tanpa object/procedure ID; tidak ada source asli, nama object, atau token diekspor dalam artifact; semua 40 query `causal_answer_verified=false`. | 40/40 mendapatkan kandidat; 39/40 memiliki handoff procedure. Median **2.858,6 ms**, p95 **4.078,4 ms**. **Precision/recall terhadap expected answers independen masih unknown**. Tidak mengklaim perubahan ranking retrieval membuatnya lebih baik. |
| **P6 — Performance/nonregression** | Menghilangkan pemindaian source berulang per evaluasi; tidak ada global cache lintas immutable generation; quoted C/AL literal menggunakan regex bounded dan scanner fallback. | Pembandingan source attestation terhadap kode staging immutable pada **12 input sumber identik × 70 iterasi = 840 evaluations**. Hasil field/keputusan lama identik. Waktu relatif awal **6,44×**, kemudian **1,55×**, terakhir **1,02×** baseline pada satu runner paired. |

## Evidence terverifikasi

- **[Final focused CI #52913616568](https://github.com/ayabenz/nav2015-agent/actions/runs/52913616568) — SUCCESS**, 124/124 passed, 0 failed. File tes dipilih secara eksplisit: source comments/string, numeric contradiction, `VAR`, MCP stdio guarded-call, existing original source archive, CFG, data flow, interprocedural bindings, independent scoring, discoverability.
- **Immutable staging parity** dalam run yang sama: 12/12 source-case compatibility, semua field sebelumnya dipertahankan, old **54,37 ms** vs candidate **55,23 ms**, `relative_time=1.02`, private source tidak diperlukan untuk microbenchmark.
- **[40Q Datascrip original-source retrieval #52913140330](https://github.com/ayabenz/nav2015-agent/actions/runs/52913140330) — SUCCESS**, 40/40 verified original-source index; 40/40 retrieved possible candidates; 39/40 procedure handoff; 40/40 scan incomplete. [Source-free diagnostic artifact](https://github.com/ayabenz/nav2015-agent/actions/runs/52913140330/artifacts/18309265076). Unreviewed business answers count **40**, correct business answers count **not measured**.
- Baseline source contract lama diuji tanpa memakai pertanyaan gold untuk mengubah jawaban, dan tidak melakukan pemetaan pertanyaan ke object ID. No deployment otomatis.

## Blockers / penerimaan

1. **P0 NOT ACCEPTED** sampai independent reviewer memeriksa 40 gold berdasarkan original Datascrip source, source SHA, caller/callee CFG/data flow dan relevant negations, lalu model menjawab soal baru tanpa menerima gold. Soal yang sudah dipakai development tidak dihitung sebagai untouched acceptance.
2. **P1/P2 PARTIAL** sampai guard feasibility yang lebih luas, dynamic dispatch, VAR transitif, VALIDATE/trigger dan downstream effects terbukti dengan expected source yang independen.
3. **P3/P5 PARTIAL** sampai evidence recovery/recall dan kelengkapan semua requirement dinilai terhadap true expected answers, bukan hanya source lexical hit.
4. **P6 FOCUSED VERIFIED**, satu run dekat baseline; perlu repeated profiling dan pengujian pada beban besar real NAV agar stabilitas performa diketahui.
5. **Stage AQ keseluruhan = PARTIAL / NOT ACCEPTED**. Tidak ada klaim kemampuan 100% pada real NAV, ataupun promosi Railway. Image staging stabil saat ini tetap baseline.

Tujuan permanen: perbaiki failure class kemampuan penalaran umum, bukan jawaban pertanyaan terakhir.
