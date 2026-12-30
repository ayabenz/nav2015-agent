# AQ P0–P4 — original-source reasoning (30 Desember 2026)

Status: **PARTIAL / NOT ACCEPTED** untuk Answer Quality. P0–P3 adalah peningkatan analisis statis, bukan pembuktian eksekusi NAV. P4 focused regression telah lolos; untouched semantic holdout belum memiliki gold dan reviewer independen.

## Root cause / failure class

1. P0: dispatch berbentuk `CODEUNIT::"Nama Object"` tidak mempunyai ID numerik di callsite. Menganggap nama sebagai ID menimbulkan target palsu; mengabaikannya menghilangkan evidence.
2. P1: regex assignment per baris mengabaikan nilai literal di IF/ELSE/CASE serta scope jalur. Analisis statis tidak dapat mengetahui reaching definition atau nilai database saat runtime.
3. P2: propagasi VAR transitif sebelumnya hanya mengizinkan formal Record, meskipun VAR scalar bertipe sama juga dapat menjadi writable alias.
4. P3: kandidat RUN dan kemungkinan efek OnRun tidak mengikat kondisi pemanggil; menggabungkan keduanya tanpa label ketidakpastian akan menciptakan klaim sebab-akibat palsu.
5. P4: CI hijau dan synthetic/source fixture tidak mengukur semantic correctness pada pertanyaan NAV yang belum pernah dipakai untuk pengembangan.

## Implementasi reusable

- `source_audit._resolve_named_object`: scan header original source secara streaming dan ber-cache berdasarkan fingerprint file; unik berdasarkan tipe dan nama; cocokkan kembali identity dan nama dari source yang di-resolve beserta SHA. Nama ambigu tetap unresolved.
- `mcp_recursive._bounded_original_dynamic_dispatch`: memakai resolver bernama hanya untuk native object RUN, lalu memverifikasi candidate lewat original source. Tidak menandai eksekusi.
- `dynamic_dispatch._source_assigned_object_ids`: menelusuri alternatif literal dalam CFG per-procedure, menyimpan kondisi, posisi source, diagnosis/truncation, dan runtime unknown. Bukan evaluasi reaching definitions yang lengkap.
- `interprocedural.analyze_direct_call_bindings` dan `_compose_bounded_transitive_var_candidates`: exact lexical scalar type equality mendukung alias scalar VAR lintas hop. Mismatch type dan field-on-scalar ditolak.
- `dynamic_dispatch.discover_dynamic_dispatch` mempertahankan guard source. Adapter recursive menghubungkan caller guard dengan target OnRun source effect secara `Possible`, tanpa mengklaim reachability gabungan atau runtime target.

## Pengujian

- Focused manual GitHub Actions [#52783423335](https://github.com/ayabenz/nav2015-agent/actions/runs/52783423335) di commit `462c42b1d17b444307b1181c1f16325e55037870`: **194 passed, 0 failed**. Exact test files: `tests/test_interprocedural.py`, `tests/test_interprocedural_assignment_flow.py`, `tests/test_interprocedural_conditional_effects.py`, `tests/test_assignment_flow.py`, `tests/test_var_mutation.py`, `tests/test_control_flow.py`, `tests/test_semantic_conditions.py`, `tests/test_agent_condition_symbol_scope.py`, `tests/test_verify_private_mcp_runtime_contract.py`, `tests/test_dynamic_dispatch.py`, `tests/test_transitive_var_candidate_lineage.py`, `tests/test_mcp_recursive_var_lineage.py`, `tests/test_static_causal_evidence.py`, `tests/test_record_trigger_lineage.py`, `tests/test_mcp_recursive.py`.
- Final focused [#52784045498](https://github.com/ayabenz/nav2015-agent/actions/runs/52784045498), commit `9a9e3ddd44fe0e7a690afabf9708199a243c3441`: **195 passed, 0 failed** including recursive caller-guard → OnRun effect integration; no new business-answer accuracy claim.
- E2E original-source manual [#52783588326](https://github.com/ayabenz/nav2015-agent/actions/runs/52783588326) **SUCCESS** at `56ad76c6` (authenticated isolated Docker only, not staging deployment): contract_passed, five diagnostics, source lines audited on 2/5, conditional source finding on 1/5, semantic_answer_accuracy=not_scored. Source retrieval/causal completeness is still not accepted.
- Belum ada blind model observations maupun original-source sealed independent gold untuk 20 pertanyaan lintas 8 domain dalam cohort `20261230-independent-p1`; tidak boleh dihitung sebagai skor ≥90%.
- QA yang dipakai untuk memperbaiki kode adalah regression terkontaminasi, bukan untouched holdout.

## Acceptance yang masih terbuka

1. Resolusi target yang berasal dari nilai Record runtime / database NAV.
2. Reaching definitions, feasible branches, trigger transitions, full CFG dan complete transitive VAR.
3. Authenticated deployed staging exact SHA dan evaluasi fresh sealed untouched cohort oleh evaluator independen, semantic ≥90%, causal ≥90%, completeness ≥90% dan nol unsupported claims.
4. Profiling p95 original-source resolver setelah warmup, khususnya scan awal nama object besar.

**Tidak diubah:** branch datascrip, production Railway, OAuth, native evidence/bucket, Hardened, dan GHCR Public/Private. Tidak ada automatic rebuild atau production promotion.
