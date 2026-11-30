# NAV Business Process Inventory

> Automatically generated from ranked object candidates, static CALL dependencies,
> source exports and indexed Table usage. Candidate groups are heuristic, not confirmed
> business processes or proof of runtime execution.

## Scope

- Candidates selected in this batch: 3
- Candidate offset: 0
- Total ranked candidates: 785
- Candidate clusters: 1
- Source traces completed: 3
- Source traces unavailable: 0
- CALL depth limit: 2
- Per-candidate node limit: 150
- Condition analysis: True
- Indexed objects with static entry-point evidence: 4073/4696
- Indexed objects without mapped entry-point evidence: 623
- Static invocation graph: 47988 edges; 26626 possible roots; 733 unresolved references

## Candidate clusters

### Cluster 1: Page 46, Page 47

- Basis: `transitive_pairwise_shared_table_usage_in_call_graph`
- Confidence: `heuristic_related_candidates`
- Shared Table universe: Table 111, Table 112, Table 120, Table 15, Table 156, Table 19, Table 246, Table 27, Table 279, Table 280, Table 290, Table 311, Table 313, Table 32, Table 325, Table 336, Table 337, Table 36, Table 37, Table 38, Table 4, Table 5714, Table 98, Table 99000829

## Candidate inventory

| Candidate | Domain hint | Role hint | Origin | Score | Procedures | Tables | Trace status |
|---|---|---|---|---:|---:|---:|---|
| Page 46 — Sales Order Subform | sales (moderate_heuristic) | posting_or_transaction_candidate | MODIFIED_STANDARD | 110 | 93 | 24 | generated |
| Page 47 — Sales Invoice Subform | sales (moderate_heuristic) | posting_or_transaction_candidate | MODIFIED_STANDARD | 110 | 74 | 17 | generated |
| Page 50000 — Loan | transfer (moderate_heuristic) | posting_or_transaction_candidate | CUSTOM | 110 | 23 | 10 | generated |

## Evidence and limitations

- CALL paths are static dependency-graph edges; they are not runtime call logs.
- Table footprints aggregate indexed usage from procedures reached within configured limits.
- A Table shared by multiple candidates does not prove they are one business process.
- Dynamic RUN targets, UI navigation, job queues and external integration triggers may be missing.
- Each successful candidate trace has a separate Markdown and JSON report with source references and branch effects when requested.
- Missing or ambiguous source exports are reported; no source object is guessed.

## Reproduction

See the command and limits recorded in the companion JSON inventory.
