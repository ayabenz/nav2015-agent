# Datascrip Custom Process Wave 004

Static source and bounded CALL-graph traces for five warehouse/WMS candidates, expanding coverage into receipt, put-away, packing, and warehouse administration.

| Object | Business-area hint | Selection reason |
|---|---|---|
| Page 50081 — Warehouse Put-away - Handheld | Warehouse put-away | Custom Page, rank 47; 5 indexed procedures and 10 outgoing dependencies |
| Page 50087 — Penerimaan Barang | Goods receipt | Custom Page, rank 86; 1 indexed procedure and 10 outgoing dependencies |
| Page 50091 — Packing List | Packing / shipment preparation | Custom Page, rank 36; 2 indexed procedures and 14 outgoing dependencies |
| Page 50117 — Penerimaan Barang - Handheld | Handheld goods receipt | Custom Page, rank 88; 1 indexed procedure and 10 outgoing dependencies |
| Page 50154 — Item Avail. by Loc Owner | Inventory availability / ownership | Custom Page, rank 68; 20 indexed procedures and 20 outgoing dependencies |

These are static investigation candidates, not confirmed entry points. Trace paths are bounded to CALL depth 2 and 100 nodes per candidate. Branch conditions and effects are source-level analysis only; no branch is claimed to have executed at runtime.
