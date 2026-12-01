# NAV Business Process Inventory

> Automatically generated from ranked object candidates, static CALL dependencies,
> source exports and indexed Table usage. Candidate groups are heuristic, not confirmed
> business processes or proof of runtime execution.

## Scope

- Candidates selected in this batch: 10
- Candidate offset: 10
- Total ranked candidates: 785
- Candidate clusters: 2
- Source traces completed: 10
- Source traces unavailable: 0
- CALL depth limit: 2
- Per-candidate node limit: 150
- Condition analysis: True
- Indexed objects with static entry-point evidence: 4064/4696
- Indexed objects without mapped entry-point evidence: 632
- Static invocation graph: 48884 edges; 29271 possible roots; 705 unresolved references

## Candidate clusters

### Cluster 1: Page 6631, Page 6641, Page 96, Page 98

- Basis: `transitive_pairwise_shared_table_usage_in_call_graph`
- Confidence: `heuristic_related_candidates`
- Shared Table universe: Table 111, Table 121, Table 15, Table 156, Table 19, Table 24, Table 246, Table 27, Table 279, Table 280, Table 290, Table 311, Table 312, Table 32, Table 336, Table 337, Table 36, Table 37, Table 38, Table 39, Table 4, Table 98, Table 99000829, Table 99000849

### Cluster 2: Page 5771, Page 5780, Page 7336

- Basis: `transitive_pairwise_shared_table_usage_in_call_graph`
- Confidence: `heuristic_related_candidates`
- Shared Table universe: Table 14, Table 27, Table 32, Table 37, Table 39, Table 5406, Table 5407, Table 5741, Table 5766, Table 5767, Table 7302, Table 7317, Table 7319, Table 7320, Table 7321, Table 7325, Table 7332, Table 7334, Table 900, Table 901, Table 904

## Candidate inventory

| Candidate | Domain hint | Role hint | Origin | Score | Procedures | Tables | Trace status |
|---|---|---|---|---:|---:|---:|---|
| Page 5771 — Whse. Put-away Subform | warehouse (moderate_heuristic) | read_or_inquiry_candidate | MODIFIED_STANDARD | 110 | 35 | 16 | generated |
| Page 5780 — Whse. Pick Subform | warehouse (moderate_heuristic) | read_or_inquiry_candidate | MODIFIED_STANDARD | 110 | 36 | 16 | generated |
| Page 6631 — Sales Return Order Subform | sales (moderate_heuristic) | posting_or_transaction_candidate | MODIFIED_STANDARD | 110 | 70 | 18 | generated |
| Page 6641 — Purchase Return Order Subform | item_master (moderate_heuristic) | posting_or_transaction_candidate | MODIFIED_STANDARD | 110 | 59 | 18 | generated |
| Page 7336 — Whse. Shipment Subform | warehouse (moderate_heuristic) | posting_or_transaction_candidate | MODIFIED_STANDARD | 110 | 23 | 12 | generated |
| Page 96 — Sales Cr. Memo Subform | sales (moderate_heuristic) | posting_or_transaction_candidate | MODIFIED_STANDARD | 110 | 65 | 16 | generated |
| Page 98 — Purch. Cr. Memo Subform | item_master (moderate_heuristic) | posting_or_transaction_candidate | MODIFIED_STANDARD | 110 | 59 | 16 | generated |
| Page 50004 — Return Loan | transfer (moderate_heuristic) | posting_or_transaction_candidate | CUSTOM | 108 | 21 | 7 | generated |
| Page 7316 — Warehouse Movement Subform | warehouse (moderate_heuristic) | read_or_inquiry_candidate | MODIFIED_STANDARD | 108 | 17 | 3 | generated |
| Page 50155 — Item Avail. by Loc Owner Lines | item_master (moderate_heuristic) | read_or_inquiry_candidate | CUSTOM | 107 | 33 | 5 | generated |

## Evidence and limitations

- CALL paths are static dependency-graph edges; they are not runtime call logs.
- Table footprints aggregate indexed usage from procedures reached within configured limits.
- A Table shared by multiple candidates does not prove they are one business process.
- Dynamic RUN targets, UI navigation, job queues and external integration triggers may be missing.
- Each successful candidate trace has a separate Markdown and JSON report with source references and branch effects when requested.
- Missing or ambiguous source exports are reported; no source object is guessed.

## Reproduction

See the command and limits recorded in the companion JSON inventory.
