# Datascrip Custom Process Wave 003

Static source and bounded CALL-graph traces for five additional candidates, expanding investigation into inventory ownership, sales reporting, and DMS integration.

| Object | Business-area hint | Selection reason |
|---|---|---|
| Page 50298 — Inventory by Lines subform | Inventory / ownership | Custom Page, rank 24; 7 indexed procedures and 13 outgoing dependencies |
| Page 50099 — Items by Owner | Inventory ownership | Custom Page, rank 29; 3 indexed procedures and 15 outgoing dependencies |
| Report 50066 — Hasil Penjualan Salesman test | Sales reporting | Custom Report, rank 26; 9 indexed procedures and 29 outgoing dependencies |
| Report 50320 — Hasil Penjualan Sales AFR | Sales reporting | Custom Report, rank 27; 9 indexed procedures and 29 outgoing dependencies |
| XMLport 50098 — DMS Universal XMLport | DMS / data exchange | Custom XMLport, rank 59; 13 indexed procedures and 16 outgoing dependencies |

These are static investigation candidates, not confirmed entry points. Trace paths are bounded to CALL depth 2 and 100 nodes per candidate. Branch conditions and effects are source-level analysis only; no branch is claimed to have executed at runtime.
