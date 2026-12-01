# NAV Business Process Inventory

> Automatically generated from ranked object candidates, static CALL dependencies,
> source exports and indexed Table usage. Candidate groups are heuristic, not confirmed
> business processes or proof of runtime execution.

## Scope

- Candidates selected in this batch: 10
- Candidate offset: 40
- Total ranked candidates: 785
- Candidate clusters: 1
- Source traces completed: 9
- Source traces unavailable: 1
- CALL depth limit: 2
- Per-candidate node limit: 150
- Condition analysis: True
- Indexed objects with static entry-point evidence: 4064/4696
- Indexed objects without mapped entry-point evidence: 632
- Static invocation graph: 48884 edges; 29271 possible roots; 705 unresolved references

## Candidate clusters

### Cluster 1: Report 50039, Report 50120, Report 50121, Report 50122, Report 50344

- Basis: `transitive_pairwise_shared_table_usage_in_call_graph`
- Confidence: `heuristic_related_candidates`
- Shared Table universe: Table 112, Table 156, Table 18, Table 203, Table 21, Table 27, Table 32, Table 348, Table 349, Table 480, Table 5722, Table 5723, Table 5802, Table 79, Table 91

## Candidate inventory

| Candidate | Domain hint | Role hint | Origin | Score | Procedures | Tables | Trace status |
|---|---|---|---|---:|---:|---:|---|
| Report 50036 — Landed Cost (Detail) | item_master (low) | read_or_inquiry_candidate | CUSTOM | 101 | 6 | 11 | generated |
| Report 50039 — SGMP AGC | item_master (moderate_heuristic) | read_or_inquiry_candidate | CUSTOM | 101 | 8 | 9 | generated |
| Report 50120 — Customer/Item Sales backup | sales (moderate_heuristic) | read_or_inquiry_candidate | CUSTOM | 101 | 8 | 14 | generated |
| Report 50121 — Customer/Item Sales test2 | sales (moderate_heuristic) | read_or_inquiry_candidate | CUSTOM | 101 | 8 | 12 | generated |
| Report 50122 — Customer/Item Sales test | sales (moderate_heuristic) | read_or_inquiry_candidate | CUSTOM | 101 | 8 | 14 | generated |
| Report 50344 — Customer/Item Sales_ | sales (moderate_heuristic) | read_or_inquiry_candidate | CUSTOM | 101 | 8 | 14 | generated |
| Page 50081 — Warehouse Put-away - Handheld | warehouse (moderate_heuristic) | read_or_inquiry_candidate | CUSTOM | 100 | 6 | 1 | generated |
| Page 50116 — Return Loan List | transfer (moderate_heuristic) | posting_or_transaction_candidate | CUSTOM | 100 | 14 | 7 | generated |
| Page 50120 — Admin WMS Role Center | unclassified (insufficient_lexical_evidence) | undetermined | CUSTOM | 100 | 0 | 0 | unavailable |
| Page 50289 — Proforma Sls Invoice Subform | finance (moderate_heuristic) | posting_or_transaction_candidate | CUSTOM | 100 | 13 | 8 | generated |

## Evidence and limitations

- CALL paths are static dependency-graph edges; they are not runtime call logs.
- Table footprints aggregate indexed usage from procedures reached within configured limits.
- A Table shared by multiple candidates does not prove they are one business process.
- Dynamic RUN targets, UI navigation, job queues and external integration triggers may be missing.
- Each successful candidate trace has a separate Markdown and JSON report with source references and branch effects when requested.
- Missing or ambiguous source exports are reported; no source object is guessed.

## Reproduction

See the command and limits recorded in the companion JSON inventory.
