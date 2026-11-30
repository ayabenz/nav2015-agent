# Datascrip Custom Process Wave 005

Static source and bounded CALL-graph traces for five sales, finance, and reporting candidates selected from the remaining high-ranked CUSTOM inventory.

| Object | Business-area hint | Selection reason |
|---|---|---|
| Report 50386 — Hasil Penjualan Salesman AFR | Sales performance reporting | CUSTOM Report; 9 indexed procedures and 29 outgoing dependencies |
| Report 50230 — Sales - Credit Memo test | Sales credit memo | CUSTOM Report; 8 indexed procedures and 36 outgoing dependencies |
| Report 50345 — Hasil Penjualan gue | Sales reporting | CUSTOM Report; 8 indexed procedures and 28 outgoing dependencies |
| Page 50111 — Bayangan VAT Specific Subform | VAT / sales line configuration | CUSTOM Page; 9 indexed procedures and 8 outgoing dependencies |
| Report 50010 — Customer/Item Sales tes | Customer and item sales analysis | CUSTOM Report; 7 indexed procedures and 19 outgoing dependencies |

These are static investigation candidates, not confirmed entry points. Trace paths are bounded to CALL depth 2 and 100 nodes per candidate. Branch conditions and effects are source-level analysis only; no branch is claimed to have executed at runtime.
