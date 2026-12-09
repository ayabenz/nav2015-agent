# NAV Business Process: Codeunit 231

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 231`
- Maximum call depth: `2`
- Procedures discovered: `1`
- CALL edges: `2`
- Procedures with condition analysis: `1`
- Table metadata loaded: `5`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 1 |
| Call edges | 2 |
| Tables referenced | 5 |
| Unresolved call targets | 0 |
| Table usage READ | 13 |
| Table usage SOURCE | 1 |
| Table usage VAR | 6 |
| Source effect error | 1 |
| Source effect exit | 2 |
| Source effect message | 3 |
| Source effect record_filter | 2 |
| Source effect record_lookup | 2 |
| Source effect record_validation | 1 |

## 3. Procedure call paths

### Codeunit 231.Code

- Depth: 0
- Call path: Codeunit 231.Code
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 242 | READ | 1 |
| Table 5601 | READ | 3 |
| Table 80 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit231.txt:99-100` — `WITH GenJnlLine DO BEGIN
        GenJnlTemplate.GET("Journal Template Name");`
- **record_lookup** — IF (GenJnlTemplate.Type = GenJnlTemplate.Type::Jobs) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit231.txt:102` — `SourceCodeSetup.GET;`
- **error** — IF (GenJnlTemplate.Type = GenJnlTemplate.Type::Jobs) THEN → IF (GenJnlTemplate."Source Code" = SourceCodeSetup."Job G/L WIP") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit231.txt:104-105` — `ERROR(Text006,GenJnlTemplate.FIELDCAPTION("Source Code"),GenJnlTemplate.TABLECAPTION,
              SourceCodeSetup.FIELDCAPTION("Job G/L WIP"),SourceCodeSetup.TABLECAPTION);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit231.txt:107` — `GenJnlTemplate.TESTFIELD("Force Posting Report",FALSE);`
- **exit** — IF (NOT CONFIRM(Text001,FALSE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit231.txt:112` — `EXIT;`
- **record_filter** — IF ("Account Type" = "Account Type"::"Fixed Asset") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit231.txt:115` — `FALedgEntry.SETRANGE("FA No.","Account No.");`
- **record_filter** — IF ("Account Type" = "Account Type"::"Fixed Asset") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit231.txt:116` — `FALedgEntry.SETRANGE("FA Posting Type","FA Posting Type"::"Acquisition Cost");`
- **exit** — IF ("Account Type" = "Account Type"::"Fixed Asset") THEN → IF (FALedgEntry.FINDFIRST AND "Depr. Acquisition Cost") THEN → IF (NOT CONFIRM(Text005,FALSE,FIELDCAPTION("Depr. Acquisition Cost"))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit231.txt:119` — `EXIT;`
- **message** — IF ("Line No." = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit231.txt:127` — `MESSAGE(Text002)`
- **message** — IF ("Line No." = 0) ELSE → IF (TempJnlBatchName = "Journal Batch Name") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit231.txt:130` — `MESSAGE(Text003)`
- **message** — IF ("Line No." = 0) ELSE → IF (TempJnlBatchName = "Journal Batch Name") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit231.txt:132-134` — `MESSAGE(
              Text004,
              "Journal Batch Name");`

---

## 4. Condition-to-data lineage

### Codeunit 231.Code

IF condition: GenJnlTemplate.Type = GenJnlTemplate.Type::Jobs
- Source: Codeunit231.txt:101
- Table field references:
  - GenJnlTemplate -> Table 80 (Gen. Journal Template).Type [Field 9, Option]
- Option member: Type::Jobs - resolved; allowed values: General, Sales, Purchases, Cash Receipts, Payments, Assets, Intercompany, Jobs
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlTemplate.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlTemplate."Source Code" = SourceCodeSetup."Job G/L WIP"
- Source: Codeunit231.txt:103
- Table field references:
  - GenJnlTemplate -> Table 80 (Gen. Journal Template).Source Code [Field 10, Code10]
  - SourceCodeSetup -> Table 242 (Source Code Setup).Job G/L WIP [Field 1001, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlTemplate.Type = GenJnlTemplate.Type::Jobs) = True
    - Unresolved incoming values: GenJnlTemplate."Source Code", SourceCodeSetup."Job G/L WIP"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlTemplate.Recurring AND (GETFILTER("Posting Date") <> '')
- Source: Codeunit231.txt:108
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlTemplate.Type = GenJnlTemplate.Type::Jobs) = True -> IF (GenJnlTemplate."Source Code" = SourceCodeSetup."Job G/L WIP") = True
  - Incoming path 2: IF (GenJnlTemplate.Type = GenJnlTemplate.Type::Jobs) = True -> IF (GenJnlTemplate."Source Code" = SourceCodeSetup."Job G/L WIP") = False
  - Incoming path 3: IF (GenJnlTemplate.Type = GenJnlTemplate.Type::Jobs) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CONFIRM(Text001,FALSE)
- Source: Codeunit231.txt:111
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlTemplate.Type = GenJnlTemplate.Type::Jobs) = True -> IF (GenJnlTemplate."Source Code" = SourceCodeSetup."Job G/L WIP") = True -> IF (GenJnlTemplate.Recurring AND (GETFILTER("Posting Date") <> '')) = True
    - Unresolved incoming values: Text001
  - Incoming path 2: IF (GenJnlTemplate.Type = GenJnlTemplate.Type::Jobs) = True -> IF (GenJnlTemplate."Source Code" = SourceCodeSetup."Job G/L WIP") = False -> IF (GenJnlTemplate.Recurring AND (GETFILTER("Posting Date") <> '')) = True
    - Unresolved incoming values: Text001
  - Incoming path 3: IF (GenJnlTemplate.Type = GenJnlTemplate.Type::Jobs) = False -> IF (GenJnlTemplate.Recurring AND (GETFILTER("Posting Date") <> '')) = True
    - Unresolved incoming values: Text001
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Account Type" = "Account Type"::"Fixed Asset"
- Source: Codeunit231.txt:114
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlTemplate.Type = GenJnlTemplate.Type::Jobs) = True -> IF (GenJnlTemplate."Source Code" = SourceCodeSetup."Job G/L WIP") = True -> IF (GenJnlTemplate.Recurring AND (GETFILTER("Posting Date") <> '')) = True -> IF (NOT CONFIRM(Text001,FALSE)) = True
  - Incoming path 2: IF (GenJnlTemplate.Type = GenJnlTemplate.Type::Jobs) = True -> IF (GenJnlTemplate."Source Code" = SourceCodeSetup."Job G/L WIP") = False -> IF (GenJnlTemplate.Recurring AND (GETFILTER("Posting Date") <> '')) = True -> IF (NOT CONFIRM(Text001,FALSE)) = True
  - Incoming path 3: IF (GenJnlTemplate.Type = GenJnlTemplate.Type::Jobs) = False -> IF (GenJnlTemplate.Recurring AND (GETFILTER("Posting Date") <> '')) = True -> IF (NOT CONFIRM(Text001,FALSE)) = True
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FALedgEntry.FINDFIRST AND "Depr. Acquisition Cost"
- Source: Codeunit231.txt:117
- Table field references:
  - FALedgEntry.FINDFIRST AND: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlTemplate.Type = GenJnlTemplate.Type::Jobs) = True -> IF (GenJnlTemplate."Source Code" = SourceCodeSetup."Job G/L WIP") = True -> IF (GenJnlTemplate.Recurring AND (GETFILTER("Posting Date") <> '')) = True -> IF (NOT CONFIRM(Text001,FALSE)) = True -> IF ("Account Type" = "Account Type"::"Fixed Asset") = True
    - Unresolved incoming values: FALedgEntry.FINDFIRST AND
  - Incoming path 2: IF (GenJnlTemplate.Type = GenJnlTemplate.Type::Jobs) = True -> IF (GenJnlTemplate."Source Code" = SourceCodeSetup."Job G/L WIP") = False -> IF (GenJnlTemplate.Recurring AND (GETFILTER("Posting Date") <> '')) = True -> IF (NOT CONFIRM(Text001,FALSE)) = True -> IF ("Account Type" = "Account Type"::"Fixed Asset") = True
    - Unresolved incoming values: FALedgEntry.FINDFIRST AND
  - Incoming path 3: IF (GenJnlTemplate.Type = GenJnlTemplate.Type::Jobs) = False -> IF (GenJnlTemplate.Recurring AND (GETFILTER("Posting Date") <> '')) = True -> IF (NOT CONFIRM(Text001,FALSE)) = True -> IF ("Account Type" = "Account Type"::"Fixed Asset") = True
    - Unresolved incoming values: FALedgEntry.FINDFIRST AND
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CONFIRM(Text005,FALSE,FIELDCAPTION("Depr. Acquisition Cost"))
- Source: Codeunit231.txt:118
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlTemplate.Type = GenJnlTemplate.Type::Jobs) = True -> IF (GenJnlTemplate."Source Code" = SourceCodeSetup."Job G/L WIP") = True -> IF (GenJnlTemplate.Recurring AND (GETFILTER("Posting Date") <> '')) = True -> IF (NOT CONFIRM(Text001,FALSE)) = True -> IF ("Account Type" = "Account Type"::"Fixed Asset") = True -> IF (FALedgEntry.FINDFIRST AND "Depr. Acquisition Cost") = True
    - Unresolved incoming values: Text005
  - Incoming path 2: IF (GenJnlTemplate.Type = GenJnlTemplate.Type::Jobs) = True -> IF (GenJnlTemplate."Source Code" = SourceCodeSetup."Job G/L WIP") = False -> IF (GenJnlTemplate.Recurring AND (GETFILTER("Posting Date") <> '')) = True -> IF (NOT CONFIRM(Text001,FALSE)) = True -> IF ("Account Type" = "Account Type"::"Fixed Asset") = True -> IF (FALedgEntry.FINDFIRST AND "Depr. Acquisition Cost") = True
    - Unresolved incoming values: Text005
  - Incoming path 3: IF (GenJnlTemplate.Type = GenJnlTemplate.Type::Jobs) = False -> IF (GenJnlTemplate.Recurring AND (GETFILTER("Posting Date") <> '')) = True -> IF (NOT CONFIRM(Text001,FALSE)) = True -> IF ("Account Type" = "Account Type"::"Fixed Asset") = True -> IF (FALedgEntry.FINDFIRST AND "Depr. Acquisition Cost") = True
    - Unresolved incoming values: Text005
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Line No." = 0
- Source: Codeunit231.txt:126
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlTemplate."Source Code" = SourceCodeSetup."Job G/L WIP") = True -> IF (GenJnlTemplate.Recurring AND (GETFILTER("Posting Date") <> '')) = True -> IF (NOT CONFIRM(Text001,FALSE)) = True -> IF ("Account Type" = "Account Type"::"Fixed Asset") = True -> IF (FALedgEntry.FINDFIRST AND "Depr. Acquisition Cost") = True -> IF (NOT CONFIRM(Text005,FALSE,FIELDCAPTION("Depr. Acquisition Cost"))) = True
  - Incoming path 2: IF (GenJnlTemplate."Source Code" = SourceCodeSetup."Job G/L WIP") = False -> IF (GenJnlTemplate.Recurring AND (GETFILTER("Posting Date") <> '')) = True -> IF (NOT CONFIRM(Text001,FALSE)) = True -> IF ("Account Type" = "Account Type"::"Fixed Asset") = True -> IF (FALedgEntry.FINDFIRST AND "Depr. Acquisition Cost") = True -> IF (NOT CONFIRM(Text005,FALSE,FIELDCAPTION("Depr. Acquisition Cost"))) = True
  - Incoming path 3: IF (GenJnlTemplate.Type = GenJnlTemplate.Type::Jobs) = False -> IF (GenJnlTemplate.Recurring AND (GETFILTER("Posting Date") <> '')) = True -> IF (NOT CONFIRM(Text001,FALSE)) = True -> IF ("Account Type" = "Account Type"::"Fixed Asset") = True -> IF (FALedgEntry.FINDFIRST AND "Depr. Acquisition Cost") = True -> IF (NOT CONFIRM(Text005,FALSE,FIELDCAPTION("Depr. Acquisition Cost"))) = True
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempJnlBatchName = "Journal Batch Name"
- Source: Codeunit231.txt:129
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlTemplate.Recurring AND (GETFILTER("Posting Date") <> '')) = True -> IF (NOT CONFIRM(Text001,FALSE)) = True -> IF ("Account Type" = "Account Type"::"Fixed Asset") = True -> IF (FALedgEntry.FINDFIRST AND "Depr. Acquisition Cost") = True -> IF (NOT CONFIRM(Text005,FALSE,FIELDCAPTION("Depr. Acquisition Cost"))) = True -> IF ("Line No." = 0) = False
    - Unresolved incoming values: TempJnlBatchName
  - Incoming path 2: IF (GenJnlTemplate.Recurring AND (GETFILTER("Posting Date") <> '')) = True -> IF (NOT CONFIRM(Text001,FALSE)) = True -> IF ("Account Type" = "Account Type"::"Fixed Asset") = True -> IF (FALedgEntry.FINDFIRST AND "Depr. Acquisition Cost") = True -> IF (NOT CONFIRM(Text005,FALSE,FIELDCAPTION("Depr. Acquisition Cost"))) = True -> IF ("Line No." = 0) = False
    - Unresolved incoming values: TempJnlBatchName
  - Incoming path 3: IF (GenJnlTemplate.Recurring AND (GETFILTER("Posting Date") <> '')) = True -> IF (NOT CONFIRM(Text001,FALSE)) = True -> IF ("Account Type" = "Account Type"::"Fixed Asset") = True -> IF (FALedgEntry.FINDFIRST AND "Depr. Acquisition Cost") = True -> IF (NOT CONFIRM(Text005,FALSE,FIELDCAPTION("Depr. Acquisition Cost"))) = True -> IF ("Line No." = 0) = False
    - Unresolved incoming values: TempJnlBatchName
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FIND('=><') OR (TempJnlBatchName <> "Journal Batch Name")
- Source: Codeunit231.txt:136
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlTemplate.Type = GenJnlTemplate.Type::Jobs) = True -> CASE 
    - Unresolved incoming values: TempJnlBatchName
  - Incoming path 2: CASE 
    - Unresolved incoming values: TempJnlBatchName
  - Incoming path 3: CASE 
    - Unresolved incoming values: TempJnlBatchName
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 21 — Cust. Ledger Entry | READ | 6 | 1 |
| Table 242 — Source Code Setup | READ | 1 | 0 |
| Table 5601 — FA Ledger Entry | READ | 3 | 0 |
| Table 80 — Gen. Journal Template | READ | 1 | 0 |
| Table 81 — Gen. Journal Line | READ | 2 | 1 |
| Table 81 — Gen. Journal Line | SOURCE | 1 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 1 | 1 |
| Table 242 — Source Code Setup | VAR | 1 | 0 |
| Table 5601 — FA Ledger Entry | VAR | 1 | 0 |
| Table 80 — Gen. Journal Template | VAR | 1 | 0 |
| Table 81 — Gen. Journal Line | VAR | 2 | 0 |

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
