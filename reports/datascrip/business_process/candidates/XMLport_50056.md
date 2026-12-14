# NAV Business Process: XMLport 50056

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `XMLport 50056`
- Maximum call depth: `5`
- Procedures discovered: `8`
- CALL edges: `8`
- Procedures with condition analysis: `8`
- Table metadata loaded: `13`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 8 |
| Call edges | 8 |
| Tables referenced | 13 |
| Unresolved call targets | 0 |
| Table usage MODIFY | 3 |
| Table usage READ | 52 |
| Table usage SOURCE | 1 |
| Table usage VALIDATE | 2 |
| Table usage VAR | 21 |
| Table usage WRITE | 3 |
| Source effect exit | 7 |
| Source effect record_filter | 5 |
| Source effect record_lookup | 1 |

## 3. Procedure call paths

### XMLport 50056.getNextDocumentNo

- Depth: 0
- Call path: XMLport 50056.getNextDocumentNo
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 232 | READ | 1 |
| Table 81 | READ | 3 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `XMLPort50056.txt:279` — `GenJnlBatch.GET(JournalTemplateName, JournalBatchName);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `XMLPort50056.txt:280` — `GenJnlLine.SETRANGE("Journal Template Name", JournalTemplateName);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `XMLPort50056.txt:281` — `GenJnlLine.SETRANGE("Journal Batch Name", JournalBatchName);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `XMLPort50056.txt:290` — `EXIT(DocumentNo);`

---

### XMLport 50056.getNextLineNo

- Depth: 0
- Call path: XMLport 50056.getNextLineNo
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 81 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `XMLPort50056.txt:264` — `GenJnlLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `XMLPort50056.txt:265` — `GenJnlLine.SETRANGE(GenJnlLine."Journal Template Name", 'CASH RECEI');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `XMLPort50056.txt:266` — `GenJnlLine.SETRANGE(GenJnlLine."Journal Batch Name", JournalBatchName);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `XMLPort50056.txt:270` — `EXIT(lineNo + 10000);`

---

### XMLport 50056.SelectStr

- Depth: 0
- Call path: XMLport 50056.SelectStr
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (SplitCounter = number) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `XMLPort50056.txt:255` — `ExitValue += FORMAT(options[i]);`

---

### XMLport 50056.strReplace

- Depth: 0
- Call path: XMLport 50056.strReplace
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `XMLPort50056.txt:240` — `EXIT (st)`

---

### XMLport 50056.strToDate

- Depth: 0
- Call path: XMLport 50056.strToDate
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `XMLPort50056.txt:310` — `EXIT(mDate);`

---

### Codeunit 396.TryGetNextNo

- Depth: 1
- Call path: XMLport 50056.getNextDocumentNo → Codeunit 396.TryGetNextNo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (NoSeriesMgt.RUN) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:319` — `EXIT(NoSeriesMgt.GetNextNo2);`

---

### Codeunit 396.GetNextNo1

- Depth: 2
- Call path: XMLport 50056.getNextDocumentNo → Codeunit 396.TryGetNextNo → Codeunit 396.GetNextNo1
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 396.GetNextNo2

- Depth: 2
- Call path: XMLport 50056.getNextDocumentNo → Codeunit 396.TryGetNextNo → Codeunit 396.GetNextNo2
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:330` — `EXIT(TryNo);`

---

## 4. Condition-to-data lineage

### XMLport 50056.getNextDocumentNo

IF condition: GenJnlLine.FINDLAST
- Source: XMLPort50056.txt:282
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlLine.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlBatch."No. Series" <> ''
- Source: XMLPort50056.txt:285
- Table field references:
  - GenJnlBatch -> Table 232 (Gen. Journal Batch).No. Series [Field 7, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine.FINDLAST) = False
    - Unresolved incoming values: GenJnlBatch."No. Series"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### XMLport 50056.getNextLineNo

IF condition: GenJnlLine.FINDLAST
- Source: XMLPort50056.txt:267
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlLine.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### XMLport 50056.SelectStr

IF condition: SplitCounter = number
- Source: XMLPort50056.txt:254
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SplitCounter, number
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### XMLport 50056.strToDate

IF condition: strDate <> ''
- Source: XMLPort50056.txt:300
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: strDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 396.TryGetNextNo

IF condition: NoSeriesMgt.RUN
- Source: Codeunit396.txt:318
- Table field references:
  - NoSeriesMgt.RUN: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NoSeriesMgt.RUN
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 309 — No. Series Line | MODIFY | 3 | 1 |
| Table 232 — Gen. Journal Batch | READ | 1 | 1 |
| Table 308 — No. Series | READ | 13 | 1 |
| Table 309 — No. Series Line | READ | 12 | 1 |
| Table 310 — No. Series Relationship | READ | 8 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 1 | 1 |
| Table 312 — Purchases & Payables Setup | READ | 1 | 1 |
| Table 313 — Inventory Setup | READ | 1 | 1 |
| Table 5769 — Warehouse Setup | READ | 1 | 1 |
| Table 5911 — Service Mgt. Setup | READ | 1 | 1 |
| Table 7301 — Warehouse Employee | READ | 3 | 1 |
| Table 81 — Gen. Journal Line | READ | 8 | 1 |
| Table 91 — User Setup | READ | 2 | 1 |
| Table 81 — Gen. Journal Line | SOURCE | 1 | 1 |
| Table 309 — No. Series Line | VALIDATE | 2 | 1 |
| Table 232 — Gen. Journal Batch | VAR | 1 | 1 |
| Table 308 — No. Series | VAR | 1 | 0 |
| Table 309 — No. Series Line | VAR | 6 | 0 |
| Table 310 — No. Series Relationship | VAR | 1 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 1 | 1 |
| Table 312 — Purchases & Payables Setup | VAR | 1 | 1 |
| Table 313 — Inventory Setup | VAR | 1 | 1 |
| Table 36 — Sales Header | VAR | 2 | 1 |
| Table 5769 — Warehouse Setup | VAR | 1 | 1 |
| Table 5911 — Service Mgt. Setup | VAR | 1 | 1 |
| Table 7301 — Warehouse Employee | VAR | 1 | 1 |
| Table 81 — Gen. Journal Line | VAR | 3 | 1 |
| Table 91 — User Setup | VAR | 1 | 1 |
| Table 309 — No. Series Line | WRITE | 3 | 1 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| XMLport 50056.getNextDocumentNo | CUSTOM | Codeunit 396.TryGetNextNo | MODIFIED_STANDARD |

These are dependency-graph CALL edges crossing object-origin classifications, not proof that the call executed.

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
