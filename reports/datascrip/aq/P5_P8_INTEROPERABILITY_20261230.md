# AQ P5–P8 — interoperabilitas, alur CFG/VAR, verifikasi source, dan recovery (30 Desember 2026)

## Status
**IMPLEMENTED / FOCUSED-VALIDATED; AQ PARTIAL / NOT ACCEPTED**. Tindakan dibatasi ke branch `aq-universal-p0-p2-20261221`; branch `datascrip`, produksi, OAuth, knowledge snapshot, GHCR, dan Hardened tidak dimodifikasi.

## Root cause dan failure class
1. **P5:** Berbagai tools mengembalikan identitas NAV, hash dan lokasi source dengan kedalaman/format berbeda. Tidak semua metadata memuat referensi kanonik lintas-tools. Risiko: AI harus mencari ulang, atau menganggap hasil retrieval sebagai klaim bisnis.
2. **P6:** VAR transitif lintas CALL sebelumnya hanya menyimpan guard pada callsite terluar, sehingga guard dari beberapa hop dapat hilang. Risiko: menggabungkan perubahan yang memiliki prasyarat berbeda.
3. **P7:** Verifier sufficiency hanya menegaskan keberadaan source line dan SHA; sebuah baris source tidak memverifikasi kondisi CFG atau hubungan sebab-akibat. Risiko: citation disalahartikan sebagai kebenaran semantik.
4. **P8:** Pagination dan gap nested pada sumber dynamic dispatch/VAR tidak selalu muncul di metadata bersama. Risiko: model AI tidak mengetahui ada evidence tersembunyi/penelusuran parsial.

## Perbaikan reusable
- **P5** (`evidence_metadata.py`): `source_handoffs` dibatasi 8 referensi; identitas object/procedure dinormalisasi, SHA bila valid, lokasi baris bila ada. Referensi tidak memuat source body atau path privat; `source_identity_verified` hanya jika flag attestation eksplisit dari tool. Handoff tidak menyatakan causal claim.
- **P6** (`analysis/interprocedural.py`): `guard_lineage` diisi untuk setiap hop CALL transitif, termasuk lokasi, guard, status analisis, sumber, serta `joint_path_feasibility_verified=false`. Deduplikasi mempertahankan jalur guard berbeda.
- **P7** (`evidence_sufficiency.py`): observation dapat menyertakan `structural_claim` dengan `kind=guarded_call`, `condition`, `outcome` Boolean, `receiver`, dan `procedure`. Setelah independent original-source line attestation, kode memverifikasi persis satu CALL dengan receiver/procedure yang diberikan dalam procedure aslinya, CFG path tunggal, dan IF guard yang sama. Keluaran `Verified`, `Contradicted`, atau `Unknown` berlaku **hanya untuk hubungan guard sintaktis**, bukan keberhasilan runtime atau kesimpulan bisnis. Input tidak lengkap/ambiguous fail-closed; semua penggunaan opsional.
- **P8** (`evidence_metadata.py`): `continuation_pointers` berasal dari `next_offset`, `next_candidate_offset`, `next_line`, pagination bounded atau checkpoint eksplisit. Nested `source_bound_dynamic_dispatch` / `source_bound_var_lineage` gaps dan evidence omitted dilaporkan. Tidak ada tool call otomatis atau kewajiban urutan investigasi.

## Pengujian
- Initial scoped [#52791445539](https://github.com/ayabenz/nav2015-agent/actions/runs/52791445539), commit `36267c11a073863cbbcdcc33648f932193fd557d`: **41 passed, 0 failed**.
- Final expanded scoped [#52791676124](https://github.com/ayabenz/nav2015-agent/actions/runs/52791676124), commit `9faae0d6d05ef15c4128f449ac81dedcfb7348e7`: periksa hasil aktual di GitHub Actions sebelum menyatakan lulus.
- Exact tests: `tests/test_evidence_metadata.py`, `tests/test_evidence_sufficiency.py`, `tests/test_transitive_var_candidate_lineage.py`, `tests/test_mcp_recursive_var_lineage.py`, `tests/test_mcp_model_owned_tool_contract.py`, `tests/test_mcp_tool_description_contract.py`.
- Yang diuji: identitas kanonik dan kerahasiaan path; pagination nested; CFG guard dari dua CALL yang berbeda dan multi-hop VAR; guarded-call source relation Verified/Contradicted/Unknown; ketidakpastian runtime; kontrak model-owned.

## Acceptance yang masih terbuka
- P7 baru menguji **static lexical IF guard → CALL**, belum menyelesaikan seluruh causal-effect correctness, data lineage nilai runtime, CASE/loop yang kompleks, atau outcome bisnis end-to-end.
- Reaching definitions penuh dan semantik CALL dinamis belum lengkap.
- Tidak ada penilaian fresh sealed untouched cohort dengan expected answer independen; belum ada pembuktian semantic/causal/completeness ≥90% atau nol unsupported claim pada jawaban model.
- Tidak ada klaim bahwa hasil tool sama dengan jawaban bisnis yang benar. **Answer Quality = PARTIAL / NOT ACCEPTED.**
