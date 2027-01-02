# NAV2015 MCP — Tahap A P1–P3, Tahap B dan Tahap C

Tanggal: 2 Januari 2027. Branch: `feature/nav-history-reasoning-20270102`.

**Prinsip penerimaan:** pengujian source statis tidak membuktikan semantic correctness jawaban AI. Stage C hanya ACCEPTED apabila jawaban AI aktual melewati pembanding independen, tanpa klaim tidak didukung.

## Tahap A

### P1 — Historical Data Flow

Root cause: history source comparison hanya memberi hash flow dan delta teks, tidak memberi jejak ekspresi/asal nilai dengan konteks path. `src/nav_history/historical_dataflow.py` menggunakan CFG + assignment_flow yang sudah ada, membandingkan ekspresi, target, operator, referensi, kondisi path, invalidasi CALL, record effect, dan source SHA sebelum/sesudah. Path yang di-merge dan loop yang belum diketahui ditandai partial, tidak dianggap nilai runtime.

[CI #53244669723](https://github.com/ayabenz/nav2015-agent/actions/runs/53244669723): **SUCCESS 13 tes baru + 7 regresi**. Status **ACCEPTED untuk kemampuan analisis simbolik statis**, bukan interprocedural runtime atau final answer quality.

### P2 — Historical Interprocedural

Root cause: historical reverse CALL graph sebelumnya menyamakan edge berdasarkan identitas caller/callee sehingga perubahan argumen atau source pada edge yang tetap ada dapat terlewat. Resolver diberi source SHA, formal-by-reference bindings, SHA argumen, serta `retained_callsite_changes`. Multiple call sites tanpa identitas unik diperlakukan parsial, bukan dipasangkan sembarang. Dynamic/WITH tetap tidak otomatis dianggap resolved.

[CI #53244821945](https://github.com/ayabenz/nav2015-agent/actions/runs/53244821945): **SUCCESS 3 kasus baru + 7 regresi**. Status **ACCEPTED untuk typed static CALL evidence** dalam cakupan teruji, bukan causal runtime behavior.

### P3 — Historical CFG Difference

Root cause: event IF/CASE sebelumnya tidak menjelaskan statement pasti tak terjangkau pada jalur statis tertentu atau pengaruh `EXIT`/`ERROR`. `src/nav_history/historical_cfg.py` membandingkan path, IF, CASE, loop, terminal, dan unreachable setelah terminal tanpa mengevaluasi predicate. CASE tanpa ELSE dianggap mungkin fallthrough; loop ditandai unknown/partial.

[CI #53244976948](https://github.com/ayabenz/nav2015-agent/actions/runs/53244976948): **SUCCESS 15 kasus baru + 12 regresi**. Status **ACCEPTED untuk CFG struktural konservatif**, tidak sama dengan runtime reachability atau dampak bisnis.

## Tahap B — Retrieval & Evidence Sufficiency

`history_discovery.py` kini melaporkan istilah query yang benar-benar cocok, cakupan per hit, dan status lexical-only. `evidence_sufficiency.py` memberi status UNKNOWN, POSSIBLE_RELEVANCE, VERIFIED_STATIC_SOURCE_ONLY, atau CONTRADICTED dan alasan recovery; hasil pencarian MCP mempertahankan kontrak sebelumnya dengan field tambahan `evidence_sufficiency`.

[CI #53245154450](https://github.com/ayabenz/nav2015-agent/actions/runs/53245154450): **SUCCESS 15 kasus baru + 7 regresi**. Status **ACCEPTED untuk penilaian provenance dan kecukupan evidence statis**, tetapi **semantic multilingual retrieval/intent accuracy belum ACCEPTED**. Tidak ada synonym mapping hardcoded atau klaim bahwa FTS sama dengan semantic proof.

## Tahap C — Independent Answer Evaluation

`independent_history_source_audit.py` memeriksa read-only source BLOB sesuai commit/objek/SHA yang dicantumkan citation, termasuk kedua snapshot; `independent_history_qa.py` kini mendukung audit tersebut di atas persyaratan reviewer terpisah dan receipt HMAC. Tidak ada model output palsu, reviewer palsu, atau pemakaian provider Vertex/Gemini berbayar.

[CI #53245314326](https://github.com/ayabenz/nav2015-agent/actions/runs/53245314326): **SUCCESS 6 tes original-source audit + 6 pengaman QA lama**.

**Tahap C PARTIAL / NOT ACCEPTED:** belum ada minimal 40 *actual model-generated NAV history answers*, independent gold/reviewer attestation pada pertanyaan history baru. Framework yang berhasil menolak jawaban tanpa bukti bukan pengganti pengukuran akurasi.

## Integrasi asli dan protokol MCP

- [GitHub Actions #53245486086](https://github.com/ayabenz/nav2015-agent/actions/runs/53245486086) **SUCCESS**: audit baseline Datascrip asli 4.696 object, V1 4.698, V2 4.697, 12 perubahan pada setiap transisi, 4.717 versi source unik; baru P1 symbolic assignment, P3 CFG, Stage B evidence_sufficiency diuji bersama tool history yang sudah ada; original-source e2e **1 passed**, MCP stdio asli **1 passed**. Tidak ada source simulasi yang diaktifkan di Railway. Hasil ini tidak menghitung 40 jawaban AI.

## Integrasi dan pembatasan keamanan

- Integrasi menyertakan `historical_dataflow`, `historical_cfg_paths`, `semantic_change_evidence` di tool comparison; `trace_nav_historical_call_impact` menyertakan binding dan perubahan retained edge; `search_nav_source_history` menyertakan coverage dan evidence_sufficiency.
- Pengujian source dasar menggunakan 4.696 object Datascrip asli dengan dua snapshot ZIP simulasi. Tidak ada perubahan pada original ZIP, branch `datascrip`, source evidence Railway aktif, image GHCR, deployment production, NAV Test/Extended/Global legacy, atau pipeline auto.
- Semua perubahan generik lintas domain tanpa question/object-ID special cases. Original-source QA berada di storage privat. Real end-to-end AI answer correctness tetap merupakan acceptance gap; tidak dinyatakan berhasil.
