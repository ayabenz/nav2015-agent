# NAV Business Process: Codeunit 50104

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 50104`
- Maximum call depth: `2`
- Procedures discovered: `22`
- CALL edges: `35`
- Procedures with condition analysis: `22`
- Table metadata loaded: `13`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 22 |
| Call edges | 35 |
| Tables referenced | 12 |
| Unresolved call targets | 0 |
| Table usage READ | 67 |
| Table usage SOURCE | 1 |
| Table usage VAR | 29 |
| Table usage WRITE | 8 |
| Source effect error | 7 |
| Source effect exit | 10 |
| Source effect message | 4 |
| Source effect record_filter | 30 |
| Source effect record_lookup | 17 |
| Source effect record_validation | 1 |
| Source effect record_write | 7 |

## 3. Procedure call paths

### Codeunit 50104.ApprovePengganti

- Depth: 0
- Call path: Codeunit 50104.ApprovePengganti
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50041 | READ | 7 |
| Table 91 | READ | 1 |
| Table 38 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — IF (NOT CONFIRM('Apakah anda mau melakukan persetujuan?')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989145` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989146` — `UrutanApprv.SETRANGE("Responsibility Center",PurchHdr."Responsibility Center");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989147` — `UrutanApprv.SETRANGE("Country Code",PurchHdr."Buy-from Country/Region Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989148` — `UrutanApprv.SETRANGE("User ID",PurchHdr."Approval Now");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989149` — `UrutanApprv.FINDFIRST;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989152` — `UrutanApprv.SETRANGE("User ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989153` — `UrutanApprv.SETFILTER(UrutanApprv."Sequence No.",'>%1',PurchHdr."Approval Sequence");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989156` — `UserSetup.GET(USERID);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989165` — `PurchHdr.MODIFY;`
- **message** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989166` — `MESSAGE('Anda sudah melakukan persetujuan');`

---

### Codeunit 50104.BatalApprove

- Depth: 0
- Call path: Codeunit 50104.BatalApprove
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50041 | READ | 4 |
| Table 91 | READ | 1 |
| Table 38 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — IF (NOT CONFIRM('Apakah anda yakin mau membatalkan persetujuan?')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988930` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988931` — `UrutanApprv.SETRANGE("Responsibility Center",PurchHdr."Responsibility Center");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988932` — `UrutanApprv.SETRANGE("Country Code",PurchHdr."Buy-from Country/Region Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988933` — `UrutanApprv.SETRANGE("User ID",UPPERCASE(USERID));`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988934` — `UrutanApprv.FINDFIRST;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988942` — `UserSetup.GET(PurchHdr."User FRONT ID");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988945` — `PurchHdr.MODIFY;`
- **message** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988947` — `MESSAGE('Anda sudah membatalkan persetujuan');`

---

### Codeunit 50104.BatalApprovePengganti

- Depth: 0
- Call path: Codeunit 50104.BatalApprovePengganti
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50041 | READ | 4 |
| Table 91 | READ | 1 |
| Table 38 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — IF (NOT CONFIRM('Apakah anda yakin mau membatalkan persetujuan?')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989118` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989119` — `UrutanApprv.SETRANGE("Responsibility Center",PurchHdr."Responsibility Center");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989120` — `UrutanApprv.SETRANGE("Country Code",PurchHdr."Buy-from Country/Region Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989121` — `UrutanApprv.SETRANGE("User ID",PurchHdr."Approval Now");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989124` — `UrutanApprv.FINDFIRST;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989132` — `UserSetup.GET(PurchHdr."User FRONT ID");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989135` — `PurchHdr.MODIFY;`
- **message** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989137` — `MESSAGE('Anda sudah membatalkan persetujuan');`

---

### Codeunit 50104.GetPOApprovalWinUri

- Depth: 0
- Call path: Codeunit 50104.GetPOApprovalWinUri
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989251` — `EXIT(GETURL(CLIENTTYPE::Windows,COMPANYNAME,OBJECTTYPE::Page,PAGE::"PO List Approval",PurchHeader));`

---

### Codeunit 50104.GetPOSubtituteApprovalWinUri

- Depth: 0
- Call path: Codeunit 50104.GetPOSubtituteApprovalWinUri
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989256` — `EXIT(GETURL(CLIENTTYPE::Windows,COMPANYNAME,OBJECTTYPE::Page,PAGE::"PO List Subtitute Approval",PurchHeader));`

---

### Codeunit 50104.GetPOWinUri

- Depth: 0
- Call path: Codeunit 50104.GetPOWinUri
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989246` — `EXIT(GETURL(CLIENTTYPE::Windows,COMPANYNAME,OBJECTTYPE::Page,PAGE::"Purchase Order",PurchHeader));`

---

### Codeunit 50104.KirimEmail

- Depth: 0
- Call path: Codeunit 50104.KirimEmail
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 38 | READ | 1 |
| Table 50041 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988966` — `PurchHeader.RESET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988967` — `PurchHeader.GET(PurchHeader."Document Type"::Order,NoPO);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988969` — `UrutanApprv.SETFILTER(UrutanApprv."User ID",Useriden);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988970` — `UrutanApprv.FINDFIRST;`

---

### Codeunit 50104.KirimEmailBatal

- Depth: 0
- Call path: Codeunit 50104.KirimEmailBatal
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 38 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989050` — `PurchHeader.RESET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989051` — `PurchHeader.GET(PurchHeader."Document Type"::Order,NoPO);`

---

### Codeunit 50104.KirimEmailCompleted

- Depth: 0
- Call path: Codeunit 50104.KirimEmailCompleted
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 38 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989014` — `PurchHeader.RESET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989015` — `PurchHeader.GET(PurchHeader."Document Type"::Order,NoPO);`

---

### Codeunit 50104.KirimEmailPORelease

- Depth: 0
- Call path: Codeunit 50104.KirimEmailPORelease
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 38 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989088` — `PurchHeader.RESET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989089` — `PurchHeader.GET(PurchHeader."Document Type"::Order,NoPO);`

---

### Codeunit 50104.SendApprove

- Depth: 0
- Call path: Codeunit 50104.SendApprove
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 13

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 312 | READ | 1 |
| Table 50041 | READ | 3 |
| Table 9 | READ | 1 |
| Table 91 | READ | 3 |
| Table 38 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — IF (NOT CONFIRM('Apakah anda mau meminta tanda tangan?')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988895` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988896` — `UrutanApprv.SETRANGE("Responsibility Center",PurchHdr."Responsibility Center");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988897` — `UrutanApprv.SETRANGE("Country Code",PurchHdr."Buy-from Country/Region Code");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988898` — `UrutanApprv.FINDFIRST;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988901` — `UserSetup.GET(UPPERCASE(USERID));`
- **error** — IF (UserSetup."E-Mail"='') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988903` — `ERROR('setup alamat email anda belum diisi');`
- **record_lookup** — IF ((PurchHdr."Buy-from Country/Region Code"<>'') AND (Country.GET(PurchHdr."Buy-from Country/Region Code")) AND
        (Country."Default User (Purchase)"<>'')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988906` — `Usersetup1.GET(Country."Default User (Purchase)");`
- **error** — IF ((PurchHdr."Buy-from Country/Region Code"<>'') AND (Country.GET(PurchHdr."Buy-from Country/Region Code")) AND
        (Country."Default User (Purchase)"<>'')) THEN → IF (STRPOS(Usersetup1."E-Mail",UserSetup."E-Mail")=0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988908` — `ERROR('anda tidak berhak minta tanda tangan');`
- **record_lookup** — IF ((PurchHdr."Buy-from Country/Region Code"<>'') AND (Country.GET(PurchHdr."Buy-from Country/Region Code")) AND
        (Country."Default User (Purchase)"<>'')) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988910` — `PurchSetup.GET;`
- **record_lookup** — IF ((PurchHdr."Buy-from Country/Region Code"<>'') AND (Country.GET(PurchHdr."Buy-from Country/Region Code")) AND
        (Country."Default User (Purchase)"<>'')) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988911` — `Usersetup1.GET(PurchSetup."Default User Purchaser");`
- **error** — IF ((PurchHdr."Buy-from Country/Region Code"<>'') AND (Country.GET(PurchHdr."Buy-from Country/Region Code")) AND
        (Country."Default User (Purchase)"<>'')) ELSE → IF (STRPOS(Usersetup1."E-Mail",UserSetup."E-Mail")=0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988913` — `ERROR('anda tidak berhak minta tanda tangan');`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988920` — `PurchHdr.MODIFY;`
- **message** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988921` — `MESSAGE('Anda sudah meminta tanda tangan');`

---

### Codeunit 50104.UpdatePurchCommApproved

- Depth: 0
- Call path: Codeunit 50104.UpdatePurchCommApproved
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 43 | READ | 3 |
| Table 43 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989198` — `PurchCommLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989199` — `PurchCommLine.SETRANGE(PurchCommLine."Document Type", PurchHeader."Document Type"::Order);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989200` — `PurchCommLine.SETFILTER(PurchCommLine."No.", PurchHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989204` — `PurchCommLine.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989212` — `PurchCommLine.INSERT;`

---

### Codeunit 50104.UpdatePurchCommRejectApprv

- Depth: 0
- Call path: Codeunit 50104.UpdatePurchCommRejectApprv
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 43 | READ | 3 |
| Table 43 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989227` — `PurchCommLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989228` — `PurchCommLine.SETRANGE(PurchCommLine."Document Type", PurchHeader."Document Type"::Order);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989229` — `PurchCommLine.SETFILTER(PurchCommLine."No.", PurchHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989233` — `PurchCommLine.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989241` — `PurchCommLine.INSERT;`

---

### Codeunit 50104.UpdatePurchCommReqApprv

- Depth: 0
- Call path: Codeunit 50104.UpdatePurchCommReqApprv
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 43 | READ | 3 |
| Table 43 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989175` — `PurchCommLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989176` — `PurchCommLine.SETRANGE(PurchCommLine."Document Type", PurchHeader."Document Type"::Order);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989177` — `PurchCommLine.SETFILTER(PurchCommLine."No.", PurchHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989181` — `PurchCommLine.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989189` — `PurchCommLine.INSERT;`

---

### Codeunit 400.AddBCC

- Depth: 1
- Call path: Codeunit 50104.KirimEmail → Codeunit 400.AddBCC
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (Result <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2798391` — `ERROR(Text003,Result);`

---

### Codeunit 400.AddRecipients

- Depth: 1
- Call path: Codeunit 50104.KirimEmailBatal → Codeunit 400.AddRecipients
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (Result <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2798371` — `ERROR(Text003,Result);`

---

### Codeunit 400.AppendBody

- Depth: 1
- Call path: Codeunit 50104.KirimEmail → Codeunit 400.AppendBody
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (Result <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2798400` — `ERROR(Text003,Result);`

---

### Codeunit 400.CreateMessage

- Depth: 1
- Call path: Codeunit 50104.KirimEmail → Codeunit 400.CreateMessage
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 409 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2798321` — `SMTPMailSetup.GET;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2798322` — `SMTPMailSetup.TESTFIELD("SMTP Server");`

---

### Codeunit 400.Send

- Depth: 1
- Call path: Codeunit 50104.KirimEmail → Codeunit 400.Send
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (NOT TrySend) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2798361` — `ERROR(Text003,SendResult+' : '+RecipientList);`

---

### Codeunit 397.FormatTextForHtml

- Depth: 2
- Call path: Codeunit 50104.KirimEmail → Codeunit 400.CreateMessage → Codeunit 397.FormatTextForHtml
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (Text <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797654` — `EXIT(String.Replace(FORMAT(Char13) + FORMAT(Char10),'<br />'));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797657` — `EXIT('');`

---

### Codeunit 400.CheckValidEmailAddresses

- Depth: 2
- Call path: Codeunit 50104.KirimEmail → Codeunit 400.AddBCC → Codeunit 400.CheckValidEmailAddresses
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 400.TrySend

- Depth: 2
- Call path: Codeunit 50104.KirimEmail → Codeunit 400.Send → Codeunit 400.TrySend
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2798355` — `EXIT(SendResult = '');`

---

## 4. Condition-to-data lineage

### Codeunit 50104.ApprovePengganti

IF condition: NOT CONFIRM('Apakah anda mau melakukan persetujuan?')
- Source: AllObjects.txt:2989144
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UrutanApprv.FINDFIRST
- Source: AllObjects.txt:2989157
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CONFIRM('Apakah anda mau melakukan persetujuan?')) = True
    - Unresolved incoming values: UrutanApprv.FINDFIRST
  - Incoming path 2: IF (NOT CONFIRM('Apakah anda mau melakukan persetujuan?')) = False
    - Unresolved incoming values: UrutanApprv.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50104.BatalApprove

IF condition: NOT CONFIRM('Apakah anda yakin mau membatalkan persetujuan?')
- Source: AllObjects.txt:2988929
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50104.BatalApprovePengganti

IF condition: NOT CONFIRM('Apakah anda yakin mau membatalkan persetujuan?')
- Source: AllObjects.txt:2989117
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50104.SendApprove

IF condition: NOT CONFIRM('Apakah anda mau meminta tanda tangan?')
- Source: AllObjects.txt:2988894
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup."E-Mail"=''
- Source: AllObjects.txt:2988902
- Table field references:
  - UserSetup -> Table 91 (User Setup).E-Mail [Field 17, Text250]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CONFIRM('Apakah anda mau meminta tanda tangan?')) = True
    - Unresolved incoming values: UserSetup."E-Mail"
  - Incoming path 2: IF (NOT CONFIRM('Apakah anda mau meminta tanda tangan?')) = False
    - Unresolved incoming values: UserSetup."E-Mail"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (PurchHdr."Buy-from Country/Region Code"<>'') AND (Country.GET(PurchHdr."Buy-from Country/Region Code")) AND         (Country."Default User (Purchase)"<>'')
- Source: AllObjects.txt:2988904
- Table field references:
  - PurchHdr -> Table 38 (Purchase Header).Buy-from Country/Region Code [Field 90, Code10]
  - Country -> Table 9 (Country/Region).Default User (Purchase) [Field 50001, Code50]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CONFIRM('Apakah anda mau meminta tanda tangan?')) = True -> IF (UserSetup."E-Mail"='') = True
    - Unresolved incoming values: PurchHdr."Buy-from Country/Region Code", Country."Default User (Purchase)"
  - Incoming path 2: IF (NOT CONFIRM('Apakah anda mau meminta tanda tangan?')) = False -> IF (UserSetup."E-Mail"='') = True
    - Unresolved incoming values: PurchHdr."Buy-from Country/Region Code", Country."Default User (Purchase)"
  - Incoming path 3: IF (NOT CONFIRM('Apakah anda mau meminta tanda tangan?')) = True -> IF (UserSetup."E-Mail"='') = False
    - Unresolved incoming values: PurchHdr."Buy-from Country/Region Code", Country."Default User (Purchase)"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: STRPOS(Usersetup1."E-Mail",UserSetup."E-Mail")=0
- Source: AllObjects.txt:2988907
- Table field references:
  - Usersetup1 -> Table 91 (User Setup).E-Mail [Field 17, Text250]
  - UserSetup -> Table 91 (User Setup).E-Mail [Field 17, Text250]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CONFIRM('Apakah anda mau meminta tanda tangan?')) = True -> IF (UserSetup."E-Mail"='') = True -> IF ((PurchHdr."Buy-from Country/Region Code"<>'') AND (Country.GET(PurchHdr."Buy-from Country/Region Co…) = True
    - Unresolved incoming values: Usersetup1."E-Mail", UserSetup."E-Mail"
  - Incoming path 2: IF (NOT CONFIRM('Apakah anda mau meminta tanda tangan?')) = False -> IF (UserSetup."E-Mail"='') = True -> IF ((PurchHdr."Buy-from Country/Region Code"<>'') AND (Country.GET(PurchHdr."Buy-from Country/Region Co…) = True
    - Unresolved incoming values: Usersetup1."E-Mail", UserSetup."E-Mail"
  - Incoming path 3: IF (NOT CONFIRM('Apakah anda mau meminta tanda tangan?')) = True -> IF (UserSetup."E-Mail"='') = False -> IF ((PurchHdr."Buy-from Country/Region Code"<>'') AND (Country.GET(PurchHdr."Buy-from Country/Region Co…) = True
    - Unresolved incoming values: Usersetup1."E-Mail", UserSetup."E-Mail"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: STRPOS(Usersetup1."E-Mail",UserSetup."E-Mail")=0
- Source: AllObjects.txt:2988912
- Table field references:
  - Usersetup1 -> Table 91 (User Setup).E-Mail [Field 17, Text250]
  - UserSetup -> Table 91 (User Setup).E-Mail [Field 17, Text250]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CONFIRM('Apakah anda mau meminta tanda tangan?')) = True -> IF (UserSetup."E-Mail"='') = True -> IF ((PurchHdr."Buy-from Country/Region Code"<>'') AND (Country.GET(PurchHdr."Buy-from Country/Region Co…) = False
    - Unresolved incoming values: Usersetup1."E-Mail", UserSetup."E-Mail"
  - Incoming path 2: IF (NOT CONFIRM('Apakah anda mau meminta tanda tangan?')) = False -> IF (UserSetup."E-Mail"='') = True -> IF ((PurchHdr."Buy-from Country/Region Code"<>'') AND (Country.GET(PurchHdr."Buy-from Country/Region Co…) = False
    - Unresolved incoming values: Usersetup1."E-Mail", UserSetup."E-Mail"
  - Incoming path 3: IF (NOT CONFIRM('Apakah anda mau meminta tanda tangan?')) = True -> IF (UserSetup."E-Mail"='') = False -> IF ((PurchHdr."Buy-from Country/Region Code"<>'') AND (Country.GET(PurchHdr."Buy-from Country/Region Co…) = False
    - Unresolved incoming values: Usersetup1."E-Mail", UserSetup."E-Mail"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: STRPOS(UserSetup."E-Mail",';')<>0
- Source: AllObjects.txt:2988915
- Table field references:
  - UserSetup -> Table 91 (User Setup).E-Mail [Field 17, Text250]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CONFIRM('Apakah anda mau meminta tanda tangan?')) = True -> IF (UserSetup."E-Mail"='') = True -> IF ((PurchHdr."Buy-from Country/Region Code"<>'') AND (Country.GET(PurchHdr."Buy-from Country/Region Co…) = True -> IF (STRPOS(Usersetup1."E-Mail",UserSetup."E-Mail")=0) = True
    - Unresolved incoming values: UserSetup."E-Mail"
  - Incoming path 2: IF (NOT CONFIRM('Apakah anda mau meminta tanda tangan?')) = False -> IF (UserSetup."E-Mail"='') = True -> IF ((PurchHdr."Buy-from Country/Region Code"<>'') AND (Country.GET(PurchHdr."Buy-from Country/Region Co…) = True -> IF (STRPOS(Usersetup1."E-Mail",UserSetup."E-Mail")=0) = True
    - Unresolved incoming values: UserSetup."E-Mail"
  - Incoming path 3: IF (NOT CONFIRM('Apakah anda mau meminta tanda tangan?')) = True -> IF (UserSetup."E-Mail"='') = False -> IF ((PurchHdr."Buy-from Country/Region Code"<>'') AND (Country.GET(PurchHdr."Buy-from Country/Region Co…) = True -> IF (STRPOS(Usersetup1."E-Mail",UserSetup."E-Mail")=0) = True
    - Unresolved incoming values: UserSetup."E-Mail"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50104.UpdatePurchCommApproved

IF condition: PurchCommLine.FINDLAST
- Source: AllObjects.txt:2989201
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchCommLine.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50104.UpdatePurchCommRejectApprv

IF condition: PurchCommLine.FINDLAST
- Source: AllObjects.txt:2989230
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchCommLine.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50104.UpdatePurchCommReqApprv

IF condition: PurchCommLine.FINDLAST
- Source: AllObjects.txt:2989178
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchCommLine.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 400.AddBCC

IF condition: Result <> ''
- Source: AllObjects.txt:2798390
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Result := Mail.AddBCC(Recipients) (source line 2798389)
      - Upstream Recipients has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 400.AddRecipients

IF condition: Result <> ''
- Source: AllObjects.txt:2798370
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Result := Mail.AddRecipients(Recipients) (source line 2798369)
      - Upstream Recipients has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 400.AppendBody

IF condition: Result <> ''
- Source: AllObjects.txt:2798399
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Result := Mail.AppendBody(BodyPart) (source line 2798398)
      - Upstream BodyPart has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 400.CreateMessage

IF condition: Recipients <> ''
- Source: AllObjects.txt:2798318
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Recipients
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ISNULL(Mail)
- Source: AllObjects.txt:2798323
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Recipients <> '') = True
    - Unresolved incoming values: Mail
  - Incoming path 2: IF (Recipients <> '') = False
    - Unresolved incoming values: Mail
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: HtmlFormatted
- Source: AllObjects.txt:2798333
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Recipients <> '') = True -> IF (NOT ISNULL(Mail)) = True
    - Unresolved incoming values: HtmlFormatted
  - Incoming path 2: IF (Recipients <> '') = False -> IF (NOT ISNULL(Mail)) = True
    - Unresolved incoming values: HtmlFormatted
  - Incoming path 3: IF (Recipients <> '') = True -> IF (NOT ISNULL(Mail)) = False
    - Unresolved incoming values: HtmlFormatted
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 400.Send

IF condition: NOT TrySend
- Source: AllObjects.txt:2798360
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TrySend
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 397.FormatTextForHtml

IF condition: Text <> ''
- Source: AllObjects.txt:2797650
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Text
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 2000000120 — User | READ | 2 | 0 |
| Table 312 — Purchases & Payables Setup | READ | 1 | 1 |
| Table 38 — Purchase Header | READ | 4 | 1 |
| Table 409 — SMTP Mail Setup | READ | 2 | 0 |
| Table 43 — Purch. Comment Line | READ | 9 | 1 |
| Table 50041 — Urutan Approval | READ | 27 | 1 |
| Table 5050 — Contact | READ | 2 | 0 |
| Table 5051 — Contact Alt. Address | READ | 1 | 0 |
| Table 5052 — Contact Alt. Addr. Date Range | READ | 6 | 0 |
| Table 5100 — Communication Method | READ | 1 | 0 |
| Table 9 — Country/Region | READ | 2 | 1 |
| Table 91 — User Setup | READ | 10 | 1 |
| Table 38 — Purchase Header | SOURCE | 1 | 1 |
| Table 2000000120 — User | VAR | 1 | 0 |
| Table 312 — Purchases & Payables Setup | VAR | 1 | 1 |
| Table 38 — Purchase Header | VAR | 8 | 1 |
| Table 409 — SMTP Mail Setup | VAR | 3 | 0 |
| Table 43 — Purch. Comment Line | VAR | 3 | 1 |
| Table 50041 — Urutan Approval | VAR | 1 | 1 |
| Table 5050 — Contact | VAR | 2 | 0 |
| Table 5051 — Contact Alt. Address | VAR | 1 | 0 |
| Table 5052 — Contact Alt. Addr. Date Range | VAR | 1 | 0 |
| Table 5100 — Communication Method | VAR | 3 | 0 |
| Table 9 — Country/Region | VAR | 1 | 1 |
| Table 91 — User Setup | VAR | 4 | 1 |
| Table 38 — Purchase Header | WRITE | 4 | 1 |
| Table 43 — Purch. Comment Line | WRITE | 3 | 1 |
| Table 5100 — Communication Method | WRITE | 1 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 400.CreateMessage | CHANGED | Codeunit 397.FormatTextForHtml | STANDARD_UNCHANGED |
| Codeunit 400.CreateMessage | CHANGED | Codeunit 400.CheckValidEmailAddresses | MODIFIED_STANDARD |
| Codeunit 400.Send | CHANGED | Codeunit 400.TrySend | MODIFIED_STANDARD |
| Codeunit 50104.KirimEmail | CUSTOM | Codeunit 400.AddBCC | MODIFIED_STANDARD |
| Codeunit 50104.KirimEmail | CUSTOM | Codeunit 400.AppendBody | MODIFIED_STANDARD |
| Codeunit 50104.KirimEmail | CUSTOM | Codeunit 400.CreateMessage | CHANGED |
| Codeunit 50104.KirimEmail | CUSTOM | Codeunit 400.Send | CHANGED |
| Codeunit 50104.KirimEmailBatal | CUSTOM | Codeunit 400.AddRecipients | MODIFIED_STANDARD |
| Codeunit 50104.KirimEmailBatal | CUSTOM | Codeunit 400.AppendBody | MODIFIED_STANDARD |
| Codeunit 50104.KirimEmailBatal | CUSTOM | Codeunit 400.CreateMessage | CHANGED |
| Codeunit 50104.KirimEmailBatal | CUSTOM | Codeunit 400.Send | CHANGED |
| Codeunit 50104.KirimEmailCompleted | CUSTOM | Codeunit 400.AddBCC | MODIFIED_STANDARD |
| Codeunit 50104.KirimEmailCompleted | CUSTOM | Codeunit 400.AppendBody | MODIFIED_STANDARD |
| Codeunit 50104.KirimEmailCompleted | CUSTOM | Codeunit 400.CreateMessage | CHANGED |
| Codeunit 50104.KirimEmailCompleted | CUSTOM | Codeunit 400.Send | CHANGED |
| Codeunit 50104.KirimEmailPORelease | CUSTOM | Codeunit 400.AddBCC | MODIFIED_STANDARD |
| Codeunit 50104.KirimEmailPORelease | CUSTOM | Codeunit 400.AppendBody | MODIFIED_STANDARD |
| Codeunit 50104.KirimEmailPORelease | CUSTOM | Codeunit 400.CreateMessage | CHANGED |
| Codeunit 50104.KirimEmailPORelease | CUSTOM | Codeunit 400.Send | CHANGED |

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
