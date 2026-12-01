# NAV Business Process Inventory

> Automatically generated from ranked object candidates, static CALL dependencies,
> source exports and indexed Table usage. Candidate groups are heuristic, not confirmed
> business processes or proof of runtime execution.

## Scope

- Candidates selected in this batch: 10
- Candidate offset: 30
- Total ranked candidates: 785
- Candidate clusters: 1
- Source traces completed: 10
- Source traces unavailable: 0
- CALL depth limit: 2
- Per-candidate node limit: 150
- Condition analysis: True
- Indexed objects with static entry-point evidence: 4064/4696
- Indexed objects without mapped entry-point evidence: 632
- Static invocation graph: 48884 edges; 29271 possible roots; 705 unresolved references

## Candidate clusters

### Cluster 1: Report 50345, Report 50346, Report 50010

- Basis: `transitive_pairwise_shared_table_usage_in_call_graph`
- Confidence: `heuristic_related_candidates`
- Shared Table universe: Table 112, Table 113, Table 114, Table 115, Table 13, Table 15, Table 156, Table 18, Table 203, Table 21, Table 254, Table 27, Table 3, Table 348, Table 349, Table 379, Table 480, Table 5722, Table 5723, Table 5802, Table 79, Table 91

## Candidate inventory

| Candidate | Domain hint | Role hint | Origin | Score | Procedures | Tables | Trace status |
|---|---|---|---|---:|---:|---:|---|
| Report 50230 — Sales - Credit Memo test | sales (moderate_heuristic) | posting_or_transaction_candidate | CUSTOM | 103 | 19 | 29 | generated |
| Report 50345 — Hasil Penjualan gue | item_master (moderate_heuristic) | read_or_inquiry_candidate | CUSTOM | 103 | 10 | 17 | generated |
| Report 50346 — Hasil Penjualan Backup | item_master (moderate_heuristic) | read_or_inquiry_candidate | CUSTOM | 103 | 10 | 17 | generated |
| Page 50111 — Bayangan VAT Specific Subform | finance (low) | posting_or_transaction_candidate | CUSTOM | 102 | 14 | 5 | generated |
| Report 50010 — Customer/Item Sales tes | sales (moderate_heuristic) | read_or_inquiry_candidate | CUSTOM | 102 | 9 | 14 | generated |
| Page 50091 — Packing List | unclassified (insufficient_lexical_evidence) | data_maintenance_candidate | CUSTOM | 101 | 7 | 2 | generated |
| Page 50101 — STBU | sales (low) | posting_or_transaction_candidate | CUSTOM | 101 | 5 | 7 | generated |
| Page 50115 — Loan List | transfer (moderate_heuristic) | posting_or_transaction_candidate | CUSTOM | 101 | 15 | 8 | generated |
| Page 50293 — Items Avail. inc ownership | ownership (low) | read_or_inquiry_candidate | CUSTOM | 101 | 8 | 5 | generated |
| Page 5703 — Location Card | ownership (low) | read_or_inquiry_candidate | MODIFIED_STANDARD | 101 | 6 | 4 | generated |

## Evidence and limitations

- CALL paths are static dependency-graph edges; they are not runtime call logs.
- Table footprints aggregate indexed usage from procedures reached within configured limits.
- A Table shared by multiple candidates does not prove they are one business process.
- Dynamic RUN targets, UI navigation, job queues and external integration triggers may be missing.
- Each successful candidate trace has a separate Markdown and JSON report with source references and branch effects when requested.
- Missing or ambiguous source exports are reported; no source object is guessed.

## Reproduction

See the command and limits recorded in the companion JSON inventory.
