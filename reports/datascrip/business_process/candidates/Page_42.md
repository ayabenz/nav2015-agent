# NAV Business Process: Page 42

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Page 42`
- Maximum call depth: `2`
- Procedures discovered: `100`
- CALL edges: `123`
- Procedures with condition analysis: `100`
- Table metadata loaded: `207`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 100 |
| Call edges | 123 |
| Tables referenced | 216 |
| Unresolved call targets | 12 |
| Table usage READ | 2343 |
| Table usage REF | 184 |
| Table usage RELATION | 9 |
| Table usage SOURCE | 16 |
| Table usage VAR | 1771 |
| Table usage WRITE | 381 |
| Source effect commit | 7 |
| Source effect confirmation | 3 |
| Source effect error | 63 |
| Source effect exit | 56 |
| Source effect message | 10 |
| Source effect object_run | 17 |
| Source effect record_calculation | 2 |
| Source effect record_filter | 191 |
| Source effect record_lookup | 35 |
| Source effect record_validation | 17 |
| Source effect record_write | 20 |

## 3. Procedure call paths

### Page 42.ActionPostInvoiceClick

- Depth: 0
- Call path: Page 42.ActionPostInvoiceClick
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 29

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 18 | READ | 1 |
| Table 37 | READ | 26 |

**Source-level effects by branch**

- **record_filter** — IF (tCust.GET("Sell-to Customer No.")) THEN → IF ((tCust."VAT Bus. Posting Group" = 'BUMN')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064634` — `tSL.SETRANGE("Document Type", "Document Type");`
- **record_filter** — IF (tCust.GET("Sell-to Customer No.")) THEN → IF ((tCust."VAT Bus. Posting Group" = 'BUMN')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064635` — `tSL.SETRANGE("Document No.", "No.");`
- **error** — IF ((tmpTotalNilai <= 10000000)) THEN → IF ("Code Transaction" <> '04') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064649` — `ERROR(TextErr01,'<=','04');`
- **error** — IF ((tmpTotalNilai <= 10000000)) ELSE → IF ("Code Transaction" <> '03') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064654` — `ERROR(TextErr01,'>','03');`
- **record_filter** — IF (("No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064661` — `tSL.RESET;`
- **record_filter** — IF (("No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064662` — `tSL.SETRANGE("Document No.", "No.");`
- **record_filter** — IF (("No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064663` — `tSL.SETRANGE("Document Type", "Document Type");`
- **record_filter** — IF (("No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064664` — `tSL.SETRANGE(Type,tSL.Type::Item);`
- **error** — IF (("No." <> '')) THEN → IF (tSL.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064665-3064667` — `REPEAT
          IF tSL."No." = '' THEN
                ERROR('Item No. masih kosong pada line no '+FORMAT(tSL."Line No."));`
- **record_filter** — IF (("No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064673` — `tSL.RESET;`
- **record_filter** — IF (("No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064674` — `tSL.SETRANGE("Document No.", "No.");`
- **record_filter** — IF (("No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064675` — `tSL.SETRANGE("Document Type", "Document Type");`
- **record_filter** — IF (("No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064676` — `tSL.SETRANGE(Type,tSL.Type::Resource);`
- **error** — IF (("No." <> '')) THEN → IF (tSL.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064677-3064679` — `REPEAT
          IF tSL."No." = '' THEN
                ERROR('Resource No. masih kosong pada line no '+FORMAT(tSL."Line No."));`
- **record_filter** — IF (("No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064685` — `tSL.RESET;`
- **record_filter** — IF (("No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064686` — `tSL.SETRANGE("Document No.", "No.");`
- **record_filter** — IF (("No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064687` — `tSL.SETRANGE("Document Type", "Document Type");`
- **error** — IF (("No." <> '')) THEN → IF (tSL.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064688-3064690` — `REPEAT
          IF (tSL."Qty. to Invoice" = 0) AND (tSL."Insentif Tambahan Line Amount" > 0) THEN
                ERROR('Tidak Bisa Proses Invoice Karena Insentif Tambahan Pada Baris '+FORMAT(tSL."Line No.")+', Quantity to Invoice-nya 0.');`
- **record_filter** — IF (("No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064697` — `tSL.RESET;`
- **record_filter** — IF (("No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064698` — `tSL.SETRANGE("Document No.", "No.");`
- **record_filter** — IF (("No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064699` — `tSL.SETRANGE("Document Type", "Document Type");`
- **error** — IF (("No." <> '')) THEN → IF (tSL.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064700-3064702` — `REPEAT
          IF (tSL."Qty. to Invoice" > tSL."Quantity Shipped") THEN
                ERROR('"Qty. to Invoice" tidak boleh lebih dari "Qty. Shipped". (Line No. : '+FORMAT(tSL."Line No.")+')');`
- **error** — IF (ApprovalMgt.PrePostApprovalCheck(Rec, PurchaseHeader)) THEN → IF (ApprovalMgt.TestSalesPrepayment(Rec)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064710` — `ERROR(STRSUBSTNO(Text001,"Document Type","No."))`
- **error** — IF (ApprovalMgt.PrePostApprovalCheck(Rec, PurchaseHeader)) THEN → IF (ApprovalMgt.TestSalesPrepayment(Rec)) ELSE → IF (ApprovalMgt.TestSalesPayment(Rec)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064713` — `ERROR(STRSUBSTNO(Text002,"Document Type","No."))`
- **object_run** — IF (ApprovalMgt.PrePostApprovalCheck(Rec, PurchaseHeader)) THEN → IF (ApprovalMgt.TestSalesPrepayment(Rec)) ELSE → IF (ApprovalMgt.TestSalesPayment(Rec)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064715` — `CODEUNIT.RUN(CODEUNIT::"Sales-Post (Y/N) Invoice",Rec);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064721` — `SlsLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064722` — `SlsLine.SETRANGE(SlsLine."Document Type", "Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064723` — `SlsLine.SETFILTER(SlsLine."Document No.", "No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064724` — `SlsLine.SETFILTER(SlsLine."Quantity Invoiced", '<>%1', 0);`

---

### Page 42.ActionPostShipClick

- Depth: 0
- Call path: Page 42.ActionPostShipClick
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 21

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 13 | READ | 3 |
| Table 37 | READ | 14 |

**Source-level effects by branch**

- **record_filter** — IF (("No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064769` — `tSL.RESET;`
- **record_filter** — IF (("No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064770` — `tSL.SETRANGE("Document No.", "No.");`
- **record_filter** — IF (("No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064771` — `tSL.SETRANGE("Document Type", "Document Type");`
- **record_filter** — IF (("No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064772` — `tSL.SETRANGE(Type,tSL.Type::Item);`
- **error** — IF (("No." <> '')) THEN → IF (tSL.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064773-3064775` — `REPEAT
          IF tSL."No." = '' THEN
                ERROR('Item No. masih kosong pada line no '+FORMAT(tSL."Line No."));`
- **record_filter** — IF (("No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064781` — `tSL.RESET;`
- **record_filter** — IF (("No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064782` — `tSL.SETRANGE("Document No.", "No.");`
- **record_filter** — IF (("No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064783` — `tSL.SETRANGE("Document Type", "Document Type");`
- **record_filter** — IF (("No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064784` — `tSL.SETRANGE(Type,tSL.Type::Resource);`
- **error** — IF (("No." <> '')) THEN → IF (tSL.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064785-3064787` — `REPEAT
          IF tSL."No." = '' THEN
                ERROR('Resource No. masih kosong pada line no '+FORMAT(tSL."Line No."));`
- **record_filter** — IF (NOT ( vSL."Location Code" = 'PLG')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064793` — `vSL.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064794` — `vSL.SETRANGE(vSL."Document No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064795` — `vSL.SETRANGE(vSL."Document Type","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064796` — `vSL.SETRANGE(vSL."Location Code", "Location Code");`
- **record_filter** — IF (vSL.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064798` — `Vsalesperson.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064799` — `Vsalesperson.SETRANGE(Vsalesperson.Code,"Salesperson Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064800` — `Vsalesperson.SETRANGE(Vsalesperson.Blocked, TRUE );`
- **error** — IF (Vsalesperson.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064802` — `ERROR('Status Sales Person '+Vsalesperson.Code+', Blocked');`
- **error** — IF (ApprovalMgt.PrePostApprovalCheck(Rec,PurchaseHeader)) THEN → IF (ApprovalMgt.TestSalesPrepayment(Rec)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064810` — `ERROR(STRSUBSTNO(Text001,"Document Type","No."))`
- **error** — IF (ApprovalMgt.PrePostApprovalCheck(Rec,PurchaseHeader)) THEN → IF (ApprovalMgt.TestSalesPrepayment(Rec)) ELSE → IF (ApprovalMgt.TestSalesPayment(Rec)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064813` — `ERROR(STRSUBSTNO(Text002,"Document Type","No."))`
- **object_run** — IF (ApprovalMgt.PrePostApprovalCheck(Rec,PurchaseHeader)) THEN → IF (ApprovalMgt.TestSalesPrepayment(Rec)) ELSE → IF (ApprovalMgt.TestSalesPayment(Rec)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064818` — `CODEUNIT.RUN(CODEUNIT::"Sales-Post (Y/N) Ship",Rec);`

---

### Page 42.ApproveCalcInvDisc

- Depth: 0
- Call path: Page 42.ApproveCalcInvDisc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 42.BilltoCustomerNoOnAfterValidat

- Depth: 0
- Call path: Page 42.BilltoCustomerNoOnAfterValidat
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 42.CheckBlockStockTake

- Depth: 0
- Call path: Page 42.CheckBlockStockTake
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 4 |
| Table 37 | READ | 7 |

**Source-level effects by branch**

- **record_filter** — IF (("No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3065033` — `SalesLine.RESET;`
- **record_filter** — IF (("No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3065034` — `SalesLine.SETRANGE("Document No.", "No.");`
- **record_filter** — IF (("No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3065035` — `SalesLine.SETRANGE("Document Type", "Document Type");`
- **record_filter** — IF (("No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3065036` — `SalesLine.SETRANGE(Type, SalesLine.Type::Item);`
- **record_filter** — IF (("No." <> '')) THEN → IF (CreateWhseShipment) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3065038` — `SalesLine.SETFILTER("Qty. To Whse. Shipment", '>%1',0)`
- **record_filter** — IF (("No." <> '')) THEN → IF (CreateWhseShipment) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3065039` — `SalesLine.SETFILTER("Qty. to Ship", '<>0');`
- **error** — IF (("No." <> '')) THEN → IF (SalesLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3065042-3065073` — `REPEAT
                  IF SalesLine."Location Code" = 'PLGx' THEN
                  BEGIN
                      IF tblItem.GET(SalesLine."No.") THEN
                      BEGIN
                        { IF (tblItem."Product Group Code" IN [

                      '101-020103',
                      '101-020302',
                      '101-020402',
                      '101-020403',
                      '101-020404',
                      '101-020502',
                      '101-020503'

                            ]) THEN
                             ERROR('Item ' + FORMAT(SalesLine."No.")
                                     + ' sedang tidak dapat digunakan, '
                                     + 'karena sedang dalam proses cut off stocktake');  }


                       { IF COPYSTR(tblItem."Item Category Code", 1 ,3) IN ['999'] THEN
                          ERROR('Item ' + FORMAT(SalesLine."No.")
                                + ' sedang tidak dapat digunakan, '
                                + 'karena sedang dalam proses cut off stocktake ');  }

                       IF tblItem."Item Category Code" IN [
                        '106-10000'
                       ] THEN
                             ERROR('Item ' + FORMAT(SalesLine."No.")
                                     + ' sedang tidak dapat digunakan, '
                                     + 'karena sedang dalam proses cut off stocktake');`
- **record_lookup** — IF (("No." <> '')) THEN → IF (SalesLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3065042-3065073` — `REPEAT
                  IF SalesLine."Location Code" = 'PLGx' THEN
                  BEGIN
                      IF tblItem.GET(SalesLine."No.") THEN
                      BEGIN
                        { IF (tblItem."Product Group Code" IN [

                      '101-020103',
                      '101-020302',
                      '101-020402',
                      '101-020403',
                      '101-020404',
                      '101-020502',
                      '101-020503'

                            ]) THEN
                             ERROR('Item ' + FORMAT(SalesLine."No.")
                                     + ' sedang tidak dapat digunakan, '
                                     + 'karena sedang dalam proses cut off stocktake');  }


                       { IF COPYSTR(tblItem."Item Category Code", 1 ,3) IN ['999'] THEN
                          ERROR('Item ' + FORMAT(SalesLine."No.")
                                + ' sedang tidak dapat digunakan, '
                                + 'karena sedang dalam proses cut off stocktake ');  }

                       IF tblItem."Item Category Code" IN [
                        '106-10000'
                       ] THEN
                             ERROR('Item ' + FORMAT(SalesLine."No.")
                                     + ' sedang tidak dapat digunakan, '
                                     + 'karena sedang dalam proses cut off stocktake');`
- **error** — IF (SalesLine."Location Code" = 'PTCx') THEN → IF (tblItem.GET(SalesLine."No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3065083-3065085` — `ERROR('Item ' + FORMAT(SalesLine."No.")
             + ' sedang tidak dapat digunakan, '
             + 'karena sedang dalam proses cut off stocktake gudang ' + FORMAT(SalesLine."Location Code"));`
- **error** — IF (SalesLine."Location Code" = 'STRx') THEN → IF (tblItem.GET(SalesLine."No.")) THEN → IF (tblItem."Item Category Code" IN [
                          '104-91000'
                         ]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3065110-3065112` — `ERROR('Item ' + FORMAT(SalesLine."No.")
                                     + ' sedang tidak dapat digunakan, '
                                                                    + 'karena sedang dalam proses cut off stocktake');`
- **error** — IF (SalesLine."Location Code" IN ['CKGx']) THEN → IF (tblItem.GET(SalesLine."No.")) THEN → IF (tblItem."Item Category Code" IN [
                           '104-91000'
                          ]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3065150-3065152` — `ERROR('Item ' + FORMAT(SalesLine."No.")
                                     + ' sedang tidak dapat digunakan, '
                                     + 'karena sedang dalam proses cut off stocktake');`

---

### Page 42.CheckDeptMAS

- Depth: 0
- Call path: Page 42.CheckDeptMAS
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **error** — IF (("Shortcut Dimension 1 Code" = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064929` — `ERROR('Dept. Code masih kosong');`
- **error** — IF (NOT ("No." IN ['371-16-01582'])) THEN → IF (("Responsibility Center" IN ['MAS JKT','KPC DAERAH','HYPER','E-COMM'])) THEN → IF (("Posting Date" > 010119D)
                AND
                ("Shortcut Dimension 1 Code" IN ['411','412','426','431','434','447','456','457','459','481'])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064972` — `ERROR('Dept Code %1 hanya bisa dipakai di tahun 2018',"Shortcut Dimension 1 Code");`
- **error** — IF (NOT ("No." IN ['371-16-01582'])) THEN → IF (("Responsibility Center" IN ['MAS JKT','KPC DAERAH','HYPER','E-COMM'])) THEN → IF (("Posting Date" > 010117D)
                AND
                (("Shortcut Dimension 1 Code" >= '301') AND ("Shortcut Dimension 1 Code" <= '399'))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064978` — `ERROR('Dept Code kepala 3 sudah tidak boleh digunakan mulai 2 Jan 2017');`

---

### Page 42.CheckECommerce

- Depth: 0
- Call path: Page 42.CheckECommerce
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 42.CheckTipeFranco

- Depth: 0
- Call path: Page 42.CheckTipeFranco
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **error** — IF (("Tipe Franco" = "Tipe Franco"::Jabodetabek) OR ("Tipe Franco" = "Tipe Franco"::"Franco Jkt")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3065014` — `ERROR('Maaf, Tipe Franco Jabodetabek dan Franco JKT tidak boleh dipilih');`
- **error** — IF (("Ship-to Post Code" = '00000')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3065017` — `ERROR('Ship to Post Code %1 tidak diperbolehkan ',"Ship-to Post Code");`

---

### Page 42.CheckVatKurs

- Depth: 0
- Call path: Page 42.CheckVatKurs
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 330 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — IF ("Posting Date" > D) THEN → IF (("Currency Code" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064597` — `recCurrExch.SETRANGE("Starting Date","Posting Date");`
- **record_filter** — IF ("Posting Date" > D) THEN → IF (("Currency Code" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064598` — `recCurrExch.SETRANGE("Currency Code","Currency Code");`
- **error** — IF ("Posting Date" > D) THEN → IF (("Currency Code" <> '')) THEN → IF (recCurrExch.FINDFIRST) THEN → IF ((recCurrExch."VAT Relational Exch Rate Amt" = 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064601` — `ERROR('Kurs VAT masih kosong');`
- **error** — IF ("Posting Date" > D) THEN → IF (("Currency Code" <> '')) THEN → IF (("KMK No." = '') OR ("KMK Date" = 0D)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064605` — `ERROR('KMK No. atau KMK Date masih kosong');`

---

### Page 42.CheckZoneCode

- Depth: 0
- Call path: Page 42.CheckZoneCode
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 42.CutOffAkhirTahun

- Depth: 0
- Call path: Page 42.CutOffAkhirTahun
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 7 |

**Source-level effects by branch**

- **record_filter** — IF (("No." <> '')) THEN → IF (("Posting Date" < DateFilter)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064901` — `tSL.RESET;`
- **record_filter** — IF (("No." <> '')) THEN → IF (("Posting Date" < DateFilter)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064902` — `tSL.SETRANGE("Document No.", "No.");`
- **record_filter** — IF (("No." <> '')) THEN → IF (("Posting Date" < DateFilter)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064903` — `tSL.SETRANGE("Document Type", "Document Type");`
- **record_filter** — IF (("No." <> '')) THEN → IF (("Posting Date" < DateFilter)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064904` — `tSL.SETRANGE(Type, tSL.Type::Item);`
- **record_filter** — IF (("No." <> '')) THEN → IF (("Posting Date" < DateFilter)) THEN → IF ((proses = 'whs')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064907` — `tSL.SETFILTER("Qty. To Whse. Shipment", '>%1',0);`
- **record_filter** — IF (("No." <> '')) THEN → IF (("Posting Date" < DateFilter)) THEN → IF ((proses = 'nwhs')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064909` — `tSL.SETFILTER("Qty. to Ship", '<>0');`
- **error** — IF (("No." <> '')) THEN → IF (("Posting Date" < DateFilter)) THEN → IF (tSL.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064912-3064915` — `REPEAT
             IF NOT( tSL."Location Code" IN ['SA','SY']) THEN
             BEGIN
                ERROR('Proses tidak dapat digunakan, karena sedang dalam proses CUT OFF Akhir tahun');`

---

### Page 42.FillKMKPajak

- Depth: 0
- Call path: Page 42.FillKMKPajak
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 330 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064567` — `recCurrExch.SETRANGE("Starting Date","Posting Date");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064568` — `recCurrExch.SETRANGE(recCurrExch."Currency Code","Currency Code");`

---

### Page 42.LastReceiptDate

- Depth: 0
- Call path: Page 42.LastReceiptDate
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 110 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064991` — `SalesShipmentHeader.SETRANGE(SalesShipmentHeader."Order No.","No.");`
- **exit** — IF (SalesShipmentHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3065005` — `EXIT(LastDate)`

---

### Page 42.Post

- Depth: 0
- Call path: Page 42.Post
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 42.Prepayment37OnAfterValidate

- Depth: 0
- Call path: Page 42.Prepayment37OnAfterValidate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 42.PricesIncludingVATOnAfterValid

- Depth: 0
- Call path: Page 42.PricesIncludingVATOnAfterValid
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 42.SalespersonCodeOnAfterValidate

- Depth: 0
- Call path: Page 42.SalespersonCodeOnAfterValidate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 42.SelltoCustomerNoOnAfterValidat

- Depth: 0
- Call path: Page 42.SelltoCustomerNoOnAfterValidat
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 42.SetDocNoVisible

- Depth: 0
- Call path: Page 42.SetDocNoVisible
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 42.SetExtDocNoMandatoryCondition

- Depth: 0
- Call path: Page 42.SetExtDocNoMandatoryCondition
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 311 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064558` — `SalesReceivablesSetup.GET;`

---

### Page 42.SetKomisiSemesteran

- Depth: 0
- Call path: Page 42.SetKomisiSemesteran
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 91 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (UserMgt.GetSalesFilter IN ['MAS JKT','KPC DAERAH']) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064886` — `UserSetup.GET(USERID);`

---

### Page 42.ShortcutDimension1CodeOnAfterV

- Depth: 0
- Call path: Page 42.ShortcutDimension1CodeOnAfterV
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 42.ShortcutDimension2CodeOnAfterV

- Depth: 0
- Call path: Page 42.ShortcutDimension2CodeOnAfterV
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 42.UpdateAllowed

- Depth: 0
- Call path: Page 42.UpdateAllowed
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **error** — IF (CurrPage.EDITABLE = FALSE) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064489` — `ERROR(Text000);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064490` — `EXIT(TRUE);`

---

### Page 42.UpdateKodeTransaksiCustomer

- Depth: 0
- Call path: Page 42.UpdateKodeTransaksiCustomer
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 18 | READ | 1 |
| Table 18 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — IF (LCustomer.GET(PCode)) THEN → IF (CONFIRM('Kode transaksi di Master Customer akan diupdate juga. Lanjutkan ?')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064834` — `LCustomer.MODIFY;`
- **error** — IF (LCustomer.GET(PCode)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064838` — `ERROR('Customer tidak ditemukan ... ');`

---

### Page 42.ValidateKodeTransaksiStatus

- Depth: 0
- Call path: Page 42.ValidateKodeTransaksiStatus
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 323 | READ | 1 |

**Source-level effects by branch**

- **error** — CASE (PItemVariantType) = 1 → IF (VATBusinessPostingGroup.GET("VAT Bus. Posting Group")) THEN → IF (VATBusinessPostingGroup."Tax Type" <> 0) THEN → IF (NOT ItemVariantTransaksi.GET('',PCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064856` — `ERROR('Kode Transaksi salah ... ');`
- **error** — CASE (PItemVariantType) = 2 → IF (NOT ItemVariantStatus.GET('',PCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3064862` — `ERROR('Kode Status salah ... ');`

---

### Codeunit 1400.SalesDocumentNoIsVisible

- Depth: 1
- Call path: Page 42.SetDocNoVisible → Codeunit 1400.SalesDocumentNoIsVisible
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 308 | READ | 2 |

**Source-level effects by branch**

- **exit** — IF (DocNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2853575` — `EXIT(FALSE);`
- **exit** — IF (NOT NoSeries.GET(DocNoSeries)) THEN → IF (NOT NoSeries.GET(DocNoSeries)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2853584` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2853587` — `EXIT(ForceShowNoSeriesForDocNo(DocNoSeries));`

---

### Codeunit 228.PrintSalesHeader

- Depth: 1
- Call path: Page 42 → Codeunit 228.PrintSalesHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 311 | READ | 1 |
| Table 36 | READ | 2 |
| Table 37 | READ | 3 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784303` — `SalesSetup.GET;`
- **record_filter** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784305` — `SalesLine.RESET;`
- **record_filter** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784306` — `SalesLine.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784307` — `SalesLine.SETRANGE("Document No.",SalesHeader."No.");`
- **record_lookup** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784308` — `SalesLine.FINDFIRST;`
- **record_lookup** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784310` — `SalesHeader.GET(SalesHeader."Document Type",SalesHeader."No.");`
- **commit** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784311` — `COMMIT;`

---

### Codeunit 228.PrintSalesHeaderPrepmt

- Depth: 1
- Call path: Page 42 → Codeunit 228.PrintSalesHeaderPrepmt
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 36 | READ | 1 |

---

### Codeunit 229.EmailSalesHeader

- Depth: 1
- Call path: Page 42 → Codeunit 229.EmailSalesHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 229.PrintSalesOrder

- Depth: 1
- Call path: Page 42 → Codeunit 229.PrintSalesOrder
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 311 | READ | 1 |
| Table 36 | READ | 2 |
| Table 37 | READ | 3 |
| Table 77 | READ | 6 |

**Source-level effects by branch**

- **exit** — IF (SalesHeader."Document Type" <> SalesHeader."Document Type"::Order) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784708` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784710` — `SalesHeader.SETRANGE("No.",SalesHeader."No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784711` — `SalesSetup.GET;`
- **record_filter** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784713` — `SalesLine.RESET;`
- **record_filter** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784714` — `SalesLine.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784715` — `SalesLine.SETRANGE("Document No.",SalesHeader."No.");`
- **record_lookup** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784716` — `SalesLine.FINDFIRST;`
- **record_lookup** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784718` — `SalesHeader.GET(SalesHeader."Document Type",SalesHeader."No.");`
- **commit** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784719` — `COMMIT;`
- **record_filter** — CASE (Usage) = Usage::"Order Confirmation" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784724` — `ReportSelection.SETRANGE(Usage,ReportSelection.Usage::"S.Order");`
- **record_filter** — CASE (Usage) = Usage::"Work Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784726` — `ReportSelection.SETRANGE(Usage,ReportSelection.Usage::"S.Return");`
- **record_filter** — CASE (Usage) = Usage::"Pick Instruction" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784728` — `ReportSelection.SETRANGE(Usage,ReportSelection.Usage::"S. Arch. Return Order");`
- **exit** — CASE (Usage) ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784730` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784733` — `ReportSelection.SETFILTER("Report ID",'<>0');`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784734` — `ReportSelection.FIND('-');`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784735-2784737` — `REPEAT
        REPORT.RUNMODAL(ReportSelection."Report ID",GUIALLOWED,FALSE,SalesHeader)
      UNTIL ReportSelection.NEXT = 0;`

---

### Codeunit 414.PerformManualRelease

- Depth: 1
- Call path: Page 42 → Codeunit 414.PerformManualRelease
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 18

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 4 |
| Table 454 | READ | 7 |
| Table 36 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802386-2802391` — `WITH SalesHeader DO BEGIN
        //T32.2
        IF "End User Information" = '' THEN
          IF  "Responsibility Center" IN ['MAS JKT','KPC DAERAH'] THEN
          BEGIN
            SlsLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802392` — `SlsLine.SETRANGE(SlsLine."Document Type", "Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802393` — `SlsLine.SETFILTER(SlsLine."Document No.", "No.");`
- **error** — IF (SlsLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802395-2802397` — `REPEAT
                IF COPYSTR(SlsLine."Item Category Code",1,3) = '103' THEN
                  ERROR('End User Information must be filled');`
- **error** — IF (ApprovalManagement.TestSalesPrepayment(SalesHeader)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802402` — `ERROR(STRSUBSTNO(Text004,"Document Type","No."));`
- **commit** — IF (("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestSalesPayment(SalesHeader)) THEN → IF (Status <> Status::"Pending Prepayment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802407` — `COMMIT;`
- **error** — IF (("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestSalesPayment(SalesHeader)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802409` — `ERROR(STRSUBSTNO(Text005,"Document Type","No."));`
- **error** — IF (ApprovalManagement.CheckApprSalesDocument(SalesHeader)) THEN → CASE (Status) = Status::"Pending Approval" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802415` — `ERROR(Text002);`
- **object_run** — IF (ApprovalManagement.CheckApprSalesDocument(SalesHeader)) THEN → CASE (Status) = Status::Released,Status::"Pending Prepayment" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802417` — `CODEUNIT.RUN(CODEUNIT::"Release Sales Document",SalesHeader);`
- **record_filter** — IF (ApprovalManagement.CheckApprSalesDocument(SalesHeader)) THEN → CASE (Status) = Status::Open (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802421` — `ApprovalEntry.SETCURRENTKEY("Table ID","Document Type","Document No.","Sequence No.");`
- **record_filter** — IF (ApprovalManagement.CheckApprSalesDocument(SalesHeader)) THEN → CASE (Status) = Status::Open (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802422` — `ApprovalEntry.SETRANGE("Table ID",DATABASE::"Sales Header");`
- **record_filter** — IF (ApprovalManagement.CheckApprSalesDocument(SalesHeader)) THEN → CASE (Status) = Status::Open (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802423` — `ApprovalEntry.SETRANGE("Document Type","Document Type");`
- **record_filter** — IF (ApprovalManagement.CheckApprSalesDocument(SalesHeader)) THEN → CASE (Status) = Status::Open (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802424` — `ApprovalEntry.SETRANGE("Document No.","No.");`
- **record_filter** — IF (ApprovalManagement.CheckApprSalesDocument(SalesHeader)) THEN → CASE (Status) = Status::Open (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802425` — `ApprovalEntry.SETFILTER(Status,'<>%1&<>%2',ApprovalEntry.Status::Rejected,ApprovalEntry.Status::Canceled);`
- **object_run** — IF (ApprovalManagement.CheckApprSalesDocument(SalesHeader)) THEN → CASE (Status) = Status::Open → IF (ApprovalEntry.FINDSET) THEN → IF (ApprovedOnly AND TestApprovalLimit(SalesHeader)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802435` — `CODEUNIT.RUN(CODEUNIT::"Release Sales Document",SalesHeader)`
- **error** — IF (ApprovalManagement.CheckApprSalesDocument(SalesHeader)) THEN → CASE (Status) = Status::Open → IF (ApprovalEntry.FINDSET) THEN → IF (ApprovedOnly AND TestApprovalLimit(SalesHeader)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802438` — `ERROR(Text002);`
- **error** — IF (ApprovalManagement.CheckApprSalesDocument(SalesHeader)) THEN → CASE (Status) = Status::Open → IF (ApprovalEntry.FINDSET) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802440` — `ERROR(Text002);`
- **object_run** — IF (ApprovalManagement.CheckApprSalesDocument(SalesHeader)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802447` — `CODEUNIT.RUN(CODEUNIT::"Release Sales Document",SalesHeader);`

---

### Codeunit 414.PerformManualReopen

- Depth: 1
- Call path: Page 42 → Codeunit 414.PerformManualReopen
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802456-2802460` — `WITH SalesHeader DO BEGIN
        IF ApprovalManagement.CheckApprSalesDocument(SalesHeader) THEN BEGIN
          CASE Status OF
            Status::"Pending Approval":
              ERROR(Text003);`

---

### Codeunit 427.SendSalesDoc

- Depth: 1
- Call path: Page 42 → Codeunit 427.SendSalesDoc
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 413 | READ | 2 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2809662` — `SalesHeader.TESTFIELD("Send IC Document");`
- **record_lookup** — IF (SalesHeader."Sell-to IC Partner Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2809664` — `ICPartner.GET(SalesHeader."Sell-to IC Partner Code")`
- **record_lookup** — IF (SalesHeader."Sell-to IC Partner Code" <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2809666` — `ICPartner.GET(SalesHeader."Bill-to IC Partner Code");`
- **exit** — IF (ICPartner."Inbox Type" = ICPartner."Inbox Type"::"No IC Transfer") THEN → IF (Post) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2809669` — `EXIT`
- **error** — IF (ICPartner."Inbox Type" = ICPartner."Inbox Type"::"No IC Transfer") THEN → IF (Post) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2809671` — `ERROR(Text002,ICPartner.TABLECAPTION,ICPartner.Code,ICPartner.FIELDCAPTION("Inbox Type"),ICPartner."Inbox Type");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2809672` — `ICPartner.TESTFIELD(Blocked,FALSE);`

---

### Codeunit 439.CancelSalesApprovalRequest

- Depth: 1
- Call path: Page 42 → Codeunit 439.CancelSalesApprovalRequest
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 452 | READ | 1 |
| Table 454 | READ | 7 |
| Table 36 | REF | 1 |
| Table 454 | WRITE | 1 |

**Source-level effects by branch**

- **error** — IF (SalesHeader.Status <> SalesHeader.Status::Released) THEN → IF (NOT ApprovalSetup.GET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814119` — `ERROR(Text004);`
- **record_filter** — IF (SalesHeader.Status <> SalesHeader.Status::Released) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814121-2814122` — `WITH SalesHeader DO BEGIN
          ApprovalEntry.SETCURRENTKEY("Table ID","Document Type","Document No.","Sequence No.");`
- **record_filter** — IF (SalesHeader.Status <> SalesHeader.Status::Released) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814123` — `ApprovalEntry.SETRANGE("Table ID",DATABASE::"Sales Header");`
- **record_filter** — IF (SalesHeader.Status <> SalesHeader.Status::Released) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814124` — `ApprovalEntry.SETRANGE("Document Type","Document Type");`
- **record_filter** — IF (SalesHeader.Status <> SalesHeader.Status::Released) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814125` — `ApprovalEntry.SETRANGE("Document No.","No.");`
- **record_filter** — IF (SalesHeader.Status <> SalesHeader.Status::Released) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814126` — `ApprovalEntry.SETFILTER(Status,'<>%1&<>%2',ApprovalEntry.Status::Rejected,ApprovalEntry.Status::Canceled);`
- **record_write** — IF (SalesHeader.Status <> SalesHeader.Status::Released) THEN → IF (ApprovalEntry.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814137` — `ApprovalEntry.MODIFY;`
- **message** — IF (ShowMessage) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814155` — `MESSAGE(Text002,SalesHeader."Document Type",SalesHeader."No.");`
- **message** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814158` — `MESSAGE(Text130);`

---

### Codeunit 439.PrePostApprovalCheck

- Depth: 1
- Call path: Page 42.ActionPostInvoiceClick → Codeunit 439.PrePostApprovalCheck
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (SalesHeader."No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815056` — `EXIT(PrePostApprovalCheckSales(SalesHeader));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815057` — `EXIT(PrePostApprovalCheckPurch(PurchaseHeader));`

---

### Codeunit 439.SendSalesApprovalRequest

- Depth: 1
- Call path: Page 42 → Codeunit 439.SendSalesApprovalRequest
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 17

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 452 | READ | 1 |
| Table 464 | READ | 7 |
| Table 36 | REF | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814050-2814052` — `WITH SalesHeader DO BEGIN
        IF Status <> Status::Open THEN
          EXIT(FALSE);`
- **error** — IF (NOT ApprovalSetup.GET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814055` — `ERROR(Text004);`
- **error** — IF (NOT SalesLinesExist) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814058` — `ERROR(Text015,FORMAT("Document Type"),"No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814063` — `TemplateRec.SETCURRENTKEY("Table ID","Document Type",Enabled,"Department Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814066` — `TemplateRec.SETRANGE("Table ID",DATABASE::"Sales Header");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814067` — `TemplateRec.SETRANGE("Document Type","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814068` — `TemplateRec.SETRANGE(Enabled,TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814070` — `TemplateRec.SETRANGE(TemplateRec."Department Code","Shortcut Dimension 1 Code");`
- **error** — IF (TemplateRec.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814073-2814075` — `REPEAT
            IF NOT FindApproverSales(SalesHeader,ApprovalSetup,TemplateRec) THEN
              ERROR(Text010);`
- **message** — IF (TemplateRec.FIND('-')) THEN → CASE (MessageType) = MessageType::AutomaticPrePayment → IF (TestSalesPrepayment(SalesHeader)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814081-2814085` — `MESSAGE(
                  UnpostedPrepaymentExistsMsg,
                  STRSUBSTNO(Text128,"Document Type","No."),
                  "Document Type",
                  "No.")`
- **message** — IF (TemplateRec.FIND('-')) THEN → CASE (MessageType) = MessageType::AutomaticPrePayment → IF (TestSalesPrepayment(SalesHeader)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814087` — `MESSAGE(Text128,"Document Type","No.");`
- **message** — IF (TemplateRec.FIND('-')) THEN → CASE (MessageType) = MessageType::AutomaticPayment → IF (TestSalesPayment(SalesHeader)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814090-2814094` — `MESSAGE(
                  UnpostedPaymentExistsMsg,
                  STRSUBSTNO(Text128,"Document Type","No."),
                  "Document Type",
                  "No.")`
- **message** — IF (TemplateRec.FIND('-')) THEN → CASE (MessageType) = MessageType::AutomaticPayment → IF (TestSalesPayment(SalesHeader)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814096` — `MESSAGE(Text128,"Document Type","No.");`
- **message** — IF (TemplateRec.FIND('-')) THEN → CASE (MessageType) = MessageType::AutomaticRelease (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814098` — `MESSAGE(Text003,"Document Type","No.");`
- **message** — IF (TemplateRec.FIND('-')) THEN → CASE (MessageType) = MessageType::RequiresApproval (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814100` — `MESSAGE(Text001,"Document Type","No.");`
- **error** — IF (TemplateRec.FIND('-')) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814103` — `ERROR(STRSUBSTNO(Text129,"Document Type"));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814104` — `EXIT(TRUE);`

---

### Codeunit 439.TestSalesPayment

- Depth: 1
- Call path: Page 42.ActionPostInvoiceClick → Codeunit 439.TestSalesPayment
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 112 | READ | 5 |
| Table 21 | READ | 5 |
| Table 311 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815521` — `SalesSetup.GET;`
- **record_filter** — IF (SalesSetup."Check Prepmt. when Posting") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815523` — `SalesInvHeader.SETCURRENTKEY("Prepayment Order No.","Prepayment Invoice");`
- **record_filter** — IF (SalesSetup."Check Prepmt. when Posting") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815524` — `SalesInvHeader.SETRANGE("Prepayment Order No.",SalesHeader."No.");`
- **record_filter** — IF (SalesSetup."Check Prepmt. when Posting") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815525` — `SalesInvHeader.SETRANGE("Prepayment Invoice",TRUE);`
- **record_filter** — IF (SalesSetup."Check Prepmt. when Posting") THEN → IF (SalesInvHeader.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815527-2815528` — `REPEAT
            CustLedgerEntry.SETCURRENTKEY("Document No.");`
- **record_filter** — IF (SalesSetup."Check Prepmt. when Posting") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815529` — `CustLedgerEntry.SETRANGE("Document Type",CustLedgerEntry."Document Type"::Invoice);`
- **record_filter** — IF (SalesSetup."Check Prepmt. when Posting") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815530` — `CustLedgerEntry.SETRANGE("Document No.",SalesInvHeader."No.");`
- **record_filter** — IF (SalesSetup."Check Prepmt. when Posting") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815531` — `CustLedgerEntry.SETFILTER("Remaining Amt. (LCY)",'<>%1',0);`
- **exit** — IF (EntryFound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815537` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815539` — `EXIT(FALSE);`

---

### Codeunit 439.TestSalesPrepayment

- Depth: 1
- Call path: Page 42.ActionPostInvoiceClick → Codeunit 439.TestSalesPrepayment
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 5 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815481` — `SalesLines.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815482` — `SalesLines.SETRANGE("Document No.",SalesHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815483` — `SalesLines.SETFILTER("Prepmt. Line Amount",'<>%1',0);`
- **exit** — IF (SalesLines.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815485-2815487` — `REPEAT
          IF SalesLines."Prepmt. Amt. Inv." <> SalesLines."Prepmt. Line Amount" THEN
            EXIT(TRUE);`

---

### Codeunit 443.PostPrepmtCrMemoYN

- Depth: 1
- Call path: Page 42 → Codeunit 443.PostPrepmtCrMemoYN
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **confirmation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2818343-2818345` — `WITH SalesHeader DO BEGIN
        IF NOT CONFIRM(Text001,FALSE,"Document Type","No.") THEN
          EXIT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2818343-2818345` — `WITH SalesHeader DO BEGIN
        IF NOT CONFIRM(Text001,FALSE,"Document Type","No.") THEN
          EXIT;`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2818352` — `COMMIT;`

---

### Codeunit 443.PostPrepmtInvoiceYN

- Depth: 1
- Call path: Page 42 → Codeunit 443.PostPrepmtInvoiceYN
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **confirmation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2818323-2818325` — `WITH SalesHeader DO BEGIN
        IF NOT CONFIRM(Text000,FALSE,"Document Type","No.") THEN
          EXIT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2818323-2818325` — `WITH SalesHeader DO BEGIN
        IF NOT CONFIRM(Text000,FALSE,"Document Type","No.") THEN
          EXIT;`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2818332` — `COMMIT;`

---

### Codeunit 50107.BlockStocktakeSalesHeader

- Depth: 1
- Call path: Page 42 → Codeunit 50107.BlockStocktakeSalesHeader
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 21

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 16 |
| Table 50063 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — IF ((SalesHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989732` — `SalesLine.RESET;`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989733` — `SalesLine.SETRANGE("Document No.", SalesHeader."No.");`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989734` — `SalesLine.SETRANGE("Document Type", SalesHeader."Document Type");`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989735` — `SalesLine.SETRANGE(Type, SalesLine.Type::Item);`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN → IF (CreateWhseShipment) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989738` — `SalesLine.SETFILTER("Qty. To Whse. Shipment", '>%1', 0)`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN → IF (CreateWhseShipment) ELSE → IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989741` — `SalesLine.SETFILTER("Qty. to Ship", '<>%1', 0)`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN → IF (CreateWhseShipment) ELSE → IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) ELSE → IF (SalesHeader."Document Type" = SalesHeader."Document Type"::"Return Order") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989743` — `SalesLine.SETFILTER("Return Qty. to Receive", '<>%1', 0);`
- **exit** — IF ((SalesHeader."No." <> '')) THEN → IF (NOT SalesLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989748` — `EXIT;`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989750` — `tblStocktake.RESET;`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989751` — `tblStocktake.SETFILTER("Start Date", '<=%1', CURRENTDATETIME);`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989752` — `tblStocktake.SETFILTER("End Date", '>=%1', CURRENTDATETIME);`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN → IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::Invoice]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989754` — `tblStocktake.SETFILTER("Jenis Transaksi", 'OUT|ALL')`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN → IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::Invoice]) ELSE → IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::"Credit Memo", SalesHeader."Document Type"::"Return Order"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989756` — `tblStocktake.SETFILTER("Jenis Transaksi", 'IN|ALL');`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN → IF (tblStocktake.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989759-2989760` — `REPEAT
            SalesLine.SETRANGE("Item Category Code");`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989761` — `SalesLine.SETRANGE("Product Group Code");`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989762` — `SalesLine.SETRANGE("No.");`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989764` — `SalesLine.SETFILTER("Location Code", tblStocktake."Location Code");`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN → IF (SalesLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group Code" <> '') OR (tblStocktake."Item No." <> ''))) THEN → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Category Code" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989768` — `SalesLine.SETFILTER("Item Category Code", tblStocktake."Item Category Code")`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN → IF (SalesLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group Code" <> '') OR (tblStocktake."Item No." <> ''))) THEN → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Category Code" <> '')) ELSE → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Product Group") AND (tblStocktake."Product Group Code" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989770` — `SalesLine.SETFILTER("Product Group Code", tblStocktake."Product Group Code")`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN → IF (SalesLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group Code" <> '') OR (tblStocktake."Item No." <> ''))) THEN → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Category Code" <> '')) ELSE → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Product Group") AND (tblStocktake."Product Group Code" <> '')) ELSE → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::Item) AND (tblStocktake."Item No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989772` — `SalesLine.SETFILTER("No.", tblStocktake."Item No.");`
- **error** — IF ((SalesHeader."No." <> '')) THEN → IF (SalesLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group Code" <> '') OR (tblStocktake."Item No." <> ''))) THEN → IF (SalesLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989774` — `ERROR(Text001, FORMAT(SalesLine."No."));`

---

### Codeunit 5063.ArchiveSalesDocument

- Depth: 1
- Call path: Page 42 → Codeunit 5063.ArchiveSalesDocument
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **message** — IF (CONFIRM(
           Text007,TRUE,SalesHeader."Document Type",
           SalesHeader."No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2856766` — `MESSAGE(Text001,SalesHeader."No.");`

---

### Codeunit 56.ResetRecalculateInvoiceDisc

- Depth: 1
- Call path: Page 42 → Codeunit 56.ResetRecalculateInvoiceDisc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 2 |
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763005` — `SalesLine.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763006` — `SalesLine.SETRANGE("Document No.",SalesHeader."No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763007` — `SalesLine.MODIFYALL("Recalculate Invoice Disc.",FALSE);`

---

### Codeunit 5700.GetSalesFilter

- Depth: 1
- Call path: Page 42.SetKomisiSemesteran → Codeunit 5700.GetSalesFilter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2881322` — `EXIT(GetSalesFilter2(USERID));`

---

### Codeunit 5700.GetUserKpcStatus

- Depth: 1
- Call path: Page 42 → Codeunit 5700.GetUserKpcStatus
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF ((GetSalesFilter = SetRespCtrFilterUserKpc)) THEN → IF ((GetUserKpcZone <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2881460` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2881462` — `EXIT(FALSE);`

---

### Codeunit 5700.GetUserKpcZone

- Depth: 1
- Call path: Page 42.SelltoCustomerNoOnAfterValidat → Codeunit 5700.GetUserKpcZone
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 349 | READ | 2 |
| Table 50022 | READ | 2 |
| Table 91 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2881475` — `tUser.GET(USERID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2881476` — `tKpcZone.SETRANGE(Code, tUser."Area KPC Filter");`
- **exit** — IF (tKpcZone.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2881478` — `EXIT(tUser."Area KPC Filter");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2881480` — `EXIT('');`

---

### Codeunit 5752.CreateFromSalesOrder

- Depth: 1
- Call path: Page 42 → Codeunit 5752.CreateFromSalesOrder
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5765 | READ | 5 |
| Table 7320 | READ | 2 |
| Table 37 | REF | 1 |
| Table 36 | WRITE | 1 |
| Table 7320 | WRITE | 1 |

**Source-level effects by branch**

- **error** — IF (WhseShpmntConflict("Document Type","No.","Shipping Advice")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886775` — `ERROR(Text003,FORMAT("Shipping Advice"));`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886777` — `WhseRqst.SETRANGE(Type,WhseRqst.Type::Outbound);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886778` — `WhseRqst.SETRANGE("Source Type",DATABASE::"Sales Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886779` — `WhseRqst.SETRANGE("Source Subtype","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886780` — `WhseRqst.SETRANGE("Source No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886781` — `WhseRqst.SETRANGE("Document Status",WhseRqst."Document Status"::Released);`
- **record_write** — IF (gDoc_WHShipmentNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886789` — `SalesHeader.MODIFY;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886794` — `WhsShptHeader.SETFILTER(WhsShptHeader."No.",gDoc_WHShipmentNo);`
- **record_write** — IF (WhsShptHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886798` — `WhsShptHeader.MODIFY;`

---

### Codeunit 80.CalcInsentifTambahanLineAmt2

- Depth: 1
- Call path: Page 42.ActionPostInvoiceClick → Codeunit 80.CalcInsentifTambahanLineAmt2
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 36 | READ | 1 |
| Table 37 | READ | 5 |
| Table 36 | WRITE | 1 |
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772316` — `SalesLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772317` — `SalesLine.SETRANGE(SalesLine."Document Type", RecSlsHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772318` — `SalesLine.SETFILTER(SalesLine."Document No.", RecSlsHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772320` — `SalesLine.SETFILTER(SalesLine.Type, '<>%1', SalesLine.Type::" ");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772332` — `SalesLine.MODIFY;`
- **record_lookup** — IF (tipe = 2) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772340` — `SalesHeader.GET(RecSlsHeader."Document Type", RecSlsHeader."No.");`
- **record_write** — IF (tipe = 2) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772342` — `SalesHeader.MODIFY;`

---

### Codeunit 80.CalcSlsChrgLineAmt

- Depth: 1
- Call path: Page 42 → Codeunit 80.CalcSlsChrgLineAmt
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 6 |
| Table 37 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772130` — `SalesLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772131` — `SalesLine.SETRANGE(SalesLine."Document Type", TempSlsHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772132` — `SalesLine.SETFILTER(SalesLine."Document No.", TempSlsHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772134` — `SalesLine.SETFILTER(SalesLine."No.",'<>%1','');`
- **record_lookup** — IF (SalesLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772137-2772138` — `REPEAT
          SalesLine."Sales Charge Line Amount" := TempSlsHeader."Sales Charge Amount" / SalesLine.COUNT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772139` — `SalesLine.MODIFY;`
- **record_write** — IF (SalesLine.Quantity <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772148` — `SalesLine.MODIFY;`

---

### Codeunit 80.SetInvBayangan

- Depth: 1
- Call path: Page 42 → Codeunit 80.SetInvBayangan
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772761` — `EXIT (VATBusPostGroup IN ['BATAM']);`

---

### Codeunit 80.UpdateSlsChrgRemLineAmt

- Depth: 1
- Call path: Page 42.ActionPostInvoiceClick → Codeunit 80.UpdateSlsChrgRemLineAmt
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 5 |
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772221` — `SlsLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772222` — `SlsLine.SETRANGE(SlsLine."Document Type", RecSlsHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772223` — `SlsLine.SETFILTER(SlsLine."Document No.", RecSlsHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772224` — `SlsLine.SETFILTER(SlsLine."Quantity Invoiced", '<>%1', 0);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772229` — `SlsLine.MODIFY;`

---

### Page 511.GetParameter

- Depth: 1
- Call path: Page 42 → Page 511.GetParameter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (UseExchRate OR NOT FAUsed) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3143754` — `EXIT(CurrencyFactor);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3143756` — `EXIT(0);`

---

### Page 511.SetParameter

- Depth: 1
- Call path: Page 42 → Page 511.SetParameter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 5830.Initialize

- Depth: 1
- Call path: Page 42 → Page 5830.Initialize
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 5830.SetCalculationParameter

- Depth: 1
- Call path: Page 42 → Page 5830.SetCalculationParameter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 658.Setfilters

- Depth: 1
- Call path: Page 42 → Page 658.Setfilters
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 99000883.SetSalesOrder

- Depth: 1
- Call path: Page 42 → Page 99000883.SetSalesOrder
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 36 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3476596` — `SalesHeader.GET(SalesHeader."Document Type"::Order,SalesOrderNo);`

---

### Report 292.SetSalesHeader

- Depth: 1
- Call path: Page 42 → Report 292.SetSalesHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:683027` — `NewSalesHeader.TESTFIELD("No.");`

---

### Report 6699.SetSalesHeader

- Depth: 1
- Call path: Page 42 → Report 6699.SetSalesHeader
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 6699.ShowDocument

- Depth: 1
- Call path: Page 42 → Report 6699.ShowDocument
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 36 | READ | 1 |

**Source-level effects by branch**

- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1712286` — `COMMIT;`

---

### Table 172.InsertSalesLines

- Depth: 1
- Call path: Page 42 → Table 172.InsertSalesLines
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 172 | READ | 3 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:49213` — `SalesHeader.TESTFIELD("No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:49214` — `SalesHeader.TESTFIELD("Sell-to Customer No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:49217` — `StdCustSalesCode.SETRANGE("Customer No.",SalesHeader."Sell-to Customer No.");`

---

### Table 904.ShowAsmOrders

- Depth: 1
- Call path: Page 42 → Table 904.ShowAsmOrders
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 900 | READ | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:98202` — `TempAssemblyHeader.DELETEALL;`
- **record_lookup** — IF (FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:98209-98212` — `REPEAT
            IF NOT TempAssemblyHeader.GET("Assembly Document Type","Assembly Document No.") THEN
              IF AssemblyHeader.GET("Assembly Document Type","Assembly Document No.") THEN BEGIN
                TempAssemblyHeader := AssemblyHeader;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:98213` — `TempAssemblyHeader.INSERT;`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:98217` — `PAGE.RUN(PAGE::"Assembly Orders",TempAssemblyHeader);`

---

### XMLport 50004.SetNomorSO

- Depth: 1
- Call path: Page 42 → XMLport 50004.SetNomorSO
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### XMLport 50007.SetNomorSO

- Depth: 1
- Call path: Page 42 → XMLport 50007.SetNomorSO
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### XMLport 50008.SetNomorSO

- Depth: 1
- Call path: Page 42 → XMLport 50008.SetNomorSO
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### XMLport 50009.SetNomorSO

- Depth: 1
- Call path: Page 42 → XMLport 50009.SetNomorSO
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### XMLport 50027.SetNomorSO

- Depth: 1
- Call path: Page 42 → XMLport 50027.SetNomorSO
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### XMLport 50053.SetNomorSO

- Depth: 1
- Call path: Page 42 → XMLport 50053.SetNomorSO
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### XMLport 50057.SetNomorSO

- Depth: 1
- Call path: Page 42 → XMLport 50057.SetNomorSO
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 1400.DetermineSalesSeriesNo

- Depth: 2
- Call path: Page 42.SetDocNoVisible → Codeunit 1400.SalesDocumentNoIsVisible → Codeunit 1400.DetermineSalesSeriesNo
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 311 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2853616` — `SalesReceivablesSetup.GET;`
- **exit** — CASE (DocType) = DocType::Quote (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2853619` — `EXIT(SalesReceivablesSetup."Quote Nos.");`
- **exit** — CASE (DocType) = DocType::Order (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2853621` — `EXIT(SalesReceivablesSetup."Order Nos.");`
- **exit** — CASE (DocType) = DocType::Invoice (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2853623` — `EXIT(SalesReceivablesSetup."Invoice Nos.");`
- **exit** — CASE (DocType) = DocType::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2853625` — `EXIT(SalesReceivablesSetup."Credit Memo Nos.");`
- **exit** — CASE (DocType) = DocType::"Blanket Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2853627` — `EXIT(SalesReceivablesSetup."Blanket Order Nos.");`
- **exit** — CASE (DocType) = DocType::"Return Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2853629` — `EXIT(SalesReceivablesSetup."Return Order Nos.");`
- **exit** — CASE (DocType) = DocType::Reminder (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2853631` — `EXIT(SalesReceivablesSetup."Reminder Nos.");`
- **exit** — CASE (DocType) = DocType::FinChMemo (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2853633` — `EXIT(SalesReceivablesSetup."Fin. Chrg. Memo Nos.");`

---

### Codeunit 1400.ForceShowNoSeriesForDocNo

- Depth: 2
- Call path: Page 42.SetDocNoVisible → Codeunit 1400.SalesDocumentNoIsVisible → Codeunit 1400.ForceShowNoSeriesForDocNo
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 308 | READ | 1 |
| Table 310 | READ | 2 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2853666` — `NoSeries.GET(NoSeriesCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2853668` — `NoSeriesRelationship.SETRANGE(Code,NoSeriesCode);`
- **exit** — IF (NOT NoSeriesRelationship.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2853670` — `EXIT(TRUE);`
- **exit** — IF (NoSeries."Manual Nos." OR (NoSeries."Default Nos." = FALSE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2853673` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2853675` — `EXIT(NoSeriesMgt.GetNextNo3(NoSeriesCode,SeriesDate,FALSE,TRUE) = '');`

---

### Codeunit 228.PrintReport

- Depth: 2
- Call path: Page 42 → Codeunit 228.PrintSalesHeader → Codeunit 228.PrintReport
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 77 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784194` — `ReportSelection.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784195` — `ReportSelection.SETRANGE(Usage,ReportUsage);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784196` — `ReportSelection.FIND('-');`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784197-2784198` — `REPEAT
        ReportSelection.TESTFIELD("Report ID");`
- **object_run** — CASE (ReportUsage) = ReportSelection.Usage::"S.Ret.Rcpt.",
          ReportSelection.Usage::"S.Test" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784202` — `REPORT.RUN(ReportSelection."Report ID",TRUE,FALSE,SalesHeader);`
- **object_run** — CASE (ReportUsage) = ReportSelection.Usage::"S.Work Order",
          ReportSelection.Usage::"P.Test" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784205` — `REPORT.RUN(ReportSelection."Report ID",TRUE,FALSE,PurchHeader);`
- **object_run** — CASE (ReportUsage) = ReportSelection.Usage::"B.Recon.Test" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784207` — `REPORT.RUN(ReportSelection."Report ID",TRUE,FALSE,BankAccRecon);`
- **object_run** — CASE (ReportUsage) = ReportSelection.Usage::"SM.Invoice" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784209` — `REPORT.RUN(ReportSelection."Report ID",TRUE,FALSE,ServiceHeader);`
- **object_run** — CASE (ReportUsage) = ReportSelection.Usage::"P.Return" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784211` — `REPORT.RUN(ReportSelection."Report ID",TRUE,FALSE,InvtPeriod);`

---

### Codeunit 229.DoPrintSalesHeader

- Depth: 2
- Call path: Page 42 → Codeunit 229.EmailSalesHeader → Codeunit 229.DoPrintSalesHeader
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 311 | READ | 1 |
| Table 36 | READ | 2 |
| Table 37 | READ | 3 |
| Table 77 | READ | 7 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784501` — `SalesHeader.SETRANGE("No.",SalesHeader."No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784502` — `SalesSetup.GET;`
- **record_filter** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784504` — `SalesLine.RESET;`
- **record_filter** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784505` — `SalesLine.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784506` — `SalesLine.SETRANGE("Document No.",SalesHeader."No.");`
- **record_lookup** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784507` — `SalesLine.FINDFIRST;`
- **record_lookup** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784509` — `SalesHeader.GET(SalesHeader."Document Type",SalesHeader."No.");`
- **commit** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784510` — `COMMIT;`
- **record_filter** — CASE (SalesHeader."Document Type") = SalesHeader."Document Type"::Quote (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784514` — `ReportSelections.SETRANGE(Usage,ReportSelections.Usage::"S.Quote");`
- **record_filter** — CASE (SalesHeader."Document Type") = SalesHeader."Document Type"::"Blanket Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784516` — `ReportSelections.SETRANGE(Usage,ReportSelections.Usage::"S.Blanket");`
- **record_filter** — CASE (SalesHeader."Document Type") = SalesHeader."Document Type"::Order (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784518` — `ReportSelections.SETRANGE(Usage,ReportSelections.Usage::"S.Order");`
- **record_filter** — CASE (SalesHeader."Document Type") = SalesHeader."Document Type"::"Return Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784520` — `ReportSelections.SETRANGE(Usage,ReportSelections.Usage::"SM.Credit Memo");`
- **exit** — CASE (SalesHeader."Document Type") ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784522` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784524` — `ReportSelections.SETFILTER("Report ID",'<>0');`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784525` — `ReportSelections.FIND('-');`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784531-2784532` — `REPORT.RUNMODAL(ReportSelections."Report ID",TRUE,FALSE,SalesHeader)
      UNTIL ReportSelections.NEXT = 0;`

---

### Codeunit 414.CheckSO

- Depth: 2
- Call path: Page 42 → Codeunit 414.PerformManualRelease → Codeunit 414.CheckSO
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 36 | READ | 3 |

**Source-level effects by branch**

- **confirmation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802535-2802539` — `WITH SalesHeader DO BEGIN
        //----- 27 Juli 2018 HSL---------
        IF "Document Type" = "Document Type"::"Return Order" THEN
          IF CONFIRM('Apakah RSO ini memiliki COS Pengganti ?') THEN BEGIN
            SalesHeader1.SETRANGE(SalesHeader1."Document Type",SalesHeader1."Document Type"::Order);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802535-2802539` — `WITH SalesHeader DO BEGIN
        //----- 27 Juli 2018 HSL---------
        IF "Document Type" = "Document Type"::"Return Order" THEN
          IF CONFIRM('Apakah RSO ini memiliki COS Pengganti ?') THEN BEGIN
            SalesHeader1.SETRANGE(SalesHeader1."Document Type",SalesHeader1."Document Type"::Order);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802540` — `SalesHeader1.SETRANGE(SalesHeader1."Responsibility Center","Responsibility Center");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802543` — `SalesHeader1.SETRANGE(SalesHeader1."Ex.Faktur Pengganti",TRUE);`
- **exit** — IF (PAGE.RUNMODAL(PAGE::"Sales Order List",SalesHeader1)=ACTION::LookupOK) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802547` — `EXIT;`

---

### Codeunit 414.Reopen

- Depth: 2
- Call path: Page 42 → Codeunit 414.PerformManualReopen → Codeunit 414.Reopen
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802361-2802363` — `WITH SalesHeader DO BEGIN
        IF Status = Status::Open THEN
          EXIT;`

---

### Codeunit 414.TestApprovalLimit

- Depth: 2
- Call path: Page 42 → Codeunit 414.PerformManualRelease → Codeunit 414.TestApprovalLimit
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 91 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802491` — `UserSetup.GET(USERID);`
- **exit** — IF (UserSetup."Unlimited Sales Approval") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802493` — `EXIT(TRUE);`
- **error** — IF (AppAmountLCY > UserSetup."Sales Amount Approval Limit") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802496` — `ERROR(Text002);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802498` — `EXIT(TRUE);`

---

### Codeunit 427.CreateOutboxSalesDocTrans

- Depth: 2
- Call path: Page 42 → Codeunit 427.SendSalesDoc → Codeunit 427.CreateOutboxSalesDocTrans
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 18 | READ | 1 |
| Table 37 | READ | 4 |
| Table 426 | REF | 1 |
| Table 427 | REF | 1 |
| Table 36 | WRITE | 1 |
| Table 414 | WRITE | 1 |
| Table 426 | WRITE | 1 |
| Table 98 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2809711` — `GLSetup.MODIFY;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2809712` — `Customer.GET(SalesHeader."Sell-to Customer No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2809735` — `OutboxTransaction.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2809748-2809749` — `WITH ICOutBoxSalesLine DO BEGIN
        SalesLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2809750` — `SalesLine.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2809751` — `SalesLine.SETRANGE("Document No.",SalesHeader."No.");`
- **record_write** — IF (LinesCreated) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2809781` — `ICOutBoxSalesHeader.INSERT;`
- **record_write** — IF (LinesCreated) THEN → IF (NOT Post) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2809784` — `SalesHeader.MODIFY;`

---

### Codeunit 439.CheckApprSalesDocument

- Depth: 2
- Call path: Page 42 → Codeunit 414.PerformManualRelease → Codeunit 439.CheckApprSalesDocument
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 464 | READ | 6 |
| Table 36 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814283` — `ApprovalTemplate.SETCURRENTKEY("Table ID","Document Type",Enabled,"Department Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814286` — `ApprovalTemplate.SETRANGE("Table ID",DATABASE::"Sales Header");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814287` — `ApprovalTemplate.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814288` — `ApprovalTemplate.SETRANGE(Enabled,TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814290` — `ApprovalTemplate.SETRANGE("Department Code",SalesHeader."Shortcut Dimension 1 Code");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814292` — `EXIT(NOT ApprovalTemplate.ISEMPTY);`

---

### Codeunit 439.FindApproverSales

- Depth: 2
- Call path: Page 42 → Codeunit 439.SendSalesApprovalRequest → Codeunit 439.FindApproverSales
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 42

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 18 | READ | 3 |
| Table 464 | READ | 2 |
| Table 91 | READ | 21 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814339` — `AddApproversTemp.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814340` — `AddApproversTemp.DELETEALL;`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → IF (SalesHeader."Salesperson Code" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814348-2814349` — `ERROR(STRSUBSTNO(Text022,SalesHeader.FIELDCAPTION("Salesperson Code"),
                  FORMAT(SalesHeader."Document Type"),SalesHeader."No."));`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814355` — `UserSetup.SETCURRENTKEY("Salespers./Purch. Code");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814356` — `UserSetup.SETRANGE("Salespers./Purch. Code",SalesHeader."Salesperson Code");`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" → IF (NOT UserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814358-2814359` — `ERROR(Text008,UserSetup."User ID",UserSetup.FIELDCAPTION("Salespers./Purch. Code"),
                      UserSetup."Salespers./Purch. Code");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" → IF (NOT UserSetup."Unlimited Sales Approval" AND
                     ((ApprovalAmountLCY > UserSetup."Sales Amount Approval Limit") OR
                      (UserSetup."Sales Amount Approval Limit" = 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814370` — `UserSetup.RESET;`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" → IF (NOT UserSetup."Unlimited Sales Approval" AND
                     ((ApprovalAmountLCY > UserSetup."Sales Amount Approval Limit") OR
                      (UserSetup."Sales Amount Approval Limit" = 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814371` — `UserSetup.SETCURRENTKEY("User ID");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" → IF (NOT UserSetup."Unlimited Sales Approval" AND
                     ((ApprovalAmountLCY > UserSetup."Sales Amount Approval Limit") OR
                      (UserSetup."Sales Amount Approval Limit" = 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814372` — `UserSetup.SETRANGE("User ID",ApproverId);`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" → IF (NOT UserSetup."Unlimited Sales Approval" AND
                     ((ApprovalAmountLCY > UserSetup."Sales Amount Approval Limit") OR
                      (UserSetup."Sales Amount Approval Limit" = 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814373-2814375` — `REPEAT
                      IF NOT UserSetup.FINDFIRST THEN
                        ERROR(Text006,ApproverId);`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" → IF (NOT UserSetup."Unlimited Sales Approval" AND
                     ((ApprovalAmountLCY > UserSetup."Sales Amount Approval Limit") OR
                      (UserSetup."Sales Amount Approval Limit" = 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814380` — `UserSetup.SETRANGE("User ID",UserSetup."Approver ID");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814390` — `AddApproversTemp.SETCURRENTKEY("Sequence No.");`
- **record_lookup** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Credit Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814401` — `Cust.GET(SalesHeader."Bill-to Customer No.");`
- **record_calculation** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Credit Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814402` — `ApprovalTemplates.CALCFIELDS("Additional Approvers");`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Credit Limits" → IF (NOT ApprovalTemplates."Additional Approvers") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814404` — `ERROR(Text023);`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Credit Limits" → IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814413` — `UserSetup.SETCURRENTKEY("Salespers./Purch. Code");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Credit Limits" → IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814414` — `UserSetup.SETRANGE("Salespers./Purch. Code",SalesHeader."Salesperson Code");`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Credit Limits" → IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) ELSE → IF (NOT UserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814416-2814417` — `ERROR(Text008,UserSetup."User ID",UserSetup.FIELDCAPTION("Salespers./Purch. Code"),
                        UserSetup."Salespers./Purch. Code");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Credit Limits" → IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814423` — `AddApproversTemp.SETCURRENTKEY("Sequence No.");`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Request Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814433` — `ERROR(STRSUBSTNO(Text024,FORMAT(ApprovalTemplates."Limit Type")));`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"No Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814437` — `UserSetup.SETCURRENTKEY("Salespers./Purch. Code");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"No Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814438` — `UserSetup.SETRANGE("Salespers./Purch. Code",SalesHeader."Salesperson Code");`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"No Limits" → IF (NOT UserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814440-2814441` — `ERROR(Text008,UserSetup."User ID",UserSetup.FIELDCAPTION("Salespers./Purch. Code"),
                      UserSetup."Salespers./Purch. Code");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"No Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814449` — `AddApproversTemp.SETCURRENTKEY("Sequence No.");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814465` — `UserSetup.SETRANGE("User ID",USERID);`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" → IF (NOT UserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814467` — `ERROR(Text005,USERID);`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" → IF (NOT UserSetup."Unlimited Sales Approval" AND
                   ((ApprovalAmountLCY > UserSetup."Sales Amount Approval Limit") OR
                    (UserSetup."Sales Amount Approval Limit" = 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814476-2814477` — `REPEAT
                    UserSetup.SETRANGE("User ID",UserSetup."Approver ID");`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" → IF (NOT UserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814479` — `ERROR(Text005,UserSetup."Approver ID");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814491` — `AddApproversTemp.SETCURRENTKEY("Sequence No.");`
- **record_lookup** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Credit Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814502` — `Cust.GET(SalesHeader."Bill-to Customer No.");`
- **record_calculation** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Credit Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814504` — `ApprovalTemplates.CALCFIELDS("Additional Approvers");`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Credit Limits" → IF (NOT ApprovalTemplates."Additional Approvers") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814506` — `ERROR(Text023);`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Credit Limits" → IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814515` — `UserSetup.SETRANGE("User ID",USERID);`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Credit Limits" → IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) ELSE → IF (NOT UserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814517` — `ERROR(Text005,USERID);`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Credit Limits" → IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814523` — `AddApproversTemp.SETCURRENTKEY("Sequence No.");`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Request Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814533` — `ERROR(STRSUBSTNO(Text024,FORMAT(ApprovalTemplates."Limit Type")));`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"No Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814537` — `UserSetup.SETRANGE("User ID",USERID);`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"No Limits" → IF (NOT UserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814539` — `ERROR(Text005,USERID);`
- **record_lookup** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::" " (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814552` — `Cust.GET(SalesHeader."Bill-to Customer No.");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::" " → IF (NOT IsCreditLimits(ApprovalTemplates) OR InsertEntries) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814564` — `AddApproversTemp.SETCURRENTKEY("Sequence No.");`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::" " → IF (NOT IsCreditLimits(ApprovalTemplates) OR InsertEntries) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814572` — `ERROR(Text027);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814577` — `EXIT(TRUE);`

---

### Codeunit 439.FinishApprovalEntrySales

- Depth: 2
- Call path: Page 42 → Codeunit 439.SendSalesApprovalRequest → Codeunit 439.FinishApprovalEntrySales
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 36 | READ | 1 |
| Table 36 | REF | 1 |
| Table 36 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (NOT IsOpenStatusSet) THEN → IF (DocReleased) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815623` — `SalesHeader.GET(SalesHeader."Document Type",SalesHeader."No.");`
- **record_write** — IF (DocReleased) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815636` — `SalesHeader.MODIFY(TRUE);`

---

### Codeunit 439.PrePostApprovalCheckPurch

- Depth: 2
- Call path: Page 42.ActionPostInvoiceClick → Codeunit 439.PrePostApprovalCheck → Codeunit 439.PrePostApprovalCheckPurch
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (NOT CheckApprPurchaseDocument(PurchaseHeader)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815072` — `EXIT(TRUE);`
- **error** — IF (NOT (PurchaseHeader.Status IN [PurchaseHeader.Status::Released,PurchaseHeader.Status::"Pending Prepayment"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815074` — `ERROR(Text013,PurchaseHeader."Document Type",PurchaseHeader."No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815075` — `EXIT(TRUE);`

---

### Codeunit 439.PrePostApprovalCheckSales

- Depth: 2
- Call path: Page 42.ActionPostInvoiceClick → Codeunit 439.PrePostApprovalCheck → Codeunit 439.PrePostApprovalCheckSales
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (NOT CheckApprSalesDocument(SalesHeader)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815063` — `EXIT(TRUE);`
- **error** — IF (NOT (SalesHeader.Status IN [SalesHeader.Status::Released,SalesHeader.Status::"Pending Prepayment"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815065` — `ERROR(Text013,SalesHeader."Document Type",SalesHeader."No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815066` — `EXIT(TRUE);`

---

### Codeunit 439.SalesLines

- Depth: 2
- Call path: Page 42.ActionPostInvoiceClick → Codeunit 439.TestSalesPrepayment → Codeunit 439.SalesLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 5 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814316` — `SalesLines.SETCURRENTKEY("Document Type","Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814317` — `SalesLines.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814318` — `SalesLines.SETRANGE("Document No.",SalesHeader."No.");`
- **exit** — IF (SalesLines.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814320-2814322` — `REPEAT
          IF (SalesLines.Quantity <> 0) AND (SalesLines."Line Amount" <> 0) THEN
            EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814325` — `EXIT(FALSE);`

---

### Codeunit 439.TestSetup

- Depth: 2
- Call path: Page 42 → Codeunit 439.CancelSalesApprovalRequest → Codeunit 439.TestSetup
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 452 | READ | 1 |

**Source-level effects by branch**

- **error** — IF (NOT ApprovalSetup.GET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815510` — `ERROR(Text004);`

---

### Codeunit 440.SendMail

- Depth: 2
- Call path: Page 42 → Codeunit 439.CancelSalesApprovalRequest → Codeunit 440.SendMail
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 440.SendSalesCancellationsMail

- Depth: 2
- Call path: Page 42 → Codeunit 439.CancelSalesApprovalRequest → Codeunit 440.SendSalesCancellationsMail
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 442.CreditMemo

- Depth: 2
- Call path: Page 42 → Codeunit 443.PostPrepmtCrMemoYN → Codeunit 442.CreditMemo
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 442.Invoice

- Depth: 2
- Call path: Page 42 → Codeunit 443.PostPrepmtInvoiceYN → Codeunit 442.Invoice
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 443.GetReport

- Depth: 2
- Call path: Page 42 → Codeunit 443.PostPrepmtCrMemoYN → Codeunit 443.GetReport
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 112 | READ | 1 |
| Table 114 | READ | 1 |

---

### Codeunit 5063.StoreSalesDocument

- Depth: 2
- Call path: Page 42 → Codeunit 5063.ArchiveSalesDocument → Codeunit 5063.StoreSalesDocument
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 4 |
| Table 36 | REF | 1 |
| Table 5107 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2856797` — `SalesHeaderArchive.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2856803` — `SalesLine.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2856804` — `SalesLine.SETRANGE("Document No.",SalesHeader."No.");`

---

### Codeunit 5700.GetSalesFilter2

- Depth: 2
- Call path: Page 42.SetKomisiSemesteran → Codeunit 5700.GetSalesFilter → Codeunit 5700.GetSalesFilter2
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 79 | READ | 1 |
| Table 91 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (NOT HasGotSalesUserSetup) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2881338` — `CompanyInfo.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2881346` — `EXIT(SalesUserRespCenter);`

---

### Codeunit 5700.SetRespCtrFilterUserKpc

- Depth: 2
- Call path: Page 42 → Codeunit 5700.GetUserKpcStatus → Codeunit 5700.SetRespCtrFilterUserKpc
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2881467` — `EXIT('KPC DAERAH');`

---

### Codeunit 5752.CheckSalesHeader

- Depth: 2
- Call path: Page 42 → Codeunit 5752.CreateFromSalesOrder → Codeunit 5752.CheckSalesHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 12

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 10 |
| Table 37 | REF | 2 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886877-2886879` — `WITH SalesHeader DO BEGIN
        IF NOT ("Shipping Advice" = "Shipping Advice"::Complete) THEN
          EXIT(FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886881` — `SalesLine.SETCURRENTKEY("Document Type",Type,"No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886882` — `SalesLine.SETRANGE("Document Type","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886883` — `SalesLine.SETRANGE("Document No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886884` — `SalesLine.SETRANGE(Type,SalesLine.Type::Item);`
- **record_filter** — IF (SalesLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886887` — `SalesLine2.SETCURRENTKEY("Document Type","Document No.","Location Code");`
- **record_filter** — IF (SalesLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886888` — `SalesLine2.SETFILTER("Location Code",'<> %1',SalesLine."Location Code");`
- **error** — IF (SalesLine.FINDSET) THEN → IF (NOT SalesLine2.ISEMPTY) THEN → IF (ShowError) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886891-2886892` — `ERROR(Text001,FIELDCAPTION("Shipping Advice"),"Shipping Advice",
                SalesOrder.CAPTION,"No.",SalesLine.Type);`
- **exit** — IF (SalesLine.FINDSET) THEN → IF (NOT SalesLine2.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886893` — `EXIT(TRUE);`
- **record_lookup** — IF (SalesLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886897` — `TotalNoOfRecords := SalesLine.COUNT;`
- **exit** — IF (SalesLine.FINDSET) THEN → IF (EqualItemVariant(CurrItemVariant,SalesLine."No.",SalesLine."Variant Code")) ELSE → IF (CheckAvailability(
                   CurrItemVariant,QtyOutstandingBase,SalesLine."Location Code",
                   SalesOrder.CAPTION,DATABASE::"Sales Line","Document Type","No.",ShowError)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886907` — `EXIT(TRUE);`
- **exit** — IF (SalesLine.FINDSET) THEN → IF (RecordNo = TotalNoOfRecords) THEN → IF (CheckAvailability(
                   CurrItemVariant,QtyOutstandingBase,SalesLine."Location Code",
                   SalesOrder.CAPTION,DATABASE::"Sales Line","Document Type","No.",ShowError)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886916` — `EXIT(TRUE);`

---

### Codeunit 5752.GetRequireShipRqst

- Depth: 2
- Call path: Page 42 → Codeunit 5752.CreateFromSalesOrder → Codeunit 5752.GetRequireShipRqst
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5765 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — IF (WhseRqst.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887050` — `WhseRqst.SETFILTER("Location Code",LocationCode);`

---

### Codeunit 5752.OpenWarehouseShipmentPage

- Depth: 2
- Call path: Page 42 → Codeunit 5752.CreateFromSalesOrder → Codeunit 5752.OpenWarehouseShipmentPage
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5765 | READ | 1 |
| Table 7320 | READ | 1 |

**Source-level effects by branch**

- **message** — IF (WarehouseRequest.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887035` — `MESSAGE(Text004,WarehouseRequest.TABLECAPTION);`

---

### Codeunit 6620.ShowSalesDoc

- Depth: 2
- Call path: Page 42 → Report 6699.ShowDocument → Codeunit 6620.ShowSalesDoc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931531-2931534` — `WITH ToSalesHeader DO
        CASE "Document Type" OF
          "Document Type"::Order:
            PAGE.RUN(PAGE::"Sales Order",ToSalesHeader);`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931535-2931536` — `"Document Type"::Invoice:
            PAGE.RUN(PAGE::"Sales Invoice",ToSalesHeader);`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931537-2931538` — `"Document Type"::"Return Order":
            PAGE.RUN(PAGE::"Sales Return Order",ToSalesHeader);`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931539-2931540` — `"Document Type"::"Credit Memo":
            PAGE.RUN(PAGE::"Sales Credit Memo",ToSalesHeader);`

---

### Page 1401.SetFieldsVisibility

- Depth: 2
- Call path: Page 42.SetDocNoVisible → Codeunit 1400.SalesDocumentNoIsVisible → Page 1401.SetFieldsVisibility
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 173.GetSelected

- Depth: 2
- Call path: Page 42 → Table 172.InsertSalesLines → Page 173.GetSelected
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 172.ApplyStdCodesToSalesLines

- Depth: 2
- Call path: Page 42 → Table 172.InsertSalesLines → Table 172.ApplyStdCodesToSalesLines
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 17

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 170 | READ | 1 |
| Table 171 | READ | 3 |
| Table 37 | READ | 2 |
| Table 4 | READ | 1 |
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (SalesHeader."Currency Code" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:49242` — `Currency.GET(SalesHeader."Currency Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:49244` — `StdCustSalesCode.TESTFIELD(Code);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:49245` — `StdCustSalesCode.TESTFIELD("Customer No.",SalesHeader."Sell-to Customer No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:49246` — `StdSalesCode.GET(StdCustSalesCode.Code);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:49247` — `StdSalesCode.TESTFIELD("Currency Code",SalesHeader."Currency Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:49248` — `StdSalesLine.SETRANGE("Standard Sales Code",StdCustSalesCode.Code);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:49251` — `SalesLine.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:49252` — `SalesLine.SETRANGE("Document No.",SalesHeader."No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:49263` — `SalesLine.VALIDATE(Type,StdSalesLine.Type);`
- **record_validation** — IF (StdSalesLine.Type = StdSalesLine.Type::" ") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:49265` — `SalesLine.VALIDATE("No.",StdSalesLine."No.");`
- **record_validation** — IF (StdSalesLine.Type = StdSalesLine.Type::" ") ELSE → IF (NOT StdSalesLine.EmptyLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:49269` — `StdSalesLine.TESTFIELD("No.");`
- **record_validation** — IF (StdSalesLine.Type = StdSalesLine.Type::" ") ELSE → IF (NOT StdSalesLine.EmptyLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:49270` — `SalesLine.VALIDATE("No.",StdSalesLine."No.");`
- **record_validation** — IF (StdSalesLine.Type = StdSalesLine.Type::" ") ELSE → IF (NOT StdSalesLine.EmptyLine) THEN → IF (StdSalesLine."Variant Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:49272` — `SalesLine.VALIDATE("Variant Code",StdSalesLine."Variant Code");`
- **record_validation** — IF (StdSalesLine.Type = StdSalesLine.Type::" ") ELSE → IF (NOT StdSalesLine.EmptyLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:49273` — `SalesLine.VALIDATE(Quantity,StdSalesLine.Quantity);`
- **record_validation** — IF (StdSalesLine.Type = StdSalesLine.Type::" ") ELSE → IF (NOT StdSalesLine.EmptyLine) THEN → IF (StdSalesLine."Unit of Measure Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:49275` — `SalesLine.VALIDATE("Unit of Measure Code",StdSalesLine."Unit of Measure Code");`
- **record_validation** — IF (StdSalesLine.Type = StdSalesLine.Type::" ") ELSE → IF (NOT StdSalesLine.EmptyLine) THEN → IF ((StdSalesLine.Type = StdSalesLine.Type::"G/L Account") OR
                 (StdSalesLine.Type = StdSalesLine.Type::"Charge (Item)")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:49280-49283` — `SalesLine.VALIDATE(
                  "Unit Price",
                  ROUND(StdSalesLine."Amount Excl. VAT" *
                    (SalesLine."VAT %" / 100 * Factor + 1),Currency."Unit-Amount Rounding Precision"));`
- **record_write** — IF (StdSalesLine.InsertLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:49293` — `SalesLine.INSERT(TRUE);`

---

## 4. Condition-to-data lineage

### Page 42.ActionPostInvoiceClick

IF condition: tCust.GET("Sell-to Customer No.")
- Source: AllObjects.txt:3064631
- Table field references:
  - Rec -> Table 36 (Sales Header).Sell-to Customer No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (tCust."VAT Bus. Posting Group" = 'BUMN')
- Source: AllObjects.txt:3064632
- Table field references:
  - tCust -> Table 18 (Customer).VAT Bus. Posting Group [Field 110, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (tCust.GET("Sell-to Customer No.")) = True
    - Unresolved incoming values: tCust."VAT Bus. Posting Group"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tSL.FINDFIRST
- Source: AllObjects.txt:3064636
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (tCust.GET("Sell-to Customer No.")) = True -> IF ((tCust."VAT Bus. Posting Group" = 'BUMN')) = True
    - Unresolved incoming values: tSL.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (tmpTotalNilai <= 10000000)
- Source: AllObjects.txt:3064646
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tCust.GET("Sell-to Customer No.")) = True -> IF ((tCust."VAT Bus. Posting Group" = 'BUMN')) = True -> IF (tSL.FINDFIRST) = True
    - tmpTotalNilai := ROUND(tmpTotalNilai,0.01) (source line 3064645)
      - Depends on tmpTotalNilai assigned ROUND(tmpTotalNilai,0.01) at line 3064645
  - Incoming path 2: IF (tCust.GET("Sell-to Customer No.")) = True -> IF ((tCust."VAT Bus. Posting Group" = 'BUMN')) = True -> IF (tSL.FINDFIRST) = False
    - tmpTotalNilai := ROUND(tmpTotalNilai,0.01) (source line 3064645)
      - Depends on tmpTotalNilai assigned ROUND(tmpTotalNilai,0.01) at line 3064645
  - Incoming path 3: IF (tCust.GET("Sell-to Customer No.")) = True -> IF ((tCust."VAT Bus. Posting Group" = 'BUMN')) = False
    - tmpTotalNilai := ROUND(tmpTotalNilai,0.01) (source line 3064645)
      - Depends on tmpTotalNilai assigned ROUND(tmpTotalNilai,0.01) at line 3064645
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Code Transaction" <> '04'
- Source: AllObjects.txt:3064648
- Table field references:
  - Rec -> Table 36 (Sales Header).Code Transaction [Field 50026, Code2]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tCust.GET("Sell-to Customer No.")) = True -> IF ((tCust."VAT Bus. Posting Group" = 'BUMN')) = True -> IF (tSL.FINDFIRST) = True -> IF ((tmpTotalNilai <= 10000000)) = True
  - Incoming path 2: IF (tCust.GET("Sell-to Customer No.")) = True -> IF ((tCust."VAT Bus. Posting Group" = 'BUMN')) = True -> IF (tSL.FINDFIRST) = False -> IF ((tmpTotalNilai <= 10000000)) = True
  - Incoming path 3: IF (tCust.GET("Sell-to Customer No.")) = True -> IF ((tCust."VAT Bus. Posting Group" = 'BUMN')) = False -> IF ((tmpTotalNilai <= 10000000)) = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Code Transaction" <> '03'
- Source: AllObjects.txt:3064653
- Table field references:
  - Rec -> Table 36 (Sales Header).Code Transaction [Field 50026, Code2]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tCust.GET("Sell-to Customer No.")) = True -> IF ((tCust."VAT Bus. Posting Group" = 'BUMN')) = True -> IF (tSL.FINDFIRST) = True -> IF ((tmpTotalNilai <= 10000000)) = False
  - Incoming path 2: IF (tCust.GET("Sell-to Customer No.")) = True -> IF ((tCust."VAT Bus. Posting Group" = 'BUMN')) = True -> IF (tSL.FINDFIRST) = False -> IF ((tmpTotalNilai <= 10000000)) = False
  - Incoming path 3: IF (tCust.GET("Sell-to Customer No.")) = True -> IF ((tCust."VAT Bus. Posting Group" = 'BUMN')) = False -> IF ((tmpTotalNilai <= 10000000)) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("No." <> '')
- Source: AllObjects.txt:3064660
- Table field references:
  - Rec -> Table 36 (Sales Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tCust.GET("Sell-to Customer No.")) = True -> IF ((tCust."VAT Bus. Posting Group" = 'BUMN')) = True -> IF (tSL.FINDFIRST) = True -> IF ((tmpTotalNilai <= 10000000)) = True -> IF ("Code Transaction" <> '04') = True
  - Incoming path 2: IF (tCust.GET("Sell-to Customer No.")) = True -> IF ((tCust."VAT Bus. Posting Group" = 'BUMN')) = True -> IF (tSL.FINDFIRST) = False -> IF ((tmpTotalNilai <= 10000000)) = True -> IF ("Code Transaction" <> '04') = True
  - Incoming path 3: IF (tCust.GET("Sell-to Customer No.")) = True -> IF ((tCust."VAT Bus. Posting Group" = 'BUMN')) = False -> IF ((tmpTotalNilai <= 10000000)) = True -> IF ("Code Transaction" <> '04') = True
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tSL.FINDFIRST
- Source: AllObjects.txt:3064665
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tCust.GET("Sell-to Customer No.")) = True -> IF ((tCust."VAT Bus. Posting Group" = 'BUMN')) = True -> IF (tSL.FINDFIRST) = True -> IF ((tmpTotalNilai <= 10000000)) = True -> IF ("Code Transaction" <> '04') = True -> IF (("No." <> '')) = True
    - Unresolved incoming values: tSL.FINDFIRST
  - Incoming path 2: IF (tCust.GET("Sell-to Customer No.")) = True -> IF ((tCust."VAT Bus. Posting Group" = 'BUMN')) = True -> IF (tSL.FINDFIRST) = False -> IF ((tmpTotalNilai <= 10000000)) = True -> IF ("Code Transaction" <> '04') = True -> IF (("No." <> '')) = True
    - Unresolved incoming values: tSL.FINDFIRST
  - Incoming path 3: IF (tCust.GET("Sell-to Customer No.")) = True -> IF ((tCust."VAT Bus. Posting Group" = 'BUMN')) = False -> IF ((tmpTotalNilai <= 10000000)) = True -> IF ("Code Transaction" <> '04') = True -> IF (("No." <> '')) = True
    - Unresolved incoming values: tSL.FINDFIRST
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("No." <> '')
- Source: AllObjects.txt:3064672
- Table field references:
  - Rec -> Table 36 (Sales Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((tCust."VAT Bus. Posting Group" = 'BUMN')) = True -> IF (tSL.FINDFIRST) = True -> IF ((tmpTotalNilai <= 10000000)) = True -> IF ("Code Transaction" <> '04') = True -> IF (("No." <> '')) = True -> IF (tSL.FINDFIRST) = True
  - Incoming path 2: IF ((tCust."VAT Bus. Posting Group" = 'BUMN')) = True -> IF (tSL.FINDFIRST) = False -> IF ((tmpTotalNilai <= 10000000)) = True -> IF ("Code Transaction" <> '04') = True -> IF (("No." <> '')) = True -> IF (tSL.FINDFIRST) = True
  - Incoming path 3: IF (tCust.GET("Sell-to Customer No.")) = True -> IF ((tCust."VAT Bus. Posting Group" = 'BUMN')) = False -> IF ((tmpTotalNilai <= 10000000)) = True -> IF ("Code Transaction" <> '04') = True -> IF (("No." <> '')) = True -> IF (tSL.FINDFIRST) = True
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tSL.FINDFIRST
- Source: AllObjects.txt:3064677
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tSL.FINDFIRST) = True -> IF ((tmpTotalNilai <= 10000000)) = True -> IF ("Code Transaction" <> '04') = True -> IF (("No." <> '')) = True -> IF (tSL.FINDFIRST) = True -> IF (("No." <> '')) = True
    - Unresolved incoming values: tSL.FINDFIRST
  - Incoming path 2: IF (tSL.FINDFIRST) = False -> IF ((tmpTotalNilai <= 10000000)) = True -> IF ("Code Transaction" <> '04') = True -> IF (("No." <> '')) = True -> IF (tSL.FINDFIRST) = True -> IF (("No." <> '')) = True
    - Unresolved incoming values: tSL.FINDFIRST
  - Incoming path 3: IF ((tCust."VAT Bus. Posting Group" = 'BUMN')) = False -> IF ((tmpTotalNilai <= 10000000)) = True -> IF ("Code Transaction" <> '04') = True -> IF (("No." <> '')) = True -> IF (tSL.FINDFIRST) = True -> IF (("No." <> '')) = True
    - Unresolved incoming values: tSL.FINDFIRST
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("No." <> '')
- Source: AllObjects.txt:3064684
- Table field references:
  - Rec -> Table 36 (Sales Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tCust.GET("Sell-to Customer No.")) = True -> IF ((tCust."VAT Bus. Posting Group" = 'BUMN')) = True -> CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: IF (tCust.GET("Sell-to Customer No.")) = True -> IF ((tCust."VAT Bus. Posting Group" = 'BUMN')) = True -> CASE 
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tSL.FINDFIRST
- Source: AllObjects.txt:3064688
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tCust.GET("Sell-to Customer No.")) = True -> IF ((tCust."VAT Bus. Posting Group" = 'BUMN')) = True -> CASE  -> IF (("No." <> '')) = True
    - Unresolved incoming values: tSL.FINDFIRST
  - Incoming path 2: CASE  -> IF (("No." <> '')) = True
    - Unresolved incoming values: tSL.FINDFIRST
  - Incoming path 3: IF (tCust.GET("Sell-to Customer No.")) = True -> IF ((tCust."VAT Bus. Posting Group" = 'BUMN')) = True -> CASE  -> IF (("No." <> '')) = True
    - Unresolved incoming values: tSL.FINDFIRST
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("No." <> '')
- Source: AllObjects.txt:3064696
- Table field references:
  - Rec -> Table 36 (Sales Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
  - Incoming path 2: CASE  -> CASE 
  - Incoming path 3: CASE  -> CASE 
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tSL.FINDFIRST
- Source: AllObjects.txt:3064700
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (("No." <> '')) = True
    - Unresolved incoming values: tSL.FINDFIRST
  - Incoming path 2: CASE  -> CASE  -> IF (("No." <> '')) = True
    - Unresolved incoming values: tSL.FINDFIRST
  - Incoming path 3: CASE  -> CASE  -> IF (("No." <> '')) = True
    - Unresolved incoming values: tSL.FINDFIRST
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalMgt.PrePostApprovalCheck(Rec, PurchaseHeader)
- Source: AllObjects.txt:3064708
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (("No." <> '')) = True -> IF (tSL.FINDFIRST) = True -> CASE  -> CASE 
    - Unresolved incoming values: Rec, PurchaseHeader
  - Incoming path 2: CASE  -> CASE  -> IF (("No." <> '')) = True -> IF (tSL.FINDFIRST) = True -> CASE  -> CASE 
    - Unresolved incoming values: Rec, PurchaseHeader
  - Incoming path 3: CASE  -> CASE  -> IF (("No." <> '')) = True -> IF (tSL.FINDFIRST) = True -> CASE  -> CASE 
    - Unresolved incoming values: Rec, PurchaseHeader
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalMgt.TestSalesPrepayment(Rec)
- Source: AllObjects.txt:3064709
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (("No." <> '')) = True -> IF (tSL.FINDFIRST) = True -> CASE  -> CASE  -> IF (ApprovalMgt.PrePostApprovalCheck(Rec, PurchaseHeader)) = True
    - Unresolved incoming values: Rec
  - Incoming path 2: CASE  -> IF (("No." <> '')) = True -> IF (tSL.FINDFIRST) = True -> CASE  -> CASE  -> IF (ApprovalMgt.PrePostApprovalCheck(Rec, PurchaseHeader)) = True
    - Unresolved incoming values: Rec
  - Incoming path 3: CASE  -> IF (("No." <> '')) = True -> IF (tSL.FINDFIRST) = True -> CASE  -> CASE  -> IF (ApprovalMgt.PrePostApprovalCheck(Rec, PurchaseHeader)) = True
    - Unresolved incoming values: Rec
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalMgt.TestSalesPayment(Rec)
- Source: AllObjects.txt:3064712
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("No." <> '')) = True -> IF (tSL.FINDFIRST) = True -> CASE  -> CASE  -> IF (ApprovalMgt.PrePostApprovalCheck(Rec, PurchaseHeader)) = True -> IF (ApprovalMgt.TestSalesPrepayment(Rec)) = False
    - Unresolved incoming values: Rec
  - Incoming path 2: IF (("No." <> '')) = True -> IF (tSL.FINDFIRST) = True -> CASE  -> CASE  -> IF (ApprovalMgt.PrePostApprovalCheck(Rec, PurchaseHeader)) = True -> IF (ApprovalMgt.TestSalesPrepayment(Rec)) = False
    - Unresolved incoming values: Rec
  - Incoming path 3: IF (("No." <> '')) = True -> IF (tSL.FINDFIRST) = True -> CASE  -> CASE  -> IF (ApprovalMgt.PrePostApprovalCheck(Rec, PurchaseHeader)) = True -> IF (ApprovalMgt.TestSalesPrepayment(Rec)) = False
    - Unresolved incoming values: Rec
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SlsLine.FIND('-')
- Source: AllObjects.txt:3064725
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (ApprovalMgt.PrePostApprovalCheck(Rec, PurchaseHeader)) = True -> IF (ApprovalMgt.TestSalesPrepayment(Rec)) = True -> CASE  -> CASE 
  - Incoming path 2: CASE  -> CASE  -> IF (ApprovalMgt.PrePostApprovalCheck(Rec, PurchaseHeader)) = True -> IF (ApprovalMgt.TestSalesPrepayment(Rec)) = True -> CASE  -> CASE 
  - Incoming path 3: CASE  -> CASE 
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 42.ActionPostShipClick

IF condition: ("No." <> '')
- Source: AllObjects.txt:3064768
- Table field references:
  - Rec -> Table 36 (Sales Header).No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tSL.FINDFIRST
- Source: AllObjects.txt:3064773
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (("No." <> '')) = True
    - Unresolved incoming values: tSL.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("No." <> '')
- Source: AllObjects.txt:3064780
- Table field references:
  - Rec -> Table 36 (Sales Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("No." <> '')) = True -> IF (tSL.FINDFIRST) = True
  - Incoming path 2: IF (("No." <> '')) = True -> IF (tSL.FINDFIRST) = False
  - Incoming path 3: IF (("No." <> '')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tSL.FINDFIRST
- Source: AllObjects.txt:3064785
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("No." <> '')) = True -> IF (tSL.FINDFIRST) = True -> IF (("No." <> '')) = True
    - Unresolved incoming values: tSL.FINDFIRST
  - Incoming path 2: IF (("No." <> '')) = True -> IF (tSL.FINDFIRST) = False -> IF (("No." <> '')) = True
    - Unresolved incoming values: tSL.FINDFIRST
  - Incoming path 3: IF (("No." <> '')) = False -> IF (("No." <> '')) = True
    - Unresolved incoming values: tSL.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ( vSL."Location Code" = 'PLG')
- Source: AllObjects.txt:3064792
- Table field references:
  - vSL -> Table 37 (Sales Line).Location Code [Field 7, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("No." <> '')) = True -> IF (tSL.FINDFIRST) = True -> IF (("No." <> '')) = True -> IF (tSL.FINDFIRST) = True
    - Unresolved incoming values: vSL."Location Code"
  - Incoming path 2: IF (("No." <> '')) = True -> IF (tSL.FINDFIRST) = False -> IF (("No." <> '')) = True -> IF (tSL.FINDFIRST) = True
    - Unresolved incoming values: vSL."Location Code"
  - Incoming path 3: IF (("No." <> '')) = False -> IF (("No." <> '')) = True -> IF (tSL.FINDFIRST) = True
    - Unresolved incoming values: vSL."Location Code"
  - 6 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: vSL.FINDFIRST
- Source: AllObjects.txt:3064797
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("No." <> '')) = True -> IF (tSL.FINDFIRST) = True -> IF (("No." <> '')) = True -> IF (tSL.FINDFIRST) = True -> IF (NOT ( vSL."Location Code" = 'PLG')) = True
    - Unresolved incoming values: vSL.FINDFIRST
  - Incoming path 2: IF (("No." <> '')) = True -> IF (tSL.FINDFIRST) = False -> IF (("No." <> '')) = True -> IF (tSL.FINDFIRST) = True -> IF (NOT ( vSL."Location Code" = 'PLG')) = True
    - Unresolved incoming values: vSL.FINDFIRST
  - Incoming path 3: IF (("No." <> '')) = False -> IF (("No." <> '')) = True -> IF (tSL.FINDFIRST) = True -> IF (NOT ( vSL."Location Code" = 'PLG')) = True
    - Unresolved incoming values: vSL.FINDFIRST
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Vsalesperson.FINDFIRST
- Source: AllObjects.txt:3064801
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("No." <> '')) = True -> IF (tSL.FINDFIRST) = True -> IF (("No." <> '')) = True -> IF (tSL.FINDFIRST) = True -> IF (NOT ( vSL."Location Code" = 'PLG')) = True -> IF (vSL.FINDFIRST) = True
    - Unresolved incoming values: Vsalesperson.FINDFIRST
  - Incoming path 2: IF (("No." <> '')) = True -> IF (tSL.FINDFIRST) = False -> IF (("No." <> '')) = True -> IF (tSL.FINDFIRST) = True -> IF (NOT ( vSL."Location Code" = 'PLG')) = True -> IF (vSL.FINDFIRST) = True
    - Unresolved incoming values: Vsalesperson.FINDFIRST
  - Incoming path 3: IF (("No." <> '')) = False -> IF (("No." <> '')) = True -> IF (tSL.FINDFIRST) = True -> IF (NOT ( vSL."Location Code" = 'PLG')) = True -> IF (vSL.FINDFIRST) = True
    - Unresolved incoming values: Vsalesperson.FINDFIRST
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalMgt.PrePostApprovalCheck(Rec,PurchaseHeader)
- Source: AllObjects.txt:3064808
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tSL.FINDFIRST) = True -> IF (("No." <> '')) = True -> IF (tSL.FINDFIRST) = True -> IF (NOT ( vSL."Location Code" = 'PLG')) = True -> IF (vSL.FINDFIRST) = True -> IF (Vsalesperson.FINDFIRST) = True
    - Unresolved incoming values: Rec, PurchaseHeader
  - Incoming path 2: IF (tSL.FINDFIRST) = False -> IF (("No." <> '')) = True -> IF (tSL.FINDFIRST) = True -> IF (NOT ( vSL."Location Code" = 'PLG')) = True -> IF (vSL.FINDFIRST) = True -> IF (Vsalesperson.FINDFIRST) = True
    - Unresolved incoming values: Rec, PurchaseHeader
  - Incoming path 3: IF (("No." <> '')) = False -> IF (("No." <> '')) = True -> IF (tSL.FINDFIRST) = True -> IF (NOT ( vSL."Location Code" = 'PLG')) = True -> IF (vSL.FINDFIRST) = True -> IF (Vsalesperson.FINDFIRST) = True
    - Unresolved incoming values: Rec, PurchaseHeader
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalMgt.TestSalesPrepayment(Rec)
- Source: AllObjects.txt:3064809
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("No." <> '')) = True -> IF (tSL.FINDFIRST) = True -> IF (NOT ( vSL."Location Code" = 'PLG')) = True -> IF (vSL.FINDFIRST) = True -> IF (Vsalesperson.FINDFIRST) = True -> IF (ApprovalMgt.PrePostApprovalCheck(Rec,PurchaseHeader)) = True
    - Unresolved incoming values: Rec
  - Incoming path 2: IF (("No." <> '')) = True -> IF (tSL.FINDFIRST) = True -> IF (NOT ( vSL."Location Code" = 'PLG')) = True -> IF (vSL.FINDFIRST) = True -> IF (Vsalesperson.FINDFIRST) = True -> IF (ApprovalMgt.PrePostApprovalCheck(Rec,PurchaseHeader)) = True
    - Unresolved incoming values: Rec
  - Incoming path 3: IF (("No." <> '')) = True -> IF (tSL.FINDFIRST) = True -> IF (NOT ( vSL."Location Code" = 'PLG')) = True -> IF (vSL.FINDFIRST) = True -> IF (Vsalesperson.FINDFIRST) = True -> IF (ApprovalMgt.PrePostApprovalCheck(Rec,PurchaseHeader)) = True
    - Unresolved incoming values: Rec
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalMgt.TestSalesPayment(Rec)
- Source: AllObjects.txt:3064812
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tSL.FINDFIRST) = True -> IF (NOT ( vSL."Location Code" = 'PLG')) = True -> IF (vSL.FINDFIRST) = True -> IF (Vsalesperson.FINDFIRST) = True -> IF (ApprovalMgt.PrePostApprovalCheck(Rec,PurchaseHeader)) = True -> IF (ApprovalMgt.TestSalesPrepayment(Rec)) = False
    - Unresolved incoming values: Rec
  - Incoming path 2: IF (tSL.FINDFIRST) = True -> IF (NOT ( vSL."Location Code" = 'PLG')) = True -> IF (vSL.FINDFIRST) = True -> IF (Vsalesperson.FINDFIRST) = True -> IF (ApprovalMgt.PrePostApprovalCheck(Rec,PurchaseHeader)) = True -> IF (ApprovalMgt.TestSalesPrepayment(Rec)) = False
    - Unresolved incoming values: Rec
  - Incoming path 3: IF (tSL.FINDFIRST) = True -> IF (NOT ( vSL."Location Code" = 'PLG')) = True -> IF (vSL.FINDFIRST) = True -> IF (Vsalesperson.FINDFIRST) = True -> IF (ApprovalMgt.PrePostApprovalCheck(Rec,PurchaseHeader)) = True -> IF (ApprovalMgt.TestSalesPrepayment(Rec)) = False
    - Unresolved incoming values: Rec
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 42.CheckBlockStockTake

IF condition: ("No." <> '')
- Source: AllObjects.txt:3065028
- Table field references:
  - Rec -> Table 36 (Sales Header).No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CreateWhseShipment
- Source: AllObjects.txt:3065037
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (("No." <> '')) = True
    - Unresolved incoming values: CreateWhseShipment
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine.FINDFIRST
- Source: AllObjects.txt:3065041
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("No." <> '')) = True -> IF (CreateWhseShipment) = True
    - Unresolved incoming values: SalesLine.FINDFIRST
  - Incoming path 2: IF (("No." <> '')) = True -> IF (CreateWhseShipment) = False
    - Unresolved incoming values: SalesLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine."Location Code" = 'PTCx'
- Source: AllObjects.txt:3065078
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Location Code [Field 7, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("No." <> '')) = True -> IF (CreateWhseShipment) = True -> IF (SalesLine.FINDFIRST) = True
    - Unresolved incoming values: SalesLine."Location Code"
  - Incoming path 2: IF (("No." <> '')) = True -> IF (CreateWhseShipment) = False -> IF (SalesLine.FINDFIRST) = True
    - Unresolved incoming values: SalesLine."Location Code"
  - Incoming path 3: IF (("No." <> '')) = True -> IF (CreateWhseShipment) = True -> IF (SalesLine.FINDFIRST) = False
    - Unresolved incoming values: SalesLine."Location Code"
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tblItem.GET(SalesLine."No.")
- Source: AllObjects.txt:3065080
- Table field references:
  - SalesLine -> Table 37 (Sales Line).No. [Field 6, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("No." <> '')) = True -> IF (CreateWhseShipment) = True -> IF (SalesLine.FINDFIRST) = True -> IF (SalesLine."Location Code" = 'PTCx') = True
    - Unresolved incoming values: SalesLine."No."
  - Incoming path 2: IF (("No." <> '')) = True -> IF (CreateWhseShipment) = False -> IF (SalesLine.FINDFIRST) = True -> IF (SalesLine."Location Code" = 'PTCx') = True
    - Unresolved incoming values: SalesLine."No."
  - Incoming path 3: IF (("No." <> '')) = True -> IF (CreateWhseShipment) = True -> IF (SalesLine.FINDFIRST) = False -> IF (SalesLine."Location Code" = 'PTCx') = True
    - Unresolved incoming values: SalesLine."No."
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine."Location Code" = 'STRx'
- Source: AllObjects.txt:3065089
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Location Code [Field 7, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("No." <> '')) = True -> IF (CreateWhseShipment) = True -> IF (SalesLine.FINDFIRST) = True -> IF (SalesLine."Location Code" = 'PTCx') = True -> IF (tblItem.GET(SalesLine."No.")) = True
    - Unresolved incoming values: SalesLine."Location Code"
  - Incoming path 2: IF (("No." <> '')) = True -> IF (CreateWhseShipment) = False -> IF (SalesLine.FINDFIRST) = True -> IF (SalesLine."Location Code" = 'PTCx') = True -> IF (tblItem.GET(SalesLine."No.")) = True
    - Unresolved incoming values: SalesLine."Location Code"
  - Incoming path 3: IF (("No." <> '')) = True -> IF (CreateWhseShipment) = True -> IF (SalesLine.FINDFIRST) = False -> IF (SalesLine."Location Code" = 'PTCx') = True -> IF (tblItem.GET(SalesLine."No.")) = True
    - Unresolved incoming values: SalesLine."Location Code"
  - 12 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tblItem.GET(SalesLine."No.")
- Source: AllObjects.txt:3065091
- Table field references:
  - SalesLine -> Table 37 (Sales Line).No. [Field 6, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("No." <> '')) = True -> IF (CreateWhseShipment) = True -> IF (SalesLine.FINDFIRST) = True -> IF (SalesLine."Location Code" = 'PTCx') = True -> IF (tblItem.GET(SalesLine."No.")) = True -> IF (SalesLine."Location Code" = 'STRx') = True
    - Unresolved incoming values: SalesLine."No."
  - Incoming path 2: IF (("No." <> '')) = True -> IF (CreateWhseShipment) = False -> IF (SalesLine.FINDFIRST) = True -> IF (SalesLine."Location Code" = 'PTCx') = True -> IF (tblItem.GET(SalesLine."No.")) = True -> IF (SalesLine."Location Code" = 'STRx') = True
    - Unresolved incoming values: SalesLine."No."
  - Incoming path 3: IF (("No." <> '')) = True -> IF (CreateWhseShipment) = True -> IF (SalesLine.FINDFIRST) = False -> IF (SalesLine."Location Code" = 'PTCx') = True -> IF (tblItem.GET(SalesLine."No.")) = True -> IF (SalesLine."Location Code" = 'STRx') = True
    - Unresolved incoming values: SalesLine."No."
  - 12 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tblItem."Item Category Code" IN [                           '104-91000'                          ]
- Source: AllObjects.txt:3065107
- Table field references:
  - tblItem -> Table 27 (Item).Item Category Code [Field 5702, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CreateWhseShipment) = True -> IF (SalesLine.FINDFIRST) = True -> IF (SalesLine."Location Code" = 'PTCx') = True -> IF (tblItem.GET(SalesLine."No.")) = True -> IF (SalesLine."Location Code" = 'STRx') = True -> IF (tblItem.GET(SalesLine."No.")) = True
    - Unresolved incoming values: tblItem."Item Category Code"
  - Incoming path 2: IF (CreateWhseShipment) = False -> IF (SalesLine.FINDFIRST) = True -> IF (SalesLine."Location Code" = 'PTCx') = True -> IF (tblItem.GET(SalesLine."No.")) = True -> IF (SalesLine."Location Code" = 'STRx') = True -> IF (tblItem.GET(SalesLine."No.")) = True
    - Unresolved incoming values: tblItem."Item Category Code"
  - Incoming path 3: IF (CreateWhseShipment) = True -> IF (SalesLine.FINDFIRST) = False -> IF (SalesLine."Location Code" = 'PTCx') = True -> IF (tblItem.GET(SalesLine."No.")) = True -> IF (SalesLine."Location Code" = 'STRx') = True -> IF (tblItem.GET(SalesLine."No.")) = True
    - Unresolved incoming values: tblItem."Item Category Code"
  - 12 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine."Location Code" IN ['CKGx']
- Source: AllObjects.txt:3065118
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Location Code [Field 7, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine.FINDFIRST) = True -> IF (SalesLine."Location Code" = 'PTCx') = True -> IF (tblItem.GET(SalesLine."No.")) = True -> IF (SalesLine."Location Code" = 'STRx') = True -> IF (tblItem.GET(SalesLine."No.")) = True -> IF (tblItem."Item Category Code" IN [                           '104-91000'                          ]) = True
    - Unresolved incoming values: SalesLine."Location Code"
  - Incoming path 2: IF (SalesLine.FINDFIRST) = True -> IF (SalesLine."Location Code" = 'PTCx') = True -> IF (tblItem.GET(SalesLine."No.")) = True -> IF (SalesLine."Location Code" = 'STRx') = True -> IF (tblItem.GET(SalesLine."No.")) = True -> IF (tblItem."Item Category Code" IN [                           '104-91000'                          ]) = True
    - Unresolved incoming values: SalesLine."Location Code"
  - Incoming path 3: IF (SalesLine.FINDFIRST) = False -> IF (SalesLine."Location Code" = 'PTCx') = True -> IF (tblItem.GET(SalesLine."No.")) = True -> IF (SalesLine."Location Code" = 'STRx') = True -> IF (tblItem.GET(SalesLine."No.")) = True -> IF (tblItem."Item Category Code" IN [                           '104-91000'                          ]) = True
    - Unresolved incoming values: SalesLine."Location Code"
  - 57 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tblItem.GET(SalesLine."No.")
- Source: AllObjects.txt:3065127
- Table field references:
  - SalesLine -> Table 37 (Sales Line).No. [Field 6, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Location Code" = 'PTCx') = True -> IF (tblItem.GET(SalesLine."No.")) = True -> IF (SalesLine."Location Code" = 'STRx') = True -> IF (tblItem.GET(SalesLine."No.")) = True -> IF (tblItem."Item Category Code" IN [                           '104-91000'                          ]) = True -> IF (SalesLine."Location Code" IN ['CKGx']) = True
    - Unresolved incoming values: SalesLine."No."
  - Incoming path 2: IF (SalesLine."Location Code" = 'PTCx') = True -> IF (tblItem.GET(SalesLine."No.")) = True -> IF (SalesLine."Location Code" = 'STRx') = True -> IF (tblItem.GET(SalesLine."No.")) = True -> IF (tblItem."Item Category Code" IN [                           '104-91000'                          ]) = True -> IF (SalesLine."Location Code" IN ['CKGx']) = True
    - Unresolved incoming values: SalesLine."No."
  - Incoming path 3: IF (SalesLine."Location Code" = 'PTCx') = True -> IF (tblItem.GET(SalesLine."No.")) = True -> IF (SalesLine."Location Code" = 'STRx') = True -> IF (tblItem.GET(SalesLine."No.")) = True -> IF (tblItem."Item Category Code" IN [                           '104-91000'                          ]) = True -> IF (SalesLine."Location Code" IN ['CKGx']) = True
    - Unresolved incoming values: SalesLine."No."
  - 57 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tblItem."Item Category Code" IN [                            '104-91000'                           ]
- Source: AllObjects.txt:3065147
- Table field references:
  - tblItem -> Table 27 (Item).Item Category Code [Field 5702, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tblItem.GET(SalesLine."No.")) = True -> IF (SalesLine."Location Code" = 'STRx') = True -> IF (tblItem.GET(SalesLine."No.")) = True -> IF (tblItem."Item Category Code" IN [                           '104-91000'                          ]) = True -> IF (SalesLine."Location Code" IN ['CKGx']) = True -> IF (tblItem.GET(SalesLine."No.")) = True
    - Unresolved incoming values: tblItem."Item Category Code"
  - Incoming path 2: IF (tblItem.GET(SalesLine."No.")) = True -> IF (SalesLine."Location Code" = 'STRx') = True -> IF (tblItem.GET(SalesLine."No.")) = True -> IF (tblItem."Item Category Code" IN [                           '104-91000'                          ]) = True -> IF (SalesLine."Location Code" IN ['CKGx']) = True -> IF (tblItem.GET(SalesLine."No.")) = True
    - Unresolved incoming values: tblItem."Item Category Code"
  - Incoming path 3: IF (tblItem.GET(SalesLine."No.")) = True -> IF (SalesLine."Location Code" = 'STRx') = True -> IF (tblItem.GET(SalesLine."No.")) = True -> IF (tblItem."Item Category Code" IN [                           '104-91000'                          ]) = True -> IF (SalesLine."Location Code" IN ['CKGx']) = True -> IF (tblItem.GET(SalesLine."No.")) = True
    - Unresolved incoming values: tblItem."Item Category Code"
  - 57 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 42.CheckDeptMAS

IF condition: ("Shortcut Dimension 1 Code" = '')
- Source: AllObjects.txt:3064928
- Table field references:
  - Rec -> Table 36 (Sales Header).Shortcut Dimension 1 Code [Field 29, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ("No." IN ['371-16-01582'])
- Source: AllObjects.txt:3064931
- Table field references:
  - Rec -> Table 36 (Sales Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Shortcut Dimension 1 Code" = '')) = True
  - Incoming path 2: IF (("Shortcut Dimension 1 Code" = '')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Responsibility Center" IN ['MAS JKT','KPC DAERAH','HYPER','E-COMM'])
- Source: AllObjects.txt:3064966
- Table field references:
  - Rec -> Table 36 (Sales Header).Responsibility Center [Field 5700, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Shortcut Dimension 1 Code" = '')) = True -> IF (NOT ("No." IN ['371-16-01582'])) = True
  - Incoming path 2: IF (("Shortcut Dimension 1 Code" = '')) = False -> IF (NOT ("No." IN ['371-16-01582'])) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Posting Date" > 010119D)                 AND                 ("Shortcut Dimension 1 Code" IN ['411','412','426','431','434','447','456','457','459','481'])
- Source: AllObjects.txt:3064968
- Table field references:
  - Rec -> Table 36 (Sales Header).Posting Date [Field 20, Date]
  - Rec -> Table 36 (Sales Header).Shortcut Dimension 1 Code [Field 29, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Shortcut Dimension 1 Code" = '')) = True -> IF (NOT ("No." IN ['371-16-01582'])) = True -> IF (("Responsibility Center" IN ['MAS JKT','KPC DAERAH','HYPER','E-COMM'])) = True
  - Incoming path 2: IF (("Shortcut Dimension 1 Code" = '')) = False -> IF (NOT ("No." IN ['371-16-01582'])) = True -> IF (("Responsibility Center" IN ['MAS JKT','KPC DAERAH','HYPER','E-COMM'])) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Posting Date" > 010117D)                 AND                 (("Shortcut Dimension 1 Code" >= '301') AND ("Shortcut Dimension 1 Code" <= '399'))
- Source: AllObjects.txt:3064974
- Table field references:
  - Rec -> Table 36 (Sales Header).Posting Date [Field 20, Date]
  - Rec -> Table 36 (Sales Header).Shortcut Dimension 1 Code [Field 29, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Shortcut Dimension 1 Code" = '')) = True -> IF (NOT ("No." IN ['371-16-01582'])) = True -> IF (("Responsibility Center" IN ['MAS JKT','KPC DAERAH','HYPER','E-COMM'])) = True -> IF (("Posting Date" > 010119D)                 AND                 ("Shortcut Dimension 1 Code" IN ['41…) = True
  - Incoming path 2: IF (("Shortcut Dimension 1 Code" = '')) = False -> IF (NOT ("No." IN ['371-16-01582'])) = True -> IF (("Responsibility Center" IN ['MAS JKT','KPC DAERAH','HYPER','E-COMM'])) = True -> IF (("Posting Date" > 010119D)                 AND                 ("Shortcut Dimension 1 Code" IN ['41…) = True
  - Incoming path 3: IF (("Shortcut Dimension 1 Code" = '')) = True -> IF (NOT ("No." IN ['371-16-01582'])) = True -> IF (("Responsibility Center" IN ['MAS JKT','KPC DAERAH','HYPER','E-COMM'])) = True -> IF (("Posting Date" > 010119D)                 AND                 ("Shortcut Dimension 1 Code" IN ['41…) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 42.CheckECommerce

IF condition: TODAY >= 090119D
- Source: AllObjects.txt:3065166
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TODAY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 42.CheckTipeFranco

IF condition: ("Tipe Franco" = "Tipe Franco"::Jabodetabek) OR ("Tipe Franco" = "Tipe Franco"::"Franco Jkt")
- Source: AllObjects.txt:3065013
- Table field references:
  - Rec -> Table 36 (Sales Header).Tipe Franco [Field 50037, Option]
- Option member: Tipe Franco::Jabodetabek - resolved; allowed values: [, Jabodetabek, Franco Jkt, Franco Tujuan, Franco Gudang]
- Option member: Tipe Franco::Franco Jkt - resolved; allowed values: [, Jabodetabek, Franco Jkt, Franco Tujuan, Franco Gudang]
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Ship-to Post Code" = '00000')
- Source: AllObjects.txt:3065016
- Table field references:
  - Rec -> Table 36 (Sales Header).Ship-to Post Code [Field 91, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Tipe Franco" = "Tipe Franco"::Jabodetabek) OR ("Tipe Franco" = "Tipe Franco"::"Franco Jkt")) = True
  - Incoming path 2: IF (("Tipe Franco" = "Tipe Franco"::Jabodetabek) OR ("Tipe Franco" = "Tipe Franco"::"Franco Jkt")) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 42.CheckVatKurs

IF condition: "Posting Date" > D
- Source: AllObjects.txt:3064595
- Table field references:
  - Rec -> Table 36 (Sales Header).Posting Date [Field 20, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - D := DMY2DATE(Day, Month, Year) (source line 3064593)
      - Upstream Day has no tracked assignment on this path
      - Upstream Month has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Currency Code" <> '')
- Source: AllObjects.txt:3064596
- Table field references:
  - Rec -> Table 36 (Sales Header).Currency Code [Field 32, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Posting Date" > D) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: recCurrExch.FINDFIRST
- Source: AllObjects.txt:3064599
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Posting Date" > D) = True -> IF (("Currency Code" <> '')) = True
    - Unresolved incoming values: recCurrExch.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (recCurrExch."VAT Relational Exch Rate Amt" = 0)
- Source: AllObjects.txt:3064600
- Table field references:
  - recCurrExch -> Table 330 (Currency Exchange Rate).VAT Relational Exch Rate Amt [Field 50000, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Posting Date" > D) = True -> IF (("Currency Code" <> '')) = True -> IF (recCurrExch.FINDFIRST) = True
    - Unresolved incoming values: recCurrExch."VAT Relational Exch Rate Amt"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("KMK No." = '') OR ("KMK Date" = 0D)
- Source: AllObjects.txt:3064604
- Table field references:
  - Rec -> Table 36 (Sales Header).KMK No. [Field 50001, Code30]
  - Rec -> Table 36 (Sales Header).KMK Date [Field 50002, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Posting Date" > D) = True -> IF (("Currency Code" <> '')) = True -> IF (recCurrExch.FINDFIRST) = True -> IF ((recCurrExch."VAT Relational Exch Rate Amt" = 0)) = True
  - Incoming path 2: IF ("Posting Date" > D) = True -> IF (("Currency Code" <> '')) = True -> IF (recCurrExch.FINDFIRST) = True -> IF ((recCurrExch."VAT Relational Exch Rate Amt" = 0)) = False
  - Incoming path 3: IF ("Posting Date" > D) = True -> IF (("Currency Code" <> '')) = True -> IF (recCurrExch.FINDFIRST) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 42.CutOffAkhirTahun

IF condition: ("No." <> '')
- Source: AllObjects.txt:3064896
- Table field references:
  - Rec -> Table 36 (Sales Header).No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Posting Date" < DateFilter)
- Source: AllObjects.txt:3064899
- Table field references:
  - Rec -> Table 36 (Sales Header).Posting Date [Field 20, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (("No." <> '')) = True
    - DateFilter := 010117D (source line 3064898)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (proses = 'whs')
- Source: AllObjects.txt:3064906
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (("No." <> '')) = True -> IF (("Posting Date" < DateFilter)) = True
    - Unresolved incoming values: proses
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (proses = 'nwhs')
- Source: AllObjects.txt:3064908
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("No." <> '')) = True -> IF (("Posting Date" < DateFilter)) = True -> IF ((proses = 'whs')) = True
    - Unresolved incoming values: proses
  - Incoming path 2: IF (("No." <> '')) = True -> IF (("Posting Date" < DateFilter)) = True -> IF ((proses = 'whs')) = False
    - Unresolved incoming values: proses
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tSL.FINDFIRST
- Source: AllObjects.txt:3064911
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("No." <> '')) = True -> IF (("Posting Date" < DateFilter)) = True -> IF ((proses = 'whs')) = True -> IF ((proses = 'nwhs')) = True
    - Unresolved incoming values: tSL.FINDFIRST
  - Incoming path 2: IF (("No." <> '')) = True -> IF (("Posting Date" < DateFilter)) = True -> IF ((proses = 'whs')) = False -> IF ((proses = 'nwhs')) = True
    - Unresolved incoming values: tSL.FINDFIRST
  - Incoming path 3: IF (("No." <> '')) = True -> IF (("Posting Date" < DateFilter)) = True -> IF ((proses = 'whs')) = True -> IF ((proses = 'nwhs')) = False
    - Unresolved incoming values: tSL.FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 42.FillKMKPajak

IF condition: recCurrExch.FINDFIRST
- Source: AllObjects.txt:3064569
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: recCurrExch.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 42.LastReceiptDate

IF condition: SalesShipmentHeader.FINDFIRST
- Source: AllObjects.txt:3064999
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesShipmentHeader.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 42.Post

IF condition: "Job Queue Status" = "Job Queue Status"::"Scheduled for Posting"
- Source: AllObjects.txt:3064481
- Table field references:
  - Rec -> Table 36 (Sales Header).Job Queue Status [Field 160, Option]
- Option member: Job Queue Status::Scheduled for Posting - resolved; allowed values: [, Scheduled for Posting, Error, Posting]
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 42.SetKomisiSemesteran

IF condition: UserMgt.GetSalesFilter IN ['MAS JKT','KPC DAERAH']
- Source: AllObjects.txt:3064884
- Table field references:
  - UserMgt.GetSalesFilter IN: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: UserMgt.GetSalesFilter IN
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 42.UpdateAllowed

IF condition: CurrPage.EDITABLE = FALSE
- Source: AllObjects.txt:3064488
- Table field references:
  - CurrPage.EDITABLE: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrPage.EDITABLE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 42.UpdateKodeTransaksiCustomer

IF condition: LCustomer.GET(PCode)
- Source: AllObjects.txt:3064829
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CONFIRM('Kode transaksi di Master Customer akan diupdate juga. Lanjutkan ?')
- Source: AllObjects.txt:3064831
- Table field references:
  - juga.Lanjutkan: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LCustomer.GET(PCode)) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 42.ValidateKodeTransaksiStatus

CASE condition: PItemVariantType
- Source: AllObjects.txt:3064847
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATBusinessPostingGroup.GET("VAT Bus. Posting Group")
- Source: AllObjects.txt:3064852
- Table field references:
  - Rec -> Table 36 (Sales Header).VAT Bus. Posting Group [Field 116, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE PItemVariantType IN (1)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATBusinessPostingGroup."Tax Type" <> 0
- Source: AllObjects.txt:3064854
- Table field references:
  - VATBusinessPostingGroup -> Table 323 (VAT Business Posting Group).Tax Type [Field 50000, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE PItemVariantType IN (1) -> IF (VATBusinessPostingGroup.GET("VAT Bus. Posting Group")) = True
    - Unresolved incoming values: VATBusinessPostingGroup."Tax Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemVariantTransaksi.GET('',PCode)
- Source: AllObjects.txt:3064855
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE PItemVariantType IN (1) -> IF (VATBusinessPostingGroup.GET("VAT Bus. Posting Group")) = True -> IF (VATBusinessPostingGroup."Tax Type" <> 0) = True
    - Unresolved incoming values: PCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemVariantStatus.GET('',PCode)
- Source: AllObjects.txt:3064861
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE PItemVariantType IN (2)
    - Unresolved incoming values: PCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 1400.SalesDocumentNoIsVisible

IF condition: DocNo <> ''
- Source: AllObjects.txt:2853574
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DocNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT NoSeries.GET(DocNoSeries)
- Source: AllObjects.txt:2853579
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DocNo <> '') = True
    - DocNoSeries := DetermineSalesSeriesNo(DocType) (source line 2853577)
      - Upstream DocType has no tracked assignment on this path
  - Incoming path 2: IF (DocNo <> '') = False
    - DocNoSeries := DetermineSalesSeriesNo(DocType) (source line 2853577)
      - Upstream DocType has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT NoSeries.GET(DocNoSeries)
- Source: AllObjects.txt:2853583
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DocNo <> '') = True -> IF (NOT NoSeries.GET(DocNoSeries)) = True
    - DocNoSeries := DetermineSalesSeriesNo(DocType) (source line 2853582)
      - Upstream DocType has no tracked assignment on this path
  - Incoming path 2: IF (DocNo <> '') = False -> IF (NOT NoSeries.GET(DocNoSeries)) = True
    - DocNoSeries := DetermineSalesSeriesNo(DocType) (source line 2853582)
      - Upstream DocType has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 228.PrintSalesHeader

IF condition: SalesSetup."Calc. Inv. Discount"
- Source: AllObjects.txt:2784304
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Calc. Inv. Discount [Field 24, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesSetup."Calc. Inv. Discount"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 229.PrintSalesOrder

IF condition: SalesHeader."Document Type" <> SalesHeader."Document Type"::Order
- Source: AllObjects.txt:2784707
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesSetup."Calc. Inv. Discount"
- Source: AllObjects.txt:2784712
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Calc. Inv. Discount [Field 24, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Document Type" <> SalesHeader."Document Type"::Order) = True
    - Unresolved incoming values: SalesSetup."Calc. Inv. Discount"
  - Incoming path 2: IF (SalesHeader."Document Type" <> SalesHeader."Document Type"::Order) = False
    - Unresolved incoming values: SalesSetup."Calc. Inv. Discount"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: Usage
- Source: AllObjects.txt:2784722
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 414.PerformManualRelease

IF condition: SlsLine.FIND('-')
- Source: AllObjects.txt:2802394
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalManagement.TestSalesPrepayment(SalesHeader)
- Source: AllObjects.txt:2802401
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SlsLine.FIND('-')) = True
    - Unresolved incoming values: SalesHeader
  - Incoming path 2: IF (SlsLine.FIND('-')) = False
    - Unresolved incoming values: SalesHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestSalesPayment(SalesHeader)
- Source: AllObjects.txt:2802403
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SlsLine.FIND('-')) = True -> IF (ApprovalManagement.TestSalesPrepayment(SalesHeader)) = True
    - Unresolved incoming values: SalesHeader
  - Incoming path 2: IF (SlsLine.FIND('-')) = False -> IF (ApprovalManagement.TestSalesPrepayment(SalesHeader)) = True
    - Unresolved incoming values: SalesHeader
  - Incoming path 3: IF (SlsLine.FIND('-')) = True -> IF (ApprovalManagement.TestSalesPrepayment(SalesHeader)) = False
    - Unresolved incoming values: SalesHeader
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Status <> Status::"Pending Prepayment"
- Source: AllObjects.txt:2802404
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SlsLine.FIND('-')) = True -> IF (ApprovalManagement.TestSalesPrepayment(SalesHeader)) = True -> IF (("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestSalesPayment(SalesHeader)) = True
    - Unresolved incoming values: Status
  - Incoming path 2: IF (SlsLine.FIND('-')) = False -> IF (ApprovalManagement.TestSalesPrepayment(SalesHeader)) = True -> IF (("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestSalesPayment(SalesHeader)) = True
    - Unresolved incoming values: Status
  - Incoming path 3: IF (SlsLine.FIND('-')) = True -> IF (ApprovalManagement.TestSalesPrepayment(SalesHeader)) = False -> IF (("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestSalesPayment(SalesHeader)) = True
    - Unresolved incoming values: Status
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalManagement.CheckApprSalesDocument(SalesHeader)
- Source: AllObjects.txt:2802412
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SlsLine.FIND('-')) = True -> IF (ApprovalManagement.TestSalesPrepayment(SalesHeader)) = True -> IF (("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestSalesPayment(SalesHeader)) = True -> IF (Status <> Status::"Pending Prepayment") = True
    - Unresolved incoming values: SalesHeader
  - Incoming path 2: IF (SlsLine.FIND('-')) = False -> IF (ApprovalManagement.TestSalesPrepayment(SalesHeader)) = True -> IF (("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestSalesPayment(SalesHeader)) = True -> IF (Status <> Status::"Pending Prepayment") = True
    - Unresolved incoming values: SalesHeader
  - Incoming path 3: IF (SlsLine.FIND('-')) = True -> IF (ApprovalManagement.TestSalesPrepayment(SalesHeader)) = False -> IF (("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestSalesPayment(SalesHeader)) = True -> IF (Status <> Status::"Pending Prepayment") = True
    - Unresolved incoming values: SalesHeader
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: Status
- Source: AllObjects.txt:2802413
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalEntry.FINDSET
- Source: AllObjects.txt:2802426
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SlsLine.FIND('-')) = False -> IF (ApprovalManagement.TestSalesPrepayment(SalesHeader)) = False -> IF (("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestSalesPayment(SalesHeader)) = False -> IF (ApprovalManagement.CheckApprSalesDocument(SalesHeader)) = True -> CASE Status IN (Status::Open)
    - Unresolved incoming values: ApprovalEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovedOnly AND TestApprovalLimit(SalesHeader)
- Source: AllObjects.txt:2802432
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SlsLine.FIND('-')) = False -> IF (ApprovalManagement.TestSalesPrepayment(SalesHeader)) = False -> IF (("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestSalesPayment(SalesHeader)) = False -> IF (ApprovalManagement.CheckApprSalesDocument(SalesHeader)) = True -> CASE Status IN (Status::Open) -> IF (ApprovalEntry.FINDSET) = True
    - Unresolved incoming values: ApprovedOnly, SalesHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Status<>Status::Released
- Source: AllObjects.txt:2802445
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SlsLine.FIND('-')) = True -> IF (ApprovalManagement.TestSalesPrepayment(SalesHeader)) = True -> IF (("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestSalesPayment(SalesHeader)) = True -> IF (Status <> Status::"Pending Prepayment") = True -> IF (ApprovalManagement.CheckApprSalesDocument(SalesHeader)) = False
    - Unresolved incoming values: Status
  - Incoming path 2: IF (SlsLine.FIND('-')) = False -> IF (ApprovalManagement.TestSalesPrepayment(SalesHeader)) = True -> IF (("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestSalesPayment(SalesHeader)) = True -> IF (Status <> Status::"Pending Prepayment") = True -> IF (ApprovalManagement.CheckApprSalesDocument(SalesHeader)) = False
    - Unresolved incoming values: Status
  - Incoming path 3: IF (SlsLine.FIND('-')) = True -> IF (ApprovalManagement.TestSalesPrepayment(SalesHeader)) = False -> IF (("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestSalesPayment(SalesHeader)) = True -> IF (Status <> Status::"Pending Prepayment") = True -> IF (ApprovalManagement.CheckApprSalesDocument(SalesHeader)) = False
    - Unresolved incoming values: Status
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 427.SendSalesDoc

IF condition: SalesHeader."Sell-to IC Partner Code" <> ''
- Source: AllObjects.txt:2809663
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Sell-to IC Partner Code [Field 125, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader."Sell-to IC Partner Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ICPartner."Inbox Type" = ICPartner."Inbox Type"::"No IC Transfer"
- Source: AllObjects.txt:2809667
- Table field references:
  - ICPartner -> Table 413 (IC Partner).Inbox Type [Field 4, Option]
- Option member: Inbox Type::No IC Transfer - resolved; allowed values: File Location, Database, E-Mail, No IC Transfer
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Sell-to IC Partner Code" <> '') = True
    - Unresolved incoming values: ICPartner."Inbox Type"
  - Incoming path 2: IF (SalesHeader."Sell-to IC Partner Code" <> '') = False
    - Unresolved incoming values: ICPartner."Inbox Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Post
- Source: AllObjects.txt:2809668
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Sell-to IC Partner Code" <> '') = True -> IF (ICPartner."Inbox Type" = ICPartner."Inbox Type"::"No IC Transfer") = True
    - Unresolved incoming values: Post
  - Incoming path 2: IF (SalesHeader."Sell-to IC Partner Code" <> '') = False -> IF (ICPartner."Inbox Type" = ICPartner."Inbox Type"::"No IC Transfer") = True
    - Unresolved incoming values: Post
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Post
- Source: AllObjects.txt:2809673
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Sell-to IC Partner Code" <> '') = True -> IF (ICPartner."Inbox Type" = ICPartner."Inbox Type"::"No IC Transfer") = True -> IF (Post) = True
    - Unresolved incoming values: Post
  - Incoming path 2: IF (SalesHeader."Sell-to IC Partner Code" <> '') = False -> IF (ICPartner."Inbox Type" = ICPartner."Inbox Type"::"No IC Transfer") = True -> IF (Post) = True
    - Unresolved incoming values: Post
  - Incoming path 3: IF (SalesHeader."Sell-to IC Partner Code" <> '') = True -> IF (ICPartner."Inbox Type" = ICPartner."Inbox Type"::"No IC Transfer") = True -> IF (Post) = False
    - Unresolved incoming values: Post
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Sell-to IC Partner Code" <> ''
- Source: AllObjects.txt:2809675
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Sell-to IC Partner Code [Field 125, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Sell-to IC Partner Code" <> '') = True -> IF (ICPartner."Inbox Type" = ICPartner."Inbox Type"::"No IC Transfer") = True -> IF (Post) = True -> IF (NOT Post) = True
    - Unresolved incoming values: SalesHeader."Sell-to IC Partner Code"
  - Incoming path 2: IF (SalesHeader."Sell-to IC Partner Code" <> '') = False -> IF (ICPartner."Inbox Type" = ICPartner."Inbox Type"::"No IC Transfer") = True -> IF (Post) = True -> IF (NOT Post) = True
    - Unresolved incoming values: SalesHeader."Sell-to IC Partner Code"
  - Incoming path 3: IF (SalesHeader."Sell-to IC Partner Code" <> '') = True -> IF (ICPartner."Inbox Type" = ICPartner."Inbox Type"::"No IC Transfer") = True -> IF (Post) = False -> IF (NOT Post) = True
    - Unresolved incoming values: SalesHeader."Sell-to IC Partner Code"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.CancelSalesApprovalRequest

IF condition: SalesHeader.Status <> SalesHeader.Status::Released
- Source: AllObjects.txt:2814117
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Status [Field 120, Option]
- Option member: Status::Released - resolved; allowed values: Open, Released, Pending Approval, Pending Prepaymen
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader.Status
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ApprovalSetup.GET
- Source: AllObjects.txt:2814118
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader.Status <> SalesHeader.Status::Released) = True
    - Unresolved incoming values: ApprovalSetup.GET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalEntry.FIND('-')
- Source: AllObjects.txt:2814128
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader.Status <> SalesHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = True
  - Incoming path 2: IF (SalesHeader.Status <> SalesHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalSetup.Cancellations AND ShowMessage AND SendMail
- Source: AllObjects.txt:2814138
- Table field references:
  - ApprovalSetup.Cancellations AND ShowMessage AND SendMail: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader.Status <> SalesHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = True -> IF (ApprovalEntry.FIND('-')) = True
    - Unresolved incoming values: ApprovalSetup.Cancellations AND ShowMessage AND SendMail
  - Incoming path 2: IF (SalesHeader.Status <> SalesHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = False -> IF (ApprovalEntry.FIND('-')) = True
    - Unresolved incoming values: ApprovalSetup.Cancellations AND ShowMessage AND SendMail
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MailCreated
- Source: AllObjects.txt:2814144
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader.Status <> SalesHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = True -> IF (ApprovalEntry.FIND('-')) = True -> IF (ApprovalSetup.Cancellations AND ShowMessage AND SendMail) = True
    - MailCreated := TRUE (source line 2814140)
  - Incoming path 2: IF (SalesHeader.Status <> SalesHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = False -> IF (ApprovalEntry.FIND('-')) = True -> IF (ApprovalSetup.Cancellations AND ShowMessage AND SendMail) = True
    - MailCreated := TRUE (source line 2814140)
  - Incoming path 3: IF (SalesHeader.Status <> SalesHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = True -> IF (ApprovalEntry.FIND('-')) = True -> IF (ApprovalSetup.Cancellations AND ShowMessage AND SendMail) = False
    - Unresolved incoming values: MailCreated
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ManualCancel OR (NOT ManualCancel AND NOT (Status = Status::Released))
- Source: AllObjects.txt:2814150
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader.Status <> SalesHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = True -> IF (ApprovalEntry.FIND('-')) = True -> IF (ApprovalSetup.Cancellations AND ShowMessage AND SendMail) = True -> IF (MailCreated) = True
    - Unresolved incoming values: ManualCancel, Status
  - Incoming path 2: IF (SalesHeader.Status <> SalesHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = False -> IF (ApprovalEntry.FIND('-')) = True -> IF (ApprovalSetup.Cancellations AND ShowMessage AND SendMail) = True -> IF (MailCreated) = True
    - Unresolved incoming values: ManualCancel, Status
  - Incoming path 3: IF (SalesHeader.Status <> SalesHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = True -> IF (ApprovalEntry.FIND('-')) = True -> IF (ApprovalSetup.Cancellations AND ShowMessage AND SendMail) = False -> IF (MailCreated) = True
    - Unresolved incoming values: ManualCancel, Status
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowMessage
- Source: AllObjects.txt:2814154
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader.Status <> SalesHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = True -> IF (ApprovalEntry.FIND('-')) = True -> IF (ApprovalSetup.Cancellations AND ShowMessage AND SendMail) = True -> IF (MailCreated) = True -> IF (ManualCancel OR (NOT ManualCancel AND NOT (Status = Status::Released))) = True
    - Unresolved incoming values: ShowMessage
  - Incoming path 2: IF (SalesHeader.Status <> SalesHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = False -> IF (ApprovalEntry.FIND('-')) = True -> IF (ApprovalSetup.Cancellations AND ShowMessage AND SendMail) = True -> IF (MailCreated) = True -> IF (ManualCancel OR (NOT ManualCancel AND NOT (Status = Status::Released))) = True
    - Unresolved incoming values: ShowMessage
  - Incoming path 3: IF (SalesHeader.Status <> SalesHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = True -> IF (ApprovalEntry.FIND('-')) = True -> IF (ApprovalSetup.Cancellations AND ShowMessage AND SendMail) = False -> IF (MailCreated) = True -> IF (ManualCancel OR (NOT ManualCancel AND NOT (Status = Status::Released))) = True
    - Unresolved incoming values: ShowMessage
  - 18 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.PrePostApprovalCheck

IF condition: SalesHeader."No." <> ''
- Source: AllObjects.txt:2815055
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.SendSalesApprovalRequest

IF condition: NOT ApprovalSetup.GET
- Source: AllObjects.txt:2814054
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ApprovalSetup.GET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SalesLinesExist
- Source: AllObjects.txt:2814057
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ApprovalSetup.GET) = True
    - Unresolved incoming values: SalesLinesExist
  - Incoming path 2: IF (NOT ApprovalSetup.GET) = False
    - Unresolved incoming values: SalesLinesExist
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TemplateRec.FIND('-')
- Source: AllObjects.txt:2814072
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ApprovalSetup.GET) = True -> IF (NOT SalesLinesExist) = True
  - Incoming path 2: IF (NOT ApprovalSetup.GET) = False -> IF (NOT SalesLinesExist) = True
  - Incoming path 3: IF (NOT ApprovalSetup.GET) = True -> IF (NOT SalesLinesExist) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: MessageType
- Source: AllObjects.txt:2814078
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TestSalesPrepayment(SalesHeader)
- Source: AllObjects.txt:2814080
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ApprovalSetup.GET) = False -> IF (NOT SalesLinesExist) = False -> IF (TemplateRec.FIND('-')) = True -> CASE MessageType IN (MessageType::AutomaticPrePayment)
    - Unresolved incoming values: SalesHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TestSalesPayment(SalesHeader)
- Source: AllObjects.txt:2814089
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ApprovalSetup.GET) = False -> IF (NOT SalesLinesExist) = False -> IF (TemplateRec.FIND('-')) = True -> CASE MessageType IN (MessageType::AutomaticPayment)
    - Unresolved incoming values: SalesHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.TestSalesPayment

IF condition: SalesSetup."Check Prepmt. when Posting"
- Source: AllObjects.txt:2815522
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Check Prepmt. when Posting [Field 32, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesSetup."Check Prepmt. when Posting"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesInvHeader.FIND('-')
- Source: AllObjects.txt:2815526
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesSetup."Check Prepmt. when Posting") = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustLedgerEntry.FINDFIRST
- Source: AllObjects.txt:2815532
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesSetup."Check Prepmt. when Posting") = True -> IF (SalesInvHeader.FIND('-')) = True
    - Unresolved incoming values: CustLedgerEntry.FINDFIRST
  - Incoming path 2: IF (SalesSetup."Check Prepmt. when Posting") = True -> IF (SalesInvHeader.FIND('-')) = False
    - Unresolved incoming values: CustLedgerEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: EntryFound
- Source: AllObjects.txt:2815536
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesSetup."Check Prepmt. when Posting") = True -> IF (SalesInvHeader.FIND('-')) = True -> IF (CustLedgerEntry.FINDFIRST) = True
    - Unresolved incoming values: EntryFound
  - Incoming path 2: IF (SalesSetup."Check Prepmt. when Posting") = True -> IF (SalesInvHeader.FIND('-')) = False -> IF (CustLedgerEntry.FINDFIRST) = True
    - Unresolved incoming values: EntryFound
  - Incoming path 3: IF (SalesSetup."Check Prepmt. when Posting") = True -> IF (SalesInvHeader.FIND('-')) = True -> IF (CustLedgerEntry.FINDFIRST) = False
    - Unresolved incoming values: EntryFound
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.TestSalesPrepayment

IF condition: SalesLines.FIND('-')
- Source: AllObjects.txt:2815484
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 443.PostPrepmtCrMemoYN

IF condition: Print
- Source: AllObjects.txt:2818349
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Print
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 443.PostPrepmtInvoiceYN

IF condition: Print
- Source: AllObjects.txt:2818329
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Print
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50107.BlockStocktakeSalesHeader

IF condition: (SalesHeader."No." <> '')
- Source: AllObjects.txt:2989730
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CreateWhseShipment
- Source: AllObjects.txt:2989737
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((SalesHeader."No." <> '')) = True
    - Unresolved incoming values: CreateWhseShipment
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Document Type" = SalesHeader."Document Type"::Order
- Source: AllObjects.txt:2989740
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((SalesHeader."No." <> '')) = True -> IF (CreateWhseShipment) = False
    - Unresolved incoming values: SalesHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Document Type" = SalesHeader."Document Type"::"Return Order"
- Source: AllObjects.txt:2989742
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((SalesHeader."No." <> '')) = True -> IF (CreateWhseShipment) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = False
    - Unresolved incoming values: SalesHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SalesLine.FINDFIRST
- Source: AllObjects.txt:2989748
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((SalesHeader."No." <> '')) = True -> IF (CreateWhseShipment) = True
    - Unresolved incoming values: SalesLine.FINDFIRST
  - Incoming path 2: IF ((SalesHeader."No." <> '')) = True -> IF (CreateWhseShipment) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = True
    - Unresolved incoming values: SalesLine.FINDFIRST
  - Incoming path 3: IF ((SalesHeader."No." <> '')) = True -> IF (CreateWhseShipment) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::"Return Order") = True
    - Unresolved incoming values: SalesLine.FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::Invoice]
- Source: AllObjects.txt:2989753
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Invoice - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((SalesHeader."No." <> '')) = True -> IF (CreateWhseShipment) = True -> IF (NOT SalesLine.FINDFIRST) = True
    - Unresolved incoming values: SalesHeader."Document Type"
  - Incoming path 2: IF ((SalesHeader."No." <> '')) = True -> IF (CreateWhseShipment) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = True -> IF (NOT SalesLine.FINDFIRST) = True
    - Unresolved incoming values: SalesHeader."Document Type"
  - Incoming path 3: IF ((SalesHeader."No." <> '')) = True -> IF (CreateWhseShipment) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::"Return Order") = True -> IF (NOT SalesLine.FINDFIRST) = True
    - Unresolved incoming values: SalesHeader."Document Type"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Document Type" IN [SalesHeader."Document Type"::"Credit Memo", SalesHeader."Document Type"::"Return Order"]
- Source: AllObjects.txt:2989755
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Credit Memo - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((SalesHeader."No." <> '')) = True -> IF (CreateWhseShipment) = True -> IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = False
    - Unresolved incoming values: SalesHeader."Document Type"
  - Incoming path 2: IF ((SalesHeader."No." <> '')) = True -> IF (CreateWhseShipment) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = True -> IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = False
    - Unresolved incoming values: SalesHeader."Document Type"
  - Incoming path 3: IF ((SalesHeader."No." <> '')) = True -> IF (CreateWhseShipment) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::"Return Order") = True -> IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = False
    - Unresolved incoming values: SalesHeader."Document Type"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tblStocktake.FINDFIRST
- Source: AllObjects.txt:2989758
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((SalesHeader."No." <> '')) = True -> IF (CreateWhseShipment) = True -> IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = True
    - Unresolved incoming values: tblStocktake.FINDFIRST
  - Incoming path 2: IF ((SalesHeader."No." <> '')) = True -> IF (CreateWhseShipment) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = True -> IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = True
    - Unresolved incoming values: tblStocktake.FINDFIRST
  - Incoming path 3: IF ((SalesHeader."No." <> '')) = True -> IF (CreateWhseShipment) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::"Return Order") = True -> IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = True
    - Unresolved incoming values: tblStocktake.FINDFIRST
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group Code" <> '') OR (tblStocktake."Item No." <> ''))
- Source: AllObjects.txt:2989765
- Table field references:
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Item Category Code [Field 1, Text250]
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Product Group Code [Field 2, Text250]
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Item No. [Field 3, Text250]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((SalesHeader."No." <> '')) = True -> IF (CreateWhseShipment) = True -> IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = True -> IF (tblStocktake.FINDFIRST) = True
    - Unresolved incoming values: tblStocktake."Item Category Code", tblStocktake."Product Group Code", tblStocktake."Item No."
  - Incoming path 2: IF ((SalesHeader."No." <> '')) = True -> IF (CreateWhseShipment) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = True -> IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = True -> IF (tblStocktake.FINDFIRST) = True
    - Unresolved incoming values: tblStocktake."Item Category Code", tblStocktake."Product Group Code", tblStocktake."Item No."
  - Incoming path 3: IF (CreateWhseShipment) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::"Return Order") = True -> IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = True -> IF (tblStocktake.FINDFIRST) = True
    - Unresolved incoming values: tblStocktake."Item Category Code", tblStocktake."Product Group Code", tblStocktake."Item No."
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Category Code" <> '')
- Source: AllObjects.txt:2989767
- Table field references:
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Block Type [Field 11, Option]
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Item Category Code [Field 1, Text250]
- Option member: Block Type::Item Category - resolved; allowed values: Item, Product Group, Item Category
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((SalesHeader."No." <> '')) = True -> IF (CreateWhseShipment) = True -> IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (SalesLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group …) = True
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Item Category Code"
  - Incoming path 2: IF (CreateWhseShipment) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = True -> IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (SalesLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group …) = True
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Item Category Code"
  - Incoming path 3: IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::"Return Order") = True -> IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (SalesLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group …) = True
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Item Category Code"
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (tblStocktake."Block Type" = tblStocktake."Block Type"::"Product Group") AND (tblStocktake."Product Group Code" <> '')
- Source: AllObjects.txt:2989769
- Table field references:
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Block Type [Field 11, Option]
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Product Group Code [Field 2, Text250]
- Option member: Block Type::Product Group - resolved; allowed values: Item, Product Group, Item Category
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CreateWhseShipment) = True -> IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (SalesLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group …) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = False
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Product Group Code"
  - Incoming path 2: IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = True -> IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (SalesLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group …) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = False
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Product Group Code"
  - Incoming path 3: IF (SalesHeader."Document Type" = SalesHeader."Document Type"::"Return Order") = True -> IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (SalesLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group …) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = False
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Product Group Code"
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (tblStocktake."Block Type" = tblStocktake."Block Type"::Item) AND (tblStocktake."Item No." <> '')
- Source: AllObjects.txt:2989771
- Table field references:
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Block Type [Field 11, Option]
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Item No. [Field 3, Text250]
- Option member: Block Type::Item - resolved; allowed values: Item, Product Group, Item Category
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (SalesLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group …) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = False -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Product Group") AND (tblStocktake."Product…) = False
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Item No."
  - Incoming path 2: IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (SalesLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group …) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = False -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Product Group") AND (tblStocktake."Product…) = False
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Item No."
  - Incoming path 3: IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (SalesLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group …) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = False -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Product Group") AND (tblStocktake."Product…) = False
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Item No."
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine.FINDFIRST
- Source: AllObjects.txt:2989773
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CreateWhseShipment) = True -> IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (SalesLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group …) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = True
    - Unresolved incoming values: SalesLine.FINDFIRST
  - Incoming path 2: IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = True -> IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (SalesLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group …) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = True
    - Unresolved incoming values: SalesLine.FINDFIRST
  - Incoming path 3: IF (SalesHeader."Document Type" = SalesHeader."Document Type"::"Return Order") = True -> IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (SalesLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group …) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = True
    - Unresolved incoming values: SalesLine.FINDFIRST
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5063.ArchiveSalesDocument

IF condition: CONFIRM(            Text007,TRUE,SalesHeader."Document Type",            SalesHeader."No.")
- Source: AllObjects.txt:2856761
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
  - SalesHeader -> Table 36 (Sales Header).No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Text007, SalesHeader."Document Type", SalesHeader."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5700.GetUserKpcStatus

IF condition: (GetSalesFilter = SetRespCtrFilterUserKpc)
- Source: AllObjects.txt:2881458
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GetSalesFilter, SetRespCtrFilterUserKpc
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (GetUserKpcZone <> '')
- Source: AllObjects.txt:2881459
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((GetSalesFilter = SetRespCtrFilterUserKpc)) = True
    - Unresolved incoming values: GetUserKpcZone
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5700.GetUserKpcZone

IF condition: tKpcZone.FINDFIRST
- Source: AllObjects.txt:2881477
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: tKpcZone.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5752.CreateFromSalesOrder

IF condition: WhseShpmntConflict("Document Type","No.","Shipping Advice")
- Source: AllObjects.txt:2886774
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: gDoc_WHShipmentNo <> ''
- Source: AllObjects.txt:2886787
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseShpmntConflict("Document Type","No.","Shipping Advice")) = True
    - Unresolved incoming values: gDoc_WHShipmentNo
  - Incoming path 2: IF (WhseShpmntConflict("Document Type","No.","Shipping Advice")) = False
    - Unresolved incoming values: gDoc_WHShipmentNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhsShptHeader.FINDFIRST
- Source: AllObjects.txt:2886795
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseShpmntConflict("Document Type","No.","Shipping Advice")) = True -> IF (gDoc_WHShipmentNo <> '') = True
    - Unresolved incoming values: WhsShptHeader.FINDFIRST
  - Incoming path 2: IF (WhseShpmntConflict("Document Type","No.","Shipping Advice")) = False -> IF (gDoc_WHShipmentNo <> '') = True
    - Unresolved incoming values: WhsShptHeader.FINDFIRST
  - Incoming path 3: IF (WhseShpmntConflict("Document Type","No.","Shipping Advice")) = True -> IF (gDoc_WHShipmentNo <> '') = False
    - Unresolved incoming values: WhsShptHeader.FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.CalcInsentifTambahanLineAmt2

IF condition: SalesLine.FIND('-')
- Source: AllObjects.txt:2772322
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tipe = 2
- Source: AllObjects.txt:2772339
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine.FIND('-')) = True
    - Unresolved incoming values: tipe
  - Incoming path 2: IF (SalesLine.FIND('-')) = False
    - Unresolved incoming values: tipe
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.CalcSlsChrgLineAmt

IF condition: SalesLine.FIND('-')
- Source: AllObjects.txt:2772136
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine.Quantity <> 0
- Source: AllObjects.txt:2772143
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Quantity [Field 15, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine.FIND('-')) = True
    - Unresolved incoming values: SalesLine.Quantity
  - Incoming path 2: IF (SalesLine.FIND('-')) = False
    - Unresolved incoming values: SalesLine.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.UpdateSlsChrgRemLineAmt

IF condition: SlsLine.FIND('-')
- Source: AllObjects.txt:2772225
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 511.GetParameter

IF condition: UseExchRate OR NOT FAUsed
- Source: AllObjects.txt:3143753
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: UseExchRate, FAUsed
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 658.Setfilters

IF condition: TableId <> 0
- Source: AllObjects.txt:3161148
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TableId
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DocumentNo <> ''
- Source: AllObjects.txt:3161153
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TableId <> 0) = True
    - Unresolved incoming values: DocumentNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 6699.ShowDocument

IF condition: ToSalesHeader.FIND
- Source: AllObjects.txt:1712287
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToSalesHeader.FIND
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CONFIRM(Text001,TRUE,ToSalesHeader."Document Type",ToSalesHeader."No.")
- Source: AllObjects.txt:1712288
- Table field references:
  - ToSalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
  - ToSalesHeader -> Table 36 (Sales Header).No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ToSalesHeader.FIND) = True
    - Unresolved incoming values: Text001, ToSalesHeader."Document Type", ToSalesHeader."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 172.InsertSalesLines

IF condition: StdCustSalesCodes.RUNMODAL = ACTION::LookupOK
- Source: AllObjects.txt:49222
- Table field references:
  - StdCustSalesCodes.RUNMODAL: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: StdCustSalesCodes.RUNMODAL, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: StdCustSalesCode.FINDSET
- Source: AllObjects.txt:49224
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (StdCustSalesCodes.RUNMODAL = ACTION::LookupOK) = True
    - Unresolved incoming values: StdCustSalesCode.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 904.ShowAsmOrders

IF condition: FINDSET
- Source: AllObjects.txt:98208
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 1400.DetermineSalesSeriesNo

CASE condition: DocType
- Source: AllObjects.txt:2853617
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 1400.ForceShowNoSeriesForDocNo

IF condition: NOT NoSeriesRelationship.ISEMPTY
- Source: AllObjects.txt:2853669
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NoSeriesRelationship.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoSeries."Manual Nos." OR (NoSeries."Default Nos." = FALSE)
- Source: AllObjects.txt:2853672
- Table field references:
  - NoSeries -> Table 308 (No. Series).Manual Nos. [Field 4, Boolean]
  - NoSeries -> Table 308 (No. Series).Default Nos. [Field 3, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT NoSeriesRelationship.ISEMPTY) = True
    - Unresolved incoming values: NoSeries."Manual Nos.", NoSeries."Default Nos."
  - Incoming path 2: IF (NOT NoSeriesRelationship.ISEMPTY) = False
    - Unresolved incoming values: NoSeries."Manual Nos.", NoSeries."Default Nos."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 228.PrintReport

CASE condition: ReportUsage
- Source: AllObjects.txt:2784199
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 229.DoPrintSalesHeader

IF condition: SalesSetup."Calc. Inv. Discount"
- Source: AllObjects.txt:2784503
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Calc. Inv. Discount [Field 24, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesSetup."Calc. Inv. Discount"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SalesHeader."Document Type"
- Source: AllObjects.txt:2784512
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 414.CheckSO

IF condition: PAGE.RUNMODAL(PAGE::"Sales Order List",SalesHeader1)=ACTION::LookupOK
- Source: AllObjects.txt:2802544
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PAGE, SalesHeader1, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Flag
- Source: AllObjects.txt:2802551
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PAGE.RUNMODAL(PAGE::"Sales Order List",SalesHeader1)=ACTION::LookupOK) = True
    - Flag := TRUE (source line 2802545)
  - Incoming path 2: IF (PAGE.RUNMODAL(PAGE::"Sales Order List",SalesHeader1)=ACTION::LookupOK) = False
    - Unresolved incoming values: Flag
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 414.Reopen

IF condition: "Document Type" <> "Document Type"::Order
- Source: AllObjects.txt:2802366
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::Order,"Document Type"::"Return Order"]
- Source: AllObjects.txt:2802374
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Type" <> "Document Type"::Order) = True
  - Incoming path 2: IF ("Document Type" <> "Document Type"::Order) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 414.TestApprovalLimit

IF condition: UserSetup."Unlimited Sales Approval"
- Source: AllObjects.txt:2802492
- Table field references:
  - UserSetup -> Table 91 (User Setup).Unlimited Sales Approval [Field 14, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: UserSetup."Unlimited Sales Approval"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AppAmountLCY > UserSetup."Sales Amount Approval Limit"
- Source: AllObjects.txt:2802495
- Table field references:
  - UserSetup -> Table 91 (User Setup).Sales Amount Approval Limit [Field 12, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (UserSetup."Unlimited Sales Approval") = True
    - Unresolved incoming values: AppAmountLCY, UserSetup."Sales Amount Approval Limit"
  - Incoming path 2: IF (UserSetup."Unlimited Sales Approval") = False
    - Unresolved incoming values: AppAmountLCY, UserSetup."Sales Amount Approval Limit"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 427.CreateOutboxSalesDocTrans

CASE condition: "Document Type"
- Source: AllObjects.txt:2809718
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rejection
- Source: AllObjects.txt:2809731
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE "Document Type" IN ("Document Type"::Order)
    - Unresolved incoming values: Rejection
  - Incoming path 2: CASE "Document Type" IN ("Document Type"::Invoice)
    - Unresolved incoming values: Rejection
  - Incoming path 3: CASE "Document Type" IN ("Document Type"::"Credit Memo")
    - Unresolved incoming values: Rejection
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OutboxTransaction."Document Type" = OutboxTransaction."Document Type"::Order
- Source: AllObjects.txt:2809738
- Table field references:
  - OutboxTransaction -> Table 414 (IC Outbox Transaction).Document Type [Field 5, Option]
- Option member: Document Type::Order - resolved; allowed values: [, Payment, Invoice, Credit Memo, Refund, Order, Return Order]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE "Document Type" IN ("Document Type"::Order) -> IF (Rejection) = True
    - Unresolved incoming values: OutboxTransaction."Document Type"
  - Incoming path 2: CASE "Document Type" IN ("Document Type"::Invoice) -> IF (Rejection) = True
    - Unresolved incoming values: OutboxTransaction."Document Type"
  - Incoming path 3: CASE "Document Type" IN ("Document Type"::"Credit Memo") -> IF (Rejection) = True
    - Unresolved incoming values: OutboxTransaction."Document Type"
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ICOutBoxSalesHeader."Currency Code" = ''
- Source: AllObjects.txt:2809743
- Table field references:
  - ICOutBoxSalesHeader -> Table 426 (IC Outbox Sales Header).Currency Code [Field 32, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE "Document Type" IN ("Document Type"::Order) -> IF (Rejection) = True -> IF (OutboxTransaction."Document Type" = OutboxTransaction."Document Type"::Order) = True
    - Unresolved incoming values: ICOutBoxSalesHeader."Currency Code"
  - Incoming path 2: CASE "Document Type" IN ("Document Type"::Invoice) -> IF (Rejection) = True -> IF (OutboxTransaction."Document Type" = OutboxTransaction."Document Type"::Order) = True
    - Unresolved incoming values: ICOutBoxSalesHeader."Currency Code"
  - Incoming path 3: CASE "Document Type" IN ("Document Type"::"Credit Memo") -> IF (Rejection) = True -> IF (OutboxTransaction."Document Type" = OutboxTransaction."Document Type"::Order) = True
    - Unresolved incoming values: ICOutBoxSalesHeader."Currency Code"
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine.FIND('-')
- Source: AllObjects.txt:2809752
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE "Document Type" IN ("Document Type"::Order) -> IF (Rejection) = True -> IF (OutboxTransaction."Document Type" = OutboxTransaction."Document Type"::Order) = True -> IF (ICOutBoxSalesHeader."Currency Code" = '') = True
  - Incoming path 2: CASE "Document Type" IN ("Document Type"::Invoice) -> IF (Rejection) = True -> IF (OutboxTransaction."Document Type" = OutboxTransaction."Document Type"::Order) = True -> IF (ICOutBoxSalesHeader."Currency Code" = '') = True
  - Incoming path 3: CASE "Document Type" IN ("Document Type"::"Credit Memo") -> IF (Rejection) = True -> IF (OutboxTransaction."Document Type" = OutboxTransaction."Document Type"::Order) = True -> IF (ICOutBoxSalesHeader."Currency Code" = '') = True
  - 37 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SalesLine."Document Type"
- Source: AllObjects.txt:2809756
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine.Type = SalesLine.Type::" "
- Source: AllObjects.txt:2809770
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Type [Field 5, Option]
- Option member: Type:: - unverified; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE "Document Type" IN ("Document Type"::Order) -> IF (Rejection) = True -> IF (OutboxTransaction."Document Type" = OutboxTransaction."Document Type"::Order) = True -> IF (ICOutBoxSalesHeader."Currency Code" = '') = True -> IF (SalesLine.FIND('-')) = True -> CASE 
    - Unresolved incoming values: SalesLine.Type
  - Incoming path 2: CASE 
    - Unresolved incoming values: SalesLine.Type
  - Incoming path 3: CASE 
    - Unresolved incoming values: SalesLine.Type
  - 97 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: INSERT(TRUE)
- Source: AllObjects.txt:2809775
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
  - Incoming path 2: CASE  -> IF (SalesLine.Type = SalesLine.Type::" ") = True -> CASE 
  - Incoming path 3: CASE 
  - 97 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LinesCreated
- Source: AllObjects.txt:2809780
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - LinesCreated := TRUE (source line 2809776)
  - Incoming path 2: CASE 
    - LinesCreated := TRUE (source line 2809776)
  - Incoming path 3: CASE  -> IF (INSERT(TRUE)) = True -> CASE 
    - LinesCreated := TRUE (source line 2809776)
  - 97 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Post
- Source: AllObjects.txt:2809782
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (LinesCreated) = True
    - Unresolved incoming values: Post
  - Incoming path 2: CASE  -> IF (LinesCreated) = True
    - Unresolved incoming values: Post
  - Incoming path 3: CASE  -> IF (INSERT(TRUE)) = True -> CASE  -> IF (LinesCreated) = True
    - Unresolved incoming values: Post
  - 97 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.FindApproverSales

CASE condition: ApprovalTemplates."Approval Type"
- Source: AllObjects.txt:2814344
- Table field references:
  - ApprovalTemplates -> Table 464 (Approval Templates).Approval Type [Field 3, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Salesperson Code" = ''
- Source: AllObjects.txt:2814347
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Salesperson Code [Field 43, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser")
    - Unresolved incoming values: SalesHeader."Salesperson Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ApprovalTemplates."Limit Type"
- Source: AllObjects.txt:2814351
- Table field references:
  - ApprovalTemplates -> Table 464 (Approval Templates).Limit Type [Field 5, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup.FINDFIRST
- Source: AllObjects.txt:2814357
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (SalesHeader."Salesperson Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits")
    - Unresolved incoming values: UserSetup.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup."Unlimited Sales Approval" AND                      ((ApprovalAmountLCY > UserSetup."Sales Amount Approval Limit") OR                       (UserSetup."Sales Amount Approval Limit" = 0))
- Source: AllObjects.txt:2814366
- Table field references:
  - UserSetup -> Table 91 (User Setup).Unlimited Sales Approval [Field 14, Boolean]
  - UserSetup -> Table 91 (User Setup).Sales Amount Approval Limit [Field 12, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (SalesHeader."Salesperson Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits") -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: UserSetup."Unlimited Sales Approval", ApprovalAmountLCY, UserSetup."Sales Amount Approval Limit"
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (SalesHeader."Salesperson Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits") -> IF (NOT UserSetup.FINDFIRST) = False
    - Unresolved incoming values: UserSetup."Unlimited Sales Approval", ApprovalAmountLCY, UserSetup."Sales Amount Approval Limit"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddApproversTemp.FINDSET
- Source: AllObjects.txt:2814391
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (SalesHeader."Salesperson Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits") -> IF (NOT UserSetup.FINDFIRST) = True -> IF (NOT UserSetup."Unlimited Sales Approval" AND                      ((ApprovalAmountLCY > UserSetup."…) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (SalesHeader."Salesperson Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits") -> IF (NOT UserSetup.FINDFIRST) = False -> IF (NOT UserSetup."Unlimited Sales Approval" AND                      ((ApprovalAmountLCY > UserSetup."…) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - Incoming path 3: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (SalesHeader."Salesperson Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits") -> IF (NOT UserSetup.FINDFIRST) = True -> IF (NOT UserSetup."Unlimited Sales Approval" AND                      ((ApprovalAmountLCY > UserSetup."…) = False
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ApprovalTemplates."Additional Approvers"
- Source: AllObjects.txt:2814403
- Table field references:
  - ApprovalTemplates -> Table 464 (Approval Templates).Additional Approvers [Field 6, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (SalesHeader."Salesperson Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Credit Limits")
    - Unresolved incoming values: ApprovalTemplates."Additional Approvers"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)
- Source: AllObjects.txt:2814407
- Table field references:
  - Cust -> Table 18 (Customer).Credit Limit (LCY) [Field 20, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (SalesHeader."Salesperson Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Credit Limits") -> IF (NOT ApprovalTemplates."Additional Approvers") = True
    - Unresolved incoming values: AboveCreditLimitAmountLCY, Cust."Credit Limit (LCY)"
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (SalesHeader."Salesperson Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Credit Limits") -> IF (NOT ApprovalTemplates."Additional Approvers") = False
    - Unresolved incoming values: AboveCreditLimitAmountLCY, Cust."Credit Limit (LCY)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup.FINDFIRST
- Source: AllObjects.txt:2814415
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (SalesHeader."Salesperson Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Credit Limits") -> IF (NOT ApprovalTemplates."Additional Approvers") = True -> IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) = False
    - Unresolved incoming values: UserSetup.FINDFIRST
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (SalesHeader."Salesperson Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Credit Limits") -> IF (NOT ApprovalTemplates."Additional Approvers") = False -> IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) = False
    - Unresolved incoming values: UserSetup.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddApproversTemp.FINDSET
- Source: AllObjects.txt:2814424
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (SalesHeader."Salesperson Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Credit Limits") -> IF (NOT ApprovalTemplates."Additional Approvers") = True -> IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) = False -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (SalesHeader."Salesperson Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Credit Limits") -> IF (NOT ApprovalTemplates."Additional Approvers") = False -> IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) = False -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - Incoming path 3: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (SalesHeader."Salesperson Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Credit Limits") -> IF (NOT ApprovalTemplates."Additional Approvers") = True -> IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) = False -> IF (NOT UserSetup.FINDFIRST) = False
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup.FINDFIRST
- Source: AllObjects.txt:2814439
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (SalesHeader."Salesperson Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"No Limits")
    - Unresolved incoming values: UserSetup.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddApproversTemp.FINDSET
- Source: AllObjects.txt:2814450
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (SalesHeader."Salesperson Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"No Limits") -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (SalesHeader."Salesperson Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"No Limits") -> IF (NOT UserSetup.FINDFIRST) = False
    - Unresolved incoming values: AddApproversTemp.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ApprovalTemplates."Limit Type"
- Source: AllObjects.txt:2814461
- Table field references:
  - ApprovalTemplates -> Table 464 (Approval Templates).Limit Type [Field 5, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup.FINDFIRST
- Source: AllObjects.txt:2814466
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits")
    - Unresolved incoming values: UserSetup.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup."Unlimited Sales Approval" AND                    ((ApprovalAmountLCY > UserSetup."Sales Amount Approval Limit") OR                     (UserSetup."Sales Amount Approval Limit" = 0))
- Source: AllObjects.txt:2814472
- Table field references:
  - UserSetup -> Table 91 (User Setup).Unlimited Sales Approval [Field 14, Boolean]
  - UserSetup -> Table 91 (User Setup).Sales Amount Approval Limit [Field 12, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits") -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: UserSetup."Unlimited Sales Approval", ApprovalAmountLCY, UserSetup."Sales Amount Approval Limit"
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits") -> IF (NOT UserSetup.FINDFIRST) = False
    - Unresolved incoming values: UserSetup."Unlimited Sales Approval", ApprovalAmountLCY, UserSetup."Sales Amount Approval Limit"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup.FINDFIRST
- Source: AllObjects.txt:2814478
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits") -> IF (NOT UserSetup.FINDFIRST) = True -> IF (NOT UserSetup."Unlimited Sales Approval" AND                    ((ApprovalAmountLCY > UserSetup."Sa…) = True
    - Unresolved incoming values: UserSetup.FINDFIRST
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits") -> IF (NOT UserSetup.FINDFIRST) = False -> IF (NOT UserSetup."Unlimited Sales Approval" AND                    ((ApprovalAmountLCY > UserSetup."Sa…) = True
    - Unresolved incoming values: UserSetup.FINDFIRST
  - Incoming path 3: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits") -> IF (NOT UserSetup.FINDFIRST) = True -> IF (NOT UserSetup."Unlimited Sales Approval" AND                    ((ApprovalAmountLCY > UserSetup."Sa…) = False
    - Unresolved incoming values: UserSetup.FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddApproversTemp.FINDSET
- Source: AllObjects.txt:2814492
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits") -> IF (NOT UserSetup.FINDFIRST) = True -> IF (NOT UserSetup."Unlimited Sales Approval" AND                    ((ApprovalAmountLCY > UserSetup."Sa…) = True -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits") -> IF (NOT UserSetup.FINDFIRST) = False -> IF (NOT UserSetup."Unlimited Sales Approval" AND                    ((ApprovalAmountLCY > UserSetup."Sa…) = True -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - Incoming path 3: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits") -> IF (NOT UserSetup.FINDFIRST) = True -> IF (NOT UserSetup."Unlimited Sales Approval" AND                    ((ApprovalAmountLCY > UserSetup."Sa…) = False -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ApprovalTemplates."Additional Approvers"
- Source: AllObjects.txt:2814505
- Table field references:
  - ApprovalTemplates -> Table 464 (Approval Templates).Additional Approvers [Field 6, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Credit Limits")
    - Unresolved incoming values: ApprovalTemplates."Additional Approvers"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)
- Source: AllObjects.txt:2814509
- Table field references:
  - Cust -> Table 18 (Customer).Credit Limit (LCY) [Field 20, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Credit Limits") -> IF (NOT ApprovalTemplates."Additional Approvers") = True
    - Unresolved incoming values: AboveCreditLimitAmountLCY, Cust."Credit Limit (LCY)"
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Credit Limits") -> IF (NOT ApprovalTemplates."Additional Approvers") = False
    - Unresolved incoming values: AboveCreditLimitAmountLCY, Cust."Credit Limit (LCY)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup.FINDFIRST
- Source: AllObjects.txt:2814516
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Credit Limits") -> IF (NOT ApprovalTemplates."Additional Approvers") = True -> IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) = False
    - Unresolved incoming values: UserSetup.FINDFIRST
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Credit Limits") -> IF (NOT ApprovalTemplates."Additional Approvers") = False -> IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) = False
    - Unresolved incoming values: UserSetup.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddApproversTemp.FINDSET
- Source: AllObjects.txt:2814524
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Credit Limits") -> IF (NOT ApprovalTemplates."Additional Approvers") = True -> IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) = False -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Credit Limits") -> IF (NOT ApprovalTemplates."Additional Approvers") = False -> IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) = False -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - Incoming path 3: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Credit Limits") -> IF (NOT ApprovalTemplates."Additional Approvers") = True -> IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) = False -> IF (NOT UserSetup.FINDFIRST) = False
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup.FINDFIRST
- Source: AllObjects.txt:2814538
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"No Limits")
    - Unresolved incoming values: UserSetup.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApproverId = ''
- Source: AllObjects.txt:2814541
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"No Limits") -> IF (NOT UserSetup.FINDFIRST) = True
    - ApproverId := UserSetup."Approver ID" (source line 2814540)
      - Upstream UserSetup."Approver ID" has no tracked assignment on this path
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"No Limits") -> IF (NOT UserSetup.FINDFIRST) = False
    - ApproverId := UserSetup."Approver ID" (source line 2814540)
      - Upstream UserSetup."Approver ID" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsCreditLimits(ApprovalTemplates)
- Source: AllObjects.txt:2814553
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::" ")
    - Unresolved incoming values: ApprovalTemplates
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)
- Source: AllObjects.txt:2814554
- Table field references:
  - Cust -> Table 18 (Customer).Credit Limit (LCY) [Field 20, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::" ") -> IF (IsCreditLimits(ApprovalTemplates)) = True
    - AboveCreditLimitAmountLCY := CheckCreditLimit(SalesHeader) (source line 2814550)
      - Upstream SalesHeader has no tracked assignment on this path
    - Unresolved incoming values: Cust."Credit Limit (LCY)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IsCreditLimits(ApprovalTemplates) OR InsertEntries
- Source: AllObjects.txt:2814562
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::" ") -> IF (IsCreditLimits(ApprovalTemplates)) = True -> IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) = True
    - Unresolved incoming values: ApprovalTemplates, InsertEntries
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::" ") -> IF (IsCreditLimits(ApprovalTemplates)) = True -> IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) = False
    - InsertEntries := TRUE (source line 2814560)
    - Unresolved incoming values: ApprovalTemplates
  - Incoming path 3: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::" ") -> IF (IsCreditLimits(ApprovalTemplates)) = False
    - InsertEntries := FALSE (source line 2814551)
    - Unresolved incoming values: ApprovalTemplates
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddApproversTemp.FINDSET
- Source: AllObjects.txt:2814565
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::" ") -> IF (IsCreditLimits(ApprovalTemplates)) = True -> IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) = True -> IF (NOT IsCreditLimits(ApprovalTemplates) OR InsertEntries) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::" ") -> IF (IsCreditLimits(ApprovalTemplates)) = True -> IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) = False -> IF (NOT IsCreditLimits(ApprovalTemplates) OR InsertEntries) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - Incoming path 3: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::" ") -> IF (IsCreditLimits(ApprovalTemplates)) = False -> IF (NOT IsCreditLimits(ApprovalTemplates) OR InsertEntries) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.FinishApprovalEntrySales

IF condition: FINDSET(TRUE,FALSE)
- Source: AllObjects.txt:2815603
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IsOpenStatusSet
- Source: AllObjects.txt:2815609
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET(TRUE,FALSE)) = True
    - Unresolved incoming values: IsOpenStatusSet
  - Incoming path 2: IF (FINDSET(TRUE,FALSE)) = False
    - Unresolved incoming values: IsOpenStatusSet
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalSetup.Approvals
- Source: AllObjects.txt:2815613
- Table field references:
  - ApprovalSetup -> Table 452 (Approval Setup).Approvals [Field 6, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET(TRUE,FALSE)) = True -> IF (NOT IsOpenStatusSet) = True
    - Unresolved incoming values: ApprovalSetup.Approvals
  - Incoming path 2: IF (FINDSET(TRUE,FALSE)) = False -> IF (NOT IsOpenStatusSet) = True
    - Unresolved incoming values: ApprovalSetup.Approvals
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IsOpenStatusSet
- Source: AllObjects.txt:2815618
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET(TRUE,FALSE)) = True -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True
    - Unresolved incoming values: IsOpenStatusSet
  - Incoming path 2: IF (FINDSET(TRUE,FALSE)) = False -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True
    - Unresolved incoming values: IsOpenStatusSet
  - Incoming path 3: IF (FINDSET(TRUE,FALSE)) = True -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = False
    - IsOpenStatusSet := TRUE (source line 2815612)
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DocReleased
- Source: AllObjects.txt:2815622
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET(TRUE,FALSE)) = True -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True -> IF (NOT IsOpenStatusSet) = True
    - DocReleased := ApproveApprovalRequest(ApprovalEntry) (source line 2815621)
      - Upstream ApprovalEntry has no tracked assignment on this path
  - Incoming path 2: IF (FINDSET(TRUE,FALSE)) = False -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True -> IF (NOT IsOpenStatusSet) = True
    - DocReleased := ApproveApprovalRequest(ApprovalEntry) (source line 2815621)
      - Upstream ApprovalEntry has no tracked assignment on this path
  - Incoming path 3: IF (FINDSET(TRUE,FALSE)) = True -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = False -> IF (NOT IsOpenStatusSet) = True
    - DocReleased := ApproveApprovalRequest(ApprovalEntry) (source line 2815621)
      - Upstream ApprovalEntry has no tracked assignment on this path
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DocReleased
- Source: AllObjects.txt:2815626
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET(TRUE,FALSE)) = True -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True
    - DocReleased := ApproveApprovalRequest(ApprovalEntry) (source line 2815621)
      - Upstream ApprovalEntry has no tracked assignment on this path
  - Incoming path 2: IF (FINDSET(TRUE,FALSE)) = False -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True
    - DocReleased := ApproveApprovalRequest(ApprovalEntry) (source line 2815621)
      - Upstream ApprovalEntry has no tracked assignment on this path
  - Incoming path 3: IF (FINDSET(TRUE,FALSE)) = True -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = False -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True
    - DocReleased := ApproveApprovalRequest(ApprovalEntry) (source line 2815621)
      - Upstream ApprovalEntry has no tracked assignment on this path
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Document Type" = SalesHeader."Document Type"::Order
- Source: AllObjects.txt:2815628
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET(TRUE,FALSE)) = True -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True -> IF (DocReleased) = True
    - Unresolved incoming values: SalesHeader."Document Type"
  - Incoming path 2: IF (FINDSET(TRUE,FALSE)) = False -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True -> IF (DocReleased) = True
    - Unresolved incoming values: SalesHeader."Document Type"
  - Incoming path 3: IF (FINDSET(TRUE,FALSE)) = True -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = False -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True -> IF (DocReleased) = True
    - Unresolved incoming values: SalesHeader."Document Type"
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TestSalesPrepayment(SalesHeader)
- Source: AllObjects.txt:2815629
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True -> IF (DocReleased) = True -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = True
    - Unresolved incoming values: SalesHeader
  - Incoming path 2: IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True -> IF (DocReleased) = True -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = True
    - Unresolved incoming values: SalesHeader
  - Incoming path 3: IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = False -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True -> IF (DocReleased) = True -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = True
    - Unresolved incoming values: SalesHeader
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TestSalesPayment(SalesHeader)
- Source: AllObjects.txt:2815632
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ApprovalSetup.Approvals) = True -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True -> IF (DocReleased) = True -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = True -> IF (TestSalesPrepayment(SalesHeader)) = False
    - Unresolved incoming values: SalesHeader
  - Incoming path 2: IF (ApprovalSetup.Approvals) = True -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True -> IF (DocReleased) = True -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = True -> IF (TestSalesPrepayment(SalesHeader)) = False
    - Unresolved incoming values: SalesHeader
  - Incoming path 3: IF (ApprovalSetup.Approvals) = False -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True -> IF (DocReleased) = True -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = True -> IF (TestSalesPrepayment(SalesHeader)) = False
    - Unresolved incoming values: SalesHeader
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.PrePostApprovalCheckPurch

IF condition: NOT CheckApprPurchaseDocument(PurchaseHeader)
- Source: AllObjects.txt:2815071
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchaseHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (PurchaseHeader.Status IN [PurchaseHeader.Status::Released,PurchaseHeader.Status::"Pending Prepayment"])
- Source: AllObjects.txt:2815073
- Table field references:
  - PurchaseHeader.Status IN: unresolved (field_not_found)
  - PurchaseHeader -> Table 38 (Purchase Header).Status [Field 120, Option]
- Option member: Status::Released - resolved; allowed values: Open, Released, Pending Approval, Pending Prepaymen
- Option member: Status::Pending Prepayment - unverified; allowed values: Open, Released, Pending Approval, Pending Prepaymen
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckApprPurchaseDocument(PurchaseHeader)) = True
    - Unresolved incoming values: PurchaseHeader.Status IN, PurchaseHeader.Status
  - Incoming path 2: IF (NOT CheckApprPurchaseDocument(PurchaseHeader)) = False
    - Unresolved incoming values: PurchaseHeader.Status IN, PurchaseHeader.Status
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.PrePostApprovalCheckSales

IF condition: NOT CheckApprSalesDocument(SalesHeader)
- Source: AllObjects.txt:2815062
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (SalesHeader.Status IN [SalesHeader.Status::Released,SalesHeader.Status::"Pending Prepayment"])
- Source: AllObjects.txt:2815064
- Table field references:
  - SalesHeader.Status IN: unresolved (field_not_found)
  - SalesHeader -> Table 36 (Sales Header).Status [Field 120, Option]
- Option member: Status::Released - resolved; allowed values: Open, Released, Pending Approval, Pending Prepaymen
- Option member: Status::Pending Prepayment - unverified; allowed values: Open, Released, Pending Approval, Pending Prepaymen
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckApprSalesDocument(SalesHeader)) = True
    - Unresolved incoming values: SalesHeader.Status IN, SalesHeader.Status
  - Incoming path 2: IF (NOT CheckApprSalesDocument(SalesHeader)) = False
    - Unresolved incoming values: SalesHeader.Status IN, SalesHeader.Status
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.SalesLines

IF condition: SalesLines.FINDSET
- Source: AllObjects.txt:2814319
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLines.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.TestSetup

IF condition: NOT ApprovalSetup.GET
- Source: AllObjects.txt:2815509
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ApprovalSetup.GET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 440.SendSalesCancellationsMail

IF condition: MailCreated
- Source: AllObjects.txt:2815860
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: MailCreated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Recipient <> SenderAddress
- Source: AllObjects.txt:2815862
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (MailCreated) = True
    - Unresolved incoming values: Recipient, SenderAddress
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Recipient <> SenderAddress
- Source: AllObjects.txt:2815870
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (MailCreated) = False
    - Unresolved incoming values: Recipient, SenderAddress
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InSReadChar = '%'
- Source: AllObjects.txt:2815877
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MailCreated) = False -> IF (Recipient <> SenderAddress) = True
    - Unresolved incoming values: InSReadChar
  - Incoming path 2: IF (MailCreated) = False -> IF (Recipient <> SenderAddress) = False
    - Unresolved incoming values: InSReadChar
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InStreamTemplate.READTEXT(InSReadChar,1) <> 0
- Source: AllObjects.txt:2815880
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MailCreated) = False -> IF (Recipient <> SenderAddress) = True -> IF (InSReadChar = '%') = True
    - Unresolved incoming values: InSReadChar
  - Incoming path 2: IF (MailCreated) = False -> IF (Recipient <> SenderAddress) = False -> IF (InSReadChar = '%') = True
    - Unresolved incoming values: InSReadChar
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (InSReadChar >= '0') AND (InSReadChar <= '9')
- Source: AllObjects.txt:2815881
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MailCreated) = False -> IF (Recipient <> SenderAddress) = True -> IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True
    - Unresolved incoming values: InSReadChar
  - Incoming path 2: IF (MailCreated) = False -> IF (Recipient <> SenderAddress) = False -> IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True
    - Unresolved incoming values: InSReadChar
  - Incoming path 3: IF (MailCreated) = False -> IF (Recipient <> SenderAddress) = True -> IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = False
    - Unresolved incoming values: InSReadChar
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (InSReadChar >= '0') AND (InSReadChar <= '9')
- Source: AllObjects.txt:2815886
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MailCreated) = False -> IF (Recipient <> SenderAddress) = True -> IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True
    - Unresolved incoming values: InSReadChar
  - Incoming path 2: IF (MailCreated) = False -> IF (Recipient <> SenderAddress) = False -> IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True
    - Unresolved incoming values: InSReadChar
  - Incoming path 3: IF (MailCreated) = False -> IF (Recipient <> SenderAddress) = True -> IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = False -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True
    - Unresolved incoming values: InSReadChar
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: I = 500
- Source: AllObjects.txt:2815897
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MailCreated) = True -> IF (Recipient <> SenderAddress) = True
    - I := I + 1 (source line 2815896)
      - Depends on I assigned I + 1 at line 2815896
  - Incoming path 2: IF (MailCreated) = True -> IF (Recipient <> SenderAddress) = False
    - I := I + 1 (source line 2815896)
      - Depends on I assigned I + 1 at line 2815896
  - Incoming path 3: IF (MailCreated) = False -> IF (Recipient <> SenderAddress) = True -> IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True
    - I := I + 1 (source line 2815896)
      - Depends on I assigned I + 1 at line 2815896
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5063.StoreSalesDocument

IF condition: SalesLine.FINDSET
- Source: AllObjects.txt:2856805
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5700.GetSalesFilter2

IF condition: NOT HasGotSalesUserSetup
- Source: AllObjects.txt:2881337
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HasGotSalesUserSetup
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup.GET(UserCode) AND (UserCode <> '')
- Source: AllObjects.txt:2881341
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HasGotSalesUserSetup) = True
    - Unresolved incoming values: UserCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup."Sales Resp. Ctr. Filter" <> ''
- Source: AllObjects.txt:2881342
- Table field references:
  - UserSetup -> Table 91 (User Setup).Sales Resp. Ctr. Filter [Field 5700, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HasGotSalesUserSetup) = True -> IF (UserSetup.GET(UserCode) AND (UserCode <> '')) = True
    - Unresolved incoming values: UserSetup."Sales Resp. Ctr. Filter"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5752.CheckSalesHeader

IF condition: SalesLine.FINDSET
- Source: AllObjects.txt:2886885
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SalesLine2.ISEMPTY
- Source: AllObjects.txt:2886889
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine.FINDSET) = True
    - Unresolved incoming values: SalesLine2.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowError
- Source: AllObjects.txt:2886890
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine.FINDSET) = True -> IF (NOT SalesLine2.ISEMPTY) = True
    - Unresolved incoming values: ShowError
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: EqualItemVariant(CurrItemVariant,SalesLine."No.",SalesLine."Variant Code")
- Source: AllObjects.txt:2886900
- Table field references:
  - SalesLine -> Table 37 (Sales Line).No. [Field 6, Code20]
  - SalesLine -> Table 37 (Sales Line).Variant Code [Field 5402, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine.FINDSET) = True -> IF (NOT SalesLine2.ISEMPTY) = True -> IF (ShowError) = True
    - Unresolved incoming values: CurrItemVariant, SalesLine."No.", SalesLine."Variant Code"
  - Incoming path 2: IF (SalesLine.FINDSET) = True -> IF (NOT SalesLine2.ISEMPTY) = True -> IF (ShowError) = False
    - Unresolved incoming values: CurrItemVariant, SalesLine."No.", SalesLine."Variant Code"
  - Incoming path 3: IF (SalesLine.FINDSET) = True -> IF (NOT SalesLine2.ISEMPTY) = False
    - Unresolved incoming values: CurrItemVariant, SalesLine."No.", SalesLine."Variant Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CheckAvailability(                    CurrItemVariant,QtyOutstandingBase,SalesLine."Location Code",                    SalesOrder.CAPTION,DATABASE::"Sales Line","Document Type","No.",ShowError)
- Source: AllObjects.txt:2886903
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Location Code [Field 7, Code10]
  - SalesOrder.CAPTION: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine.FINDSET) = True -> IF (NOT SalesLine2.ISEMPTY) = True -> IF (ShowError) = True -> IF (EqualItemVariant(CurrItemVariant,SalesLine."No.",SalesLine."Variant Code")) = False
    - Unresolved incoming values: CurrItemVariant, QtyOutstandingBase, SalesLine."Location Code", SalesOrder.CAPTION, DATABASE, ShowError
  - Incoming path 2: IF (SalesLine.FINDSET) = True -> IF (NOT SalesLine2.ISEMPTY) = True -> IF (ShowError) = False -> IF (EqualItemVariant(CurrItemVariant,SalesLine."No.",SalesLine."Variant Code")) = False
    - Unresolved incoming values: CurrItemVariant, QtyOutstandingBase, SalesLine."Location Code", SalesOrder.CAPTION, DATABASE, ShowError
  - Incoming path 3: IF (SalesLine.FINDSET) = True -> IF (NOT SalesLine2.ISEMPTY) = False -> IF (EqualItemVariant(CurrItemVariant,SalesLine."No.",SalesLine."Variant Code")) = False
    - Unresolved incoming values: CurrItemVariant, QtyOutstandingBase, SalesLine."Location Code", SalesOrder.CAPTION, DATABASE, ShowError
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RecordNo = TotalNoOfRecords
- Source: AllObjects.txt:2886911
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine.FINDSET) = True -> IF (NOT SalesLine2.ISEMPTY) = True -> IF (ShowError) = True -> IF (EqualItemVariant(CurrItemVariant,SalesLine."No.",SalesLine."Variant Code")) = True
    - TotalNoOfRecords := SalesLine.COUNT (source line 2886897)
      - Upstream SalesLine.COUNT has no tracked assignment on this path
    - Unresolved incoming values: RecordNo
  - Incoming path 2: IF (SalesLine.FINDSET) = True -> IF (NOT SalesLine2.ISEMPTY) = True -> IF (ShowError) = False -> IF (EqualItemVariant(CurrItemVariant,SalesLine."No.",SalesLine."Variant Code")) = True
    - TotalNoOfRecords := SalesLine.COUNT (source line 2886897)
      - Upstream SalesLine.COUNT has no tracked assignment on this path
    - Unresolved incoming values: RecordNo
  - Incoming path 3: IF (SalesLine.FINDSET) = True -> IF (NOT SalesLine2.ISEMPTY) = False -> IF (EqualItemVariant(CurrItemVariant,SalesLine."No.",SalesLine."Variant Code")) = True
    - TotalNoOfRecords := SalesLine.COUNT (source line 2886897)
      - Upstream SalesLine.COUNT has no tracked assignment on this path
    - Unresolved incoming values: RecordNo
  - 6 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CheckAvailability(                    CurrItemVariant,QtyOutstandingBase,SalesLine."Location Code",                    SalesOrder.CAPTION,DATABASE::"Sales Line","Document Type","No.",ShowError)
- Source: AllObjects.txt:2886912
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Location Code [Field 7, Code10]
  - SalesOrder.CAPTION: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine.FINDSET) = True -> IF (NOT SalesLine2.ISEMPTY) = True -> IF (ShowError) = True -> IF (EqualItemVariant(CurrItemVariant,SalesLine."No.",SalesLine."Variant Code")) = True -> IF (RecordNo = TotalNoOfRecords) = True
    - Unresolved incoming values: CurrItemVariant, QtyOutstandingBase, SalesLine."Location Code", SalesOrder.CAPTION, DATABASE, ShowError
  - Incoming path 2: IF (SalesLine.FINDSET) = True -> IF (NOT SalesLine2.ISEMPTY) = True -> IF (ShowError) = False -> IF (EqualItemVariant(CurrItemVariant,SalesLine."No.",SalesLine."Variant Code")) = True -> IF (RecordNo = TotalNoOfRecords) = True
    - Unresolved incoming values: CurrItemVariant, QtyOutstandingBase, SalesLine."Location Code", SalesOrder.CAPTION, DATABASE, ShowError
  - Incoming path 3: IF (SalesLine.FINDSET) = True -> IF (NOT SalesLine2.ISEMPTY) = False -> IF (EqualItemVariant(CurrItemVariant,SalesLine."No.",SalesLine."Variant Code")) = True -> IF (RecordNo = TotalNoOfRecords) = True
    - Unresolved incoming values: CurrItemVariant, QtyOutstandingBase, SalesLine."Location Code", SalesOrder.CAPTION, DATABASE, ShowError
  - 6 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5752.GetRequireShipRqst

IF condition: WhseRqst.FINDSET
- Source: AllObjects.txt:2887043
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseRqst.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LocationCode <> ''
- Source: AllObjects.txt:2887048
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (WhseRqst.FINDSET) = True
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5752.OpenWarehouseShipmentPage

IF condition: WarehouseRequest.FINDFIRST
- Source: AllObjects.txt:2887023
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WarehouseRequest.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: gRec_WSH.GET(WarehouseShipmentHeader."No.")
- Source: AllObjects.txt:2887030
- Table field references:
  - WarehouseShipmentHeader -> Table 7320 (Warehouse Shipment Header).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (WarehouseRequest.FINDFIRST) = True
    - Unresolved incoming values: WarehouseShipmentHeader."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 172.ApplyStdCodesToSalesLines

IF condition: SalesHeader."Currency Code" = ''
- Source: AllObjects.txt:49239
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Currency Code [Field 32, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Prices Including VAT"
- Source: AllObjects.txt:49253
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" = '') = True
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - Incoming path 2: IF (SalesHeader."Currency Code" = '') = False
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: StdSalesLine.FIND('-')
- Source: AllObjects.txt:49259
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" = '') = True -> IF (SalesHeader."Prices Including VAT") = True
  - Incoming path 2: IF (SalesHeader."Currency Code" = '') = False -> IF (SalesHeader."Prices Including VAT") = True
  - Incoming path 3: IF (SalesHeader."Currency Code" = '') = True -> IF (SalesHeader."Prices Including VAT") = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: StdSalesLine.Type = StdSalesLine.Type::" "
- Source: AllObjects.txt:49264
- Table field references:
  - StdSalesLine -> Table 171 (Standard Sales Line).Type [Field 3, Option]
- Option member: Type:: - unverified; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" = '') = True -> IF (SalesHeader."Prices Including VAT") = True -> IF (StdSalesLine.FIND('-')) = True
    - Unresolved incoming values: StdSalesLine.Type
  - Incoming path 2: IF (SalesHeader."Currency Code" = '') = False -> IF (SalesHeader."Prices Including VAT") = True -> IF (StdSalesLine.FIND('-')) = True
    - Unresolved incoming values: StdSalesLine.Type
  - Incoming path 3: IF (SalesHeader."Currency Code" = '') = True -> IF (SalesHeader."Prices Including VAT") = False -> IF (StdSalesLine.FIND('-')) = True
    - Unresolved incoming values: StdSalesLine.Type
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT StdSalesLine.EmptyLine
- Source: AllObjects.txt:49268
- Table field references:
  - StdSalesLine.EmptyLine: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" = '') = True -> IF (SalesHeader."Prices Including VAT") = True -> IF (StdSalesLine.FIND('-')) = True -> IF (StdSalesLine.Type = StdSalesLine.Type::" ") = False
    - Unresolved incoming values: StdSalesLine.EmptyLine
  - Incoming path 2: IF (SalesHeader."Currency Code" = '') = False -> IF (SalesHeader."Prices Including VAT") = True -> IF (StdSalesLine.FIND('-')) = True -> IF (StdSalesLine.Type = StdSalesLine.Type::" ") = False
    - Unresolved incoming values: StdSalesLine.EmptyLine
  - Incoming path 3: IF (SalesHeader."Currency Code" = '') = True -> IF (SalesHeader."Prices Including VAT") = False -> IF (StdSalesLine.FIND('-')) = True -> IF (StdSalesLine.Type = StdSalesLine.Type::" ") = False
    - Unresolved incoming values: StdSalesLine.EmptyLine
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: StdSalesLine."Variant Code" <> ''
- Source: AllObjects.txt:49271
- Table field references:
  - StdSalesLine -> Table 171 (Standard Sales Line).Variant Code [Field 11, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" = '') = True -> IF (SalesHeader."Prices Including VAT") = True -> IF (StdSalesLine.FIND('-')) = True -> IF (StdSalesLine.Type = StdSalesLine.Type::" ") = False -> IF (NOT StdSalesLine.EmptyLine) = True
    - Unresolved incoming values: StdSalesLine."Variant Code"
  - Incoming path 2: IF (SalesHeader."Currency Code" = '') = False -> IF (SalesHeader."Prices Including VAT") = True -> IF (StdSalesLine.FIND('-')) = True -> IF (StdSalesLine.Type = StdSalesLine.Type::" ") = False -> IF (NOT StdSalesLine.EmptyLine) = True
    - Unresolved incoming values: StdSalesLine."Variant Code"
  - Incoming path 3: IF (SalesHeader."Currency Code" = '') = True -> IF (SalesHeader."Prices Including VAT") = False -> IF (StdSalesLine.FIND('-')) = True -> IF (StdSalesLine.Type = StdSalesLine.Type::" ") = False -> IF (NOT StdSalesLine.EmptyLine) = True
    - Unresolved incoming values: StdSalesLine."Variant Code"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: StdSalesLine."Unit of Measure Code" <> ''
- Source: AllObjects.txt:49274
- Table field references:
  - StdSalesLine -> Table 171 (Standard Sales Line).Unit of Measure Code [Field 8, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" = '') = True -> IF (SalesHeader."Prices Including VAT") = True -> IF (StdSalesLine.FIND('-')) = True -> IF (StdSalesLine.Type = StdSalesLine.Type::" ") = False -> IF (NOT StdSalesLine.EmptyLine) = True -> IF (StdSalesLine."Variant Code" <> '') = True
    - Unresolved incoming values: StdSalesLine."Unit of Measure Code"
  - Incoming path 2: IF (SalesHeader."Currency Code" = '') = False -> IF (SalesHeader."Prices Including VAT") = True -> IF (StdSalesLine.FIND('-')) = True -> IF (StdSalesLine.Type = StdSalesLine.Type::" ") = False -> IF (NOT StdSalesLine.EmptyLine) = True -> IF (StdSalesLine."Variant Code" <> '') = True
    - Unresolved incoming values: StdSalesLine."Unit of Measure Code"
  - Incoming path 3: IF (SalesHeader."Currency Code" = '') = True -> IF (SalesHeader."Prices Including VAT") = False -> IF (StdSalesLine.FIND('-')) = True -> IF (StdSalesLine.Type = StdSalesLine.Type::" ") = False -> IF (NOT StdSalesLine.EmptyLine) = True -> IF (StdSalesLine."Variant Code" <> '') = True
    - Unresolved incoming values: StdSalesLine."Unit of Measure Code"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (StdSalesLine.Type = StdSalesLine.Type::"G/L Account") OR                  (StdSalesLine.Type = StdSalesLine.Type::"Charge (Item)")
- Source: AllObjects.txt:49277
- Table field references:
  - StdSalesLine -> Table 171 (Standard Sales Line).Type [Field 3, Option]
- Option member: Type::G/L Account - resolved; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Option member: Type::Charge (Item) - unverified; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Prices Including VAT") = True -> IF (StdSalesLine.FIND('-')) = True -> IF (StdSalesLine.Type = StdSalesLine.Type::" ") = False -> IF (NOT StdSalesLine.EmptyLine) = True -> IF (StdSalesLine."Variant Code" <> '') = True -> IF (StdSalesLine."Unit of Measure Code" <> '') = True
    - Unresolved incoming values: StdSalesLine.Type
  - Incoming path 2: IF (SalesHeader."Prices Including VAT") = True -> IF (StdSalesLine.FIND('-')) = True -> IF (StdSalesLine.Type = StdSalesLine.Type::" ") = False -> IF (NOT StdSalesLine.EmptyLine) = True -> IF (StdSalesLine."Variant Code" <> '') = True -> IF (StdSalesLine."Unit of Measure Code" <> '') = True
    - Unresolved incoming values: StdSalesLine.Type
  - Incoming path 3: IF (SalesHeader."Prices Including VAT") = False -> IF (StdSalesLine.FIND('-')) = True -> IF (StdSalesLine.Type = StdSalesLine.Type::" ") = False -> IF (NOT StdSalesLine.EmptyLine) = True -> IF (StdSalesLine."Variant Code" <> '') = True -> IF (StdSalesLine."Unit of Measure Code" <> '') = True
    - Unresolved incoming values: StdSalesLine.Type
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: StdSalesLine.InsertLine
- Source: AllObjects.txt:49291
- Table field references:
  - StdSalesLine.InsertLine: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" = '') = True -> IF (SalesHeader."Prices Including VAT") = True -> IF (StdSalesLine.FIND('-')) = True -> IF (StdSalesLine.Type = StdSalesLine.Type::" ") = True
    - Unresolved incoming values: StdSalesLine.InsertLine
  - Incoming path 2: IF (SalesHeader."Currency Code" = '') = False -> IF (SalesHeader."Prices Including VAT") = True -> IF (StdSalesLine.FIND('-')) = True -> IF (StdSalesLine.Type = StdSalesLine.Type::" ") = True
    - Unresolved incoming values: StdSalesLine.InsertLine
  - Incoming path 3: IF (SalesHeader."Currency Code" = '') = True -> IF (SalesHeader."Prices Including VAT") = False -> IF (StdSalesLine.FIND('-')) = True -> IF (StdSalesLine.Type = StdSalesLine.Type::" ") = True
    - Unresolved incoming values: StdSalesLine.InsertLine
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 1003 — Job Planning Line | READ | 3 | 0 |
| Table 110 — Sales Shipment Header | READ | 14 | 1 |
| Table 111 — Sales Shipment Line | READ | 26 | 0 |
| Table 112 — Sales Invoice Header | READ | 21 | 1 |
| Table 113 — Sales Invoice Line | READ | 23 | 1 |
| Table 114 — Sales Cr.Memo Header | READ | 11 | 1 |
| Table 115 — Sales Cr.Memo Line | READ | 23 | 1 |
| Table 120 — Purch. Rcpt. Header | READ | 2 | 0 |
| Table 121 — Purch. Rcpt. Line | READ | 2 | 0 |
| Table 122 — Purch. Inv. Header | READ | 7 | 0 |
| Table 123 — Purch. Inv. Line | READ | 3 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | READ | 2 | 0 |
| Table 125 — Purch. Cr. Memo Line | READ | 3 | 0 |
| Table 13 — Salesperson/Purchaser | READ | 6 | 1 |
| Table 14 — Location | READ | 2 | 0 |
| Table 15 — G/L Account | READ | 6 | 1 |
| Table 156 — Resource | READ | 2 | 1 |
| Table 167 — Job | READ | 1 | 0 |
| Table 17 — G/L Entry | READ | 13 | 1 |
| Table 170 — Standard Sales Code | READ | 2 | 0 |
| Table 171 — Standard Sales Line | READ | 3 | 0 |
| Table 172 — Standard Customer Sales Code | READ | 3 | 0 |
| Table 18 — Customer | READ | 55 | 1 |
| Table 19 — Cust. Invoice Disc. | READ | 2 | 0 |
| Table 2000000120 — User | READ | 2 | 0 |
| Table 206 — Res. Journal Template | READ | 2 | 0 |
| Table 207 — Res. Journal Line | READ | 2 | 0 |
| Table 209 — Job Journal Template | READ | 2 | 0 |
| Table 21 — Cust. Ledger Entry | READ | 27 | 0 |
| Table 210 — Job Journal Line | READ | 2 | 0 |
| Table 222 — Ship-to Address | READ | 1 | 0 |
| Table 225 — Post Code | READ | 2 | 1 |
| Table 23 — Vendor | READ | 6 | 0 |
| Table 230 — Source Code | READ | 1 | 0 |
| Table 232 — Gen. Journal Batch | READ | 1 | 0 |
| Table 233 — Item Journal Batch | READ | 1 | 0 |
| Table 236 — Res. Journal Batch | READ | 1 | 0 |
| Table 237 — Job Journal Batch | READ | 1 | 0 |
| Table 242 — Source Code Setup | READ | 4 | 0 |
| Table 246 — Requisition Line | READ | 1 | 0 |
| Table 25 — Vendor Ledger Entry | READ | 21 | 0 |
| Table 252 — General Posting Setup | READ | 3 | 0 |
| Table 255 — VAT Statement Template | READ | 2 | 0 |
| Table 256 — VAT Statement Line | READ | 2 | 0 |
| Table 257 — VAT Statement Name | READ | 1 | 0 |
| Table 261 — Intrastat Jnl. Template | READ | 1 | 0 |
| Table 263 — Intrastat Jnl. Line | READ | 3 | 0 |
| Table 27 — Item | READ | 38 | 1 |
| Table 273 — Bank Acc. Reconciliation | READ | 1 | 0 |
| Table 275 — Bank Account Statement | READ | 1 | 0 |
| Table 289 — Payment Method | READ | 1 | 0 |
| Table 290 — VAT Amount Line | READ | 2 | 0 |
| Table 3 — Payment Terms | READ | 3 | 0 |
| Table 308 — No. Series | READ | 7 | 1 |
| Table 309 — No. Series Line | READ | 11 | 1 |
| Table 310 — No. Series Relationship | READ | 2 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 26 | 1 |
| Table 312 — Purchases & Payables Setup | READ | 6 | 0 |
| Table 313 — Inventory Setup | READ | 2 | 0 |
| Table 32 — Item Ledger Entry | READ | 53 | 1 |
| Table 323 — VAT Business Posting Group | READ | 2 | 1 |
| Table 325 — VAT Posting Setup | READ | 4 | 1 |
| Table 330 — Currency Exchange Rate | READ | 6 | 1 |
| Table 336 — Tracking Specification | READ | 5 | 0 |
| Table 337 — Reservation Entry | READ | 71 | 0 |
| Table 339 — Item Application Entry | READ | 4 | 0 |
| Table 349 — Dimension Value | READ | 4 | 1 |
| Table 36 — Sales Header | READ | 104 | 1 |
| Table 37 — Sales Line | READ | 534 | 1 |
| Table 38 — Purchase Header | READ | 21 | 0 |
| Table 39 — Purchase Line | READ | 69 | 1 |
| Table 4 — Currency | READ | 8 | 0 |
| Table 409 — SMTP Mail Setup | READ | 1 | 1 |
| Table 410 — IC G/L Account | READ | 2 | 0 |
| Table 413 — IC Partner | READ | 24 | 0 |
| Table 415 — IC Outbox Jnl. Line | READ | 3 | 0 |
| Table 417 — Handled IC Outbox Jnl. Line | READ | 4 | 0 |
| Table 418 — IC Inbox Transaction | READ | 1 | 0 |
| Table 419 — IC Inbox Jnl. Line | READ | 5 | 0 |
| Table 420 — Handled IC Inbox Trans. | READ | 4 | 0 |
| Table 421 — Handled IC Inbox Jnl. Line | READ | 4 | 0 |
| Table 423 — IC Inbox/Outbox Jnl. Line Dim. | READ | 23 | 0 |
| Table 424 — IC Comment Line | READ | 16 | 0 |
| Table 426 — IC Outbox Sales Header | READ | 3 | 0 |
| Table 427 — IC Outbox Sales Line | READ | 5 | 0 |
| Table 428 — IC Outbox Purchase Header | READ | 3 | 0 |
| Table 429 — IC Outbox Purchase Line | READ | 5 | 0 |
| Table 43 — Purch. Comment Line | READ | 8 | 0 |
| Table 430 — Handled IC Outbox Sales Header | READ | 1 | 0 |
| Table 431 — Handled IC Outbox Sales Line | READ | 5 | 0 |
| Table 432 — Handled IC Outbox Purch. Hdr | READ | 1 | 0 |
| Table 433 — Handled IC Outbox Purch. Line | READ | 5 | 0 |
| Table 434 — IC Inbox Sales Header | READ | 1 | 0 |
| Table 435 — IC Inbox Sales Line | READ | 5 | 0 |
| Table 436 — IC Inbox Purchase Header | READ | 1 | 0 |
| Table 437 — IC Inbox Purchase Line | READ | 5 | 0 |
| Table 438 — Handled IC Inbox Sales Header | READ | 1 | 0 |
| Table 439 — Handled IC Inbox Sales Line | READ | 5 | 0 |
| Table 44 — Sales Comment Line | READ | 15 | 0 |
| Table 440 — Handled IC Inbox Purch. Header | READ | 1 | 0 |
| Table 441 — Handled IC Inbox Purch. Line | READ | 5 | 0 |
| Table 442 — IC Document Dimension | READ | 48 | 0 |
| Table 452 — Approval Setup | READ | 15 | 0 |
| Table 453 — Approval Code | READ | 3 | 0 |
| Table 454 — Approval Entry | READ | 70 | 0 |
| Table 455 — Approval Comment Line | READ | 30 | 0 |
| Table 456 — Posted Approval Entry | READ | 3 | 0 |
| Table 457 — Posted Approval Comment Line | READ | 3 | 0 |
| Table 461 — Prepayment Inv. Line Buffer | READ | 12 | 0 |
| Table 464 — Approval Templates | READ | 29 | 0 |
| Table 465 — Additional Approvers | READ | 7 | 0 |
| Table 480 — Dimension Set Entry | READ | 12 | 1 |
| Table 50002 — Stamp Duty Setup | READ | 3 | 1 |
| Table 50004 — Proforma Inv. Line | READ | 10 | 1 |
| Table 50010 — External Document Line | READ | 5 | 1 |
| Table 50016 — Sales Item Customer Register | READ | 1 | 1 |
| Table 50022 — KPC Zone | READ | 4 | 1 |
| Table 50031 — Penerimaan Barang Header | READ | 2 | 1 |
| Table 50063 — Setting Blocked Stocktake | READ | 22 | 1 |
| Table 5092 — Opportunity | READ | 5 | 0 |
| Table 5093 — Opportunity Entry | READ | 4 | 0 |
| Table 5107 — Sales Header Archive | READ | 13 | 0 |
| Table 5108 — Sales Line Archive | READ | 6 | 0 |
| Table 5109 — Purchase Header Archive | READ | 13 | 0 |
| Table 5126 — Sales Comment Line Archive | READ | 6 | 0 |
| Table 5401 — Item Variant | READ | 1 | 0 |
| Table 5404 — Item Unit of Measure | READ | 1 | 0 |
| Table 5405 — Production Order | READ | 1 | 0 |
| Table 5406 — Prod. Order Line | READ | 1 | 0 |
| Table 5600 — Fixed Asset | READ | 1 | 0 |
| Table 5611 — Depreciation Book | READ | 1 | 0 |
| Table 5619 — FA Journal Template | READ | 2 | 0 |
| Table 5620 — FA Journal Batch | READ | 1 | 0 |
| Table 5621 — FA Journal Line | READ | 2 | 0 |
| Table 5633 — Insurance Journal Template | READ | 2 | 0 |
| Table 5634 — Insurance Journal Batch | READ | 1 | 0 |
| Table 5635 — Insurance Journal Line | READ | 2 | 0 |
| Table 5700 — Stockkeeping Unit | READ | 1 | 0 |
| Table 5714 — Responsibility Center | READ | 3 | 1 |
| Table 5717 — Item Cross Reference | READ | 17 | 0 |
| Table 5740 — Transfer Header | READ | 3 | 1 |
| Table 5741 — Transfer Line | READ | 27 | 1 |
| Table 5746 — Transfer Receipt Header | READ | 1 | 1 |
| Table 5747 — Transfer Receipt Line | READ | 7 | 1 |
| Table 5765 — Warehouse Request | READ | 29 | 0 |
| Table 5767 — Warehouse Activity Line | READ | 8 | 0 |
| Table 5769 — Warehouse Setup | READ | 1 | 0 |
| Table 5770 — Warehouse Comment Line | READ | 5 | 1 |
| Table 5771 — Warehouse Source Filter | READ | 1 | 0 |
| Table 5802 — Value Entry | READ | 18 | 1 |
| Table 5805 — Item Charge Assignment (Purch) | READ | 6 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | READ | 36 | 0 |
| Table 5814 — Inventory Period | READ | 1 | 0 |
| Table 5830 — Availability Calc. Overview | READ | 12 | 0 |
| Table 5900 — Service Header | READ | 5 | 0 |
| Table 5902 — Service Line | READ | 6 | 0 |
| Table 5940 — Service Item | READ | 1 | 0 |
| Table 5941 — Service Item Component | READ | 1 | 0 |
| Table 5964 — Service Contract Line | READ | 12 | 0 |
| Table 5965 — Service Contract Header | READ | 1 | 0 |
| Table 6502 — Item Tracking Code | READ | 2 | 0 |
| Table 6507 — Item Entry Relation | READ | 2 | 0 |
| Table 6650 — Return Shipment Header | READ | 2 | 0 |
| Table 6651 — Return Shipment Line | READ | 2 | 0 |
| Table 6660 — Return Receipt Header | READ | 7 | 0 |
| Table 6661 — Return Receipt Line | READ | 20 | 0 |
| Table 7301 — Warehouse Employee | READ | 3 | 1 |
| Table 7309 — Warehouse Journal Template | READ | 2 | 0 |
| Table 7310 — Warehouse Journal Batch | READ | 1 | 0 |
| Table 7311 — Warehouse Journal Line | READ | 2 | 0 |
| Table 7316 — Warehouse Receipt Header | READ | 2 | 0 |
| Table 7317 — Warehouse Receipt Line | READ | 18 | 1 |
| Table 7320 — Warehouse Shipment Header | READ | 8 | 1 |
| Table 7321 — Warehouse Shipment Line | READ | 14 | 0 |
| Table 7325 — Whse. Pick Request | READ | 4 | 0 |
| Table 7327 — Whse. Worksheet Name | READ | 1 | 0 |
| Table 7601 — Base Calendar Change | READ | 4 | 1 |
| Table 77 — Report Selections | READ | 66 | 0 |
| Table 79 — Company Information | READ | 5 | 1 |
| Table 80 — Gen. Journal Template | READ | 2 | 0 |
| Table 81 — Gen. Journal Line | READ | 2 | 0 |
| Table 82 — Item Journal Template | READ | 2 | 0 |
| Table 83 — Item Journal Line | READ | 2 | 0 |
| Table 90 — BOM Component | READ | 4 | 0 |
| Table 900 — Assembly Header | READ | 8 | 0 |
| Table 901 — Assembly Line | READ | 34 | 0 |
| Table 904 — Assemble-to-Order Link | READ | 1 | 0 |
| Table 906 — Assembly Comment Line | READ | 4 | 0 |
| Table 91 — User Setup | READ | 69 | 1 |
| Table 911 — Posted Assembly Line | READ | 7 | 0 |
| Table 914 — Posted Assemble-to-Order Link | READ | 1 | 0 |
| Table 92 — Customer Posting Group | READ | 11 | 1 |
| Table 93 — Vendor Posting Group | READ | 1 | 0 |
| Table 98 — General Ledger Setup | READ | 11 | 1 |
| Table 99 — Item Vendor | READ | 4 | 0 |
| Table 1003 — Job Planning Line | REF | 1 | 0 |
| Table 110 — Sales Shipment Header | REF | 1 | 0 |
| Table 111 — Sales Shipment Line | REF | 1 | 0 |
| Table 112 — Sales Invoice Header | REF | 3 | 0 |
| Table 113 — Sales Invoice Line | REF | 3 | 0 |
| Table 114 — Sales Cr.Memo Header | REF | 3 | 0 |
| Table 115 — Sales Cr.Memo Line | REF | 2 | 0 |
| Table 120 — Purch. Rcpt. Header | REF | 1 | 0 |
| Table 121 — Purch. Rcpt. Line | REF | 1 | 0 |
| Table 13 — Salesperson/Purchaser | REF | 4 | 0 |
| Table 15 — G/L Account | REF | 1 | 0 |
| Table 167 — Job | REF | 4 | 0 |
| Table 18 — Customer | REF | 4 | 0 |
| Table 23 — Vendor | REF | 1 | 0 |
| Table 246 — Requisition Line | REF | 1 | 0 |
| Table 32 — Item Ledger Entry | REF | 2 | 0 |
| Table 36 — Sales Header | REF | 19 | 0 |
| Table 37 — Sales Line | REF | 27 | 0 |
| Table 38 — Purchase Header | REF | 11 | 0 |
| Table 39 — Purchase Line | REF | 5 | 0 |
| Table 415 — IC Outbox Jnl. Line | REF | 5 | 0 |
| Table 417 — Handled IC Outbox Jnl. Line | REF | 2 | 0 |
| Table 419 — IC Inbox Jnl. Line | REF | 3 | 0 |
| Table 421 — Handled IC Inbox Jnl. Line | REF | 1 | 0 |
| Table 426 — IC Outbox Sales Header | REF | 6 | 0 |
| Table 427 — IC Outbox Sales Line | REF | 6 | 0 |
| Table 428 — IC Outbox Purchase Header | REF | 4 | 0 |
| Table 429 — IC Outbox Purchase Line | REF | 4 | 0 |
| Table 430 — Handled IC Outbox Sales Header | REF | 2 | 0 |
| Table 431 — Handled IC Outbox Sales Line | REF | 2 | 0 |
| Table 432 — Handled IC Outbox Purch. Hdr | REF | 2 | 0 |
| Table 433 — Handled IC Outbox Purch. Line | REF | 2 | 0 |
| Table 434 — IC Inbox Sales Header | REF | 3 | 0 |
| Table 435 — IC Inbox Sales Line | REF | 4 | 0 |
| Table 436 — IC Inbox Purchase Header | REF | 3 | 0 |
| Table 437 — IC Inbox Purchase Line | REF | 4 | 0 |
| Table 438 — Handled IC Inbox Sales Header | REF | 3 | 0 |
| Table 439 — Handled IC Inbox Sales Line | REF | 3 | 0 |
| Table 440 — Handled IC Inbox Purch. Header | REF | 3 | 0 |
| Table 441 — Handled IC Inbox Purch. Line | REF | 3 | 0 |
| Table 5071 — Campaign | REF | 4 | 0 |
| Table 5105 — Customer Template | REF | 1 | 0 |
| Table 5406 — Prod. Order Line | REF | 2 | 0 |
| Table 5407 — Prod. Order Component | REF | 1 | 0 |
| Table 5714 — Responsibility Center | REF | 5 | 0 |
| Table 5741 — Transfer Line | REF | 4 | 0 |
| Table 5902 — Service Line | REF | 2 | 0 |
| Table 6660 — Return Receipt Header | REF | 1 | 0 |
| Table 6661 — Return Receipt Line | REF | 1 | 0 |
| Table 900 — Assembly Header | REF | 2 | 0 |
| Table 901 — Assembly Line | REF | 1 | 0 |
| Table 1230 — SEPA Direct Debit Mandate | RELATION | 1 | 0 |
| Table 170 — Standard Sales Code | RELATION | 1 | 0 |
| Table 18 — Customer | RELATION | 3 | 0 |
| Table 289 — Payment Method | RELATION | 1 | 0 |
| Table 3 — Payment Terms | RELATION | 1 | 0 |
| Table 37 — Sales Line | RELATION | 1 | 0 |
| Table 900 — Assembly Header | RELATION | 1 | 0 |
| Table 172 — Standard Customer Sales Code | SOURCE | 1 | 0 |
| Table 311 — Sales & Receivables Setup | SOURCE | 1 | 0 |
| Table 36 — Sales Header | SOURCE | 3 | 0 |
| Table 37 — Sales Line | SOURCE | 8 | 1 |
| Table 454 — Approval Entry | SOURCE | 1 | 0 |
| Table 5830 — Availability Calc. Overview | SOURCE | 1 | 0 |
| Table 99000800 — Sales Planning Line | SOURCE | 1 | 0 |
| Table 1003 — Job Planning Line | VAR | 1 | 0 |
| Table 1022 — Job Planning Line Invoice | VAR | 1 | 0 |
| Table 110 — Sales Shipment Header | VAR | 13 | 1 |
| Table 111 — Sales Shipment Line | VAR | 19 | 0 |
| Table 112 — Sales Invoice Header | VAR | 21 | 0 |
| Table 113 — Sales Invoice Line | VAR | 12 | 0 |
| Table 114 — Sales Cr.Memo Header | VAR | 16 | 0 |
| Table 115 — Sales Cr.Memo Line | VAR | 11 | 0 |
| Table 120 — Purch. Rcpt. Header | VAR | 4 | 0 |
| Table 121 — Purch. Rcpt. Line | VAR | 6 | 0 |
| Table 122 — Purch. Inv. Header | VAR | 4 | 0 |
| Table 123 — Purch. Inv. Line | VAR | 3 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | VAR | 3 | 0 |
| Table 125 — Purch. Cr. Memo Line | VAR | 2 | 0 |
| Table 13 — Salesperson/Purchaser | VAR | 3 | 1 |
| Table 130 — Incoming Document | VAR | 1 | 0 |
| Table 14 — Location | VAR | 4 | 0 |
| Table 15 — G/L Account | VAR | 6 | 0 |
| Table 156 — Resource | VAR | 2 | 1 |
| Table 167 — Job | VAR | 1 | 0 |
| Table 17 — G/L Entry | VAR | 3 | 0 |
| Table 170 — Standard Sales Code | VAR | 2 | 0 |
| Table 171 — Standard Sales Line | VAR | 2 | 0 |
| Table 172 — Standard Customer Sales Code | VAR | 4 | 0 |
| Table 18 — Customer | VAR | 34 | 1 |
| Table 19 — Cust. Invoice Disc. | VAR | 1 | 0 |
| Table 2000000120 — User | VAR | 1 | 0 |
| Table 206 — Res. Journal Template | VAR | 1 | 0 |
| Table 207 — Res. Journal Line | VAR | 3 | 0 |
| Table 209 — Job Journal Template | VAR | 1 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 10 | 0 |
| Table 210 — Job Journal Line | VAR | 2 | 0 |
| Table 222 — Ship-to Address | VAR | 1 | 0 |
| Table 225 — Post Code | VAR | 1 | 1 |
| Table 23 — Vendor | VAR | 5 | 0 |
| Table 230 — Source Code | VAR | 1 | 0 |
| Table 232 — Gen. Journal Batch | VAR | 1 | 0 |
| Table 233 — Item Journal Batch | VAR | 1 | 0 |
| Table 236 — Res. Journal Batch | VAR | 1 | 0 |
| Table 237 — Job Journal Batch | VAR | 1 | 0 |
| Table 242 — Source Code Setup | VAR | 3 | 0 |
| Table 246 — Requisition Line | VAR | 1 | 0 |
| Table 25 — Vendor Ledger Entry | VAR | 3 | 0 |
| Table 252 — General Posting Setup | VAR | 2 | 0 |
| Table 255 — VAT Statement Template | VAR | 1 | 0 |
| Table 256 — VAT Statement Line | VAR | 2 | 0 |
| Table 257 — VAT Statement Name | VAR | 1 | 0 |
| Table 261 — Intrastat Jnl. Template | VAR | 1 | 0 |
| Table 263 — Intrastat Jnl. Line | VAR | 2 | 0 |
| Table 27 — Item | VAR | 28 | 1 |
| Table 273 — Bank Acc. Reconciliation | VAR | 2 | 0 |
| Table 275 — Bank Account Statement | VAR | 1 | 0 |
| Table 289 — Payment Method | VAR | 1 | 0 |
| Table 290 — VAT Amount Line | VAR | 4 | 0 |
| Table 3 — Payment Terms | VAR | 4 | 0 |
| Table 308 — No. Series | VAR | 4 | 1 |
| Table 309 — No. Series Line | VAR | 3 | 1 |
| Table 310 — No. Series Relationship | VAR | 1 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 25 | 1 |
| Table 312 — Purchases & Payables Setup | VAR | 6 | 0 |
| Table 313 — Inventory Setup | VAR | 2 | 0 |
| Table 32 — Item Ledger Entry | VAR | 28 | 0 |
| Table 323 — VAT Business Posting Group | VAR | 2 | 1 |
| Table 325 — VAT Posting Setup | VAR | 4 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 11 | 1 |
| Table 336 — Tracking Specification | VAR | 15 | 0 |
| Table 337 — Reservation Entry | VAR | 14 | 0 |
| Table 339 — Item Application Entry | VAR | 3 | 0 |
| Table 349 — Dimension Value | VAR | 3 | 1 |
| Table 36 — Sales Header | VAR | 225 | 1 |
| Table 37 — Sales Line | VAR | 314 | 1 |
| Table 38 — Purchase Header | VAR | 91 | 1 |
| Table 39 — Purchase Line | VAR | 66 | 1 |
| Table 4 — Currency | VAR | 12 | 0 |
| Table 409 — SMTP Mail Setup | VAR | 1 | 1 |
| Table 410 — IC G/L Account | VAR | 2 | 0 |
| Table 413 — IC Partner | VAR | 16 | 0 |
| Table 414 — IC Outbox Transaction | VAR | 9 | 0 |
| Table 415 — IC Outbox Jnl. Line | VAR | 5 | 0 |
| Table 416 — Handled IC Outbox Trans. | VAR | 5 | 0 |
| Table 417 — Handled IC Outbox Jnl. Line | VAR | 2 | 0 |
| Table 418 — IC Inbox Transaction | VAR | 11 | 0 |
| Table 419 — IC Inbox Jnl. Line | VAR | 5 | 0 |
| Table 420 — Handled IC Inbox Trans. | VAR | 7 | 0 |
| Table 421 — Handled IC Inbox Jnl. Line | VAR | 3 | 0 |
| Table 423 — IC Inbox/Outbox Jnl. Line Dim. | VAR | 8 | 0 |
| Table 424 — IC Comment Line | VAR | 7 | 0 |
| Table 426 — IC Outbox Sales Header | VAR | 8 | 0 |
| Table 427 — IC Outbox Sales Line | VAR | 8 | 0 |
| Table 428 — IC Outbox Purchase Header | VAR | 5 | 0 |
| Table 429 — IC Outbox Purchase Line | VAR | 5 | 0 |
| Table 43 — Purch. Comment Line | VAR | 4 | 0 |
| Table 430 — Handled IC Outbox Sales Header | VAR | 2 | 0 |
| Table 431 — Handled IC Outbox Sales Line | VAR | 2 | 0 |
| Table 432 — Handled IC Outbox Purch. Hdr | VAR | 2 | 0 |
| Table 433 — Handled IC Outbox Purch. Line | VAR | 2 | 0 |
| Table 434 — IC Inbox Sales Header | VAR | 4 | 0 |
| Table 435 — IC Inbox Sales Line | VAR | 6 | 0 |
| Table 436 — IC Inbox Purchase Header | VAR | 4 | 0 |
| Table 437 — IC Inbox Purchase Line | VAR | 6 | 0 |
| Table 438 — Handled IC Inbox Sales Header | VAR | 3 | 0 |
| Table 439 — Handled IC Inbox Sales Line | VAR | 3 | 0 |
| Table 44 — Sales Comment Line | VAR | 7 | 0 |
| Table 440 — Handled IC Inbox Purch. Header | VAR | 3 | 0 |
| Table 441 — Handled IC Inbox Purch. Line | VAR | 3 | 0 |
| Table 442 — IC Document Dimension | VAR | 19 | 0 |
| Table 452 — Approval Setup | VAR | 19 | 0 |
| Table 453 — Approval Code | VAR | 3 | 0 |
| Table 454 — Approval Entry | VAR | 39 | 0 |
| Table 455 — Approval Comment Line | VAR | 8 | 0 |
| Table 456 — Posted Approval Entry | VAR | 2 | 0 |
| Table 457 — Posted Approval Comment Line | VAR | 2 | 0 |
| Table 458 — Overdue Notification Entry | VAR | 1 | 0 |
| Table 461 — Prepayment Inv. Line Buffer | VAR | 23 | 0 |
| Table 464 — Approval Templates | VAR | 15 | 0 |
| Table 465 — Additional Approvers | VAR | 1 | 0 |
| Table 480 — Dimension Set Entry | VAR | 4 | 1 |
| Table 49 — Invoice Post. Buffer | VAR | 1 | 0 |
| Table 50002 — Stamp Duty Setup | VAR | 1 | 1 |
| Table 50003 — Proforma Inv. Header | VAR | 9 | 1 |
| Table 50004 — Proforma Inv. Line | VAR | 6 | 1 |
| Table 50010 — External Document Line | VAR | 2 | 1 |
| Table 50016 — Sales Item Customer Register | VAR | 1 | 1 |
| Table 50022 — KPC Zone | VAR | 2 | 1 |
| Table 50031 — Penerimaan Barang Header | VAR | 1 | 1 |
| Table 50063 — Setting Blocked Stocktake | VAR | 4 | 1 |
| Table 5092 — Opportunity | VAR | 1 | 0 |
| Table 5093 — Opportunity Entry | VAR | 1 | 0 |
| Table 5107 — Sales Header Archive | VAR | 6 | 0 |
| Table 5108 — Sales Line Archive | VAR | 2 | 0 |
| Table 5109 — Purchase Header Archive | VAR | 5 | 0 |
| Table 5110 — Purchase Line Archive | VAR | 1 | 0 |
| Table 5125 — Purch. Comment Line Archive | VAR | 1 | 0 |
| Table 5126 — Sales Comment Line Archive | VAR | 2 | 0 |
| Table 5401 — Item Variant | VAR | 6 | 0 |
| Table 5404 — Item Unit of Measure | VAR | 1 | 0 |
| Table 5405 — Production Order | VAR | 1 | 0 |
| Table 5406 — Prod. Order Line | VAR | 1 | 0 |
| Table 5600 — Fixed Asset | VAR | 1 | 0 |
| Table 5611 — Depreciation Book | VAR | 1 | 0 |
| Table 5619 — FA Journal Template | VAR | 1 | 0 |
| Table 5620 — FA Journal Batch | VAR | 1 | 0 |
| Table 5621 — FA Journal Line | VAR | 2 | 0 |
| Table 5633 — Insurance Journal Template | VAR | 1 | 0 |
| Table 5634 — Insurance Journal Batch | VAR | 1 | 0 |
| Table 5635 — Insurance Journal Line | VAR | 2 | 0 |
| Table 5700 — Stockkeeping Unit | VAR | 1 | 0 |
| Table 5714 — Responsibility Center | VAR | 3 | 1 |
| Table 5717 — Item Cross Reference | VAR | 6 | 0 |
| Table 5740 — Transfer Header | VAR | 10 | 1 |
| Table 5741 — Transfer Line | VAR | 5 | 1 |
| Table 5746 — Transfer Receipt Header | VAR | 2 | 1 |
| Table 5747 — Transfer Receipt Line | VAR | 1 | 1 |
| Table 5765 — Warehouse Request | VAR | 8 | 0 |
| Table 5767 — Warehouse Activity Line | VAR | 8 | 0 |
| Table 5769 — Warehouse Setup | VAR | 1 | 0 |
| Table 5770 — Warehouse Comment Line | VAR | 1 | 1 |
| Table 5771 — Warehouse Source Filter | VAR | 1 | 0 |
| Table 5802 — Value Entry | VAR | 3 | 1 |
| Table 5805 — Item Charge Assignment (Purch) | VAR | 2 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | VAR | 10 | 0 |
| Table 5814 — Inventory Period | VAR | 2 | 0 |
| Table 5830 — Availability Calc. Overview | VAR | 6 | 0 |
| Table 5900 — Service Header | VAR | 5 | 0 |
| Table 5902 — Service Line | VAR | 2 | 0 |
| Table 5940 — Service Item | VAR | 1 | 0 |
| Table 5941 — Service Item Component | VAR | 1 | 0 |
| Table 5964 — Service Contract Line | VAR | 5 | 0 |
| Table 5965 — Service Contract Header | VAR | 4 | 0 |
| Table 6502 — Item Tracking Code | VAR | 3 | 0 |
| Table 6507 — Item Entry Relation | VAR | 5 | 0 |
| Table 6508 — Value Entry Relation | VAR | 1 | 0 |
| Table 6650 — Return Shipment Header | VAR | 3 | 0 |
| Table 6651 — Return Shipment Line | VAR | 5 | 0 |
| Table 6660 — Return Receipt Header | VAR | 9 | 0 |
| Table 6661 — Return Receipt Line | VAR | 8 | 0 |
| Table 7301 — Warehouse Employee | VAR | 1 | 1 |
| Table 7309 — Warehouse Journal Template | VAR | 1 | 0 |
| Table 7310 — Warehouse Journal Batch | VAR | 1 | 0 |
| Table 7311 — Warehouse Journal Line | VAR | 2 | 0 |
| Table 7316 — Warehouse Receipt Header | VAR | 3 | 1 |
| Table 7317 — Warehouse Receipt Line | VAR | 2 | 1 |
| Table 7318 — Posted Whse. Receipt Header | VAR | 1 | 0 |
| Table 7319 — Posted Whse. Receipt Line | VAR | 1 | 0 |
| Table 7320 — Warehouse Shipment Header | VAR | 7 | 0 |
| Table 7321 — Warehouse Shipment Line | VAR | 10 | 0 |
| Table 7322 — Posted Whse. Shipment Header | VAR | 1 | 0 |
| Table 7323 — Posted Whse. Shipment Line | VAR | 1 | 0 |
| Table 7325 — Whse. Pick Request | VAR | 1 | 0 |
| Table 7327 — Whse. Worksheet Name | VAR | 1 | 0 |
| Table 7601 — Base Calendar Change | VAR | 1 | 1 |
| Table 77 — Report Selections | VAR | 15 | 0 |
| Table 780 — Certificate of Supply | VAR | 1 | 0 |
| Table 79 — Company Information | VAR | 2 | 0 |
| Table 80 — Gen. Journal Template | VAR | 2 | 0 |
| Table 81 — Gen. Journal Line | VAR | 12 | 0 |
| Table 82 — Item Journal Template | VAR | 1 | 0 |
| Table 83 — Item Journal Line | VAR | 9 | 0 |
| Table 90 — BOM Component | VAR | 2 | 0 |
| Table 900 — Assembly Header | VAR | 45 | 0 |
| Table 901 — Assembly Line | VAR | 20 | 0 |
| Table 904 — Assemble-to-Order Link | VAR | 7 | 0 |
| Table 906 — Assembly Comment Line | VAR | 2 | 0 |
| Table 91 — User Setup | VAR | 16 | 1 |
| Table 910 — Posted Assembly Header | VAR | 7 | 0 |
| Table 911 — Posted Assembly Line | VAR | 2 | 0 |
| Table 914 — Posted Assemble-to-Order Link | VAR | 3 | 0 |
| Table 92 — Customer Posting Group | VAR | 6 | 0 |
| Table 93 — Vendor Posting Group | VAR | 1 | 0 |
| Table 98 — General Ledger Setup | VAR | 7 | 0 |
| Table 99 — Item Vendor | VAR | 1 | 0 |
| Table 99000800 — Sales Planning Line | VAR | 1 | 0 |
| Table 1003 — Job Planning Line | WRITE | 1 | 0 |
| Table 1022 — Job Planning Line Invoice | WRITE | 1 | 0 |
| Table 110 — Sales Shipment Header | WRITE | 2 | 0 |
| Table 111 — Sales Shipment Line | WRITE | 2 | 0 |
| Table 112 — Sales Invoice Header | WRITE | 8 | 0 |
| Table 113 — Sales Invoice Line | WRITE | 9 | 0 |
| Table 114 — Sales Cr.Memo Header | WRITE | 8 | 0 |
| Table 115 — Sales Cr.Memo Line | WRITE | 9 | 0 |
| Table 120 — Purch. Rcpt. Header | WRITE | 1 | 0 |
| Table 121 — Purch. Rcpt. Line | WRITE | 1 | 0 |
| Table 18 — Customer | WRITE | 1 | 1 |
| Table 290 — VAT Amount Line | WRITE | 3 | 0 |
| Table 32 — Item Ledger Entry | WRITE | 2 | 0 |
| Table 336 — Tracking Specification | WRITE | 5 | 0 |
| Table 337 — Reservation Entry | WRITE | 7 | 0 |
| Table 36 — Sales Header | WRITE | 47 | 1 |
| Table 37 — Sales Line | WRITE | 47 | 1 |
| Table 38 — Purchase Header | WRITE | 9 | 0 |
| Table 39 — Purchase Line | WRITE | 17 | 0 |
| Table 414 — IC Outbox Transaction | WRITE | 8 | 0 |
| Table 415 — IC Outbox Jnl. Line | WRITE | 5 | 0 |
| Table 416 — Handled IC Outbox Trans. | WRITE | 4 | 0 |
| Table 417 — Handled IC Outbox Jnl. Line | WRITE | 1 | 0 |
| Table 418 — IC Inbox Transaction | WRITE | 2 | 0 |
| Table 419 — IC Inbox Jnl. Line | WRITE | 2 | 0 |
| Table 420 — Handled IC Inbox Trans. | WRITE | 5 | 0 |
| Table 421 — Handled IC Inbox Jnl. Line | WRITE | 2 | 0 |
| Table 423 — IC Inbox/Outbox Jnl. Line Dim. | WRITE | 6 | 0 |
| Table 424 — IC Comment Line | WRITE | 5 | 0 |
| Table 426 — IC Outbox Sales Header | WRITE | 6 | 0 |
| Table 427 — IC Outbox Sales Line | WRITE | 3 | 0 |
| Table 428 — IC Outbox Purchase Header | WRITE | 4 | 0 |
| Table 429 — IC Outbox Purchase Line | WRITE | 3 | 0 |
| Table 43 — Purch. Comment Line | WRITE | 1 | 0 |
| Table 430 — Handled IC Outbox Sales Header | WRITE | 2 | 0 |
| Table 431 — Handled IC Outbox Sales Line | WRITE | 2 | 0 |
| Table 432 — Handled IC Outbox Purch. Hdr | WRITE | 2 | 0 |
| Table 433 — Handled IC Outbox Purch. Line | WRITE | 2 | 0 |
| Table 434 — IC Inbox Sales Header | WRITE | 2 | 0 |
| Table 435 — IC Inbox Sales Line | WRITE | 2 | 0 |
| Table 436 — IC Inbox Purchase Header | WRITE | 2 | 0 |
| Table 437 — IC Inbox Purchase Line | WRITE | 2 | 0 |
| Table 438 — Handled IC Inbox Sales Header | WRITE | 3 | 0 |
| Table 439 — Handled IC Inbox Sales Line | WRITE | 3 | 0 |
| Table 44 — Sales Comment Line | WRITE | 6 | 0 |
| Table 440 — Handled IC Inbox Purch. Header | WRITE | 3 | 0 |
| Table 441 — Handled IC Inbox Purch. Line | WRITE | 3 | 0 |
| Table 442 — IC Document Dimension | WRITE | 10 | 0 |
| Table 453 — Approval Code | WRITE | 1 | 0 |
| Table 454 — Approval Entry | WRITE | 9 | 0 |
| Table 455 — Approval Comment Line | WRITE | 2 | 0 |
| Table 456 — Posted Approval Entry | WRITE | 2 | 0 |
| Table 457 — Posted Approval Comment Line | WRITE | 2 | 0 |
| Table 458 — Overdue Notification Entry | WRITE | 1 | 0 |
| Table 461 — Prepayment Inv. Line Buffer | WRITE | 4 | 0 |
| Table 464 — Approval Templates | WRITE | 14 | 0 |
| Table 50003 — Proforma Inv. Header | WRITE | 2 | 1 |
| Table 50004 — Proforma Inv. Line | WRITE | 2 | 1 |
| Table 50010 — External Document Line | WRITE | 2 | 1 |
| Table 50016 — Sales Item Customer Register | WRITE | 2 | 1 |
| Table 5092 — Opportunity | WRITE | 1 | 0 |
| Table 5093 — Opportunity Entry | WRITE | 1 | 0 |
| Table 5107 — Sales Header Archive | WRITE | 1 | 0 |
| Table 5109 — Purchase Header Archive | WRITE | 1 | 0 |
| Table 5125 — Purch. Comment Line Archive | WRITE | 1 | 0 |
| Table 5126 — Sales Comment Line Archive | WRITE | 1 | 0 |
| Table 5740 — Transfer Header | WRITE | 3 | 1 |
| Table 5741 — Transfer Line | WRITE | 3 | 1 |
| Table 5765 — Warehouse Request | WRITE | 1 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | WRITE | 4 | 0 |
| Table 5830 — Availability Calc. Overview | WRITE | 3 | 0 |
| Table 5941 — Service Item Component | WRITE | 1 | 0 |
| Table 5964 — Service Contract Line | WRITE | 1 | 0 |
| Table 6507 — Item Entry Relation | WRITE | 3 | 0 |
| Table 6508 — Value Entry Relation | WRITE | 1 | 0 |
| Table 6660 — Return Receipt Header | WRITE | 2 | 0 |
| Table 6661 — Return Receipt Line | WRITE | 3 | 0 |
| Table 7320 — Warehouse Shipment Header | WRITE | 3 | 1 |
| Table 900 — Assembly Header | WRITE | 9 | 0 |
| Table 901 — Assembly Line | WRITE | 6 | 0 |
| Table 904 — Assemble-to-Order Link | WRITE | 1 | 0 |
| Table 906 — Assembly Comment Line | WRITE | 1 | 0 |
| Table 914 — Posted Assemble-to-Order Link | WRITE | 1 | 0 |
| Table 98 — General Ledger Setup | WRITE | 5 | 0 |

## 6. Unresolved call targets

- `Codeunit 228.PrintSalesHeader` → `Codeunit 60`: CALL edge targets an object/non-procedure graph node
- `Codeunit 229.PrintSalesOrder` → `Codeunit 60`: CALL edge targets an object/non-procedure graph node
- `Codeunit 427.SendSalesDoc` → `Codeunit 414`: CALL edge targets an object/non-procedure graph node
- `Codeunit 427.SendSalesDoc` → `Codeunit 415`: CALL edge targets an object/non-procedure graph node
- `Page 42` → `Page 658`: CALL edge targets an object/non-procedure graph node
- `Page 42` → `XMLport 50004`: CALL edge targets an object/non-procedure graph node
- `Page 42` → `XMLport 50007`: CALL edge targets an object/non-procedure graph node
- `Page 42` → `XMLport 50008`: CALL edge targets an object/non-procedure graph node
- `Page 42` → `XMLport 50009`: CALL edge targets an object/non-procedure graph node
- `Page 42` → `XMLport 50027`: CALL edge targets an object/non-procedure graph node
- `Page 42` → `XMLport 50053`: CALL edge targets an object/non-procedure graph node
- `Page 42` → `XMLport 50057`: CALL edge targets an object/non-procedure graph node

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 228.PrintSalesHeader | MODIFIED_STANDARD | Codeunit 228.PrintReport | CHANGED |
| Codeunit 229.EmailSalesHeader | MODIFIED_STANDARD | Codeunit 229.DoPrintSalesHeader | CHANGED |
| Codeunit 414.PerformManualRelease | CHANGED | Codeunit 414.CheckSO | ADDED |
| Codeunit 414.PerformManualRelease | CHANGED | Codeunit 414.TestApprovalLimit | MODIFIED_STANDARD |
| Codeunit 414.PerformManualRelease | CHANGED | Codeunit 439.TestSalesPayment | MODIFIED_STANDARD |
| Codeunit 414.PerformManualRelease | CHANGED | Codeunit 439.TestSalesPrepayment | MODIFIED_STANDARD |
| Codeunit 414.PerformManualReopen | MODIFIED_STANDARD | Codeunit 414.Reopen | CHANGED |
| Codeunit 414.PerformManualReopen | MODIFIED_STANDARD | Codeunit 439.CheckApprSalesDocument | CHANGED |
| Codeunit 439.CancelSalesApprovalRequest | MODIFIED_STANDARD | Codeunit 440.SendMail | STANDARD_UNCHANGED |
| Codeunit 439.CancelSalesApprovalRequest | MODIFIED_STANDARD | Codeunit 440.SendSalesCancellationsMail | STANDARD_UNCHANGED |
| Codeunit 439.PrePostApprovalCheckSales | MODIFIED_STANDARD | Codeunit 439.CheckApprSalesDocument | CHANGED |
| Codeunit 439.SendSalesApprovalRequest | CHANGED | Codeunit 439.FindApproverSales | MODIFIED_STANDARD |
| Codeunit 439.SendSalesApprovalRequest | CHANGED | Codeunit 439.FinishApprovalEntrySales | MODIFIED_STANDARD |
| Codeunit 439.SendSalesApprovalRequest | CHANGED | Codeunit 439.TestSalesPayment | MODIFIED_STANDARD |
| Codeunit 439.SendSalesApprovalRequest | CHANGED | Codeunit 439.TestSalesPrepayment | MODIFIED_STANDARD |
| Codeunit 439.SendSalesApprovalRequest | CHANGED | Codeunit 439.TestSetup | MODIFIED_STANDARD |
| Codeunit 5700.GetUserKpcStatus | ADDED | Codeunit 5700.GetSalesFilter | MODIFIED_STANDARD |
| Codeunit 5752.CreateFromSalesOrder | CHANGED | Codeunit 50107.BlockStocktakeSalesHeader | CUSTOM |
| Codeunit 5752.CreateFromSalesOrder | CHANGED | Codeunit 5752.CheckSalesHeader | MODIFIED_STANDARD |
| Codeunit 5752.CreateFromSalesOrder | CHANGED | Codeunit 5752.GetRequireShipRqst | MODIFIED_STANDARD |
| Page 42.ActionPostInvoiceClick | ADDED | Codeunit 439.PrePostApprovalCheck | MODIFIED_STANDARD |
| Page 42.ActionPostInvoiceClick | ADDED | Codeunit 439.TestSalesPayment | MODIFIED_STANDARD |
| Page 42.ActionPostInvoiceClick | ADDED | Codeunit 439.TestSalesPrepayment | MODIFIED_STANDARD |
| Page 42.ActionPostInvoiceClick | ADDED | Page 42.Post | MODIFIED_STANDARD |
| Page 42.ActionPostShipClick | ADDED | Codeunit 439.PrePostApprovalCheck | MODIFIED_STANDARD |
| Page 42.ActionPostShipClick | ADDED | Codeunit 439.TestSalesPayment | MODIFIED_STANDARD |
| Page 42.ActionPostShipClick | ADDED | Codeunit 439.TestSalesPrepayment | MODIFIED_STANDARD |
| Page 42.ActionPostShipClick | ADDED | Page 42.Post | MODIFIED_STANDARD |
| Page 42.CheckTipeFranco | ADDED | Page 42.Post | MODIFIED_STANDARD |
| Page 42.SelltoCustomerNoOnAfterValidat | CHANGED | Codeunit 5700.GetUserKpcZone | ADDED |
| Page 42.SetDocNoVisible | MODIFIED_STANDARD | Codeunit 1400.SalesDocumentNoIsVisible | STANDARD_UNCHANGED |
| Page 42.SetKomisiSemesteran | ADDED | Codeunit 5700.GetSalesFilter | MODIFIED_STANDARD |
| Report 6699.ShowDocument | STANDARD_UNCHANGED | Codeunit 6620.ShowSalesDoc | MODIFIED_STANDARD |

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
