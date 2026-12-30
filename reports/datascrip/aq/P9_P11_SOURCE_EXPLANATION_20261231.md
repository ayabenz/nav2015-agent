# P9–P11: Investigasi Mandiri, Penjelasan Lineage, dan Evaluasi Independen

**Tanggal checkpoint:** 31 Desember 2026  
**Branch kerja:** `aq-universal-p0-p2-20261221`  
**Status teknis:** IMPLEMENTED / FOCUSED VALIDATED  
**Status Answer Quality:** **PARTIAL / NOT ACCEPTED**

## Root cause dan kelas kegagalan

1. **Berhenti setelah satu hasil retrieval:** AI dapat menjawab berdasarkan source kandidat sebelum mengaudit asal nilai, CALL, atau ketidaklengkapan evidence. Perbaikannya adalah kebijakan model-neutral yang mengutamakan kecukupan evidence, bukan jumlah minimum tool call.
2. **Evidence terfragmentasi:** CFG, assignment flow, call binding, source resolver dan causal effects sudah tersedia tetapi tidak selalu disajikan sebagai hubungan penjelasan yang satu konteks. Perbaikannya adalah komposisi ulang modul bersama, bukan engine baru.
3. **Kebenaran penjelasan belum diukur:** Citation, unit test dan tool success tidak membuktikan bahwa jawaban bisnis benar. Perbaikannya adalah evaluator yang memerlukan gold dan review independen; hasil benchmark sendiri masih belum ada.

## P9 — Model-owned Investigation & Explanation Policy

- `src/nav_ai/investigation_policy.py` berisi kebijakan bagi AI untuk memeriksa asal nilai, penggunaan parameter, procedure tujuan, kondisi, efek dan evidence yang belum terjangkau. Model tetap menentukan tool, urutan, kedalaman dan kapan berhenti.
- Gemini real-MCP sanitized probe menggunakan kebijakan yang sama melalui `scripts/workflows/gemini_real_mcp_sanitized_probe.py`. Instruksi tidak memperkenalkan pemetaan khusus Sales/WMS/Purchase ataupun orchestrator wajib.
- Kebijakan model tidak bisa menggantikan evidence engine dan tidak boleh dipakai sebagai bukti peningkatan akurasi jawaban.

## P10 — Original-source explanation evidence di shared core

- Modul baru `src/nav_ai/source_lineage_explanation.py` menggunakan **original NAV source resolver**, `analyze_control_flow`, `analyze_assignment_flow`, `summarize_static_causal_evidence`, `_record_types`, `analyze_direct_call_bindings`, dan `_annotate_callsite_cfg_guards`. Tidak membuat CFG/data flow engine kedua.
- Tool publik **`analyze_nav_procedure_conditions`** kini menerima `include_source_lineage=true`, `focus_symbol` opsional, dan `caller_target` opsional. Default tetap efisien, tanpa traversal tambahan.
- **P10.1 Variable Origin:** Menampilkan assignment simbolik, asal literal/qualified field/parameter/expression, source span, jalur kondisi dan dependency chain dari assignment flow; tidak menjanjikan reaching definition runtime.
- **P10.2 Parameter:** Binding argumen caller ke parameter callee di source asli, termasuk `VAR` dan guard pada CALL. VAR transitif tetap dapat ditelusuri melalui `trace_nav_recursive_call_graph(include_var_effects=true)`; mekanisme P10 ini baru melampirkan binding langsung, bukan bukti lengkap seluruh multi-hop.
- **P10.3 CALL Explanation:** Memverifikasi target yang cocok dengan deklarasi receiver dan signature/arity; mengambil source callee dan menampilkan parameter, kondisi/ERROR/mutation kandidat; menyertakan argumen lanjutan opsional untuk source reader dan recursive CALL trace.
- **P10.4 Conditional Effects:** Menggunakan CFG + assignment + static causal source; semua effects diberi status kemungkinan dan `runtime_verified=false`. Unknown CALL, source hilang, guards lintas scope dan potongan hasil yang dibatasi tidak diklaim lengkap.
- Batas default: maksimum enam source CALL, 32 origin candidates, maksimal enam effect callee per CALL. Budget, unresolved edges, CFG diagnostics dan truncation disampaikan apa adanya.

## P11 — Independent Explanation Quality Evaluation

- `src/nav_ai/independent_explanation_evaluation.py` menilai **obligasi penjelasan** berjenis `variable_origin`, `parameter_lineage`, `call_explanation`, `conditional_effect`, `abstention`.
- Membutuhkan inventory gold dengan digest SHA-256 yang cocok, pengarang expected answer independen, review source independen, verdict reviewer per obligasi dan commit kandidat yang tepat.
- Menolak pertanyaan/gold yang tidak lengkap, review yang berasal dari model kandidat, duplicate/missing verdict, dan pelaporan development cohort sebagai untouched holdout.
- Skor dihitung dari **judgment reviewer independen**, bukan dari banyaknya citation atau JSON. Skor obligasi tidak otomatis sama dengan semantic answer correctness. Status `answer_quality_accepted=false` sampai acceptance end-to-end benar-benar terpenuhi.
- **Belum ada 40 untouched questions dengan gold independen yang dievaluasi.** Tidak boleh mengklaim akurasi jawaban atau kenaikan dari baseline.

## Verifikasi aktual

1. [Focused #52798480298](https://github.com/ayabenz/nav2015-agent/actions/runs/52798480298): 82 tests passed, tanpa failure.
2. [Focused #52798709332](https://github.com/ayabenz/nav2015-agent/actions/runs/52798709332): strict caller/callee VAR dan CFG guard, 82 passed.
3. [Focused #52798892878](https://github.com/ayabenz/nav2015-agent/actions/runs/52798892878): efek ERROR callee dan referensi penelusuran lanjutan, 82 passed.
4. [Focused #52799141901](https://github.com/ayabenz/nav2015-agent/actions/runs/52799141901): opt-in, klasifikasi asal nilai dan P9 contract, 84 passed.
5. [Focused #52799448382](https://github.com/ayabenz/nav2015-agent/actions/runs/52799448382): 84 scoped tests + 1 original Datascrip archive smoke pada dua jenis object, semua passed.
6. **[Final focused #52799670903](https://github.com/ayabenz/nav2015-agent/actions/runs/52799670903): SUCCESS — 84 scoped regression + 1 actual MCP stdio integration + 1 original Datascrip archive source test = 86 passed, 0 failed.** Source SHA-256 dan bound static claims diuji tanpa hardcoded object ID/procedure.

Semua pengujian dibatasi pada file relevan, secara manual melalui trigger khusus. Tidak ada Hardened rebuild, production deployment atau perubahan branch `datascrip`.

## Keterbatasan dan acceptance yang belum terpenuhi

- P10 tidak menjamin semua assignment runtime, reaching definitions lintas arbitrary CFG, CASE/loop path-feasibility, dynamic CALL, trigger transitive, atau interprocedural conditional effects lengkap.
- Pengujian original source membuktikan source-bound API dan CFG/data flow interoperability pada object yang dipilih dinamis, **bukan** bahwa penjelasan jawabannya benar pada semua domain.
- Gemini authenticated staging pernah terverifikasi pada run sebelumnya, tetapi **belum dipromosikan build P9–P11 ke staging**; belum ada Gemini source-backed semantic answer evaluation menggunakan P9–P11.
- P11 scorer merupakan infrastruktur evaluasi, **belum ada gold/reviewer independent end-to-end holdout actual**. Metrik semantic correctness, causal correctness, completeness, unsupported-claim rate lintas unseen NAV questions belum diukur.
- Snapshot/provenance harus tetap immutable; stage AQ tetap **PARTIAL / NOT ACCEPTED**, tanpa klaim generalisasi.

## Langkah selanjutnya

Buat gold independen tanpa melihat candidate answer; siapkan cohort development, regression dan untouched holdout lintas Sales/Purchase/Inventory/Warehouse/Transfer/Finance/Manufacturing/custom, jalankan Gemini/MCP pada snapshot yang sama, review klaim berbasis original source, lalu ukur A/B baseline vs P9–P11. Jaga privatnya source ketika menggunakan layanan AI eksternal.
