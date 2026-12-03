# NAV Business Process: Page 21

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Page 21`
- Maximum call depth: `2`
- Procedures discovered: `20`
- CALL edges: `21`
- Procedures with condition analysis: `20`
- Table metadata loaded: `66`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 20 |
| Call edges | 21 |
| Tables referenced | 106 |
| Unresolved call targets | 0 |
| Table usage READ | 611 |
| Table usage REF | 140 |
| Table usage RELATION | 32 |
| Table usage SOURCE | 2 |
| Table usage VAR | 270 |
| Table usage WRITE | 61 |
| Source effect commit | 1 |
| Source effect error | 3 |
| Source effect exit | 5 |
| Source effect object_run | 4 |
| Source effect record_filter | 27 |
| Source effect record_lookup | 1 |
| Source effect record_validation | 1 |
| Source effect record_write | 3 |

## 3. Procedure call paths

### Page 21.ActivateFields

- Depth: 0
- Call path: Page 21.ActivateFields
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 21.BlockedCustomer

- Depth: 0
- Call path: Page 21.BlockedCustomer
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3054060` — `CommentLineTemp.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3054061` — `CommentLineTemp.SETRANGE(CommentLineTemp."Table Name",CommentLineTemp."Table Name"::Customer);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3054062` — `CommentLineTemp.SETRANGE("No.","No.");`
- **error** — IF (FormCommentSheet.RUNMODAL = ACTION::LookupOK) THEN → IF (xJumlah = FormCommentSheet.GETRECORDCOUNT) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3054083` — `ERROR('Comment Line perlu ditambahkan ... ');`

---

### Page 21.ContactOnAfterValidate

- Depth: 0
- Call path: Page 21.ContactOnAfterValidate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 21.SetSocialListeningFactboxVisibility

- Depth: 0
- Call path: Page 21.SetSocialListeningFactboxVisibility
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 21.ValidateKodeTransaksi

- Depth: 0
- Call path: Page 21.ValidateKodeTransaksi
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 323 | READ | 1 |

**Source-level effects by branch**

- **error** — IF (VATBusinessPostingGroup.GET("VAT Bus. Posting Group")) THEN → IF (VATBusinessPostingGroup."Tax Type" <> 0) THEN → IF (NOT ItemVariantTransaksi.GET('',PCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3054123` — `ERROR('Kode Transaksi salah ... ');`

---

### Page 21.ValidatePostCode

- Depth: 0
- Call path: Page 21.ValidatePostCode
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 249.AssistEditCustomerVATReg

- Depth: 1
- Call path: Page 21 → Codeunit 249.AssistEditCustomerVATReg
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2786854` — `PAGE.RUNMODAL(PAGE::"VAT Registration Log",VATRegistrationLog);`

---

### Codeunit 6500.CallItemTrackingEntryForm

- Depth: 1
- Call path: Page 21 → Codeunit 6500.CallItemTrackingEntryForm
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 13

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |
| Table 32 | READ | 11 |

**Source-level effects by branch**

- **record_filter** — IF (SourceNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923676` — `ItemLedgEntry.SETCURRENTKEY("Source Type","Source No.","Item No.","Variant Code");`
- **record_filter** — IF (SourceNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923677` — `ItemLedgEntry.SETRANGE("Source No.",SourceNo);`
- **record_filter** — IF (SourceNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923678` — `ItemLedgEntry.SETRANGE("Source Type",SourceType);`
- **record_filter** — IF (SourceNo <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923680` — `ItemLedgEntry.SETCURRENTKEY("Item No.",Open,"Variant Code");`
- **record_filter** — IF (LocationCode <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923683` — `ItemLedgEntry.SETRANGE("Location Code",LocationCode);`
- **record_lookup** — IF (ItemNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923686` — `Item.GET(ItemNo);`
- **record_validation** — IF (ItemNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923687` — `Item.TESTFIELD("Item Tracking Code");`
- **record_filter** — IF (ItemNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923688` — `ItemLedgEntry.SETRANGE("Item No.",ItemNo);`
- **record_filter** — IF (SourceType = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923691` — `ItemLedgEntry.SETRANGE("Variant Code",VariantCode);`
- **record_filter** — IF (SerialNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923693` — `ItemLedgEntry.SETRANGE("Serial No.",SerialNo);`
- **record_filter** — IF (LotNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923695` — `ItemLedgEntry.SETRANGE("Lot No.",LotNo);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923701` — `TempItemLedgEntry.INSERT;`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923705` — `PAGE.RUNMODAL(PAGE::"Item Tracking Entries",TempItemLedgEntry);`

---

### Codeunit 7600.CustomizedCalendarExistText

- Depth: 1
- Call path: Page 21 → Codeunit 7600.CustomizedCalendarExistText
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (CustomizedChangesExist(SourceType,SourceCode,AdditionalSourceCode,BaseCalendarCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2961513` — `EXIT(Text001);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2961514` — `EXIT(Text002);`

---

### Codeunit 7600.ShowCustomizedCalendar

- Depth: 1
- Call path: Page 21 → Codeunit 7600.ShowCustomizedCalendar
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2961245` — `TempCustomizedCalEntry.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2961251` — `TempCustomizedCalEntry.INSERT;`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2961252` — `PAGE.RUN(PAGE::"Customized Calendar Entries",TempCustomizedCalEntry);`

---

### Codeunit 802.TestSetup

- Depth: 1
- Call path: Page 21 → Codeunit 802.TestSetup
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 800 | READ | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2825462` — `EXIT(NOT OnlineMapSetup.ISEMPTY);`

---

### Codeunit 8612.UpdateFromTemplateSelection

- Depth: 1
- Call path: Page 21 → Codeunit 8612.UpdateFromTemplateSelection
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 8618 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2966664` — `ConfigTemplateHeader.SETRANGE("Table ID",RecRef.NUMBER);`

---

### Codeunit 871.GetCustFactboxVisibility

- Depth: 1
- Call path: Page 21.SetSocialListeningFactboxVisibility → Codeunit 871.GetCustFactboxVisibility
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 124.GETRECORDCOUNT

- Depth: 1
- Call path: Page 21.BlockedCustomer → Page 124.GETRECORDCOUNT
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3083967` — `EXIT(COUNT);`

---

### Page 124.INSERTONLY

- Depth: 1
- Call path: Page 21.BlockedCustomer → Page 124.INSERTONLY
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 124.SETBLOCKED

- Depth: 1
- Call path: Page 21.BlockedCustomer → Page 124.SETBLOCKED
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 21.DrillDownOnEntries

- Depth: 1
- Call path: Page 21 → Table 21.DrillDownOnEntries
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 21 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:5082` — `CustLedgEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:5087` — `CustLedgEntry.SETCURRENTKEY("Customer No.","Posting Date");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:5088` — `CustLedgEntry.SETRANGE(Open,TRUE);`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:5089` — `PAGE.RUN(0,CustLedgEntry);`

---

### Codeunit 249.LogUnloggedVATRegistrationNumbers

- Depth: 2
- Call path: Page 21 → Codeunit 249.AssistEditCustomerVATReg → Codeunit 249.LogUnloggedVATRegistrationNumbers
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 18 | READ | 3 |
| Table 23 | READ | 3 |
| Table 249 | READ | 6 |
| Table 5050 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2786785` — `Customer.SETFILTER("VAT Registration No.",'<>%1','');`
- **record_filter** — IF (Customer.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2786787-2786788` — `REPEAT
          VATRegistrationLog.SETRANGE("VAT Registration No.",Customer."VAT Registration No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2786793` — `Vendor.SETFILTER("VAT Registration No.",'<>%1','');`
- **record_filter** — IF (Vendor.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2786795-2786796` — `REPEAT
          VATRegistrationLog.SETRANGE("VAT Registration No.",Vendor."VAT Registration No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2786801` — `Contact.SETFILTER("VAT Registration No.",'<>%1','');`
- **record_filter** — IF (Contact.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2786803-2786804` — `REPEAT
          VATRegistrationLog.SETRANGE("VAT Registration No.",Contact."VAT Registration No.");`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2786809` — `COMMIT;`

---

### Codeunit 7600.CustomizedChangesExist

- Depth: 2
- Call path: Page 21 → Codeunit 7600.CustomizedCalendarExistText → Codeunit 7600.CustomizedChangesExist
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7602 | READ | 5 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2961501` — `CustCalChange.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2961502` — `CustCalChange.SETRANGE("Source Type",SourceType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2961503` — `CustCalChange.SETRANGE("Source Code",SourceCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2961504` — `CustCalChange.SETRANGE("Additional Source Code",AdditionalSourceCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2961505` — `CustCalChange.SETRANGE("Base Calendar Code",BaseCalendarCode);`
- **exit** — IF (CustCalChange.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2961507` — `EXIT(TRUE);`

---

### Codeunit 8612.UpdateRecord

- Depth: 2
- Call path: Page 21 → Codeunit 8612.UpdateFromTemplateSelection → Codeunit 8612.UpdateRecord
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (TestKeyFields(RecRef)) ELSE → IF (TestKeyFields(RecRef)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2966678` — `ERROR(STRSUBSTNO(Text001,RecRef.NUMBER,RecRef.CAPTION));`

---

## 4. Condition-to-data lineage

### Page 21.BlockedCustomer

IF condition: Pb_Blocked=1
- Source: AllObjects.txt:3054069
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Pb_Blocked
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Pb_Blocked=2
- Source: AllObjects.txt:3054072
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Pb_Blocked=1) = False
    - Unresolved incoming values: Pb_Blocked
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Pb_Blocked=3
- Source: AllObjects.txt:3054075
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Pb_Blocked=1) = False -> IF (Pb_Blocked=2) = False
    - Unresolved incoming values: Pb_Blocked
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FormCommentSheet.RUNMODAL = ACTION::LookupOK
- Source: AllObjects.txt:3054080
- Table field references:
  - FormCommentSheet.RUNMODAL: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Pb_Blocked=1) = True
    - Unresolved incoming values: FormCommentSheet.RUNMODAL, ACTION
  - Incoming path 2: IF (Pb_Blocked=1) = False -> IF (Pb_Blocked=2) = True
    - Unresolved incoming values: FormCommentSheet.RUNMODAL, ACTION
  - Incoming path 3: IF (Pb_Blocked=1) = False -> IF (Pb_Blocked=2) = False -> IF (Pb_Blocked=3) = True
    - Unresolved incoming values: FormCommentSheet.RUNMODAL, ACTION
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: xJumlah = FormCommentSheet.GETRECORDCOUNT
- Source: AllObjects.txt:3054081
- Table field references:
  - FormCommentSheet.GETRECORDCOUNT: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Pb_Blocked=1) = True -> IF (FormCommentSheet.RUNMODAL = ACTION::LookupOK) = True
    - xJumlah := FormCommentSheet.GETRECORDCOUNT (source line 3054079)
      - Upstream FormCommentSheet.GETRECORDCOUNT has no tracked assignment on this path
    - Unresolved incoming values: FormCommentSheet.GETRECORDCOUNT
  - Incoming path 2: IF (Pb_Blocked=1) = False -> IF (Pb_Blocked=2) = True -> IF (FormCommentSheet.RUNMODAL = ACTION::LookupOK) = True
    - xJumlah := FormCommentSheet.GETRECORDCOUNT (source line 3054079)
      - Upstream FormCommentSheet.GETRECORDCOUNT has no tracked assignment on this path
    - Unresolved incoming values: FormCommentSheet.GETRECORDCOUNT
  - Incoming path 3: IF (Pb_Blocked=1) = False -> IF (Pb_Blocked=2) = False -> IF (Pb_Blocked=3) = True -> IF (FormCommentSheet.RUNMODAL = ACTION::LookupOK) = True
    - xJumlah := FormCommentSheet.GETRECORDCOUNT (source line 3054079)
      - Upstream FormCommentSheet.GETRECORDCOUNT has no tracked assignment on this path
    - Unresolved incoming values: FormCommentSheet.GETRECORDCOUNT
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Blocked=1)OR(Blocked=2)OR(Blocked=3)
- Source: AllObjects.txt:3054085
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Pb_Blocked=1) = True -> IF (FormCommentSheet.RUNMODAL = ACTION::LookupOK) = True -> IF (xJumlah = FormCommentSheet.GETRECORDCOUNT) = True
    - Unresolved incoming values: Blocked
  - Incoming path 2: IF (Pb_Blocked=1) = False -> IF (Pb_Blocked=2) = True -> IF (FormCommentSheet.RUNMODAL = ACTION::LookupOK) = True -> IF (xJumlah = FormCommentSheet.GETRECORDCOUNT) = True
    - Unresolved incoming values: Blocked
  - Incoming path 3: IF (Pb_Blocked=1) = False -> IF (Pb_Blocked=2) = False -> IF (Pb_Blocked=3) = True -> IF (FormCommentSheet.RUNMODAL = ACTION::LookupOK) = True -> IF (xJumlah = FormCommentSheet.GETRECORDCOUNT) = True
    - Unresolved incoming values: Blocked
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Blocked=3) AND _IsBlockPermanent
- Source: AllObjects.txt:3054090
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Pb_Blocked=1) = True -> IF (FormCommentSheet.RUNMODAL = ACTION::LookupOK) = True -> IF (xJumlah = FormCommentSheet.GETRECORDCOUNT) = True -> IF ((Blocked=1)OR(Blocked=2)OR(Blocked=3)) = True
    - Blocked := Blocked (source line 3054086)
      - Depends on Blocked assigned Blocked at line 3054086
    - Unresolved incoming values: _IsBlockPermanent
  - Incoming path 2: IF (Pb_Blocked=1) = False -> IF (Pb_Blocked=2) = True -> IF (FormCommentSheet.RUNMODAL = ACTION::LookupOK) = True -> IF (xJumlah = FormCommentSheet.GETRECORDCOUNT) = True -> IF ((Blocked=1)OR(Blocked=2)OR(Blocked=3)) = True
    - Blocked := Blocked (source line 3054086)
      - Depends on Blocked assigned Blocked at line 3054086
    - Unresolved incoming values: _IsBlockPermanent
  - Incoming path 3: IF (Pb_Blocked=1) = False -> IF (Pb_Blocked=2) = False -> IF (Pb_Blocked=3) = True -> IF (FormCommentSheet.RUNMODAL = ACTION::LookupOK) = True -> IF (xJumlah = FormCommentSheet.GETRECORDCOUNT) = True -> IF ((Blocked=1)OR(Blocked=2)OR(Blocked=3)) = True
    - Blocked := Blocked (source line 3054086)
      - Depends on Blocked assigned Blocked at line 3054086
    - Unresolved incoming values: _IsBlockPermanent
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Blocked Permanent"
- Source: AllObjects.txt:3054096
- Table field references:
  - Rec -> Table 18 (Customer).Blocked Permanent [Field 50017, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Pb_Blocked=1) = True -> IF (FormCommentSheet.RUNMODAL = ACTION::LookupOK) = True -> IF (xJumlah = FormCommentSheet.GETRECORDCOUNT) = True -> IF ((Blocked=1)OR(Blocked=2)OR(Blocked=3)) = False
  - Incoming path 2: IF (Pb_Blocked=1) = False -> IF (Pb_Blocked=2) = True -> IF (FormCommentSheet.RUNMODAL = ACTION::LookupOK) = True -> IF (xJumlah = FormCommentSheet.GETRECORDCOUNT) = True -> IF ((Blocked=1)OR(Blocked=2)OR(Blocked=3)) = False
  - Incoming path 3: IF (Pb_Blocked=1) = False -> IF (Pb_Blocked=2) = False -> IF (Pb_Blocked=3) = True -> IF (FormCommentSheet.RUNMODAL = ACTION::LookupOK) = True -> IF (xJumlah = FormCommentSheet.GETRECORDCOUNT) = True -> IF ((Blocked=1)OR(Blocked=2)OR(Blocked=3)) = False
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Blocked=1)OR(Blocked=2)OR(Blocked=3)
- Source: AllObjects.txt:3054103
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Pb_Blocked=1) = True -> IF (FormCommentSheet.RUNMODAL = ACTION::LookupOK) = False
    - Unresolved incoming values: Blocked
  - Incoming path 2: IF (Pb_Blocked=1) = False -> IF (Pb_Blocked=2) = True -> IF (FormCommentSheet.RUNMODAL = ACTION::LookupOK) = False
    - Unresolved incoming values: Blocked
  - Incoming path 3: IF (Pb_Blocked=1) = False -> IF (Pb_Blocked=2) = False -> IF (Pb_Blocked=3) = True -> IF (FormCommentSheet.RUNMODAL = ACTION::LookupOK) = False
    - Unresolved incoming values: Blocked
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 21.ValidateKodeTransaksi

IF condition: VATBusinessPostingGroup.GET("VAT Bus. Posting Group")
- Source: AllObjects.txt:3054119
- Table field references:
  - Rec -> Table 18 (Customer).VAT Bus. Posting Group [Field 110, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATBusinessPostingGroup."Tax Type" <> 0
- Source: AllObjects.txt:3054121
- Table field references:
  - VATBusinessPostingGroup -> Table 323 (VAT Business Posting Group).Tax Type [Field 50000, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (VATBusinessPostingGroup.GET("VAT Bus. Posting Group")) = True
    - Unresolved incoming values: VATBusinessPostingGroup."Tax Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemVariantTransaksi.GET('',PCode)
- Source: AllObjects.txt:3054122
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (VATBusinessPostingGroup.GET("VAT Bus. Posting Group")) = True -> IF (VATBusinessPostingGroup."Tax Type" <> 0) = True
    - Unresolved incoming values: PCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 21.ValidatePostCode

IF condition: "Customer Posting Group" <> 'FOREIGN'
- Source: AllObjects.txt:3054130
- Table field references:
  - Rec -> Table 18 (Customer).Customer Posting Group [Field 21, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.CallItemTrackingEntryForm

IF condition: SourceNo <> ''
- Source: AllObjects.txt:2923675
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SourceNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LocationCode <> ''
- Source: AllObjects.txt:2923682
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceNo <> '') = True
    - Unresolved incoming values: LocationCode
  - Incoming path 2: IF (SourceNo <> '') = False
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemNo <> ''
- Source: AllObjects.txt:2923685
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceNo <> '') = True -> IF (LocationCode <> '') = True
    - Unresolved incoming values: ItemNo
  - Incoming path 2: IF (SourceNo <> '') = False -> IF (LocationCode <> '') = True
    - Unresolved incoming values: ItemNo
  - Incoming path 3: IF (SourceNo <> '') = True -> IF (LocationCode <> '') = False
    - Unresolved incoming values: ItemNo
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SourceType = 0
- Source: AllObjects.txt:2923690
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceNo <> '') = True -> IF (LocationCode <> '') = True -> IF (ItemNo <> '') = True
    - Unresolved incoming values: SourceType
  - Incoming path 2: IF (SourceNo <> '') = False -> IF (LocationCode <> '') = True -> IF (ItemNo <> '') = True
    - Unresolved incoming values: SourceType
  - Incoming path 3: IF (SourceNo <> '') = True -> IF (LocationCode <> '') = False -> IF (ItemNo <> '') = True
    - Unresolved incoming values: SourceType
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SerialNo <> ''
- Source: AllObjects.txt:2923692
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceNo <> '') = True -> IF (LocationCode <> '') = True -> IF (ItemNo <> '') = True -> IF (SourceType = 0) = True
    - Unresolved incoming values: SerialNo
  - Incoming path 2: IF (SourceNo <> '') = False -> IF (LocationCode <> '') = True -> IF (ItemNo <> '') = True -> IF (SourceType = 0) = True
    - Unresolved incoming values: SerialNo
  - Incoming path 3: IF (SourceNo <> '') = True -> IF (LocationCode <> '') = False -> IF (ItemNo <> '') = True -> IF (SourceType = 0) = True
    - Unresolved incoming values: SerialNo
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LotNo <> ''
- Source: AllObjects.txt:2923694
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceNo <> '') = True -> IF (LocationCode <> '') = True -> IF (ItemNo <> '') = True -> IF (SourceType = 0) = True -> IF (SerialNo <> '') = True
    - Unresolved incoming values: LotNo
  - Incoming path 2: IF (SourceNo <> '') = False -> IF (LocationCode <> '') = True -> IF (ItemNo <> '') = True -> IF (SourceType = 0) = True -> IF (SerialNo <> '') = True
    - Unresolved incoming values: LotNo
  - Incoming path 3: IF (SourceNo <> '') = True -> IF (LocationCode <> '') = False -> IF (ItemNo <> '') = True -> IF (SourceType = 0) = True -> IF (SerialNo <> '') = True
    - Unresolved incoming values: LotNo
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgEntry.FINDSET
- Source: AllObjects.txt:2923697
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceNo <> '') = True -> IF (LocationCode <> '') = True -> IF (ItemNo <> '') = True -> IF (SourceType = 0) = True -> IF (SerialNo <> '') = True -> IF (LotNo <> '') = True
    - Unresolved incoming values: ItemLedgEntry.FINDSET
  - Incoming path 2: IF (SourceNo <> '') = False -> IF (LocationCode <> '') = True -> IF (ItemNo <> '') = True -> IF (SourceType = 0) = True -> IF (SerialNo <> '') = True -> IF (LotNo <> '') = True
    - Unresolved incoming values: ItemLedgEntry.FINDSET
  - Incoming path 3: IF (SourceNo <> '') = True -> IF (LocationCode <> '') = False -> IF (ItemNo <> '') = True -> IF (SourceType = 0) = True -> IF (SerialNo <> '') = True -> IF (LotNo <> '') = True
    - Unresolved incoming values: ItemLedgEntry.FINDSET
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7600.CustomizedCalendarExistText

IF condition: CustomizedChangesExist(SourceType,SourceCode,AdditionalSourceCode,BaseCalendarCode)
- Source: AllObjects.txt:2961512
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SourceType, SourceCode, AdditionalSourceCode, BaseCalendarCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8612.UpdateFromTemplateSelection

IF condition: PAGE.RUNMODAL(PAGE::"Config. Template List",ConfigTemplateHeader,ConfigTemplateHeader.Code) = ACTION::LookupOK
- Source: AllObjects.txt:2966665
- Table field references:
  - ConfigTemplateHeader -> Table 8618 (Config. Template Header).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PAGE, ConfigTemplateHeader, ConfigTemplateHeader.Code, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 249.LogUnloggedVATRegistrationNumbers

IF condition: Customer.FINDSET
- Source: AllObjects.txt:2786786
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Customer.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATRegistrationLog.ISEMPTY
- Source: AllObjects.txt:2786789
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Customer.FINDSET) = True
    - Unresolved incoming values: VATRegistrationLog.ISEMPTY
  - Incoming path 2: IF (Customer.FINDSET) = False
    - Unresolved incoming values: VATRegistrationLog.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Vendor.FINDSET
- Source: AllObjects.txt:2786794
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Customer.FINDSET) = True -> IF (VATRegistrationLog.ISEMPTY) = True
    - Unresolved incoming values: Vendor.FINDSET
  - Incoming path 2: IF (Customer.FINDSET) = False -> IF (VATRegistrationLog.ISEMPTY) = True
    - Unresolved incoming values: Vendor.FINDSET
  - Incoming path 3: IF (Customer.FINDSET) = True -> IF (VATRegistrationLog.ISEMPTY) = False
    - Unresolved incoming values: Vendor.FINDSET
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATRegistrationLog.ISEMPTY
- Source: AllObjects.txt:2786797
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Customer.FINDSET) = True -> IF (VATRegistrationLog.ISEMPTY) = True -> IF (Vendor.FINDSET) = True
    - Unresolved incoming values: VATRegistrationLog.ISEMPTY
  - Incoming path 2: IF (Customer.FINDSET) = False -> IF (VATRegistrationLog.ISEMPTY) = True -> IF (Vendor.FINDSET) = True
    - Unresolved incoming values: VATRegistrationLog.ISEMPTY
  - Incoming path 3: IF (Customer.FINDSET) = True -> IF (VATRegistrationLog.ISEMPTY) = False -> IF (Vendor.FINDSET) = True
    - Unresolved incoming values: VATRegistrationLog.ISEMPTY
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Contact.FINDSET
- Source: AllObjects.txt:2786802
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Customer.FINDSET) = True -> IF (VATRegistrationLog.ISEMPTY) = True -> IF (Vendor.FINDSET) = True -> IF (VATRegistrationLog.ISEMPTY) = True
    - Unresolved incoming values: Contact.FINDSET
  - Incoming path 2: IF (Customer.FINDSET) = False -> IF (VATRegistrationLog.ISEMPTY) = True -> IF (Vendor.FINDSET) = True -> IF (VATRegistrationLog.ISEMPTY) = True
    - Unresolved incoming values: Contact.FINDSET
  - Incoming path 3: IF (Customer.FINDSET) = True -> IF (VATRegistrationLog.ISEMPTY) = False -> IF (Vendor.FINDSET) = True -> IF (VATRegistrationLog.ISEMPTY) = True
    - Unresolved incoming values: Contact.FINDSET
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATRegistrationLog.ISEMPTY
- Source: AllObjects.txt:2786805
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Customer.FINDSET) = True -> IF (VATRegistrationLog.ISEMPTY) = True -> IF (Vendor.FINDSET) = True -> IF (VATRegistrationLog.ISEMPTY) = True -> IF (Contact.FINDSET) = True
    - Unresolved incoming values: VATRegistrationLog.ISEMPTY
  - Incoming path 2: IF (Customer.FINDSET) = False -> IF (VATRegistrationLog.ISEMPTY) = True -> IF (Vendor.FINDSET) = True -> IF (VATRegistrationLog.ISEMPTY) = True -> IF (Contact.FINDSET) = True
    - Unresolved incoming values: VATRegistrationLog.ISEMPTY
  - Incoming path 3: IF (Customer.FINDSET) = True -> IF (VATRegistrationLog.ISEMPTY) = False -> IF (Vendor.FINDSET) = True -> IF (VATRegistrationLog.ISEMPTY) = True -> IF (Contact.FINDSET) = True
    - Unresolved incoming values: VATRegistrationLog.ISEMPTY
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7600.CustomizedChangesExist

IF condition: CustCalChange.FINDFIRST
- Source: AllObjects.txt:2961506
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CustCalChange.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8612.UpdateRecord

IF condition: TestKeyFields(RecRef)
- Source: AllObjects.txt:2966671
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: RecRef
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TestKeyFields(RecRef)
- Source: AllObjects.txt:2966675
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TestKeyFields(RecRef)) = False
    - Unresolved incoming values: RecRef
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 111 — Sales Shipment Line | READ | 4 | 0 |
| Table 112 — Sales Invoice Header | READ | 1 | 0 |
| Table 113 — Sales Invoice Line | READ | 4 | 0 |
| Table 114 — Sales Cr.Memo Header | READ | 1 | 0 |
| Table 14 — Location | READ | 4 | 0 |
| Table 18 — Customer | READ | 7 | 0 |
| Table 21 — Cust. Ledger Entry | READ | 6 | 0 |
| Table 23 — Vendor | READ | 7 | 0 |
| Table 249 — VAT Registration Log | READ | 6 | 0 |
| Table 27 — Item | READ | 12 | 1 |
| Table 300 — Reminder/Fin. Charge Entry | READ | 5 | 0 |
| Table 32 — Item Ledger Entry | READ | 55 | 0 |
| Table 323 — VAT Business Posting Group | READ | 1 | 1 |
| Table 336 — Tracking Specification | READ | 35 | 0 |
| Table 337 — Reservation Entry | READ | 108 | 1 |
| Table 339 — Item Application Entry | READ | 4 | 0 |
| Table 36 — Sales Header | READ | 1 | 1 |
| Table 37 — Sales Line | READ | 7 | 0 |
| Table 379 — Detailed Cust. Ledg. Entry | READ | 1 | 0 |
| Table 39 — Purchase Line | READ | 5 | 0 |
| Table 5050 — Contact | READ | 3 | 0 |
| Table 5409 — Prod. Order Routing Line | READ | 1 | 0 |
| Table 5741 — Transfer Line | READ | 2 | 0 |
| Table 5767 — Warehouse Activity Line | READ | 8 | 0 |
| Table 5773 — Registered Whse. Activity Line | READ | 20 | 0 |
| Table 5790 — Shipping Agent Services | READ | 4 | 0 |
| Table 5802 — Value Entry | READ | 1 | 0 |
| Table 5902 — Service Line | READ | 5 | 0 |
| Table 5911 — Service Mgt. Setup | READ | 2 | 0 |
| Table 5991 — Service Shipment Line | READ | 4 | 0 |
| Table 5993 — Service Invoice Line | READ | 4 | 0 |
| Table 6502 — Item Tracking Code | READ | 4 | 1 |
| Table 6504 — Serial No. Information | READ | 2 | 0 |
| Table 6505 — Lot No. Information | READ | 2 | 0 |
| Table 6506 — Item Tracking Comment | READ | 12 | 0 |
| Table 6507 — Item Entry Relation | READ | 65 | 0 |
| Table 6508 — Value Entry Relation | READ | 7 | 0 |
| Table 6509 — Whse. Item Entry Relation | READ | 21 | 0 |
| Table 6550 — Whse. Item Tracking Line | READ | 72 | 0 |
| Table 7319 — Posted Whse. Receipt Line | READ | 3 | 0 |
| Table 7321 — Warehouse Shipment Line | READ | 10 | 0 |
| Table 7326 — Whse. Worksheet Line | READ | 8 | 0 |
| Table 7328 — Whse. Worksheet Template | READ | 1 | 0 |
| Table 7601 — Base Calendar Change | READ | 6 | 0 |
| Table 7602 — Customized Calendar Change | READ | 11 | 0 |
| Table 79 — Company Information | READ | 7 | 0 |
| Table 800 — Online Map Setup | READ | 6 | 0 |
| Table 801 — Online Map Parameter Setup | READ | 2 | 0 |
| Table 8618 — Config. Template Header | READ | 5 | 0 |
| Table 8619 — Config. Template Line | READ | 29 | 0 |
| Table 870 — Social Listening Setup | READ | 1 | 0 |
| Table 9 — Country/Region | READ | 2 | 0 |
| Table 91 — User Setup | READ | 4 | 1 |
| Table 911 — Posted Assembly Line | READ | 3 | 0 |
| Table 110 — Sales Shipment Header | REF | 1 | 0 |
| Table 111 — Sales Shipment Line | REF | 4 | 0 |
| Table 112 — Sales Invoice Header | REF | 1 | 0 |
| Table 113 — Sales Invoice Line | REF | 2 | 0 |
| Table 121 — Purch. Rcpt. Line | REF | 2 | 0 |
| Table 125 — Purch. Cr. Memo Line | REF | 1 | 0 |
| Table 14 — Location | REF | 2 | 0 |
| Table 156 — Resource | REF | 2 | 0 |
| Table 167 — Job | REF | 2 | 0 |
| Table 18 — Customer | REF | 2 | 0 |
| Table 210 — Job Journal Line | REF | 1 | 0 |
| Table 222 — Ship-to Address | REF | 2 | 0 |
| Table 224 — Order Address | REF | 2 | 0 |
| Table 23 — Vendor | REF | 2 | 0 |
| Table 270 — Bank Account | REF | 2 | 0 |
| Table 32 — Item Ledger Entry | REF | 1 | 0 |
| Table 36 — Sales Header | REF | 1 | 0 |
| Table 37 — Sales Line | REF | 9 | 0 |
| Table 38 — Purchase Header | REF | 1 | 0 |
| Table 39 — Purchase Line | REF | 6 | 0 |
| Table 5050 — Contact | REF | 2 | 0 |
| Table 5200 — Employee | REF | 2 | 0 |
| Table 5406 — Prod. Order Line | REF | 7 | 0 |
| Table 5407 — Prod. Order Component | REF | 18 | 0 |
| Table 5741 — Transfer Line | REF | 9 | 0 |
| Table 5745 — Transfer Shipment Line | REF | 2 | 0 |
| Table 5747 — Transfer Receipt Line | REF | 1 | 0 |
| Table 5900 — Service Header | REF | 1 | 0 |
| Table 5902 — Service Line | REF | 4 | 0 |
| Table 5990 — Service Shipment Header | REF | 1 | 0 |
| Table 5991 — Service Shipment Line | REF | 3 | 0 |
| Table 5992 — Service Invoice Header | REF | 1 | 0 |
| Table 5993 — Service Invoice Line | REF | 2 | 0 |
| Table 6651 — Return Shipment Line | REF | 2 | 0 |
| Table 6661 — Return Receipt Line | REF | 1 | 0 |
| Table 7311 — Warehouse Journal Line | REF | 2 | 0 |
| Table 7319 — Posted Whse. Receipt Line | REF | 7 | 0 |
| Table 7321 — Warehouse Shipment Line | REF | 5 | 0 |
| Table 7326 — Whse. Worksheet Line | REF | 1 | 0 |
| Table 7332 — Whse. Internal Put-away Line | REF | 2 | 0 |
| Table 7334 — Whse. Internal Pick Line | REF | 1 | 0 |
| Table 79 — Company Information | REF | 4 | 0 |
| Table 83 — Item Journal Line | REF | 2 | 0 |
| Table 900 — Assembly Header | REF | 4 | 0 |
| Table 901 — Assembly Line | REF | 7 | 0 |
| Table 911 — Posted Assembly Line | REF | 2 | 0 |
| Table 99000829 — Planning Component | REF | 1 | 0 |
| Table 1230 — SEPA Direct Debit Mandate | RELATION | 1 | 0 |
| Table 15 — G/L Account | RELATION | 1 | 0 |
| Table 18 — Customer | RELATION | 8 | 0 |
| Table 2000000120 — User | RELATION | 1 | 0 |
| Table 21 — Cust. Ledger Entry | RELATION | 3 | 0 |
| Table 23 — Vendor | RELATION | 2 | 0 |
| Table 230 — Source Code | RELATION | 1 | 0 |
| Table 231 — Reason Code | RELATION | 1 | 0 |
| Table 270 — Bank Account | RELATION | 1 | 0 |
| Table 287 — Customer Bank Account | RELATION | 1 | 0 |
| Table 289 — Payment Method | RELATION | 1 | 0 |
| Table 308 — No. Series | RELATION | 1 | 0 |
| Table 348 — Dimension | RELATION | 2 | 0 |
| Table 349 — Dimension Value | RELATION | 2 | 0 |
| Table 4 — Currency | RELATION | 2 | 0 |
| Table 413 — IC Partner | RELATION | 1 | 0 |
| Table 480 — Dimension Set Entry | RELATION | 1 | 0 |
| Table 5600 — Fixed Asset | RELATION | 1 | 0 |
| Table 92 — Customer Posting Group | RELATION | 1 | 0 |
| Table 18 — Customer | SOURCE | 1 | 0 |
| Table 97 — Comment Line | SOURCE | 1 | 0 |
| Table 111 — Sales Shipment Line | VAR | 1 | 0 |
| Table 112 — Sales Invoice Header | VAR | 1 | 0 |
| Table 113 — Sales Invoice Line | VAR | 1 | 0 |
| Table 114 — Sales Cr.Memo Header | VAR | 1 | 0 |
| Table 130 — Incoming Document | VAR | 1 | 0 |
| Table 14 — Location | VAR | 6 | 0 |
| Table 18 — Customer | VAR | 6 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 3 | 0 |
| Table 23 — Vendor | VAR | 6 | 0 |
| Table 249 — VAT Registration Log | VAR | 11 | 0 |
| Table 27 — Item | VAR | 12 | 0 |
| Table 300 — Reminder/Fin. Charge Entry | VAR | 1 | 0 |
| Table 32 — Item Ledger Entry | VAR | 18 | 0 |
| Table 323 — VAT Business Posting Group | VAR | 1 | 1 |
| Table 330 — Currency Exchange Rate | VAR | 1 | 0 |
| Table 336 — Tracking Specification | VAR | 18 | 0 |
| Table 337 — Reservation Entry | VAR | 34 | 0 |
| Table 339 — Item Application Entry | VAR | 1 | 0 |
| Table 36 — Sales Header | VAR | 1 | 1 |
| Table 37 — Sales Line | VAR | 7 | 0 |
| Table 379 — Detailed Cust. Ledg. Entry | VAR | 3 | 0 |
| Table 39 — Purchase Line | VAR | 4 | 0 |
| Table 5050 — Contact | VAR | 4 | 0 |
| Table 5409 — Prod. Order Routing Line | VAR | 1 | 0 |
| Table 5741 — Transfer Line | VAR | 2 | 0 |
| Table 5767 — Warehouse Activity Line | VAR | 3 | 0 |
| Table 5773 — Registered Whse. Activity Line | VAR | 2 | 0 |
| Table 5790 — Shipping Agent Services | VAR | 1 | 0 |
| Table 5802 — Value Entry | VAR | 1 | 0 |
| Table 5902 — Service Line | VAR | 3 | 0 |
| Table 5911 — Service Mgt. Setup | VAR | 1 | 0 |
| Table 5991 — Service Shipment Line | VAR | 1 | 0 |
| Table 5993 — Service Invoice Line | VAR | 1 | 0 |
| Table 6502 — Item Tracking Code | VAR | 4 | 0 |
| Table 6504 — Serial No. Information | VAR | 3 | 0 |
| Table 6505 — Lot No. Information | VAR | 3 | 0 |
| Table 6506 — Item Tracking Comment | VAR | 2 | 0 |
| Table 6507 — Item Entry Relation | VAR | 7 | 0 |
| Table 6508 — Value Entry Relation | VAR | 2 | 0 |
| Table 6509 — Whse. Item Entry Relation | VAR | 4 | 0 |
| Table 6550 — Whse. Item Tracking Line | VAR | 12 | 0 |
| Table 7311 — Warehouse Journal Line | VAR | 1 | 0 |
| Table 7312 — Warehouse Entry | VAR | 2 | 0 |
| Table 7319 — Posted Whse. Receipt Line | VAR | 5 | 0 |
| Table 7321 — Warehouse Shipment Line | VAR | 3 | 0 |
| Table 7326 — Whse. Worksheet Line | VAR | 8 | 0 |
| Table 7328 — Whse. Worksheet Template | VAR | 1 | 0 |
| Table 7601 — Base Calendar Change | VAR | 1 | 0 |
| Table 7602 — Customized Calendar Change | VAR | 2 | 0 |
| Table 7603 — Customized Calendar Entry | VAR | 1 | 0 |
| Table 7604 — Where Used Base Calendar | VAR | 1 | 0 |
| Table 79 — Company Information | VAR | 3 | 0 |
| Table 800 — Online Map Setup | VAR | 7 | 0 |
| Table 801 — Online Map Parameter Setup | VAR | 4 | 0 |
| Table 81 — Gen. Journal Line | VAR | 1 | 0 |
| Table 83 — Item Journal Line | VAR | 3 | 0 |
| Table 8618 — Config. Template Header | VAR | 5 | 0 |
| Table 8619 — Config. Template Line | VAR | 11 | 0 |
| Table 870 — Social Listening Setup | VAR | 5 | 0 |
| Table 871 — Social Listening Search Topic | VAR | 3 | 0 |
| Table 9 — Country/Region | VAR | 2 | 0 |
| Table 900 — Assembly Header | VAR | 1 | 0 |
| Table 904 — Assemble-to-Order Link | VAR | 1 | 0 |
| Table 91 — User Setup | VAR | 2 | 1 |
| Table 910 — Posted Assembly Header | VAR | 1 | 0 |
| Table 911 — Posted Assembly Line | VAR | 1 | 0 |
| Table 249 — VAT Registration Log | WRITE | 2 | 0 |
| Table 336 — Tracking Specification | WRITE | 2 | 0 |
| Table 337 — Reservation Entry | WRITE | 14 | 1 |
| Table 37 — Sales Line | WRITE | 3 | 1 |
| Table 39 — Purchase Line | WRITE | 1 | 0 |
| Table 6504 — Serial No. Information | WRITE | 2 | 0 |
| Table 6505 — Lot No. Information | WRITE | 2 | 0 |
| Table 6506 — Item Tracking Comment | WRITE | 2 | 0 |
| Table 6507 — Item Entry Relation | WRITE | 1 | 0 |
| Table 6508 — Value Entry Relation | WRITE | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | WRITE | 11 | 0 |
| Table 7604 — Where Used Base Calendar | WRITE | 7 | 0 |
| Table 800 — Online Map Setup | WRITE | 2 | 0 |
| Table 801 — Online Map Parameter Setup | WRITE | 2 | 0 |
| Table 8618 — Config. Template Header | WRITE | 3 | 0 |
| Table 8619 — Config. Template Line | WRITE | 6 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Page 21.ActivateFields | MODIFIED_STANDARD | Page 21.SetSocialListeningFactboxVisibility | CHANGED |
| Page 21.SetSocialListeningFactboxVisibility | CHANGED | Codeunit 871.GetCustFactboxVisibility | STANDARD_UNCHANGED |

These are dependency-graph CALL edges crossing object-origin classifications, not proof that the call executed.

## 8. Evidence limitations

- Only CALL edges already present in the dependency graph are traversed.
- CALL edges targeting object nodes (for example Var.RUN) are reported as unresolved targets, not expanded into guessed procedures.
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
