# NAV Business Process Inventory

> **Legacy snapshot:** this report describes the old sequential inventory batch (offset 0, 10 candidates). It is retained for historical reference and is superseded by [`candidate_manifest.json`](candidate_manifest.json) from Hardened Inventory run [#47139467286](https://github.com/ayabenz/nav2015-agent/actions/runs/47139467286). Do not interpret this 10-candidate report as the aggregate 785-candidate result.

> Automatically generated from ranked object candidates, static CALL dependencies,
> source exports and indexed Table usage. Candidate groups are heuristic, not confirmed
> business processes or proof of runtime execution.

## Scope

- Candidates selected in this batch: 10
- Candidate offset: 0
- Total ranked candidates: 785
- Candidate clusters: 3
- Source traces completed: 10
- Source traces unavailable: 0
- CALL depth limit: 2
- Per-candidate node limit: 150
- Condition analysis: True
- Indexed objects with static entry-point evidence: 4064/4696
- Indexed objects without mapped entry-point evidence: 632
- Static invocation graph: 48884 edges; 29271 possible roots; 705 unresolved references

## Candidate clusters

### Cluster 1: Page 46, Page 47, Page 54, Page 55

- Basis: `transitive_pairwise_shared_table_usage_in_call_graph`
- Confidence: `heuristic_related_candidates`
- Shared Table universe: Table 111, Table 112, Table 120, Table 121, Table 15, Table 156, Table 19, Table 24, Table 246, Table 27, Table 279, Table 280, Table 290, Table 311, Table 312, Table 313, Table 32, Table 325, Table 336, Table 337, Table 36, Table 37, Table 38, Table 39, Table 4, Table 5714, Table 98, Table 99000829, Table 99000849

### Cluster 2: Page 50162, Page 5769

- Basis: `transitive_pairwise_shared_table_usage_in_call_graph`
- Confidence: `heuristic_related_candidates`
- Shared Table universe: Table 14, Table 27, Table 32, Table 37, Table 39, Table 50031, Table 50032, Table 50033, Table 5406, Table 5407, Table 5700, Table 5741, Table 5767, Table 5768, Table 7302, Table 7316, Table 7317, Table 7319, Table 7321, Table 7332, Table 7334, Table 901

### Cluster 3: Page 50201, Page 50202

- Basis: `transitive_pairwise_shared_table_usage_in_call_graph`
- Confidence: `heuristic_related_candidates`
- Shared Table universe: Table 122, Table 124, Table 15, Table 173, Table 174, Table 175, Table 23, Table 25, Table 27, Table 279, Table 308, Table 310, Table 312, Table 36, Table 37, Table 38, Table 39, Table 4, Table 413, Table 414, Table 428, Table 429, Table 43, Table 452, Table 454, Table 464, Table 50041, Table 50063, Table 5109, Table 5404, Table 5765, Table 77, Table 79, Table 9, Table 91, Table 98

## Candidate inventory

| Candidate | Domain hint | Role hint | Origin | Score | Procedures | Tables | Trace status |
|---|---|---|---|---:|---:|---:|---|
| Page 46 — Sales Order Subform | sales (moderate_heuristic) | posting_or_transaction_candidate | MODIFIED_STANDARD | 110 | 93 | 24 | generated |
| Page 47 — Sales Invoice Subform | sales (moderate_heuristic) | posting_or_transaction_candidate | MODIFIED_STANDARD | 110 | 74 | 17 | generated |
| Page 50000 — Loan | transfer (moderate_heuristic) | posting_or_transaction_candidate | CUSTOM | 110 | 23 | 10 | generated |
| Page 50054 — P2B Transaction | inventory (low) | posting_or_transaction_candidate | CUSTOM | 110 | 29 | 14 | generated |
| Page 50162 — Whse. Put-away Sub - Handheld | warehouse (moderate_heuristic) | read_or_inquiry_candidate | CUSTOM | 110 | 33 | 15 | generated |
| Page 50201 — PO Approval | purchase (moderate_heuristic) | data_exchange_candidate | CUSTOM | 110 | 78 | 36 | generated |
| Page 50202 — PO Subtitute Approval | purchase (moderate_heuristic) | data_exchange_candidate | CUSTOM | 110 | 79 | 36 | generated |
| Page 54 — Purchase Order Subform | item_master (moderate_heuristic) | posting_or_transaction_candidate | MODIFIED_STANDARD | 110 | 77 | 20 | generated |
| Page 55 — Purch. Invoice Subform | item_master (moderate_heuristic) | posting_or_transaction_candidate | MODIFIED_STANDARD | 110 | 72 | 17 | generated |
| Page 5769 — Whse. Receipt Subform | warehouse (moderate_heuristic) | posting_or_transaction_candidate | MODIFIED_STANDARD | 110 | 34 | 15 | generated |

## Evidence and limitations

- CALL paths are static dependency-graph edges; they are not runtime call logs.
- Table footprints aggregate indexed usage from procedures reached within configured limits.
- A Table shared by multiple candidates does not prove they are one business process.
- Dynamic RUN targets, UI navigation, job queues and external integration triggers may be missing.
- Each successful candidate trace has a separate Markdown and JSON report with source references and branch effects when requested.
- Missing or ambiguous source exports are reported; no source object is guessed.

## Reproduction

See the command and limits recorded in the companion JSON inventory.
