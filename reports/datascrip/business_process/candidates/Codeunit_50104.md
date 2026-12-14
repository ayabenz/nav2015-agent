# NAV Business Process: Codeunit 50104

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 50104`
- Maximum call depth: `5`
- Procedures discovered: `24`
- CALL edges: `37`
- Procedures with condition analysis: `24`
- Table metadata loaded: `14`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 24 |
| Call edges | 37 |
| Tables referenced | 13 |
| Unresolved call targets | 0 |
| Table usage DELETEALL | 1 |
| Table usage INSERT | 3 |
| Table usage MODIFY | 4 |
| Table usage READ | 67 |
| Table usage SOURCE | 1 |
| Table usage VAR | 30 |
| Table usage WRITE | 8 |
| Source effect error | 12 |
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
| Table 38 | MODIFY | 1 |
| Table 50041 | READ | 7 |
| Table 91 | READ | 1 |
| Table 38 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — IF (NOT CONFIRM('Apakah anda mau melakukan persetujuan?')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50104.txt:315` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50104.txt:316` — `UrutanApprv.SETRANGE("Responsibility Center",PurchHdr."Responsibility Center");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50104.txt:317` — `UrutanApprv.SETRANGE("Country Code",PurchHdr."Buy-from Country/Region Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50104.txt:318` — `UrutanApprv.SETRANGE("User ID",PurchHdr."Approval Now");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50104.txt:319` — `UrutanApprv.FINDFIRST;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50104.txt:322` — `UrutanApprv.SETRANGE("User ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50104.txt:323` — `UrutanApprv.SETFILTER(UrutanApprv."Sequence No.",'>%1',PurchHdr."Approval Sequence");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50104.txt:326` — `UserSetup.GET(USERID);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50104.txt:335` — `PurchHdr.MODIFY;`
- **message** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50104.txt:336` — `MESSAGE('Anda sudah melakukan persetujuan');`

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
| Table 38 | MODIFY | 1 |
| Table 50041 | READ | 4 |
| Table 91 | READ | 1 |
| Table 38 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — IF (NOT CONFIRM('Apakah anda yakin mau membatalkan persetujuan?')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50104.txt:100` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50104.txt:101` — `UrutanApprv.SETRANGE("Responsibility Center",PurchHdr."Responsibility Center");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50104.txt:102` — `UrutanApprv.SETRANGE("Country Code",PurchHdr."Buy-from Country/Region Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50104.txt:103` — `UrutanApprv.SETRANGE("User ID",UPPERCASE(USERID));`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50104.txt:104` — `UrutanApprv.FINDFIRST;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50104.txt:112` — `UserSetup.GET(PurchHdr."User FRONT ID");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50104.txt:115` — `PurchHdr.MODIFY;`
- **message** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50104.txt:117` — `MESSAGE('Anda sudah membatalkan persetujuan');`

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
| Table 38 | MODIFY | 1 |
| Table 50041 | READ | 4 |
| Table 91 | READ | 1 |
| Table 38 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — IF (NOT CONFIRM('Apakah anda yakin mau membatalkan persetujuan?')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50104.txt:288` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50104.txt:289` — `UrutanApprv.SETRANGE("Responsibility Center",PurchHdr."Responsibility Center");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50104.txt:290` — `UrutanApprv.SETRANGE("Country Code",PurchHdr."Buy-from Country/Region Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50104.txt:291` — `UrutanApprv.SETRANGE("User ID",PurchHdr."Approval Now");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50104.txt:294` — `UrutanApprv.FINDFIRST;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50104.txt:302` — `UserSetup.GET(PurchHdr."User FRONT ID");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50104.txt:305` — `PurchHdr.MODIFY;`
- **message** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50104.txt:307` — `MESSAGE('Anda sudah membatalkan persetujuan');`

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
  - Evidence: `Codeunit50104.txt:421` — `EXIT(GETURL(CLIENTTYPE::Windows,COMPANYNAME,OBJECTTYPE::Page,PAGE::"PO List Approval",PurchHeader));`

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
  - Evidence: `Codeunit50104.txt:426` — `EXIT(GETURL(CLIENTTYPE::Windows,COMPANYNAME,OBJECTTYPE::Page,PAGE::"PO List Subtitute Approval",PurchHeader));`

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
  - Evidence: `Codeunit50104.txt:416` — `EXIT(GETURL(CLIENTTYPE::Windows,COMPANYNAME,OBJECTTYPE::Page,PAGE::"Purchase Order",PurchHeader));`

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
  - Evidence: `Codeunit50104.txt:136` — `PurchHeader.RESET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50104.txt:137` — `PurchHeader.GET(PurchHeader."Document Type"::Order,NoPO);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50104.txt:139` — `UrutanApprv.SETFILTER(UrutanApprv."User ID",Useriden);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50104.txt:140` — `UrutanApprv.FINDFIRST;`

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
  - Evidence: `Codeunit50104.txt:220` — `PurchHeader.RESET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50104.txt:221` — `PurchHeader.GET(PurchHeader."Document Type"::Order,NoPO);`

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
  - Evidence: `Codeunit50104.txt:184` — `PurchHeader.RESET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50104.txt:185` — `PurchHeader.GET(PurchHeader."Document Type"::Order,NoPO);`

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
  - Evidence: `Codeunit50104.txt:258` — `PurchHeader.RESET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50104.txt:259` — `PurchHeader.GET(PurchHeader."Document Type"::Order,NoPO);`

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
| Table 38 | MODIFY | 1 |
| Table 312 | READ | 1 |
| Table 50041 | READ | 3 |
| Table 9 | READ | 1 |
| Table 91 | READ | 3 |
| Table 38 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — IF (NOT CONFIRM('Apakah anda mau meminta tanda tangan?')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50104.txt:65` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50104.txt:66` — `UrutanApprv.SETRANGE("Responsibility Center",PurchHdr."Responsibility Center");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50104.txt:67` — `UrutanApprv.SETRANGE("Country Code",PurchHdr."Buy-from Country/Region Code");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50104.txt:68` — `UrutanApprv.FINDFIRST;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50104.txt:71` — `UserSetup.GET(UPPERCASE(USERID));`
- **error** — IF (UserSetup."E-Mail"='') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50104.txt:73` — `ERROR('setup alamat email anda belum diisi');`
- **record_lookup** — IF ((PurchHdr."Buy-from Country/Region Code"<>'') AND (Country.GET(PurchHdr."Buy-from Country/Region Code")) AND
        (Country."Default User (Purchase)"<>'')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50104.txt:76` — `Usersetup1.GET(Country."Default User (Purchase)");`
- **error** — IF ((PurchHdr."Buy-from Country/Region Code"<>'') AND (Country.GET(PurchHdr."Buy-from Country/Region Code")) AND
        (Country."Default User (Purchase)"<>'')) THEN → IF (STRPOS(Usersetup1."E-Mail",UserSetup."E-Mail")=0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50104.txt:78` — `ERROR('anda tidak berhak minta tanda tangan');`
- **record_lookup** — IF ((PurchHdr."Buy-from Country/Region Code"<>'') AND (Country.GET(PurchHdr."Buy-from Country/Region Code")) AND
        (Country."Default User (Purchase)"<>'')) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50104.txt:80` — `PurchSetup.GET;`
- **record_lookup** — IF ((PurchHdr."Buy-from Country/Region Code"<>'') AND (Country.GET(PurchHdr."Buy-from Country/Region Code")) AND
        (Country."Default User (Purchase)"<>'')) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50104.txt:81` — `Usersetup1.GET(PurchSetup."Default User Purchaser");`
- **error** — IF ((PurchHdr."Buy-from Country/Region Code"<>'') AND (Country.GET(PurchHdr."Buy-from Country/Region Code")) AND
        (Country."Default User (Purchase)"<>'')) ELSE → IF (STRPOS(Usersetup1."E-Mail",UserSetup."E-Mail")=0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50104.txt:83` — `ERROR('anda tidak berhak minta tanda tangan');`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50104.txt:90` — `PurchHdr.MODIFY;`
- **message** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50104.txt:91` — `MESSAGE('Anda sudah meminta tanda tangan');`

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
| Table 43 | INSERT | 1 |
| Table 43 | READ | 3 |
| Table 43 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50104.txt:368` — `PurchCommLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50104.txt:369` — `PurchCommLine.SETRANGE(PurchCommLine."Document Type", PurchHeader."Document Type"::Order);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50104.txt:370` — `PurchCommLine.SETFILTER(PurchCommLine."No.", PurchHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50104.txt:374` — `PurchCommLine.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50104.txt:382` — `PurchCommLine.INSERT;`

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
| Table 43 | INSERT | 1 |
| Table 43 | READ | 3 |
| Table 43 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50104.txt:397` — `PurchCommLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50104.txt:398` — `PurchCommLine.SETRANGE(PurchCommLine."Document Type", PurchHeader."Document Type"::Order);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50104.txt:399` — `PurchCommLine.SETFILTER(PurchCommLine."No.", PurchHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50104.txt:403` — `PurchCommLine.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50104.txt:411` — `PurchCommLine.INSERT;`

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
| Table 43 | INSERT | 1 |
| Table 43 | READ | 3 |
| Table 43 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50104.txt:345` — `PurchCommLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50104.txt:346` — `PurchCommLine.SETRANGE(PurchCommLine."Document Type", PurchHeader."Document Type"::Order);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50104.txt:347` — `PurchCommLine.SETFILTER(PurchCommLine."No.", PurchHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50104.txt:351` — `PurchCommLine.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50104.txt:359` — `PurchCommLine.INSERT;`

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
  - Evidence: `Codeunit400.txt:105` — `ERROR(Text003,Result);`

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
  - Evidence: `Codeunit400.txt:85` — `ERROR(Text003,Result);`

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
  - Evidence: `Codeunit400.txt:114` — `ERROR(Text003,Result);`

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
  - Evidence: `Codeunit400.txt:35` — `SMTPMailSetup.GET;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit400.txt:36` — `SMTPMailSetup.TESTFIELD("SMTP Server");`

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
  - Evidence: `Codeunit400.txt:75` — `ERROR(Text003,SendResult+' : '+RecipientList);`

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
  - Evidence: `Codeunit397.txt:281` — `EXIT(String.Replace(FORMAT(Char13) + FORMAT(Char10),'<br />'));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit397.txt:284` — `EXIT('');`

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
  - Evidence: `Codeunit400.txt:69` — `EXIT(SendResult = '');`

---

### Codeunit 9520.CheckValidEmailAddresses

- Depth: 3
- Call path: Codeunit 50104.KirimEmail → Codeunit 400.AddBCC → Codeunit 400.CheckValidEmailAddresses → Codeunit 9520.CheckValidEmailAddresses
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (Recipients = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit9520.txt:112` — `ERROR(InvalidEmailAddressErr,Recipients);`

---

### Codeunit 9520.CheckValidEmailAddress

- Depth: 4
- Call path: Codeunit 50104.KirimEmail → Codeunit 400.AddBCC → Codeunit 400.CheckValidEmailAddresses → Codeunit 9520.CheckValidEmailAddresses → Codeunit 9520.CheckValidEmailAddress
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **error** — IF (EmailAddress = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit9520.txt:130` — `ERROR(InvalidEmailAddressErr,EmailAddress);`
- **error** — IF ((EmailAddress[1] = '@') OR (EmailAddress[STRLEN(EmailAddress)] = '@')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit9520.txt:133` — `ERROR(InvalidEmailAddressErr,EmailAddress);`
- **error** — IF (EmailAddress[i] = ' ') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit9520.txt:140` — `ERROR(InvalidEmailAddressErr,EmailAddress);`
- **error** — IF (NoOfAtSigns <> 1) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit9520.txt:144` — `ERROR(InvalidEmailAddressErr,EmailAddress);`

---

## 4. Condition-to-data lineage

### Codeunit 50104.ApprovePengganti

IF condition: NOT CONFIRM('Apakah anda mau melakukan persetujuan?')
- Source: Codeunit50104.txt:314
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UrutanApprv.FINDFIRST
- Source: Codeunit50104.txt:327
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CONFIRM('Apakah anda mau melakukan persetujuan?')) = True
    - Unresolved incoming values: UrutanApprv.FINDFIRST
  - Incoming path 2: IF (NOT CONFIRM('Apakah anda mau melakukan persetujuan?')) = False
    - Unresolved incoming values: UrutanApprv.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50104.BatalApprove

IF condition: NOT CONFIRM('Apakah anda yakin mau membatalkan persetujuan?')
- Source: Codeunit50104.txt:99
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50104.BatalApprovePengganti

IF condition: NOT CONFIRM('Apakah anda yakin mau membatalkan persetujuan?')
- Source: Codeunit50104.txt:287
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50104.SendApprove

IF condition: NOT CONFIRM('Apakah anda mau meminta tanda tangan?')
- Source: Codeunit50104.txt:64
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup."E-Mail"=''
- Source: Codeunit50104.txt:72
- Table field references:
  - UserSetup -> Table 91 (User Setup).E-Mail [Field 17, Text250]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CONFIRM('Apakah anda mau meminta tanda tangan?')) = True
    - Unresolved incoming values: UserSetup."E-Mail"
  - Incoming path 2: IF (NOT CONFIRM('Apakah anda mau meminta tanda tangan?')) = False
    - Unresolved incoming values: UserSetup."E-Mail"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (PurchHdr."Buy-from Country/Region Code"<>'') AND (Country.GET(PurchHdr."Buy-from Country/Region Code")) AND         (Country."Default User (Purchase)"<>'')
- Source: Codeunit50104.txt:74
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
- Source: Codeunit50104.txt:77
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
- Source: Codeunit50104.txt:82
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
- Source: Codeunit50104.txt:85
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
- Source: Codeunit50104.txt:371
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchCommLine.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50104.UpdatePurchCommRejectApprv

IF condition: PurchCommLine.FINDLAST
- Source: Codeunit50104.txt:400
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchCommLine.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50104.UpdatePurchCommReqApprv

IF condition: PurchCommLine.FINDLAST
- Source: Codeunit50104.txt:348
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchCommLine.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 400.AddBCC

IF condition: Result <> ''
- Source: Codeunit400.txt:104
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Result := Mail.AddBCC(Recipients) (source line 103)
      - Upstream Recipients has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 400.AddRecipients

IF condition: Result <> ''
- Source: Codeunit400.txt:84
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Result := Mail.AddRecipients(Recipients) (source line 83)
      - Upstream Recipients has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 400.AppendBody

IF condition: Result <> ''
- Source: Codeunit400.txt:113
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Result := Mail.AppendBody(BodyPart) (source line 112)
      - Upstream BodyPart has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 400.CreateMessage

IF condition: Recipients <> ''
- Source: Codeunit400.txt:32
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Recipients
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ISNULL(Mail)
- Source: Codeunit400.txt:37
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Recipients <> '') = True
    - Unresolved incoming values: Mail
  - Incoming path 2: IF (Recipients <> '') = False
    - Unresolved incoming values: Mail
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: HtmlFormatted
- Source: Codeunit400.txt:47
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
- Source: Codeunit400.txt:74
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TrySend
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 397.FormatTextForHtml

IF condition: Text <> ''
- Source: Codeunit397.txt:277
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Text
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 9520.CheckValidEmailAddresses

IF condition: Recipients = ''
- Source: Codeunit9520.txt:111
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Recipients
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 9520.CheckValidEmailAddress

IF condition: EmailAddress = ''
- Source: Codeunit9520.txt:129
- Assignment provenance: path_specific; symbolic only, not evaluated
    - EmailAddress := DELCHR(EmailAddress,'<>') (source line 127)
      - Depends on EmailAddress assigned DELCHR(EmailAddress,'<>') at line 127
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (EmailAddress[1] = '@') OR (EmailAddress[STRLEN(EmailAddress)] = '@')
- Source: Codeunit9520.txt:132
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (EmailAddress = '') = True
    - Unresolved incoming values: EmailAddress
  - Incoming path 2: IF (EmailAddress = '') = False
    - EmailAddress := DELCHR(EmailAddress,'<>') (source line 127)
      - Depends on EmailAddress assigned DELCHR(EmailAddress,'<>') at line 127
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: EmailAddress[i] = ' '
- Source: Codeunit9520.txt:139
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (EmailAddress = '') = True -> IF ((EmailAddress[1] = '@') OR (EmailAddress[STRLEN(EmailAddress)] = '@')) = True
    - Unresolved incoming values: EmailAddress, i
  - Incoming path 2: IF (EmailAddress = '') = False -> IF ((EmailAddress[1] = '@') OR (EmailAddress[STRLEN(EmailAddress)] = '@')) = True
    - Unresolved incoming values: EmailAddress, i
  - Incoming path 3: IF (EmailAddress = '') = True -> IF ((EmailAddress[1] = '@') OR (EmailAddress[STRLEN(EmailAddress)] = '@')) = False
    - Unresolved incoming values: EmailAddress, i
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoOfAtSigns <> 1
- Source: Codeunit9520.txt:143
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (EmailAddress = '') = True -> IF ((EmailAddress[1] = '@') OR (EmailAddress[STRLEN(EmailAddress)] = '@')) = True -> IF (EmailAddress[i] = ' ') = True
    - Unresolved incoming values: NoOfAtSigns
  - Incoming path 2: IF (EmailAddress = '') = False -> IF ((EmailAddress[1] = '@') OR (EmailAddress[STRLEN(EmailAddress)] = '@')) = True -> IF (EmailAddress[i] = ' ') = True
    - Unresolved incoming values: NoOfAtSigns
  - Incoming path 3: IF (EmailAddress = '') = True -> IF ((EmailAddress[1] = '@') OR (EmailAddress[STRLEN(EmailAddress)] = '@')) = False -> IF (EmailAddress[i] = ' ') = True
    - Unresolved incoming values: NoOfAtSigns
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 5100 — Communication Method | DELETEALL | 1 | 0 |
| Table 43 — Purch. Comment Line | INSERT | 3 | 1 |
| Table 38 — Purchase Header | MODIFY | 4 | 1 |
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
| Table 9500 — Email Item | VAR | 1 | 0 |
| Table 38 — Purchase Header | WRITE | 4 | 1 |
| Table 43 — Purch. Comment Line | WRITE | 3 | 1 |
| Table 5100 — Communication Method | WRITE | 1 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 400.CheckValidEmailAddresses | MODIFIED_STANDARD | Codeunit 9520.CheckValidEmailAddresses | STANDARD_UNCHANGED |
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
