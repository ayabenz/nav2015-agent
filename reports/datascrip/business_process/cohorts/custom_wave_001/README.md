# Datascrip Custom Process Wave 001

Static source and bounded CALL-graph traces for four high-ranked custom entry candidates.

| Object | Business-area hint | Selection reason |
|---|---|---|
| Page 50054 — P2B Transaction | P2B transaction | Custom Page with 10 indexed procedures and 34 outgoing dependencies |
| Page 50162 — Whse. Put-away Sub - Handheld | Warehouse handheld | Custom Page with 13 indexed procedures and 22 outgoing dependencies |
| Page 50201 — PO Approval | Purchase approval | Custom Page with 11 indexed procedures and 80 outgoing dependencies |
| Page 50202 — PO Subtitute Approval | Purchase approval | Custom Page with 11 indexed procedures and 79 outgoing dependencies |

These are static investigation candidates, not confirmed entry points. Trace paths are bounded to CALL depth 2 and 100 nodes per candidate. Branch conditions and effects are source-level analysis only; no branch is claimed to have executed at runtime.
