# NAV Business Process: Codeunit 50052

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 50052`
- Maximum call depth: `5`
- Procedures discovered: `2`
- CALL edges: `0`
- Procedures with condition analysis: `2`
- Table metadata loaded: `2`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 2 |
| Call edges | 0 |
| Tables referenced | 2 |
| Unresolved call targets | 0 |
| Table usage MODIFY | 2 |
| Table usage VAR | 2 |
| Table usage WRITE | 2 |
| Source effect error | 2 |
| Source effect record_write | 2 |

## 3. Procedure call paths

### Codeunit 50052.ReOpenPackingList

- Depth: 0
- Call path: Codeunit 50052.ReOpenPackingList
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50025 | MODIFY | 1 |
| Table 50025 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — IF (tPLH.Status = tPLH.Status::Registered) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50052.txt:44` — `tPLH.MODIFY;`

---

### Codeunit 50052.ReOpenPenerimaanBarang

- Depth: 0
- Call path: Codeunit 50052.ReOpenPenerimaanBarang
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50031 | MODIFY | 1 |
| Table 50031 | WRITE | 1 |

**Source-level effects by branch**

- **error** — IF (PenerimaanBrgHdr."Applied Status" = PenerimaanBrgHdr."Applied Status"::"Completely Applied") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50052.txt:23` — `ERROR('Cannot Reopen Penerimaan Barang With Completely Applied Status');`
- **error** — IF (PenerimaanBrgHdr."Applied Status" IN [PenerimaanBrgHdr."Applied Status"::"Completely Applied",PenerimaanBrgHdr."Applied Status"::"Undo Shipment"
        ,PenerimaanBrgHdr."Applied Status"::"PO Proforma"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50052.txt:27` — `ERROR('Cannot Reopen Penerimaan Barang With Completely Applied/Undo Shipment/PO Proforma Status');`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50052.txt:31` — `PenerimaanBrgHdr.MODIFY;`

---

## 4. Condition-to-data lineage

### Codeunit 50052.ReOpenPackingList

IF condition: tPLH.Status = tPLH.Status::Registered
- Source: Codeunit50052.txt:38
- Table field references:
  - tPLH -> Table 50025 (Packing List Header).Status [Field 14, Option]
- Option member: Status::Registered - resolved; allowed values: Open, Registered
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: tPLH.Status
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50052.ReOpenPenerimaanBarang

IF condition: PenerimaanBrgHdr."Applied Status" = PenerimaanBrgHdr."Applied Status"::"Completely Applied"
- Source: Codeunit50052.txt:22
- Table field references:
  - PenerimaanBrgHdr -> Table 50031 (Penerimaan Barang Header).Applied Status [Field 9, Option]
- Option member: Applied Status::Completely Applied - resolved; allowed values: Open, Partially Applied, Completely Applied, Undo Shipment, PO Proforma
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PenerimaanBrgHdr."Applied Status"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PenerimaanBrgHdr."Applied Status" IN [PenerimaanBrgHdr."Applied Status"::"Completely Applied",PenerimaanBrgHdr."Applied Status"::"Undo Shipment"         ,PenerimaanBrgHdr."Applied Status"::"PO Proforma"]
- Source: Codeunit50052.txt:25
- Table field references:
  - PenerimaanBrgHdr -> Table 50031 (Penerimaan Barang Header).Applied Status [Field 9, Option]
- Option member: Applied Status::Completely Applied - resolved; allowed values: Open, Partially Applied, Completely Applied, Undo Shipment, PO Proforma
- Option member: Applied Status::Undo Shipment - resolved; allowed values: Open, Partially Applied, Completely Applied, Undo Shipment, PO Proforma
- Option member: Applied Status::PO Proforma - resolved; allowed values: Open, Partially Applied, Completely Applied, Undo Shipment, PO Proforma
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PenerimaanBrgHdr."Applied Status" = PenerimaanBrgHdr."Applied Status"::"Completely Applied") = True
    - Unresolved incoming values: PenerimaanBrgHdr."Applied Status"
  - Incoming path 2: IF (PenerimaanBrgHdr."Applied Status" = PenerimaanBrgHdr."Applied Status"::"Completely Applied") = False
    - Unresolved incoming values: PenerimaanBrgHdr."Applied Status"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 50025 — Packing List Header | MODIFY | 1 | 1 |
| Table 50031 — Penerimaan Barang Header | MODIFY | 1 | 1 |
| Table 50025 — Packing List Header | VAR | 1 | 1 |
| Table 50031 — Penerimaan Barang Header | VAR | 1 | 1 |
| Table 50025 — Packing List Header | WRITE | 1 | 1 |
| Table 50031 — Penerimaan Barang Header | WRITE | 1 | 1 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

No cross-origin procedure CALL transitions were found in the traced subgraph.

## 8. Evidence limitations

- Only CALL edges already present in the dependency graph are traversed.
- CALL edges targeting indexed object nodes (for example Var.RUN) are reported as object_dispatch_targets and are not expanded into guessed procedures.
- Only CALL targets absent from both the procedure and object indexes are classified as unresolved.
- Calls absent from the graph, dynamic dispatch, triggers and implicit side effects are not discovered.
- Missing or ambiguous source exports are reported rather than inferred.
- Depth is measured in procedure-call edges; starting all procedures of an object begins at depth zero.
- Each procedure has one shortest first-discovered call_path; alternate paths are retained in call_edges, not collapsed into a single asserted execution path.
- Branch-effect counts are syntactic source occurrences, not execution counts.
- A source-level MODIFY/INSERT/DELETE is not proof that the database change committed.
- Record filter and snapshot conclusions require explicit supported input values; absent values remain unknown.
- Assignment provenance reports visible symbolic assignments only; unknown calls, VAR side effects, and implicit NAV behavior may make values unresolved.

## 9. Reproducibility

The companion JSON file contains the full trace payload, including source-resolution status,
condition trees, assignment/filter analysis, graph edges, and branch-effect evidence.
