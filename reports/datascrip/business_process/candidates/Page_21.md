# NAV Business Process: Page 21

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Page 21`
- Maximum call depth: `5`
- Procedures discovered: `30`
- CALL edges: `35`
- Procedures with condition analysis: `30`
- Table metadata loaded: `110`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 30 |
| Call edges | 35 |
| Tables referenced | 109 |
| Unresolved call targets | 0 |
| Table usage DELETE | 5 |
| Table usage DELETEALL | 10 |
| Table usage INSERT | 29 |
| Table usage MODIFY | 16 |
| Table usage MODIFYALL | 1 |
| Table usage READ | 614 |
| Table usage REF | 142 |
| Table usage RELATION | 32 |
| Table usage SOURCE | 2 |
| Table usage VALIDATE | 20 |
| Table usage VAR | 273 |
| Table usage WRITE | 61 |
| Source effect commit | 1 |
| Source effect error | 5 |
| Source effect exit | 15 |
| Source effect object_run | 4 |
| Source effect record_filter | 30 |
| Source effect record_lookup | 3 |
| Source effect record_validation | 2 |
| Source effect record_write | 5 |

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
  - Evidence: `Page21.txt:1168` — `CommentLineTemp.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page21.txt:1169` — `CommentLineTemp.SETRANGE(CommentLineTemp."Table Name",CommentLineTemp."Table Name"::Customer);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page21.txt:1170` — `CommentLineTemp.SETRANGE("No.","No.");`
- **error** — IF (FormCommentSheet.RUNMODAL = ACTION::LookupOK) THEN → IF (xJumlah = FormCommentSheet.GETRECORDCOUNT) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page21.txt:1191` — `ERROR('Comment Line perlu ditambahkan ... ');`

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
  - Evidence: `Page21.txt:1231` — `ERROR('Kode Transaksi salah ... ');`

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
  - Evidence: `Codeunit249.txt:187` — `PAGE.RUNMODAL(PAGE::"VAT Registration Log",VATRegistrationLog);`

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
  - Evidence: `Codeunit6500.txt:687` — `ItemLedgEntry.SETCURRENTKEY("Source Type","Source No.","Item No.","Variant Code");`
- **record_filter** — IF (SourceNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:688` — `ItemLedgEntry.SETRANGE("Source No.",SourceNo);`
- **record_filter** — IF (SourceNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:689` — `ItemLedgEntry.SETRANGE("Source Type",SourceType);`
- **record_filter** — IF (SourceNo <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:691` — `ItemLedgEntry.SETCURRENTKEY("Item No.",Open,"Variant Code");`
- **record_filter** — IF (LocationCode <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:694` — `ItemLedgEntry.SETRANGE("Location Code",LocationCode);`
- **record_lookup** — IF (ItemNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:697` — `Item.GET(ItemNo);`
- **record_validation** — IF (ItemNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:698` — `Item.TESTFIELD("Item Tracking Code");`
- **record_filter** — IF (ItemNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:699` — `ItemLedgEntry.SETRANGE("Item No.",ItemNo);`
- **record_filter** — IF (SourceType = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:702` — `ItemLedgEntry.SETRANGE("Variant Code",VariantCode);`
- **record_filter** — IF (SerialNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:704` — `ItemLedgEntry.SETRANGE("Serial No.",SerialNo);`
- **record_filter** — IF (LotNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:706` — `ItemLedgEntry.SETRANGE("Lot No.",LotNo);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:712` — `TempItemLedgEntry.INSERT;`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:716` — `PAGE.RUNMODAL(PAGE::"Item Tracking Entries",TempItemLedgEntry);`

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
  - Evidence: `Codeunit7600.txt:308` — `EXIT(Text001);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7600.txt:309` — `EXIT(Text002);`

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
  - Evidence: `Codeunit7600.txt:40` — `TempCustomizedCalEntry.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7600.txt:46` — `TempCustomizedCalEntry.INSERT;`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7600.txt:47` — `PAGE.RUN(PAGE::"Customized Calendar Entries",TempCustomizedCalEntry);`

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
  - Evidence: `Codeunit802.txt:331` — `EXIT(NOT OnlineMapSetup.ISEMPTY);`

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
  - Evidence: `Codeunit8612.txt:28` — `ConfigTemplateHeader.SETRANGE("Table ID",RecRef.NUMBER);`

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
  - Evidence: `Page124.txt:144` — `EXIT(COUNT);`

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
  - Evidence: `Table21.txt:390` — `CustLedgEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table21.txt:395` — `CustLedgEntry.SETCURRENTKEY("Customer No.","Posting Date");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table21.txt:396` — `CustLedgEntry.SETRANGE(Open,TRUE);`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table21.txt:397` — `PAGE.RUN(0,CustLedgEntry);`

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
  - Evidence: `Codeunit249.txt:118` — `Customer.SETFILTER("VAT Registration No.",'<>%1','');`
- **record_filter** — IF (Customer.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit249.txt:120-121` — `REPEAT
          VATRegistrationLog.SETRANGE("VAT Registration No.",Customer."VAT Registration No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit249.txt:126` — `Vendor.SETFILTER("VAT Registration No.",'<>%1','');`
- **record_filter** — IF (Vendor.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit249.txt:128-129` — `REPEAT
          VATRegistrationLog.SETRANGE("VAT Registration No.",Vendor."VAT Registration No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit249.txt:134` — `Contact.SETFILTER("VAT Registration No.",'<>%1','');`
- **record_filter** — IF (Contact.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit249.txt:136-137` — `REPEAT
          VATRegistrationLog.SETRANGE("VAT Registration No.",Contact."VAT Registration No.");`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit249.txt:142` — `COMMIT;`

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
  - Evidence: `Codeunit7600.txt:296` — `CustCalChange.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7600.txt:297` — `CustCalChange.SETRANGE("Source Type",SourceType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7600.txt:298` — `CustCalChange.SETRANGE("Source Code",SourceCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7600.txt:299` — `CustCalChange.SETRANGE("Additional Source Code",AdditionalSourceCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7600.txt:300` — `CustCalChange.SETRANGE("Base Calendar Code",BaseCalendarCode);`
- **exit** — IF (CustCalChange.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7600.txt:302` — `EXIT(TRUE);`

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
  - Evidence: `Codeunit8612.txt:42` — `ERROR(STRSUBSTNO(Text001,RecRef.NUMBER,RecRef.CAPTION));`

---

### Codeunit 249.LogContact

- Depth: 3
- Call path: Page 21 → Codeunit 249.AssistEditCustomerVATReg → Codeunit 249.LogUnloggedVATRegistrationNumbers → Codeunit 249.LogContact
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (NOT IsEUCountry(Contact."Country/Region Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit249.txt:62` — `EXIT;`

---

### Codeunit 249.LogCustomer

- Depth: 3
- Call path: Page 21 → Codeunit 249.AssistEditCustomerVATReg → Codeunit 249.LogUnloggedVATRegistrationNumbers → Codeunit 249.LogCustomer
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (NOT IsEUCountry(Customer."Country/Region Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit249.txt:28` — `EXIT;`

---

### Codeunit 249.LogVendor

- Depth: 3
- Call path: Page 21 → Codeunit 249.AssistEditCustomerVATReg → Codeunit 249.LogUnloggedVATRegistrationNumbers → Codeunit 249.LogVendor
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (NOT IsEUCountry(Vendor."Country/Region Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit249.txt:45` — `EXIT;`

---

### Codeunit 8612.InsertRecordWithKeyFields

- Depth: 3
- Call path: Page 21 → Codeunit 8612.UpdateFromTemplateSelection → Codeunit 8612.UpdateRecord → Codeunit 8612.InsertRecordWithKeyFields
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 8619 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8612.txt:153` — `ConfigTemplateLine.SETRANGE("Data Template Code",ConfigTemplateHeader.Code);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8612.txt:158` — `ConfigTemplateLine.SETRANGE("Field ID",FieldRef.NUMBER);`
- **error** — IF (ConfigTemplateLine.FINDFIRST) ELSE → IF (KeyRef.FIELDCOUNT <> 1) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8612.txt:164` — `ERROR(STRSUBSTNO(Text003,FieldRef.NAME));`
- **error** — IF (RecRef1.FIND('=')) THEN → IF (NOT UpdatingRelatedTable) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8612.txt:173` — `ERROR(STRSUBSTNO(Text002,MessageString,RecRef.NUMBER,RecRef.CAPTION));`
- **exit** — IF (RecRef1.FIND('=')) THEN → IF (NOT UpdatingRelatedTable) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8612.txt:175` — `EXIT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8612.txt:177` — `RecRef.INSERT(TRUE);`

---

### Codeunit 8612.InsertTemplate

- Depth: 3
- Call path: Page 21 → Codeunit 8612.UpdateFromTemplateSelection → Codeunit 8612.UpdateRecord → Codeunit 8612.InsertTemplate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 8618 | READ | 1 |
| Table 8619 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8612.txt:53` — `ConfigTemplateLine.SETRANGE("Data Template Code",ConfigTemplateHeader.Code);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8612.txt:62-66` — `ConfigTemplateLine.Type::Template:
              IF ConfigTemplateLine."Template Code" <> '' THEN
                IF ConfigTemplateHeader2.GET(ConfigTemplateLine."Template Code") THEN
                  IF ConfigTemplateHeader2."Table ID" = ConfigTemplateHeader."Table ID" THEN
                    InsertTemplate(RecRef,ConfigTemplateHeader2)`

---

### Codeunit 8612.TestKeyFields

- Depth: 3
- Call path: Page 21 → Codeunit 8612.UpdateFromTemplateSelection → Codeunit 8612.UpdateRecord → Codeunit 8612.TestKeyFields
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (FORMAT(FieldRef.VALUE) = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8612.txt:95` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8612.txt:97` — `EXIT(TRUE);`

---

### Codeunit 249.IsEUCountry

- Depth: 4
- Call path: Page 21 → Codeunit 249.AssistEditCustomerVATReg → Codeunit 249.LogUnloggedVATRegistrationNumbers → Codeunit 249.LogContact → Codeunit 249.IsEUCountry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 9 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (CountryRegion.GET(CountryCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit249.txt:222` — `EXIT(CountryRegion."EU Country/Region Code" <> '');`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit249.txt:223` — `EXIT(FALSE);`

---

### Codeunit 8612.ModifyRecordWithField

- Depth: 4
- Call path: Page 21 → Codeunit 8612.UpdateFromTemplateSelection → Codeunit 8612.UpdateRecord → Codeunit 8612.InsertTemplate → Codeunit 8612.ModifyRecordWithField
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8612.txt:82` — `RecRef.MODIFY(TRUE);`

---

### Codeunit 8617.ValidateFieldValue

- Depth: 4
- Call path: Page 21 → Codeunit 8612.UpdateFromTemplateSelection → Codeunit 8612.UpdateRecord → Codeunit 8612.InsertRecordWithKeyFields → Codeunit 8617.ValidateFieldValue
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8617.txt:36` — `Field.GET(RecRef.NUMBER,FieldRef.NUMBER);`
- **exit** — IF (Field.Class <> Field.Class::Normal) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8617.txt:39` — `EXIT;`
- **record_validation** — IF (NOT SkipValidation) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8617.txt:56` — `FieldRef.VALIDATE(NewValue);`

---

### Codeunit 8617.GetOptionNo

- Depth: 5
- Call path: Page 21 → Codeunit 8612.UpdateFromTemplateSelection → Codeunit 8612.UpdateRecord → Codeunit 8612.InsertRecordWithKeyFields → Codeunit 8617.ValidateFieldValue → Codeunit 8617.GetOptionNo
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8617.txt:84` — `EXIT(TypeHelper.GetOptionNo(Value,OptionString));`

---

## 4. Condition-to-data lineage

### Page 21.BlockedCustomer

IF condition: Pb_Blocked=1
- Source: Page21.txt:1177
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Pb_Blocked
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Pb_Blocked=2
- Source: Page21.txt:1180
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Pb_Blocked=1) = False
    - Unresolved incoming values: Pb_Blocked
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Pb_Blocked=3
- Source: Page21.txt:1183
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Pb_Blocked=1) = False -> IF (Pb_Blocked=2) = False
    - Unresolved incoming values: Pb_Blocked
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FormCommentSheet.RUNMODAL = ACTION::LookupOK
- Source: Page21.txt:1188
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
- Source: Page21.txt:1189
- Table field references:
  - FormCommentSheet.GETRECORDCOUNT: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Pb_Blocked=1) = True -> IF (FormCommentSheet.RUNMODAL = ACTION::LookupOK) = True
    - xJumlah := FormCommentSheet.GETRECORDCOUNT (source line 1187)
      - Upstream FormCommentSheet.GETRECORDCOUNT has no tracked assignment on this path
    - Unresolved incoming values: FormCommentSheet.GETRECORDCOUNT
  - Incoming path 2: IF (Pb_Blocked=1) = False -> IF (Pb_Blocked=2) = True -> IF (FormCommentSheet.RUNMODAL = ACTION::LookupOK) = True
    - xJumlah := FormCommentSheet.GETRECORDCOUNT (source line 1187)
      - Upstream FormCommentSheet.GETRECORDCOUNT has no tracked assignment on this path
    - Unresolved incoming values: FormCommentSheet.GETRECORDCOUNT
  - Incoming path 3: IF (Pb_Blocked=1) = False -> IF (Pb_Blocked=2) = False -> IF (Pb_Blocked=3) = True -> IF (FormCommentSheet.RUNMODAL = ACTION::LookupOK) = True
    - xJumlah := FormCommentSheet.GETRECORDCOUNT (source line 1187)
      - Upstream FormCommentSheet.GETRECORDCOUNT has no tracked assignment on this path
    - Unresolved incoming values: FormCommentSheet.GETRECORDCOUNT
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Blocked=1)OR(Blocked=2)OR(Blocked=3)
- Source: Page21.txt:1193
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
- Source: Page21.txt:1198
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Pb_Blocked=1) = True -> IF (FormCommentSheet.RUNMODAL = ACTION::LookupOK) = True -> IF (xJumlah = FormCommentSheet.GETRECORDCOUNT) = True -> IF ((Blocked=1)OR(Blocked=2)OR(Blocked=3)) = True
    - Blocked := Blocked (source line 1194)
      - Depends on Blocked assigned Blocked at line 1194
    - Unresolved incoming values: _IsBlockPermanent
  - Incoming path 2: IF (Pb_Blocked=1) = False -> IF (Pb_Blocked=2) = True -> IF (FormCommentSheet.RUNMODAL = ACTION::LookupOK) = True -> IF (xJumlah = FormCommentSheet.GETRECORDCOUNT) = True -> IF ((Blocked=1)OR(Blocked=2)OR(Blocked=3)) = True
    - Blocked := Blocked (source line 1194)
      - Depends on Blocked assigned Blocked at line 1194
    - Unresolved incoming values: _IsBlockPermanent
  - Incoming path 3: IF (Pb_Blocked=1) = False -> IF (Pb_Blocked=2) = False -> IF (Pb_Blocked=3) = True -> IF (FormCommentSheet.RUNMODAL = ACTION::LookupOK) = True -> IF (xJumlah = FormCommentSheet.GETRECORDCOUNT) = True -> IF ((Blocked=1)OR(Blocked=2)OR(Blocked=3)) = True
    - Blocked := Blocked (source line 1194)
      - Depends on Blocked assigned Blocked at line 1194
    - Unresolved incoming values: _IsBlockPermanent
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Blocked Permanent"
- Source: Page21.txt:1204
- Table field references:
  - Rec -> Table 18 (Customer).Blocked Permanent [Field 50017, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Pb_Blocked=1) = True -> IF (FormCommentSheet.RUNMODAL = ACTION::LookupOK) = True -> IF (xJumlah = FormCommentSheet.GETRECORDCOUNT) = True -> IF ((Blocked=1)OR(Blocked=2)OR(Blocked=3)) = False
  - Incoming path 2: IF (Pb_Blocked=1) = False -> IF (Pb_Blocked=2) = True -> IF (FormCommentSheet.RUNMODAL = ACTION::LookupOK) = True -> IF (xJumlah = FormCommentSheet.GETRECORDCOUNT) = True -> IF ((Blocked=1)OR(Blocked=2)OR(Blocked=3)) = False
  - Incoming path 3: IF (Pb_Blocked=1) = False -> IF (Pb_Blocked=2) = False -> IF (Pb_Blocked=3) = True -> IF (FormCommentSheet.RUNMODAL = ACTION::LookupOK) = True -> IF (xJumlah = FormCommentSheet.GETRECORDCOUNT) = True -> IF ((Blocked=1)OR(Blocked=2)OR(Blocked=3)) = False
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Blocked=1)OR(Blocked=2)OR(Blocked=3)
- Source: Page21.txt:1211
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
- Source: Page21.txt:1227
- Table field references:
  - Rec -> Table 18 (Customer).VAT Bus. Posting Group [Field 110, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATBusinessPostingGroup."Tax Type" <> 0
- Source: Page21.txt:1229
- Table field references:
  - VATBusinessPostingGroup -> Table 323 (VAT Business Posting Group).Tax Type [Field 50000, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (VATBusinessPostingGroup.GET("VAT Bus. Posting Group")) = True
    - Unresolved incoming values: VATBusinessPostingGroup."Tax Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemVariantTransaksi.GET('',PCode)
- Source: Page21.txt:1230
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (VATBusinessPostingGroup.GET("VAT Bus. Posting Group")) = True -> IF (VATBusinessPostingGroup."Tax Type" <> 0) = True
    - Unresolved incoming values: PCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 21.ValidatePostCode

IF condition: "Customer Posting Group" <> 'FOREIGN'
- Source: Page21.txt:1238
- Table field references:
  - Rec -> Table 18 (Customer).Customer Posting Group [Field 21, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.CallItemTrackingEntryForm

IF condition: SourceNo <> ''
- Source: Codeunit6500.txt:686
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SourceNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LocationCode <> ''
- Source: Codeunit6500.txt:693
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceNo <> '') = True
    - Unresolved incoming values: LocationCode
  - Incoming path 2: IF (SourceNo <> '') = False
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemNo <> ''
- Source: Codeunit6500.txt:696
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
- Source: Codeunit6500.txt:701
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
- Source: Codeunit6500.txt:703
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
- Source: Codeunit6500.txt:705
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
- Source: Codeunit6500.txt:708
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
- Source: Codeunit7600.txt:307
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SourceType, SourceCode, AdditionalSourceCode, BaseCalendarCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8612.UpdateFromTemplateSelection

IF condition: PAGE.RUNMODAL(PAGE::"Config. Template List",ConfigTemplateHeader,ConfigTemplateHeader.Code) = ACTION::LookupOK
- Source: Codeunit8612.txt:29
- Table field references:
  - ConfigTemplateHeader -> Table 8618 (Config. Template Header).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PAGE, ConfigTemplateHeader, ConfigTemplateHeader.Code, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 249.LogUnloggedVATRegistrationNumbers

IF condition: Customer.FINDSET
- Source: Codeunit249.txt:119
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Customer.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATRegistrationLog.ISEMPTY
- Source: Codeunit249.txt:122
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Customer.FINDSET) = True
    - Unresolved incoming values: VATRegistrationLog.ISEMPTY
  - Incoming path 2: IF (Customer.FINDSET) = False
    - Unresolved incoming values: VATRegistrationLog.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Vendor.FINDSET
- Source: Codeunit249.txt:127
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
- Source: Codeunit249.txt:130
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
- Source: Codeunit249.txt:135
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
- Source: Codeunit249.txt:138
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
- Source: Codeunit7600.txt:301
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CustCalChange.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8612.UpdateRecord

IF condition: TestKeyFields(RecRef)
- Source: Codeunit8612.txt:35
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: RecRef
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TestKeyFields(RecRef)
- Source: Codeunit8612.txt:39
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TestKeyFields(RecRef)) = False
    - Unresolved incoming values: RecRef
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 249.LogContact

IF condition: NOT IsEUCountry(Contact."Country/Region Code")
- Source: Codeunit249.txt:61
- Table field references:
  - Contact -> Table 5050 (Contact).Country/Region Code [Field 35, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Contact."Country/Region Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 249.LogCustomer

IF condition: NOT IsEUCountry(Customer."Country/Region Code")
- Source: Codeunit249.txt:27
- Table field references:
  - Customer -> Table 18 (Customer).Country/Region Code [Field 35, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Customer."Country/Region Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 249.LogVendor

IF condition: NOT IsEUCountry(Vendor."Country/Region Code")
- Source: Codeunit249.txt:44
- Table field references:
  - Vendor -> Table 23 (Vendor).Country/Region Code [Field 35, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Vendor."Country/Region Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8612.InsertRecordWithKeyFields

IF condition: ConfigTemplateLine.FINDFIRST
- Source: Codeunit8612.txt:159
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ConfigTemplateLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: KeyRef.FIELDCOUNT <> 1
- Source: Codeunit8612.txt:163
- Table field references:
  - KeyRef.FIELDCOUNT: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ConfigTemplateLine.FINDFIRST) = False
    - Unresolved incoming values: KeyRef.FIELDCOUNT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RecRef1.FIND('=')
- Source: Codeunit8612.txt:169
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ConfigTemplateLine.FINDFIRST) = True
  - Incoming path 2: IF (ConfigTemplateLine.FINDFIRST) = False -> IF (KeyRef.FIELDCOUNT <> 1) = True
  - Incoming path 3: IF (ConfigTemplateLine.FINDFIRST) = False -> IF (KeyRef.FIELDCOUNT <> 1) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UpdatingRelatedTable
- Source: Codeunit8612.txt:170
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ConfigTemplateLine.FINDFIRST) = True -> IF (RecRef1.FIND('=')) = True
    - Unresolved incoming values: UpdatingRelatedTable
  - Incoming path 2: IF (ConfigTemplateLine.FINDFIRST) = False -> IF (KeyRef.FIELDCOUNT <> 1) = True -> IF (RecRef1.FIND('=')) = True
    - Unresolved incoming values: UpdatingRelatedTable
  - Incoming path 3: IF (ConfigTemplateLine.FINDFIRST) = False -> IF (KeyRef.FIELDCOUNT <> 1) = False -> IF (RecRef1.FIND('=')) = True
    - Unresolved incoming values: UpdatingRelatedTable
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8612.InsertTemplate

IF condition: ConfigTemplateLine.FINDSET
- Source: Codeunit8612.txt:54
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ConfigTemplateLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8612.TestKeyFields

IF condition: FORMAT(FieldRef.VALUE) = ''
- Source: Codeunit8612.txt:94
- Table field references:
  - FieldRef.VALUE: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FieldRef.VALUE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 249.IsEUCountry

IF condition: CountryRegion.GET(CountryCode)
- Source: Codeunit249.txt:221
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CountryCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8617.ValidateFieldValue

IF condition: (LanguageID <> 0) AND (LanguageID <> GLOBALLANGUAGE)
- Source: Codeunit8617.txt:33
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LanguageID, GLOBALLANGUAGE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Field.Class <> Field.Class::Normal
- Source: Codeunit8617.txt:38
- Table field references:
  - Field.Class: unresolved (table_metadata_not_found)
- Option member: Class::Normal - unresolved
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((LanguageID <> 0) AND (LanguageID <> GLOBALLANGUAGE)) = True
    - Unresolved incoming values: Field.Class
  - Incoming path 2: IF ((LanguageID <> 0) AND (LanguageID <> GLOBALLANGUAGE)) = False
    - Unresolved incoming values: Field.Class
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SkipValidation
- Source: Codeunit8617.txt:41
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((LanguageID <> 0) AND (LanguageID <> GLOBALLANGUAGE)) = True -> IF (Field.Class <> Field.Class::Normal) = True
    - Unresolved incoming values: SkipValidation
  - Incoming path 2: IF ((LanguageID <> 0) AND (LanguageID <> GLOBALLANGUAGE)) = False -> IF (Field.Class <> Field.Class::Normal) = True
    - Unresolved incoming values: SkipValidation
  - Incoming path 3: IF ((LanguageID <> 0) AND (LanguageID <> GLOBALLANGUAGE)) = True -> IF (Field.Class <> Field.Class::Normal) = False
    - Unresolved incoming values: SkipValidation
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Field.Type <> Field.Type::Option
- Source: Codeunit8617.txt:44
- Table field references:
  - Field.Type: unresolved (table_metadata_not_found)
- Option member: Type::Option - unresolved
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((LanguageID <> 0) AND (LanguageID <> GLOBALLANGUAGE)) = True -> IF (Field.Class <> Field.Class::Normal) = True -> IF (NOT SkipValidation) = True
    - Unresolved incoming values: Field.Type
  - Incoming path 2: IF ((LanguageID <> 0) AND (LanguageID <> GLOBALLANGUAGE)) = False -> IF (Field.Class <> Field.Class::Normal) = True -> IF (NOT SkipValidation) = True
    - Unresolved incoming values: Field.Type
  - Incoming path 3: IF ((LanguageID <> 0) AND (LanguageID <> GLOBALLANGUAGE)) = True -> IF (Field.Class <> Field.Class::Normal) = False -> IF (NOT SkipValidation) = True
    - Unresolved incoming values: Field.Type
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Value <> ''
- Source: Codeunit8617.txt:45
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((LanguageID <> 0) AND (LanguageID <> GLOBALLANGUAGE)) = True -> IF (Field.Class <> Field.Class::Normal) = True -> IF (NOT SkipValidation) = True -> IF (Field.Type <> Field.Type::Option) = True
    - Unresolved incoming values: Value
  - Incoming path 2: IF ((LanguageID <> 0) AND (LanguageID <> GLOBALLANGUAGE)) = False -> IF (Field.Class <> Field.Class::Normal) = True -> IF (NOT SkipValidation) = True -> IF (Field.Type <> Field.Type::Option) = True
    - Unresolved incoming values: Value
  - Incoming path 3: IF ((LanguageID <> 0) AND (LanguageID <> GLOBALLANGUAGE)) = True -> IF (Field.Class <> Field.Class::Normal) = False -> IF (NOT SkipValidation) = True -> IF (Field.Type <> Field.Type::Option) = True
    - Unresolved incoming values: Value
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OptionAsInteger <> -1
- Source: Codeunit8617.txt:49
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((LanguageID <> 0) AND (LanguageID <> GLOBALLANGUAGE)) = True -> IF (Field.Class <> Field.Class::Normal) = True -> IF (NOT SkipValidation) = True -> IF (Field.Type <> Field.Type::Option) = False
    - OptionAsInteger := GetOptionNo(Value,FieldRef.OPTIONCAPTION) (source line 48)
      - Upstream Value has no tracked assignment on this path
      - Upstream FieldRef.OPTIONCAPTION has no tracked assignment on this path
  - Incoming path 2: IF ((LanguageID <> 0) AND (LanguageID <> GLOBALLANGUAGE)) = False -> IF (Field.Class <> Field.Class::Normal) = True -> IF (NOT SkipValidation) = True -> IF (Field.Type <> Field.Type::Option) = False
    - OptionAsInteger := GetOptionNo(Value,FieldRef.OPTIONCAPTION) (source line 48)
      - Upstream Value has no tracked assignment on this path
      - Upstream FieldRef.OPTIONCAPTION has no tracked assignment on this path
  - Incoming path 3: IF ((LanguageID <> 0) AND (LanguageID <> GLOBALLANGUAGE)) = True -> IF (Field.Class <> Field.Class::Normal) = False -> IF (NOT SkipValidation) = True -> IF (Field.Type <> Field.Type::Option) = False
    - OptionAsInteger := GetOptionNo(Value,FieldRef.OPTIONCAPTION) (source line 48)
      - Upstream Value has no tracked assignment on this path
      - Upstream FieldRef.OPTIONCAPTION has no tracked assignment on this path
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SkipValidation
- Source: Codeunit8617.txt:53
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((LanguageID <> 0) AND (LanguageID <> GLOBALLANGUAGE)) = True -> IF (Field.Class <> Field.Class::Normal) = True -> IF (NOT SkipValidation) = True -> IF (Field.Type <> Field.Type::Option) = True -> IF (Value <> '') = True
    - Unresolved incoming values: SkipValidation
  - Incoming path 2: IF ((LanguageID <> 0) AND (LanguageID <> GLOBALLANGUAGE)) = False -> IF (Field.Class <> Field.Class::Normal) = True -> IF (NOT SkipValidation) = True -> IF (Field.Type <> Field.Type::Option) = True -> IF (Value <> '') = True
    - Unresolved incoming values: SkipValidation
  - Incoming path 3: IF ((LanguageID <> 0) AND (LanguageID <> GLOBALLANGUAGE)) = True -> IF (Field.Class <> Field.Class::Normal) = False -> IF (NOT SkipValidation) = True -> IF (Field.Type <> Field.Type::Option) = True -> IF (Value <> '') = True
    - Unresolved incoming values: SkipValidation
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MainLanguageID <> GLOBALLANGUAGE
- Source: Codeunit8617.txt:59
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((LanguageID <> 0) AND (LanguageID <> GLOBALLANGUAGE)) = True -> IF (Field.Class <> Field.Class::Normal) = True -> IF (NOT SkipValidation) = True -> IF (Field.Type <> Field.Type::Option) = True -> IF (Value <> '') = True -> IF (NOT SkipValidation) = True
    - Unresolved incoming values: MainLanguageID, GLOBALLANGUAGE
  - Incoming path 2: IF ((LanguageID <> 0) AND (LanguageID <> GLOBALLANGUAGE)) = False -> IF (Field.Class <> Field.Class::Normal) = True -> IF (NOT SkipValidation) = True -> IF (Field.Type <> Field.Type::Option) = True -> IF (Value <> '') = True -> IF (NOT SkipValidation) = True
    - Unresolved incoming values: MainLanguageID, GLOBALLANGUAGE
  - Incoming path 3: IF ((LanguageID <> 0) AND (LanguageID <> GLOBALLANGUAGE)) = True -> IF (Field.Class <> Field.Class::Normal) = False -> IF (NOT SkipValidation) = True -> IF (Field.Type <> Field.Type::Option) = True -> IF (Value <> '') = True -> IF (NOT SkipValidation) = True
    - Unresolved incoming values: MainLanguageID, GLOBALLANGUAGE
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 6550 — Whse. Item Tracking Line | DELETE | 2 | 0 |
| Table 8618 — Config. Template Header | DELETE | 1 | 0 |
| Table 8619 — Config. Template Line | DELETE | 2 | 0 |
| Table 336 — Tracking Specification | DELETEALL | 1 | 0 |
| Table 337 — Reservation Entry | DELETEALL | 2 | 0 |
| Table 6506 — Item Tracking Comment | DELETEALL | 1 | 0 |
| Table 6507 — Item Entry Relation | DELETEALL | 1 | 0 |
| Table 6508 — Value Entry Relation | DELETEALL | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | DELETEALL | 1 | 0 |
| Table 7604 — Where Used Base Calendar | DELETEALL | 1 | 0 |
| Table 800 — Online Map Setup | DELETEALL | 1 | 0 |
| Table 801 — Online Map Parameter Setup | DELETEALL | 1 | 0 |
| Table 249 — VAT Registration Log | INSERT | 2 | 0 |
| Table 336 — Tracking Specification | INSERT | 1 | 0 |
| Table 337 — Reservation Entry | INSERT | 6 | 0 |
| Table 6504 — Serial No. Information | INSERT | 1 | 0 |
| Table 6505 — Lot No. Information | INSERT | 1 | 0 |
| Table 6506 — Item Tracking Comment | INSERT | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | INSERT | 5 | 0 |
| Table 7604 — Where Used Base Calendar | INSERT | 6 | 0 |
| Table 800 — Online Map Setup | INSERT | 1 | 0 |
| Table 801 — Online Map Parameter Setup | INSERT | 1 | 0 |
| Table 8618 — Config. Template Header | INSERT | 1 | 0 |
| Table 8619 — Config. Template Line | INSERT | 3 | 0 |
| Table 337 — Reservation Entry | MODIFY | 5 | 0 |
| Table 37 — Sales Line | MODIFY | 3 | 1 |
| Table 39 — Purchase Line | MODIFY | 1 | 0 |
| Table 6504 — Serial No. Information | MODIFY | 1 | 0 |
| Table 6505 — Lot No. Information | MODIFY | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | MODIFY | 3 | 0 |
| Table 8618 — Config. Template Header | MODIFY | 1 | 0 |
| Table 8619 — Config. Template Line | MODIFY | 1 | 0 |
| Table 337 — Reservation Entry | MODIFYALL | 1 | 1 |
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
| Table 8616 — Config. Package Field | READ | 3 | 0 |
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
| Table 2000000004 — Permission Set | REF | 1 | 0 |
| Table 2000000005 — Permission | REF | 1 | 0 |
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
| Table 337 — Reservation Entry | VALIDATE | 13 | 0 |
| Table 37 — Sales Line | VALIDATE | 1 | 0 |
| Table 39 — Purchase Line | VALIDATE | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | VALIDATE | 5 | 0 |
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
| Table 8616 — Config. Package Field | VAR | 2 | 0 |
| Table 8618 — Config. Template Header | VAR | 5 | 0 |
| Table 8619 — Config. Template Line | VAR | 12 | 0 |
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
