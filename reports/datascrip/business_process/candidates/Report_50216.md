# NAV Business Process: Report 50216

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 50216`
- Maximum call depth: `2`
- Procedures discovered: `1`
- CALL edges: `1`
- Procedures with condition analysis: `1`
- Table metadata loaded: `2`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 1 |
| Call edges | 1 |
| Tables referenced | 3 |
| Unresolved call targets | 0 |
| Table usage READ | 9 |
| Table usage SOURCE | 1 |
| Table usage VAR | 2 |
| Source effect record_filter | 9 |
| Source effect record_lookup | 3 |

## 3. Procedure call paths

### Report 50216.GetCustPriceGroup

- Depth: 0
- Call path: Report 50216.GetCustPriceGroup
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 12

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 112 | READ | 9 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50216.txt:187` — `SlsInvHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50216.txt:188` — `SlsInvHeader.SETRANGE("Sell-to Customer No.",CustNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50216.txt:189` — `SlsInvHeader.SETFILTER("Customer Price Group",'DEALER');`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50216.txt:190` — `dealer := SlsInvHeader.COUNT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50216.txt:192` — `SlsInvHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50216.txt:193` — `SlsInvHeader.SETRANGE("Sell-to Customer No.",CustNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50216.txt:194` — `SlsInvHeader.SETFILTER("Customer Price Group",'HYPER');`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50216.txt:195` — `hyper := SlsInvHeader.COUNT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50216.txt:197` — `SlsInvHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50216.txt:198` — `SlsInvHeader.SETRANGE("Sell-to Customer No.",CustNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50216.txt:199` — `SlsInvHeader.SETFILTER("Customer Price Group",'ENDUSER');`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50216.txt:200` — `enduser := SlsInvHeader.COUNT;`

---

## 4. Condition-to-data lineage

### Report 50216.GetCustPriceGroup

IF condition: (dealer <> 0) OR (enduser <> 0) OR (hyper <> 0)
- Source: Report50216.txt:203
- Assignment provenance: path_specific; symbolic only, not evaluated
    - dealer := SlsInvHeader.COUNT (source line 190)
      - Upstream SlsInvHeader.COUNT has no tracked assignment on this path
    - enduser := SlsInvHeader.COUNT (source line 200)
      - Upstream SlsInvHeader.COUNT has no tracked assignment on this path
    - hyper := SlsInvHeader.COUNT (source line 195)
      - Upstream SlsInvHeader.COUNT has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (dealer >= hyper) AND (enduser <= dealer )
- Source: Report50216.txt:204
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((dealer <> 0) OR (enduser <> 0) OR (hyper <> 0)) = True
    - dealer := SlsInvHeader.COUNT (source line 190)
      - Upstream SlsInvHeader.COUNT has no tracked assignment on this path
    - hyper := SlsInvHeader.COUNT (source line 195)
      - Upstream SlsInvHeader.COUNT has no tracked assignment on this path
    - enduser := SlsInvHeader.COUNT (source line 200)
      - Upstream SlsInvHeader.COUNT has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (hyper >= enduser)
- Source: Report50216.txt:206
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((dealer <> 0) OR (enduser <> 0) OR (hyper <> 0)) = True -> IF ((dealer >= hyper) AND (enduser <= dealer )) = False
    - hyper := SlsInvHeader.COUNT (source line 195)
      - Upstream SlsInvHeader.COUNT has no tracked assignment on this path
    - enduser := SlsInvHeader.COUNT (source line 200)
      - Upstream SlsInvHeader.COUNT has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (enduser > hyper) OR (enduser > dealer)
- Source: Report50216.txt:208
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((dealer <> 0) OR (enduser <> 0) OR (hyper <> 0)) = True -> IF ((dealer >= hyper) AND (enduser <= dealer )) = False -> IF ((hyper >= enduser)) = False
    - enduser := SlsInvHeader.COUNT (source line 200)
      - Upstream SlsInvHeader.COUNT has no tracked assignment on this path
    - hyper := SlsInvHeader.COUNT (source line 195)
      - Upstream SlsInvHeader.COUNT has no tracked assignment on this path
    - dealer := SlsInvHeader.COUNT (source line 190)
      - Upstream SlsInvHeader.COUNT has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 112 — Sales Invoice Header | READ | 9 | 1 |
| Table 18 — Customer | SOURCE | 1 | 1 |
| Table 112 — Sales Invoice Header | VAR | 1 | 1 |
| Table 21 — Cust. Ledger Entry | VAR | 1 | 1 |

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
