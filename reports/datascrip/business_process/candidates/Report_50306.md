# NAV Business Process: Report 50306

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 50306`
- Maximum call depth: `5`
- Procedures discovered: `6`
- CALL edges: `8`
- Procedures with condition analysis: `6`
- Table metadata loaded: `40`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 6 |
| Call edges | 8 |
| Tables referenced | 36 |
| Unresolved call targets | 0 |
| Table usage MODIFY | 1 |
| Table usage READ | 8 |
| Table usage SOURCE | 1 |
| Table usage VAR | 79 |
| Table usage WRITE | 1 |
| Source effect commit | 1 |
| Source effect record_lookup | 3 |
| Source effect record_write | 1 |

## 3. Procedure call paths

### Codeunit 365.TransferShptTransferFrom

- Depth: 1
- Call path: Report 50306 → Codeunit 365.TransferShptTransferFrom
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.TransferShptTransferTo

- Depth: 1
- Call path: Report 50306 → Codeunit 365.TransferShptTransferTo
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5779.TransferShptPrinted

- Depth: 1
- Call path: Report 50306 → Codeunit 5779.TransferShptPrinted
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5744 | MODIFY | 1 |
| Table 5744 | READ | 1 |
| Table 5744 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5779.txt:37` — `TransferShptHeader.FIND;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5779.txt:39` — `TransferShptHeader.MODIFY;`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5779.txt:40` — `COMMIT;`

---

### Codeunit 365.FormatAddr

- Depth: 2
- Call path: Report 50306 → Codeunit 365.TransferShptTransferFrom → Codeunit 365.FormatAddr
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 9 | READ | 1 |
| Table 98 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (CountryCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit365.txt:38` — `GLSetup.GET;`
- **record_lookup** — IF (CountryCode = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit365.txt:43` — `Country.GET(CountryCode);`

---

### Codeunit 365.Company

- Depth: 3
- Call path: Report 50306 → Codeunit 365.TransferShptTransferFrom → Codeunit 365.FormatAddr → Codeunit 365.Company
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.GeneratePostCodeCity

- Depth: 3
- Call path: Report 50306 → Codeunit 365.TransferShptTransferFrom → Codeunit 365.FormatAddr → Codeunit 365.GeneratePostCodeCity
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

## 4. Condition-to-data lineage

### Codeunit 365.FormatAddr

IF condition: CountryCode = ''
- Source: Codeunit365.txt:37
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CountryCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: Country."Contact Address Format"
- Source: Codeunit365.txt:45
- Table field references:
  - Country -> Table 9 (Country/Region).Contact Address Format [Field 9, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: Country."Address Format"
- Source: Codeunit365.txt:86
- Table field references:
  - Country -> Table 9 (Country/Region).Address Format [Field 8, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ContLineNo < PostCodeCityLineNo
- Source: Codeunit365.txt:98
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (CountryCode = '') = False -> CASE Country."Contact Address Format" unmatched -> CASE Country."Address Format" IN (Country."Address Format"::"Blank Line+Post Code+City")
    - Unresolved incoming values: ContLineNo, PostCodeCityLineNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 365.GeneratePostCodeCity

CASE condition: Country."Address Format"
- Source: Codeunit365.txt:143
- Table field references:
  - Country -> Table 9 (Country/Region).Address Format [Field 8, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostCode <> ''
- Source: Codeunit365.txt:146
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE Country."Address Format" IN (Country."Address Format"::"Post Code+City")
    - Unresolved incoming values: PostCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (County <> '') AND (PostCode <> '')
- Source: Codeunit365.txt:154
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE Country."Address Format" IN (Country."Address Format"::"City+County+Post Code")
    - Unresolved incoming values: County, PostCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostCode = ''
- Source: Codeunit365.txt:159
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE Country."Address Format" IN (Country."Address Format"::"City+County+Post Code") -> IF ((County <> '') AND (PostCode <> '')) = False
    - Unresolved incoming values: PostCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (County = '') AND (PostCode <> '')
- Source: Codeunit365.txt:163
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE Country."Address Format" IN (Country."Address Format"::"City+County+Post Code") -> IF ((County <> '') AND (PostCode <> '')) = False -> IF (PostCode = '') = False
    - Unresolved incoming values: County, PostCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostCode <> ''
- Source: Codeunit365.txt:168
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE Country."Address Format" IN (Country."Address Format"::"City+Post Code")
    - Unresolved incoming values: PostCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostCode <> ''
- Source: Codeunit365.txt:176
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE Country."Address Format" IN (Country."Address Format"::"Blank Line+Post Code+City")
    - Unresolved incoming values: PostCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 5744 — Transfer Shipment Header | MODIFY | 1 | 1 |
| Table 5050 — Contact | READ | 1 | 0 |
| Table 5079 — Marketing Setup | READ | 1 | 0 |
| Table 5201 — Alternative Address | READ | 1 | 0 |
| Table 5744 — Transfer Shipment Header | READ | 1 | 1 |
| Table 9 — Country/Region | READ | 2 | 0 |
| Table 98 — General Ledger Setup | READ | 2 | 0 |
| Table 5766 — Warehouse Activity Header | SOURCE | 1 | 0 |
| Table 110 — Sales Shipment Header | VAR | 3 | 0 |
| Table 112 — Sales Invoice Header | VAR | 3 | 0 |
| Table 114 — Sales Cr.Memo Header | VAR | 3 | 0 |
| Table 120 — Purch. Rcpt. Header | VAR | 3 | 0 |
| Table 122 — Purch. Inv. Header | VAR | 3 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | VAR | 3 | 0 |
| Table 18 — Customer | VAR | 1 | 0 |
| Table 23 — Vendor | VAR | 1 | 0 |
| Table 270 — Bank Account | VAR | 1 | 0 |
| Table 287 — Customer Bank Account | VAR | 1 | 0 |
| Table 288 — Vendor Bank Account | VAR | 1 | 0 |
| Table 36 — Sales Header | VAR | 3 | 0 |
| Table 38 — Purchase Header | VAR | 3 | 0 |
| Table 50043 — Bayangan Sales Invoice Header | VAR | 2 | 1 |
| Table 5050 — Contact | VAR | 3 | 0 |
| Table 5051 — Contact Alt. Address | VAR | 1 | 0 |
| Table 5079 — Marketing Setup | VAR | 1 | 0 |
| Table 5107 — Sales Header Archive | VAR | 2 | 0 |
| Table 5109 — Purchase Header Archive | VAR | 3 | 0 |
| Table 5200 — Employee | VAR | 3 | 0 |
| Table 5201 — Alternative Address | VAR | 2 | 0 |
| Table 5714 — Responsibility Center | VAR | 1 | 0 |
| Table 5740 — Transfer Header | VAR | 2 | 0 |
| Table 5744 — Transfer Shipment Header | VAR | 3 | 1 |
| Table 5746 — Transfer Receipt Header | VAR | 2 | 0 |
| Table 5900 — Service Header | VAR | 5 | 0 |
| Table 5965 — Service Contract Header | VAR | 2 | 0 |
| Table 5990 — Service Shipment Header | VAR | 3 | 0 |
| Table 5992 — Service Invoice Header | VAR | 2 | 0 |
| Table 5994 — Service Cr.Memo Header | VAR | 2 | 0 |
| Table 6650 — Return Shipment Header | VAR | 3 | 0 |
| Table 6660 — Return Receipt Header | VAR | 3 | 0 |
| Table 79 — Company Information | VAR | 1 | 0 |
| Table 9 — Country/Region | VAR | 3 | 0 |
| Table 98 — General Ledger Setup | VAR | 1 | 0 |
| Table 5744 — Transfer Shipment Header | WRITE | 1 | 1 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 365.Company | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.FormatAddr | CHANGED | Codeunit 365.Company | MODIFIED_STANDARD |
| Codeunit 365.FormatAddr | CHANGED | Codeunit 365.GeneratePostCodeCity | MODIFIED_STANDARD |
| Codeunit 365.TransferShptTransferFrom | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |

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
