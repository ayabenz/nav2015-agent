# Datascrip Custom Process Wave 002

Static source and bounded CALL-graph traces for five additional high-ranked custom candidates, selected to expand coverage beyond P2B and purchase approval.

| Object | Business-area hint | Selection reason |
|---|---|---|
| Page 50004 — Return Loan | Loan return | Custom Page, rank 18; 8 indexed procedures and 33 outgoing dependencies |
| Page 50155 — Item Avail. by Loc Owner Lines | Inventory availability / ownership | Custom Page, rank 20; 7 indexed procedures and 21 outgoing dependencies |
| Page 50063 — P2B Approval subform | P2B approval | Custom Page, rank 21; 6 indexed procedures and 23 outgoing dependencies |
| Page 50288 — Proforma Sls Invoice | Sales proforma | Custom Page, rank 22; 6 indexed procedures and 28 outgoing dependencies |
| Page 50165 — Warehouse Pick - Handheld | Warehouse handheld picking | Custom Page, rank 25; 5 indexed procedures and 14 outgoing dependencies |

These are static investigation candidates, not confirmed entry points. Trace paths are bounded to CALL depth 2 and 100 nodes per candidate. Branch conditions and effects are source-level analysis only; no branch is claimed to have executed at runtime.
