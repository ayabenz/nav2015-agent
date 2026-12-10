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
