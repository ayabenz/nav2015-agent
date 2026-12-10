# NAV Business Process: Page 202

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Page 202`
- Maximum call depth: `5`
- Procedures discovered: `1`
- CALL edges: `1`
- Procedures with condition analysis: `1`
- Table metadata loaded: `51`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 1 |
| Call edges | 1 |
| Tables referenced | 50 |
| Unresolved call targets | 0 |
| Table usage READ | 219 |
| Table usage REF | 139 |
| Table usage SOURCE | 1 |
| Table usage VAR | 59 |

## 3. Procedure call paths

### Page 344.SetDoc

- Depth: 1
- Call path: Page 202 → Page 344.SetDoc
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

## 4. Condition-to-data lineage

No parsed IF/CASE conditions with provenance metadata were available in this trace.

This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 1004 — Job WIP Entry | READ | 3 | 0 |
| Table 1005 — Job WIP G/L Entry | READ | 4 | 0 |
| Table 110 — Sales Shipment Header | READ | 8 | 0 |
| Table 1104 — Cost Entry | READ | 4 | 0 |
| Table 112 — Sales Invoice Header | READ | 8 | 0 |
| Table 114 — Sales Cr.Memo Header | READ | 8 | 0 |
| Table 120 — Purch. Rcpt. Header | READ | 4 | 0 |
| Table 122 — Purch. Inv. Header | READ | 4 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | READ | 4 | 0 |
| Table 130 — Incoming Document | READ | 3 | 0 |
| Table 1305 — Mini Pages Mapping | READ | 1 | 0 |
| Table 169 — Job Ledger Entry | READ | 4 | 0 |
| Table 17 — G/L Entry | READ | 4 | 0 |
| Table 18 — Customer | READ | 1 | 0 |
| Table 203 — Res. Ledger Entry | READ | 4 | 0 |
| Table 21 — Cust. Ledger Entry | READ | 5 | 0 |
| Table 23 — Vendor | READ | 1 | 0 |
| Table 25 — Vendor Ledger Entry | READ | 10 | 0 |
| Table 254 — VAT Entry | READ | 4 | 0 |
| Table 271 — Bank Account Ledger Entry | READ | 4 | 0 |
| Table 272 — Check Ledger Entry | READ | 4 | 0 |
| Table 281 — Phys. Inventory Ledger Entry | READ | 4 | 0 |
| Table 297 — Issued Reminder Header | READ | 4 | 0 |
| Table 300 — Reminder/Fin. Charge Entry | READ | 4 | 0 |
| Table 304 — Issued Fin. Charge Memo Header | READ | 4 | 0 |
| Table 32 — Item Ledger Entry | READ | 4 | 0 |
| Table 36 — Sales Header | READ | 5 | 0 |
| Table 379 — Detailed Cust. Ledg. Entry | READ | 5 | 0 |
| Table 380 — Detailed Vendor Ledg. Entry | READ | 5 | 0 |
| Table 5405 — Production Order | READ | 3 | 0 |
| Table 5601 — FA Ledger Entry | READ | 4 | 0 |
| Table 5625 — Maintenance Ledger Entry | READ | 4 | 0 |
| Table 5629 — Ins. Coverage Ledger Entry | READ | 4 | 0 |
| Table 5744 — Transfer Shipment Header | READ | 3 | 0 |
| Table 5746 — Transfer Receipt Header | READ | 3 | 0 |
| Table 5802 — Value Entry | READ | 4 | 0 |
| Table 5832 — Capacity Ledger Entry | READ | 4 | 0 |
| Table 5900 — Service Header | READ | 4 | 0 |
| Table 5907 — Service Ledger Entry | READ | 5 | 0 |
| Table 5908 — Warranty Ledger Entry | READ | 5 | 0 |
| Table 5990 — Service Shipment Header | READ | 7 | 0 |
| Table 5992 — Service Invoice Header | READ | 7 | 0 |
| Table 5994 — Service Cr.Memo Header | READ | 7 | 0 |
| Table 6650 — Return Shipment Header | READ | 4 | 0 |
| Table 6660 — Return Receipt Header | READ | 8 | 0 |
| Table 7312 — Warehouse Entry | READ | 4 | 0 |
| Table 7319 — Posted Whse. Receipt Line | READ | 5 | 0 |
| Table 7323 — Posted Whse. Shipment Line | READ | 5 | 0 |
| Table 910 — Posted Assembly Header | READ | 2 | 0 |
| Table 1004 — Job WIP Entry | REF | 2 | 0 |
| Table 1005 — Job WIP G/L Entry | REF | 2 | 0 |
| Table 110 — Sales Shipment Header | REF | 5 | 0 |
| Table 1104 — Cost Entry | REF | 2 | 0 |
| Table 112 — Sales Invoice Header | REF | 5 | 0 |
| Table 114 — Sales Cr.Memo Header | REF | 5 | 0 |
| Table 120 — Purch. Rcpt. Header | REF | 4 | 0 |
| Table 122 — Purch. Inv. Header | REF | 4 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | REF | 4 | 0 |
| Table 130 — Incoming Document | REF | 2 | 0 |
| Table 169 — Job Ledger Entry | REF | 2 | 0 |
| Table 17 — G/L Entry | REF | 2 | 0 |
| Table 203 — Res. Ledger Entry | REF | 2 | 0 |
| Table 21 — Cust. Ledger Entry | REF | 4 | 0 |
| Table 25 — Vendor Ledger Entry | REF | 4 | 0 |
| Table 254 — VAT Entry | REF | 2 | 0 |
| Table 271 — Bank Account Ledger Entry | REF | 2 | 0 |
| Table 272 — Check Ledger Entry | REF | 2 | 0 |
| Table 281 — Phys. Inventory Ledger Entry | REF | 2 | 0 |
| Table 297 — Issued Reminder Header | REF | 4 | 0 |
| Table 300 — Reminder/Fin. Charge Entry | REF | 2 | 0 |
| Table 304 — Issued Fin. Charge Memo Header | REF | 4 | 0 |
| Table 32 — Item Ledger Entry | REF | 2 | 0 |
| Table 36 — Sales Header | REF | 3 | 0 |
| Table 379 — Detailed Cust. Ledg. Entry | REF | 3 | 0 |
| Table 380 — Detailed Vendor Ledg. Entry | REF | 3 | 0 |
| Table 5405 — Production Order | REF | 2 | 0 |
| Table 5601 — FA Ledger Entry | REF | 2 | 0 |
| Table 5625 — Maintenance Ledger Entry | REF | 2 | 0 |
| Table 5629 — Ins. Coverage Ledger Entry | REF | 2 | 0 |
| Table 5744 — Transfer Shipment Header | REF | 3 | 0 |
| Table 5746 — Transfer Receipt Header | REF | 3 | 0 |
| Table 5802 — Value Entry | REF | 2 | 0 |
| Table 5832 — Capacity Ledger Entry | REF | 2 | 0 |
| Table 5900 — Service Header | REF | 3 | 0 |
| Table 5907 — Service Ledger Entry | REF | 3 | 0 |
| Table 5908 — Warranty Ledger Entry | REF | 3 | 0 |
| Table 5990 — Service Shipment Header | REF | 5 | 0 |
| Table 5992 — Service Invoice Header | REF | 5 | 0 |
| Table 5994 — Service Cr.Memo Header | REF | 5 | 0 |
| Table 6650 — Return Shipment Header | REF | 4 | 0 |
| Table 6660 — Return Receipt Header | REF | 5 | 0 |
| Table 7312 — Warehouse Entry | REF | 2 | 0 |
| Table 7319 — Posted Whse. Receipt Line | REF | 3 | 0 |
| Table 7323 — Posted Whse. Shipment Line | REF | 3 | 0 |
| Table 910 — Posted Assembly Header | REF | 2 | 0 |
| Table 265 — Document Entry | SOURCE | 1 | 0 |
| Table 1004 — Job WIP Entry | VAR | 1 | 0 |
| Table 1005 — Job WIP G/L Entry | VAR | 1 | 0 |
| Table 110 — Sales Shipment Header | VAR | 1 | 0 |
| Table 1104 — Cost Entry | VAR | 1 | 0 |
| Table 112 — Sales Invoice Header | VAR | 1 | 0 |
| Table 114 — Sales Cr.Memo Header | VAR | 1 | 0 |
| Table 120 — Purch. Rcpt. Header | VAR | 1 | 0 |
| Table 122 — Purch. Inv. Header | VAR | 1 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | VAR | 1 | 0 |
| Table 130 — Incoming Document | VAR | 1 | 0 |
| Table 1305 — Mini Pages Mapping | VAR | 1 | 0 |
| Table 169 — Job Ledger Entry | VAR | 1 | 0 |
| Table 17 — G/L Entry | VAR | 1 | 0 |
| Table 18 — Customer | VAR | 2 | 0 |
| Table 203 — Res. Ledger Entry | VAR | 1 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 1 | 0 |
| Table 23 — Vendor | VAR | 2 | 0 |
| Table 25 — Vendor Ledger Entry | VAR | 2 | 0 |
| Table 254 — VAT Entry | VAR | 1 | 0 |
| Table 271 — Bank Account Ledger Entry | VAR | 1 | 0 |
| Table 272 — Check Ledger Entry | VAR | 1 | 0 |
| Table 281 — Phys. Inventory Ledger Entry | VAR | 1 | 0 |
| Table 297 — Issued Reminder Header | VAR | 1 | 0 |
| Table 300 — Reminder/Fin. Charge Entry | VAR | 1 | 0 |
| Table 304 — Issued Fin. Charge Memo Header | VAR | 1 | 0 |
| Table 32 — Item Ledger Entry | VAR | 1 | 0 |
| Table 36 — Sales Header | VAR | 5 | 0 |
| Table 379 — Detailed Cust. Ledg. Entry | VAR | 1 | 0 |
| Table 380 — Detailed Vendor Ledg. Entry | VAR | 1 | 0 |
| Table 5405 — Production Order | VAR | 1 | 0 |
| Table 5601 — FA Ledger Entry | VAR | 1 | 0 |
| Table 5625 — Maintenance Ledger Entry | VAR | 1 | 0 |
| Table 5629 — Ins. Coverage Ledger Entry | VAR | 1 | 0 |
| Table 5744 — Transfer Shipment Header | VAR | 1 | 0 |
| Table 5746 — Transfer Receipt Header | VAR | 1 | 0 |
| Table 5802 — Value Entry | VAR | 1 | 0 |
| Table 5832 — Capacity Ledger Entry | VAR | 1 | 0 |
| Table 5900 — Service Header | VAR | 4 | 0 |
| Table 5907 — Service Ledger Entry | VAR | 1 | 0 |
| Table 5908 — Warranty Ledger Entry | VAR | 1 | 0 |
| Table 5990 — Service Shipment Header | VAR | 1 | 0 |
| Table 5992 — Service Invoice Header | VAR | 1 | 0 |
| Table 5994 — Service Cr.Memo Header | VAR | 1 | 0 |
| Table 6650 — Return Shipment Header | VAR | 1 | 0 |
| Table 6660 — Return Receipt Header | VAR | 1 | 0 |
| Table 7312 — Warehouse Entry | VAR | 1 | 0 |
| Table 7319 — Posted Whse. Receipt Line | VAR | 1 | 0 |
| Table 7323 — Posted Whse. Shipment Line | VAR | 1 | 0 |
| Table 910 — Posted Assembly Header | VAR | 1 | 0 |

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
