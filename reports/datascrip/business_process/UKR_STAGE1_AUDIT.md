# UKR Stage 1 audit — 2026-12-11

| Area | Observed evidence | Gap / next gate |
|---|---|---|
| Original reconstruction filename | Absent from complete branch tree; actual generated reconstructed/sales_order.md and canonical sales_order_stage1_evidence.md | Original Claude artifact location not recoverable from available evidence |
| Canonical provenance | All eight manifest Git blob identities match repository; RBP verification run 48606100047 passed 87 tests | MCP canonical consumption Stage 3.5/4.5 |
| Global / Hardened | candidate_manifest.json 785/785; global fingerprint 9fe850b617324e1c45a9a997f1acaff553c0acfee077e0494468344452582607; candidate fingerprint dac7f527305ac3b9542ccd71e3508a8c250af5bce15000c19d147b87d6fb697f; run 48280016765 artifact listing empty | Live artifact availability not established |
| Graph / source | data/depgraph/datascrip/depgraph.db and data/input/datascrip/datascrip.zip tracked | Search index absent in CI; conditions, assignments, table usage, cycles and recursive checkpoint storage not independently inventoried |
| Transport | Dockerfiles package reports/data/src; production deployment 06335154-ebc9-401a-8070-7fe0c5baf3cc startup success; bearer middleware fail closed; shared create_server | Actual production authenticated calls deferred to production gate |
| Retrieval | CI 48609160711 and 48609429702 each 12 tests passed; Indonesian query HTTP 200, 1622 bytes; cold 16.445/18.338 ms, warm 8.764/10.241 ms | Generated report, not canonical consumption |
| Trace | CI 48609429702 Codeunit 80 root budget rejection 44.507 ms; procedure target PostItemJnlLine success 19.149s cold / 7.578s warm, timeout_seconds=10 | End-to-end timeout exceeds requested budget; original Claude trace_process timeout not reproduced; profile Stage 8 |
| Procedure lookup | Same CI: NAV_ANALYSIS_ERROR Required index not found: data/search/datascrip/search.db | Packaging/index availability gap |

Source commit recorded in manifest: 5845d2897ba41e8cda5c230eb9d2ee1014e4aa0d. Source archive SHA256 from canonical manifest: d448bdcbd167f8fbd906f1e4823d2ed7cf6ee42757f75b18be7f186f82005e86. Manifest identity comparison is not a fresh fingerprint computation. No retracing of candidate inventory. Local HTTP CI is not production client verification.

## Detailed index lifecycle inventory
- Symbol index producer: src/nav_ai/analysis/search.py; incremental object digests independent of tracing. Production Dockerfile provisions it from committed ZIP. nav-incremental-analysis.yml restores fingerprint-matched search/graph cache and validates data/analysis-index-manifest.json. CI run 48612227051 indexed 4696 objects, zero skipped; procedure lookup answered in 69.149 ms with source citation 2672–2909, 3 callers, 13 callees. Run failed only because assertion expected success instead of answered; corrected fcd9222, run 48612585933 pending.
- Graph schema: objects, procedures, edges, table_usage, custom_to_standard (depgraph.py); tracked depgraph.db. Source archive tracked.
- Recursive checkpoints: data/recursive_checkpoints/datascrip, identity and persistence in mcp_recursive.py; no checkpoint directory tracked. Runtime availability not established.
- Condition and assignment evidence: analysis/condition_expression.py, semantic_conditions.py (resolve_condition, enrich_control_flow, resolve_assignment, enrich_assignment_flow), assignment_flow.py (analyze_assignment_flow), trace_interprocedural.py (analyze_trace_call_edges). These are derived on demand, not separately verified persisted indexes.
- Cycle postprocessing: scripts/postprocessing/recursive_cycles.py (analyze_cycles, analyze_trace, analyze_inventory), dedicated workflow; persisted cycle output not established in Git tree.
- Original filename unavailable in repository; historical Actions artifact listing empty for candidate run. Do not infer historical file digest or production presence.

- Verification run 48612585933, job 149388660459, commit fcd9222: success, 12 passed; 4696 objects indexed, zero skipped; procedure answered 60.99ms with source evidence; recursive cold/warm 18.94/7.29s. Stage 1.2 verified; original artifact provenance remains open. No production invocation or retracing.

## Historical artifact provenance closure
Historical file reports/datascrip/business_process/sales_order_posting_reconstruction.md added by cea1229b77c9033f4465a33bfa987859c64513ce, blob 970478efa938433b4c909eac45cb7104d9379072. Historical source 2290720a82bf99915239b507d9b221941d4e7673 and analysis fingerprint f226e2ea6197a2610aa65703d8d7655e305a8be66393b32a19c16bf99a5395ea differ from current. Current evidence blob 243ddac588b44640e95528840a000c0f7c67b1b2 and narrative blob 3d1590c44b7a70e28bce1f46974787b5cd35e1e5 expand typed writes, WMS, custom wrappers 50081/50082/50084, transaction boundaries. Historical Page46/47 details, exact old metrics and custom delivery fields not proven equivalent; do not silently merge stale evidence. Current artifact 16433109504, run 48606100047, unexpired, digest sha256:9327ba40a497a64f5cf0755d9f4837dd8fc2baa53f08536021a4daf6be6f7f0f (API metadata, not downloaded). Current MCP consumer uses generated report, canonical integration pending. Stage 1 audit 5/5 closed; production gate remains open. No retracing.
