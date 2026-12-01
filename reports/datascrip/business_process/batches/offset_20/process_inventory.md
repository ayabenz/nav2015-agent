# NAV Business Process Inventory

> Automatically generated from ranked object candidates, static CALL dependencies,
> source exports and indexed Table usage. Candidate groups are heuristic, not confirmed
> business processes or proof of runtime execution.

## Scope

- Candidates selected in this batch: 10
- Candidate offset: 20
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

### Cluster 1: Page 50063, Page 50288, Page 50298, Page 50099

- Basis: `transitive_pairwise_shared_table_usage_in_call_graph`
- Confidence: `heuristic_related_candidates`
- Shared Table universe: Table 14, Table 18, Table 27, Table 311, Table 32, Table 349, Table 37, Table 39, Table 44, Table 50003, Table 50004, Table 50013, Table 50014, Table 50017, Table 50022, Table 50044, Table 5714, Table 5722, Table 5723, Table 5741, Table 5902, Table 5913, Table 79, Table 83, Table 91

### Cluster 2: Report 50066, Report 50320, Report 50386

- Basis: `transitive_pairwise_shared_table_usage_in_call_graph`
- Confidence: `heuristic_related_candidates`
- Shared Table universe: Table 112, Table 113, Table 114, Table 115, Table 13, Table 15, Table 156, Table 18, Table 21, Table 254, Table 27, Table 349, Table 379, Table 5722, Table 5723, Table 5802, Table 91

## Candidate inventory

| Candidate | Domain hint | Role hint | Origin | Score | Procedures | Tables | Trace status |
|---|---|---|---|---:|---:|---:|---|
| Page 50063 — P2B Approval subform | item_master (moderate_heuristic) | read_or_inquiry_candidate | CUSTOM | 106 | 16 | 15 | generated |
| Page 50288 — Proforma Sls Invoice | sales (moderate_heuristic) | read_or_inquiry_candidate | CUSTOM | 106 | 12 | 10 | generated |
| Page 5666 — FA Depreciation Books Subform | finance (low) | read_or_inquiry_candidate | MODIFIED_STANDARD | 106 | 9 | 4 | generated |
| Page 50298 — Inventory by Lines subform | item_master (moderate_heuristic) | read_or_inquiry_candidate | CUSTOM | 105 | 19 | 5 | generated |
| Page 50165 — Warehouse Pick - Handheld | warehouse (moderate_heuristic) | posting_or_transaction_candidate | CUSTOM | 104 | 7 | 2 | generated |
| Report 50066 — Hasil Penjualan Salesman test | item_master (moderate_heuristic) | read_or_inquiry_candidate | CUSTOM | 104 | 11 | 17 | generated |
| Report 50320 — Hasil Penjualan Sales AFR | item_master (moderate_heuristic) | read_or_inquiry_candidate | CUSTOM | 104 | 11 | 17 | generated |
| Report 50386 — Hasil Penjualan Salesman AFR | item_master (moderate_heuristic) | read_or_inquiry_candidate | CUSTOM | 104 | 11 | 17 | generated |
| Page 50099 — Items by Owner | ownership (low) | read_or_inquiry_candidate | CUSTOM | 103 | 13 | 6 | generated |
| Page 9087 — Sales Line FactBox | sales (moderate_heuristic) | read_or_inquiry_candidate | MODIFIED_STANDARD | 103 | 48 | 6 | generated |

## Evidence and limitations

- CALL paths are static dependency-graph edges; they are not runtime call logs.
- Table footprints aggregate indexed usage from procedures reached within configured limits.
- A Table shared by multiple candidates does not prove they are one business process.
- Dynamic RUN targets, UI navigation, job queues and external integration triggers may be missing.
- Each successful candidate trace has a separate Markdown and JSON report with source references and branch effects when requested.
- Missing or ambiguous source exports are reported; no source object is guessed.

## Reproduction

See the command and limits recorded in the companion JSON inventory.
