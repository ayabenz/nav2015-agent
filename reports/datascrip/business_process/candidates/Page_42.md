# NAV Business Process: Page 42

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Page 42`
- Maximum call depth: `5`
- Procedures discovered: `240`
- CALL edges: `325`
- Procedures with condition analysis: `240`
- Table metadata loaded: `358`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 240 |
| Call edges | 325 |
| Tables referenced | 352 |
| Unresolved call targets | 0 |
| Table usage DELETE | 42 |
| Table usage DELETEALL | 85 |
| Table usage INSERT | 229 |
| Table usage MODIFY | 203 |
| Table usage MODIFYALL | 20 |
| Table usage READ | 4121 |
| Table usage REF | 339 |
| Table usage RELATION | 356 |
| Table usage SOURCE | 28 |
| Table usage VALIDATE | 366 |
| Table usage VAR | 2793 |
| Table usage WRITE | 579 |
| Source effect commit | 12 |
| Source effect confirmation | 3 |
| Source effect error | 87 |
| Source effect exit | 155 |
| Source effect message | 12 |
| Source effect object_run | 19 |
| Source effect record_calculation | 7 |
| Source effect record_filter | 339 |
| Source effect record_lookup | 82 |
| Source effect record_validation | 51 |
| Source effect record_write | 79 |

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
  - Evidence: `Page42.txt:1953` — `tSL.SETRANGE("Document Type", "Document Type");`
- **record_filter** — IF (tCust.GET("Sell-to Customer No.")) THEN → IF ((tCust."VAT Bus. Posting Group" = 'BUMN')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:1954` — `tSL.SETRANGE("Document No.", "No.");`
- **error** — IF ((tmpTotalNilai <= 10000000)) THEN → IF ("Code Transaction" <> '04') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:1968` — `ERROR(TextErr01,'<=','04');`
- **error** — IF ((tmpTotalNilai <= 10000000)) ELSE → IF ("Code Transaction" <> '03') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:1973` — `ERROR(TextErr01,'>','03');`
- **record_filter** — IF (("No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:1980` — `tSL.RESET;`
- **record_filter** — IF (("No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:1981` — `tSL.SETRANGE("Document No.", "No.");`
- **record_filter** — IF (("No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:1982` — `tSL.SETRANGE("Document Type", "Document Type");`
- **record_filter** — IF (("No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:1983` — `tSL.SETRANGE(Type,tSL.Type::Item);`
- **error** — IF (("No." <> '')) THEN → IF (tSL.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:1984-1986` — `REPEAT
          IF tSL."No." = '' THEN
                ERROR('Item No. masih kosong pada line no '+FORMAT(tSL."Line No."));`
- **record_filter** — IF (("No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:1992` — `tSL.RESET;`
- **record_filter** — IF (("No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:1993` — `tSL.SETRANGE("Document No.", "No.");`
- **record_filter** — IF (("No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:1994` — `tSL.SETRANGE("Document Type", "Document Type");`
- **record_filter** — IF (("No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:1995` — `tSL.SETRANGE(Type,tSL.Type::Resource);`
- **error** — IF (("No." <> '')) THEN → IF (tSL.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:1996-1998` — `REPEAT
          IF tSL."No." = '' THEN
                ERROR('Resource No. masih kosong pada line no '+FORMAT(tSL."Line No."));`
- **record_filter** — IF (("No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:2004` — `tSL.RESET;`
- **record_filter** — IF (("No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:2005` — `tSL.SETRANGE("Document No.", "No.");`
- **record_filter** — IF (("No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:2006` — `tSL.SETRANGE("Document Type", "Document Type");`
- **error** — IF (("No." <> '')) THEN → IF (tSL.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:2007-2009` — `REPEAT
          IF (tSL."Qty. to Invoice" = 0) AND (tSL."Insentif Tambahan Line Amount" > 0) THEN
                ERROR('Tidak Bisa Proses Invoice Karena Insentif Tambahan Pada Baris '+FORMAT(tSL."Line No.")+', Quantity to Invoice-nya 0.');`
- **record_filter** — IF (("No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:2016` — `tSL.RESET;`
- **record_filter** — IF (("No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:2017` — `tSL.SETRANGE("Document No.", "No.");`
- **record_filter** — IF (("No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:2018` — `tSL.SETRANGE("Document Type", "Document Type");`
- **error** — IF (("No." <> '')) THEN → IF (tSL.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:2019-2021` — `REPEAT
          IF (tSL."Qty. to Invoice" > tSL."Quantity Shipped") THEN
                ERROR('"Qty. to Invoice" tidak boleh lebih dari "Qty. Shipped". (Line No. : '+FORMAT(tSL."Line No.")+')');`
- **error** — IF (ApprovalMgt.PrePostApprovalCheck(Rec, PurchaseHeader)) THEN → IF (ApprovalMgt.TestSalesPrepayment(Rec)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:2029` — `ERROR(STRSUBSTNO(Text001,"Document Type","No."))`
- **error** — IF (ApprovalMgt.PrePostApprovalCheck(Rec, PurchaseHeader)) THEN → IF (ApprovalMgt.TestSalesPrepayment(Rec)) ELSE → IF (ApprovalMgt.TestSalesPayment(Rec)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:2032` — `ERROR(STRSUBSTNO(Text002,"Document Type","No."))`
- **object_run** — IF (ApprovalMgt.PrePostApprovalCheck(Rec, PurchaseHeader)) THEN → IF (ApprovalMgt.TestSalesPrepayment(Rec)) ELSE → IF (ApprovalMgt.TestSalesPayment(Rec)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:2034` — `CODEUNIT.RUN(CODEUNIT::"Sales-Post (Y/N) Invoice",Rec);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page42.txt:2040` — `SlsLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page42.txt:2041` — `SlsLine.SETRANGE(SlsLine."Document Type", "Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page42.txt:2042` — `SlsLine.SETFILTER(SlsLine."Document No.", "No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page42.txt:2043` — `SlsLine.SETFILTER(SlsLine."Quantity Invoiced", '<>%1', 0);`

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
  - Evidence: `Page42.txt:2088` — `tSL.RESET;`
- **record_filter** — IF (("No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:2089` — `tSL.SETRANGE("Document No.", "No.");`
- **record_filter** — IF (("No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:2090` — `tSL.SETRANGE("Document Type", "Document Type");`
- **record_filter** — IF (("No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:2091` — `tSL.SETRANGE(Type,tSL.Type::Item);`
- **error** — IF (("No." <> '')) THEN → IF (tSL.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:2092-2094` — `REPEAT
          IF tSL."No." = '' THEN
                ERROR('Item No. masih kosong pada line no '+FORMAT(tSL."Line No."));`
- **record_filter** — IF (("No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:2100` — `tSL.RESET;`
- **record_filter** — IF (("No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:2101` — `tSL.SETRANGE("Document No.", "No.");`
- **record_filter** — IF (("No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:2102` — `tSL.SETRANGE("Document Type", "Document Type");`
- **record_filter** — IF (("No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:2103` — `tSL.SETRANGE(Type,tSL.Type::Resource);`
- **error** — IF (("No." <> '')) THEN → IF (tSL.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:2104-2106` — `REPEAT
          IF tSL."No." = '' THEN
                ERROR('Resource No. masih kosong pada line no '+FORMAT(tSL."Line No."));`
- **record_filter** — IF (NOT ( vSL."Location Code" = 'PLG')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:2112` — `vSL.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page42.txt:2113` — `vSL.SETRANGE(vSL."Document No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page42.txt:2114` — `vSL.SETRANGE(vSL."Document Type","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page42.txt:2115` — `vSL.SETRANGE(vSL."Location Code", "Location Code");`
- **record_filter** — IF (vSL.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:2117` — `Vsalesperson.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page42.txt:2118` — `Vsalesperson.SETRANGE(Vsalesperson.Code,"Salesperson Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page42.txt:2119` — `Vsalesperson.SETRANGE(Vsalesperson.Blocked, TRUE );`
- **error** — IF (Vsalesperson.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:2121` — `ERROR('Status Sales Person '+Vsalesperson.Code+', Blocked');`
- **error** — IF (ApprovalMgt.PrePostApprovalCheck(Rec,PurchaseHeader)) THEN → IF (ApprovalMgt.TestSalesPrepayment(Rec)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:2129` — `ERROR(STRSUBSTNO(Text001,"Document Type","No."))`
- **error** — IF (ApprovalMgt.PrePostApprovalCheck(Rec,PurchaseHeader)) THEN → IF (ApprovalMgt.TestSalesPrepayment(Rec)) ELSE → IF (ApprovalMgt.TestSalesPayment(Rec)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:2132` — `ERROR(STRSUBSTNO(Text002,"Document Type","No."))`
- **object_run** — IF (ApprovalMgt.PrePostApprovalCheck(Rec,PurchaseHeader)) THEN → IF (ApprovalMgt.TestSalesPrepayment(Rec)) ELSE → IF (ApprovalMgt.TestSalesPayment(Rec)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:2137` — `CODEUNIT.RUN(CODEUNIT::"Sales-Post (Y/N) Ship",Rec);`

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
  - Evidence: `Page42.txt:2352` — `SalesLine.RESET;`
- **record_filter** — IF (("No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:2353` — `SalesLine.SETRANGE("Document No.", "No.");`
- **record_filter** — IF (("No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:2354` — `SalesLine.SETRANGE("Document Type", "Document Type");`
- **record_filter** — IF (("No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:2355` — `SalesLine.SETRANGE(Type, SalesLine.Type::Item);`
- **record_filter** — IF (("No." <> '')) THEN → IF (CreateWhseShipment) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:2357` — `SalesLine.SETFILTER("Qty. To Whse. Shipment", '>%1',0)`
- **record_filter** — IF (("No." <> '')) THEN → IF (CreateWhseShipment) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:2358` — `SalesLine.SETFILTER("Qty. to Ship", '<>0');`
- **error** — IF (("No." <> '')) THEN → IF (SalesLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:2361-2392` — `REPEAT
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
  - Evidence: `Page42.txt:2361-2392` — `REPEAT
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
  - Evidence: `Page42.txt:2402-2404` — `ERROR('Item ' + FORMAT(SalesLine."No.")
             + ' sedang tidak dapat digunakan, '
             + 'karena sedang dalam proses cut off stocktake gudang ' + FORMAT(SalesLine."Location Code"));`
- **error** — IF (SalesLine."Location Code" = 'STRx') THEN → IF (tblItem.GET(SalesLine."No.")) THEN → IF (tblItem."Item Category Code" IN [
                          '104-91000'
                         ]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:2429-2431` — `ERROR('Item ' + FORMAT(SalesLine."No.")
                                     + ' sedang tidak dapat digunakan, '
                                                                    + 'karena sedang dalam proses cut off stocktake');`
- **error** — IF (SalesLine."Location Code" IN ['CKGx']) THEN → IF (tblItem.GET(SalesLine."No.")) THEN → IF (tblItem."Item Category Code" IN [
                           '104-91000'
                          ]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:2469-2471` — `ERROR('Item ' + FORMAT(SalesLine."No.")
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
  - Evidence: `Page42.txt:2248` — `ERROR('Dept. Code masih kosong');`
- **error** — IF (NOT ("No." IN ['371-16-01582'])) THEN → IF (("Responsibility Center" IN ['MAS JKT','KPC DAERAH','HYPER','E-COMM'])) THEN → IF (("Posting Date" > 010119D)
                AND
                ("Shortcut Dimension 1 Code" IN ['411','412','426','431','434','447','456','457','459','481'])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:2291` — `ERROR('Dept Code %1 hanya bisa dipakai di tahun 2018',"Shortcut Dimension 1 Code");`
- **error** — IF (NOT ("No." IN ['371-16-01582'])) THEN → IF (("Responsibility Center" IN ['MAS JKT','KPC DAERAH','HYPER','E-COMM'])) THEN → IF (("Posting Date" > 010117D)
                AND
                (("Shortcut Dimension 1 Code" >= '301') AND ("Shortcut Dimension 1 Code" <= '399'))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:2297` — `ERROR('Dept Code kepala 3 sudah tidak boleh digunakan mulai 2 Jan 2017');`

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
  - Evidence: `Page42.txt:2333` — `ERROR('Maaf, Tipe Franco Jabodetabek dan Franco JKT tidak boleh dipilih');`
- **error** — IF (("Ship-to Post Code" = '00000')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:2336` — `ERROR('Ship to Post Code %1 tidak diperbolehkan ',"Ship-to Post Code");`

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
  - Evidence: `Page42.txt:1916` — `recCurrExch.SETRANGE("Starting Date","Posting Date");`
- **record_filter** — IF ("Posting Date" > D) THEN → IF (("Currency Code" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:1917` — `recCurrExch.SETRANGE("Currency Code","Currency Code");`
- **error** — IF ("Posting Date" > D) THEN → IF (("Currency Code" <> '')) THEN → IF (recCurrExch.FINDFIRST) THEN → IF ((recCurrExch."VAT Relational Exch Rate Amt" = 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:1920` — `ERROR('Kurs VAT masih kosong');`
- **error** — IF ("Posting Date" > D) THEN → IF (("Currency Code" <> '')) THEN → IF (("KMK No." = '') OR ("KMK Date" = 0D)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:1924` — `ERROR('KMK No. atau KMK Date masih kosong');`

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
  - Evidence: `Page42.txt:2220` — `tSL.RESET;`
- **record_filter** — IF (("No." <> '')) THEN → IF (("Posting Date" < DateFilter)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:2221` — `tSL.SETRANGE("Document No.", "No.");`
- **record_filter** — IF (("No." <> '')) THEN → IF (("Posting Date" < DateFilter)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:2222` — `tSL.SETRANGE("Document Type", "Document Type");`
- **record_filter** — IF (("No." <> '')) THEN → IF (("Posting Date" < DateFilter)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:2223` — `tSL.SETRANGE(Type, tSL.Type::Item);`
- **record_filter** — IF (("No." <> '')) THEN → IF (("Posting Date" < DateFilter)) THEN → IF ((proses = 'whs')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:2226` — `tSL.SETFILTER("Qty. To Whse. Shipment", '>%1',0);`
- **record_filter** — IF (("No." <> '')) THEN → IF (("Posting Date" < DateFilter)) THEN → IF ((proses = 'nwhs')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:2228` — `tSL.SETFILTER("Qty. to Ship", '<>0');`
- **error** — IF (("No." <> '')) THEN → IF (("Posting Date" < DateFilter)) THEN → IF (tSL.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:2231-2234` — `REPEAT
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
  - Evidence: `Page42.txt:1886` — `recCurrExch.SETRANGE("Starting Date","Posting Date");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page42.txt:1887` — `recCurrExch.SETRANGE(recCurrExch."Currency Code","Currency Code");`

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
  - Evidence: `Page42.txt:2310` — `SalesShipmentHeader.SETRANGE(SalesShipmentHeader."Order No.","No.");`
- **exit** — IF (SalesShipmentHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:2324` — `EXIT(LastDate)`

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
  - Evidence: `Page42.txt:1877` — `SalesReceivablesSetup.GET;`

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
  - Evidence: `Page42.txt:2205` — `UserSetup.GET(USERID);`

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
  - Evidence: `Page42.txt:1808` — `ERROR(Text000);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page42.txt:1809` — `EXIT(TRUE);`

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
| Table 18 | MODIFY | 1 |
| Table 18 | READ | 1 |
| Table 18 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — IF (LCustomer.GET(PCode)) THEN → IF (CONFIRM('Kode transaksi di Master Customer akan diupdate juga. Lanjutkan ?')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:2153` — `LCustomer.MODIFY;`
- **error** — IF (LCustomer.GET(PCode)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:2157` — `ERROR('Customer tidak ditemukan ... ');`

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
  - Evidence: `Page42.txt:2175` — `ERROR('Kode Transaksi salah ... ');`
- **error** — CASE (PItemVariantType) = 2 → IF (NOT ItemVariantStatus.GET('',PCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page42.txt:2181` — `ERROR('Kode Status salah ... ');`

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
  - Evidence: `Codeunit1400.txt:25` — `EXIT(FALSE);`
- **exit** — IF (NOT NoSeries.GET(DocNoSeries)) THEN → IF (NOT NoSeries.GET(DocNoSeries)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit1400.txt:34` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit1400.txt:37` — `EXIT(ForceShowNoSeriesForDocNo(DocNoSeries));`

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
  - Evidence: `Codeunit228.txt:163` — `SalesSetup.GET;`
- **record_filter** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit228.txt:165` — `SalesLine.RESET;`
- **record_filter** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit228.txt:166` — `SalesLine.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit228.txt:167` — `SalesLine.SETRANGE("Document No.",SalesHeader."No.");`
- **record_lookup** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit228.txt:168` — `SalesLine.FINDFIRST;`
- **record_lookup** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit228.txt:170` — `SalesHeader.GET(SalesHeader."Document Type",SalesHeader."No.");`
- **commit** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit228.txt:171` — `COMMIT;`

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
  - Evidence: `Codeunit229.txt:254` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:256` — `SalesHeader.SETRANGE("No.",SalesHeader."No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:257` — `SalesSetup.GET;`
- **record_filter** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:259` — `SalesLine.RESET;`
- **record_filter** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:260` — `SalesLine.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:261` — `SalesLine.SETRANGE("Document No.",SalesHeader."No.");`
- **record_lookup** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:262` — `SalesLine.FINDFIRST;`
- **record_lookup** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:264` — `SalesHeader.GET(SalesHeader."Document Type",SalesHeader."No.");`
- **commit** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:265` — `COMMIT;`
- **record_filter** — CASE (Usage) = Usage::"Order Confirmation" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:270` — `ReportSelection.SETRANGE(Usage,ReportSelection.Usage::"S.Order");`
- **record_filter** — CASE (Usage) = Usage::"Work Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:272` — `ReportSelection.SETRANGE(Usage,ReportSelection.Usage::"S.Return");`
- **record_filter** — CASE (Usage) = Usage::"Pick Instruction" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:274` — `ReportSelection.SETRANGE(Usage,ReportSelection.Usage::"S. Arch. Return Order");`
- **exit** — CASE (Usage) ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:276` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:279` — `ReportSelection.SETFILTER("Report ID",'<>0');`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:280` — `ReportSelection.FIND('-');`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:281-283` — `REPEAT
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
  - Evidence: `Codeunit414.txt:234-239` — `WITH SalesHeader DO BEGIN
        //T32.2
        IF "End User Information" = '' THEN
          IF  "Responsibility Center" IN ['MAS JKT','KPC DAERAH'] THEN
          BEGIN
            SlsLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:240` — `SlsLine.SETRANGE(SlsLine."Document Type", "Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:241` — `SlsLine.SETFILTER(SlsLine."Document No.", "No.");`
- **error** — IF (SlsLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:243-245` — `REPEAT
                IF COPYSTR(SlsLine."Item Category Code",1,3) = '103' THEN
                  ERROR('End User Information must be filled');`
- **error** — IF (ApprovalManagement.TestSalesPrepayment(SalesHeader)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:250` — `ERROR(STRSUBSTNO(Text004,"Document Type","No."));`
- **commit** — IF (("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestSalesPayment(SalesHeader)) THEN → IF (Status <> Status::"Pending Prepayment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:255` — `COMMIT;`
- **error** — IF (("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestSalesPayment(SalesHeader)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:257` — `ERROR(STRSUBSTNO(Text005,"Document Type","No."));`
- **error** — IF (ApprovalManagement.CheckApprSalesDocument(SalesHeader)) THEN → CASE (Status) = Status::"Pending Approval" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:263` — `ERROR(Text002);`
- **object_run** — IF (ApprovalManagement.CheckApprSalesDocument(SalesHeader)) THEN → CASE (Status) = Status::Released,Status::"Pending Prepayment" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:265` — `CODEUNIT.RUN(CODEUNIT::"Release Sales Document",SalesHeader);`
- **record_filter** — IF (ApprovalManagement.CheckApprSalesDocument(SalesHeader)) THEN → CASE (Status) = Status::Open (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:269` — `ApprovalEntry.SETCURRENTKEY("Table ID","Document Type","Document No.","Sequence No.");`
- **record_filter** — IF (ApprovalManagement.CheckApprSalesDocument(SalesHeader)) THEN → CASE (Status) = Status::Open (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:270` — `ApprovalEntry.SETRANGE("Table ID",DATABASE::"Sales Header");`
- **record_filter** — IF (ApprovalManagement.CheckApprSalesDocument(SalesHeader)) THEN → CASE (Status) = Status::Open (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:271` — `ApprovalEntry.SETRANGE("Document Type","Document Type");`
- **record_filter** — IF (ApprovalManagement.CheckApprSalesDocument(SalesHeader)) THEN → CASE (Status) = Status::Open (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:272` — `ApprovalEntry.SETRANGE("Document No.","No.");`
- **record_filter** — IF (ApprovalManagement.CheckApprSalesDocument(SalesHeader)) THEN → CASE (Status) = Status::Open (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:273` — `ApprovalEntry.SETFILTER(Status,'<>%1&<>%2',ApprovalEntry.Status::Rejected,ApprovalEntry.Status::Canceled);`
- **object_run** — IF (ApprovalManagement.CheckApprSalesDocument(SalesHeader)) THEN → CASE (Status) = Status::Open → IF (ApprovalEntry.FINDSET) THEN → IF (ApprovedOnly AND TestApprovalLimit(SalesHeader)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:283` — `CODEUNIT.RUN(CODEUNIT::"Release Sales Document",SalesHeader)`
- **error** — IF (ApprovalManagement.CheckApprSalesDocument(SalesHeader)) THEN → CASE (Status) = Status::Open → IF (ApprovalEntry.FINDSET) THEN → IF (ApprovedOnly AND TestApprovalLimit(SalesHeader)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:286` — `ERROR(Text002);`
- **error** — IF (ApprovalManagement.CheckApprSalesDocument(SalesHeader)) THEN → CASE (Status) = Status::Open → IF (ApprovalEntry.FINDSET) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:288` — `ERROR(Text002);`
- **object_run** — IF (ApprovalManagement.CheckApprSalesDocument(SalesHeader)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:295` — `CODEUNIT.RUN(CODEUNIT::"Release Sales Document",SalesHeader);`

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
  - Evidence: `Codeunit414.txt:304-308` — `WITH SalesHeader DO BEGIN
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
  - Evidence: `Codeunit427.txt:74` — `SalesHeader.TESTFIELD("Send IC Document");`
- **record_lookup** — IF (SalesHeader."Sell-to IC Partner Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit427.txt:76` — `ICPartner.GET(SalesHeader."Sell-to IC Partner Code")`
- **record_lookup** — IF (SalesHeader."Sell-to IC Partner Code" <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit427.txt:78` — `ICPartner.GET(SalesHeader."Bill-to IC Partner Code");`
- **exit** — IF (ICPartner."Inbox Type" = ICPartner."Inbox Type"::"No IC Transfer") THEN → IF (Post) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit427.txt:81` — `EXIT`
- **error** — IF (ICPartner."Inbox Type" = ICPartner."Inbox Type"::"No IC Transfer") THEN → IF (Post) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit427.txt:83` — `ERROR(Text002,ICPartner.TABLECAPTION,ICPartner.Code,ICPartner.FIELDCAPTION("Inbox Type"),ICPartner."Inbox Type");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit427.txt:84` — `ICPartner.TESTFIELD(Blocked,FALSE);`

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
| Table 454 | MODIFY | 1 |
| Table 452 | READ | 1 |
| Table 454 | READ | 7 |
| Table 36 | REF | 1 |
| Table 454 | WRITE | 1 |

**Source-level effects by branch**

- **error** — IF (SalesHeader.Status <> SalesHeader.Status::Released) THEN → IF (NOT ApprovalSetup.GET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:155` — `ERROR(Text004);`
- **record_filter** — IF (SalesHeader.Status <> SalesHeader.Status::Released) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:157-158` — `WITH SalesHeader DO BEGIN
          ApprovalEntry.SETCURRENTKEY("Table ID","Document Type","Document No.","Sequence No.");`
- **record_filter** — IF (SalesHeader.Status <> SalesHeader.Status::Released) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:159` — `ApprovalEntry.SETRANGE("Table ID",DATABASE::"Sales Header");`
- **record_filter** — IF (SalesHeader.Status <> SalesHeader.Status::Released) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:160` — `ApprovalEntry.SETRANGE("Document Type","Document Type");`
- **record_filter** — IF (SalesHeader.Status <> SalesHeader.Status::Released) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:161` — `ApprovalEntry.SETRANGE("Document No.","No.");`
- **record_filter** — IF (SalesHeader.Status <> SalesHeader.Status::Released) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:162` — `ApprovalEntry.SETFILTER(Status,'<>%1&<>%2',ApprovalEntry.Status::Rejected,ApprovalEntry.Status::Canceled);`
- **record_write** — IF (SalesHeader.Status <> SalesHeader.Status::Released) THEN → IF (ApprovalEntry.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:173` — `ApprovalEntry.MODIFY;`
- **message** — IF (ShowMessage) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:191` — `MESSAGE(Text002,SalesHeader."Document Type",SalesHeader."No.");`
- **message** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:194` — `MESSAGE(Text130);`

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
  - Evidence: `Codeunit439.txt:1092` — `EXIT(PrePostApprovalCheckSales(SalesHeader));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1093` — `EXIT(PrePostApprovalCheckPurch(PurchaseHeader));`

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
  - Evidence: `Codeunit439.txt:86-88` — `WITH SalesHeader DO BEGIN
        IF Status <> Status::Open THEN
          EXIT(FALSE);`
- **error** — IF (NOT ApprovalSetup.GET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:91` — `ERROR(Text004);`
- **error** — IF (NOT SalesLinesExist) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:94` — `ERROR(Text015,FORMAT("Document Type"),"No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:99` — `TemplateRec.SETCURRENTKEY("Table ID","Document Type",Enabled,"Department Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:102` — `TemplateRec.SETRANGE("Table ID",DATABASE::"Sales Header");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:103` — `TemplateRec.SETRANGE("Document Type","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:104` — `TemplateRec.SETRANGE(Enabled,TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:106` — `TemplateRec.SETRANGE(TemplateRec."Department Code","Shortcut Dimension 1 Code");`
- **error** — IF (TemplateRec.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:109-111` — `REPEAT
            IF NOT FindApproverSales(SalesHeader,ApprovalSetup,TemplateRec) THEN
              ERROR(Text010);`
- **message** — IF (TemplateRec.FIND('-')) THEN → CASE (MessageType) = MessageType::AutomaticPrePayment → IF (TestSalesPrepayment(SalesHeader)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:117-121` — `MESSAGE(
                  UnpostedPrepaymentExistsMsg,
                  STRSUBSTNO(Text128,"Document Type","No."),
                  "Document Type",
                  "No.")`
- **message** — IF (TemplateRec.FIND('-')) THEN → CASE (MessageType) = MessageType::AutomaticPrePayment → IF (TestSalesPrepayment(SalesHeader)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:123` — `MESSAGE(Text128,"Document Type","No.");`
- **message** — IF (TemplateRec.FIND('-')) THEN → CASE (MessageType) = MessageType::AutomaticPayment → IF (TestSalesPayment(SalesHeader)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:126-130` — `MESSAGE(
                  UnpostedPaymentExistsMsg,
                  STRSUBSTNO(Text128,"Document Type","No."),
                  "Document Type",
                  "No.")`
- **message** — IF (TemplateRec.FIND('-')) THEN → CASE (MessageType) = MessageType::AutomaticPayment → IF (TestSalesPayment(SalesHeader)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:132` — `MESSAGE(Text128,"Document Type","No.");`
- **message** — IF (TemplateRec.FIND('-')) THEN → CASE (MessageType) = MessageType::AutomaticRelease (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:134` — `MESSAGE(Text003,"Document Type","No.");`
- **message** — IF (TemplateRec.FIND('-')) THEN → CASE (MessageType) = MessageType::RequiresApproval (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:136` — `MESSAGE(Text001,"Document Type","No.");`
- **error** — IF (TemplateRec.FIND('-')) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:139` — `ERROR(STRSUBSTNO(Text129,"Document Type"));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:140` — `EXIT(TRUE);`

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
  - Evidence: `Codeunit439.txt:1557` — `SalesSetup.GET;`
- **record_filter** — IF (SalesSetup."Check Prepmt. when Posting") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1559` — `SalesInvHeader.SETCURRENTKEY("Prepayment Order No.","Prepayment Invoice");`
- **record_filter** — IF (SalesSetup."Check Prepmt. when Posting") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1560` — `SalesInvHeader.SETRANGE("Prepayment Order No.",SalesHeader."No.");`
- **record_filter** — IF (SalesSetup."Check Prepmt. when Posting") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1561` — `SalesInvHeader.SETRANGE("Prepayment Invoice",TRUE);`
- **record_filter** — IF (SalesSetup."Check Prepmt. when Posting") THEN → IF (SalesInvHeader.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1563-1564` — `REPEAT
            CustLedgerEntry.SETCURRENTKEY("Document No.");`
- **record_filter** — IF (SalesSetup."Check Prepmt. when Posting") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1565` — `CustLedgerEntry.SETRANGE("Document Type",CustLedgerEntry."Document Type"::Invoice);`
- **record_filter** — IF (SalesSetup."Check Prepmt. when Posting") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1566` — `CustLedgerEntry.SETRANGE("Document No.",SalesInvHeader."No.");`
- **record_filter** — IF (SalesSetup."Check Prepmt. when Posting") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1567` — `CustLedgerEntry.SETFILTER("Remaining Amt. (LCY)",'<>%1',0);`
- **exit** — IF (EntryFound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1573` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1575` — `EXIT(FALSE);`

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
  - Evidence: `Codeunit439.txt:1517` — `SalesLines.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1518` — `SalesLines.SETRANGE("Document No.",SalesHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1519` — `SalesLines.SETFILTER("Prepmt. Line Amount",'<>%1',0);`
- **exit** — IF (SalesLines.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1521-1523` — `REPEAT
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
  - Evidence: `Codeunit443.txt:49-51` — `WITH SalesHeader DO BEGIN
        IF NOT CONFIRM(Text001,FALSE,"Document Type","No.") THEN
          EXIT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit443.txt:49-51` — `WITH SalesHeader DO BEGIN
        IF NOT CONFIRM(Text001,FALSE,"Document Type","No.") THEN
          EXIT;`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit443.txt:58` — `COMMIT;`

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
  - Evidence: `Codeunit443.txt:29-31` — `WITH SalesHeader DO BEGIN
        IF NOT CONFIRM(Text000,FALSE,"Document Type","No.") THEN
          EXIT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit443.txt:29-31` — `WITH SalesHeader DO BEGIN
        IF NOT CONFIRM(Text000,FALSE,"Document Type","No.") THEN
          EXIT;`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit443.txt:38` — `COMMIT;`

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
  - Evidence: `Codeunit50107.txt:76` — `SalesLine.RESET;`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:77` — `SalesLine.SETRANGE("Document No.", SalesHeader."No.");`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:78` — `SalesLine.SETRANGE("Document Type", SalesHeader."Document Type");`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:79` — `SalesLine.SETRANGE(Type, SalesLine.Type::Item);`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN → IF (CreateWhseShipment) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:82` — `SalesLine.SETFILTER("Qty. To Whse. Shipment", '>%1', 0)`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN → IF (CreateWhseShipment) ELSE → IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:85` — `SalesLine.SETFILTER("Qty. to Ship", '<>%1', 0)`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN → IF (CreateWhseShipment) ELSE → IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) ELSE → IF (SalesHeader."Document Type" = SalesHeader."Document Type"::"Return Order") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:87` — `SalesLine.SETFILTER("Return Qty. to Receive", '<>%1', 0);`
- **exit** — IF ((SalesHeader."No." <> '')) THEN → IF (NOT SalesLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:92` — `EXIT;`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:94` — `tblStocktake.RESET;`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:95` — `tblStocktake.SETFILTER("Start Date", '<=%1', CURRENTDATETIME);`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:96` — `tblStocktake.SETFILTER("End Date", '>=%1', CURRENTDATETIME);`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN → IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::Invoice]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:98` — `tblStocktake.SETFILTER("Jenis Transaksi", 'OUT|ALL')`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN → IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::Invoice]) ELSE → IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::"Credit Memo", SalesHeader."Document Type"::"Return Order"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:100` — `tblStocktake.SETFILTER("Jenis Transaksi", 'IN|ALL');`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN → IF (tblStocktake.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:103-104` — `REPEAT
            SalesLine.SETRANGE("Item Category Code");`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:105` — `SalesLine.SETRANGE("Product Group Code");`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:106` — `SalesLine.SETRANGE("No.");`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:108` — `SalesLine.SETFILTER("Location Code", tblStocktake."Location Code");`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN → IF (SalesLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group Code" <> '') OR (tblStocktake."Item No." <> ''))) THEN → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Category Code" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:112` — `SalesLine.SETFILTER("Item Category Code", tblStocktake."Item Category Code")`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN → IF (SalesLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group Code" <> '') OR (tblStocktake."Item No." <> ''))) THEN → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Category Code" <> '')) ELSE → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Product Group") AND (tblStocktake."Product Group Code" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:114` — `SalesLine.SETFILTER("Product Group Code", tblStocktake."Product Group Code")`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN → IF (SalesLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group Code" <> '') OR (tblStocktake."Item No." <> ''))) THEN → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Category Code" <> '')) ELSE → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Product Group") AND (tblStocktake."Product Group Code" <> '')) ELSE → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::Item) AND (tblStocktake."Item No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:116` — `SalesLine.SETFILTER("No.", tblStocktake."Item No.");`
- **error** — IF ((SalesHeader."No." <> '')) THEN → IF (SalesLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group Code" <> '') OR (tblStocktake."Item No." <> ''))) THEN → IF (SalesLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:118` — `ERROR(Text001, FORMAT(SalesLine."No."));`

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
  - Evidence: `Codeunit5063.txt:36` — `MESSAGE(Text001,SalesHeader."No.");`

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
| Table 37 | MODIFYALL | 1 |
| Table 37 | READ | 2 |
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit56.txt:172` — `SalesLine.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit56.txt:173` — `SalesLine.SETRANGE("Document No.",SalesHeader."No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit56.txt:174` — `SalesLine.MODIFYALL("Recalculate Invoice Disc.",FALSE);`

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
  - Evidence: `Codeunit5700.txt:39` — `EXIT(GetSalesFilter2(USERID));`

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
  - Evidence: `Codeunit5700.txt:177` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:179` — `EXIT(FALSE);`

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
  - Evidence: `Codeunit5700.txt:192` — `tUser.GET(USERID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:193` — `tKpcZone.SETRANGE(Code, tUser."Area KPC Filter");`
- **exit** — IF (tKpcZone.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:195` — `EXIT(tUser."Area KPC Filter");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:197` — `EXIT('');`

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
| Table 36 | MODIFY | 1 |
| Table 7320 | MODIFY | 1 |
| Table 5765 | READ | 5 |
| Table 7320 | READ | 2 |
| Table 37 | REF | 1 |
| Table 36 | WRITE | 1 |
| Table 7320 | WRITE | 1 |

**Source-level effects by branch**

- **error** — IF (WhseShpmntConflict("Document Type","No.","Shipping Advice")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:88` — `ERROR(Text003,FORMAT("Shipping Advice"));`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:90` — `WhseRqst.SETRANGE(Type,WhseRqst.Type::Outbound);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:91` — `WhseRqst.SETRANGE("Source Type",DATABASE::"Sales Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:92` — `WhseRqst.SETRANGE("Source Subtype","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:93` — `WhseRqst.SETRANGE("Source No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:94` — `WhseRqst.SETRANGE("Document Status",WhseRqst."Document Status"::Released);`
- **record_write** — IF (gDoc_WHShipmentNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:102` — `SalesHeader.MODIFY;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:107` — `WhsShptHeader.SETFILTER(WhsShptHeader."No.",gDoc_WHShipmentNo);`
- **record_write** — IF (WhsShptHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:111` — `WhsShptHeader.MODIFY;`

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
| Table 36 | MODIFY | 1 |
| Table 37 | MODIFY | 1 |
| Table 36 | READ | 1 |
| Table 37 | READ | 5 |
| Table 36 | WRITE | 1 |
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:7359` — `SalesLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:7360` — `SalesLine.SETRANGE(SalesLine."Document Type", RecSlsHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:7361` — `SalesLine.SETFILTER(SalesLine."Document No.", RecSlsHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:7363` — `SalesLine.SETFILTER(SalesLine.Type, '<>%1', SalesLine.Type::" ");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:7375` — `SalesLine.MODIFY;`
- **record_lookup** — IF (tipe = 2) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:7383` — `SalesHeader.GET(RecSlsHeader."Document Type", RecSlsHeader."No.");`
- **record_write** — IF (tipe = 2) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:7385` — `SalesHeader.MODIFY;`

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
| Table 37 | MODIFY | 2 |
| Table 37 | READ | 6 |
| Table 37 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:7173` — `SalesLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:7174` — `SalesLine.SETRANGE(SalesLine."Document Type", TempSlsHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:7175` — `SalesLine.SETFILTER(SalesLine."Document No.", TempSlsHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:7177` — `SalesLine.SETFILTER(SalesLine."No.",'<>%1','');`
- **record_lookup** — IF (SalesLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:7180-7181` — `REPEAT
          SalesLine."Sales Charge Line Amount" := TempSlsHeader."Sales Charge Amount" / SalesLine.COUNT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:7182` — `SalesLine.MODIFY;`
- **record_write** — IF (SalesLine.Quantity <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:7191` — `SalesLine.MODIFY;`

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
  - Evidence: `Codeunit80.txt:7804` — `EXIT (VATBusPostGroup IN ['BATAM']);`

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
| Table 37 | MODIFY | 1 |
| Table 37 | READ | 5 |
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:7264` — `SlsLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:7265` — `SlsLine.SETRANGE(SlsLine."Document Type", RecSlsHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:7266` — `SlsLine.SETFILTER(SlsLine."Document No.", RecSlsHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:7267` — `SlsLine.SETFILTER(SlsLine."Quantity Invoiced", '<>%1', 0);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:7272` — `SlsLine.MODIFY;`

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
  - Evidence: `Page511.txt:202` — `EXIT(CurrencyFactor);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page511.txt:204` — `EXIT(0);`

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
  - Evidence: `Page99000883.txt:244` — `SalesHeader.GET(SalesHeader."Document Type"::Order,SalesOrderNo);`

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
  - Evidence: `Report292.txt:162` — `NewSalesHeader.TESTFIELD("No.");`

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
  - Evidence: `Report6699.txt:127` — `COMMIT;`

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
  - Evidence: `Table172.txt:81` — `SalesHeader.TESTFIELD("No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table172.txt:82` — `SalesHeader.TESTFIELD("Sell-to Customer No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table172.txt:85` — `StdCustSalesCode.SETRANGE("Customer No.",SalesHeader."Sell-to Customer No.");`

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
  - Evidence: `Table904.txt:1167` — `TempAssemblyHeader.DELETEALL;`
- **record_lookup** — IF (FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table904.txt:1174-1177` — `REPEAT
            IF NOT TempAssemblyHeader.GET("Assembly Document Type","Assembly Document No.") THEN
              IF AssemblyHeader.GET("Assembly Document Type","Assembly Document No.") THEN BEGIN
                TempAssemblyHeader := AssemblyHeader;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:1178` — `TempAssemblyHeader.INSERT;`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:1182` — `PAGE.RUN(PAGE::"Assembly Orders",TempAssemblyHeader);`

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
  - Evidence: `Codeunit1400.txt:66` — `SalesReceivablesSetup.GET;`
- **exit** — CASE (DocType) = DocType::Quote (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit1400.txt:69` — `EXIT(SalesReceivablesSetup."Quote Nos.");`
- **exit** — CASE (DocType) = DocType::Order (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit1400.txt:71` — `EXIT(SalesReceivablesSetup."Order Nos.");`
- **exit** — CASE (DocType) = DocType::Invoice (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit1400.txt:73` — `EXIT(SalesReceivablesSetup."Invoice Nos.");`
- **exit** — CASE (DocType) = DocType::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit1400.txt:75` — `EXIT(SalesReceivablesSetup."Credit Memo Nos.");`
- **exit** — CASE (DocType) = DocType::"Blanket Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit1400.txt:77` — `EXIT(SalesReceivablesSetup."Blanket Order Nos.");`
- **exit** — CASE (DocType) = DocType::"Return Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit1400.txt:79` — `EXIT(SalesReceivablesSetup."Return Order Nos.");`
- **exit** — CASE (DocType) = DocType::Reminder (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit1400.txt:81` — `EXIT(SalesReceivablesSetup."Reminder Nos.");`
- **exit** — CASE (DocType) = DocType::FinChMemo (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit1400.txt:83` — `EXIT(SalesReceivablesSetup."Fin. Chrg. Memo Nos.");`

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
  - Evidence: `Codeunit1400.txt:116` — `NoSeries.GET(NoSeriesCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit1400.txt:118` — `NoSeriesRelationship.SETRANGE(Code,NoSeriesCode);`
- **exit** — IF (NOT NoSeriesRelationship.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit1400.txt:120` — `EXIT(TRUE);`
- **exit** — IF (NoSeries."Manual Nos." OR (NoSeries."Default Nos." = FALSE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit1400.txt:123` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit1400.txt:125` — `EXIT(NoSeriesMgt.GetNextNo3(NoSeriesCode,SeriesDate,FALSE,TRUE) = '');`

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
  - Evidence: `Codeunit228.txt:54` — `ReportSelection.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit228.txt:55` — `ReportSelection.SETRANGE(Usage,ReportUsage);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit228.txt:56` — `ReportSelection.FIND('-');`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit228.txt:57-58` — `REPEAT
        ReportSelection.TESTFIELD("Report ID");`
- **object_run** — CASE (ReportUsage) = ReportSelection.Usage::"S.Ret.Rcpt.",
          ReportSelection.Usage::"S.Test" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit228.txt:62` — `REPORT.RUN(ReportSelection."Report ID",TRUE,FALSE,SalesHeader);`
- **object_run** — CASE (ReportUsage) = ReportSelection.Usage::"S.Work Order",
          ReportSelection.Usage::"P.Test" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit228.txt:65` — `REPORT.RUN(ReportSelection."Report ID",TRUE,FALSE,PurchHeader);`
- **object_run** — CASE (ReportUsage) = ReportSelection.Usage::"B.Recon.Test" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit228.txt:67` — `REPORT.RUN(ReportSelection."Report ID",TRUE,FALSE,BankAccRecon);`
- **object_run** — CASE (ReportUsage) = ReportSelection.Usage::"SM.Invoice" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit228.txt:69` — `REPORT.RUN(ReportSelection."Report ID",TRUE,FALSE,ServiceHeader);`
- **object_run** — CASE (ReportUsage) = ReportSelection.Usage::"P.Return" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit228.txt:71` — `REPORT.RUN(ReportSelection."Report ID",TRUE,FALSE,InvtPeriod);`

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
  - Evidence: `Codeunit229.txt:47` — `SalesHeader.SETRANGE("No.",SalesHeader."No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:48` — `SalesSetup.GET;`
- **record_filter** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:50` — `SalesLine.RESET;`
- **record_filter** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:51` — `SalesLine.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:52` — `SalesLine.SETRANGE("Document No.",SalesHeader."No.");`
- **record_lookup** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:53` — `SalesLine.FINDFIRST;`
- **record_lookup** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:55` — `SalesHeader.GET(SalesHeader."Document Type",SalesHeader."No.");`
- **commit** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:56` — `COMMIT;`
- **record_filter** — CASE (SalesHeader."Document Type") = SalesHeader."Document Type"::Quote (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:60` — `ReportSelections.SETRANGE(Usage,ReportSelections.Usage::"S.Quote");`
- **record_filter** — CASE (SalesHeader."Document Type") = SalesHeader."Document Type"::"Blanket Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:62` — `ReportSelections.SETRANGE(Usage,ReportSelections.Usage::"S.Blanket");`
- **record_filter** — CASE (SalesHeader."Document Type") = SalesHeader."Document Type"::Order (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:64` — `ReportSelections.SETRANGE(Usage,ReportSelections.Usage::"S.Order");`
- **record_filter** — CASE (SalesHeader."Document Type") = SalesHeader."Document Type"::"Return Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:66` — `ReportSelections.SETRANGE(Usage,ReportSelections.Usage::"SM.Credit Memo");`
- **exit** — CASE (SalesHeader."Document Type") ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:68` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:70` — `ReportSelections.SETFILTER("Report ID",'<>0');`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:71` — `ReportSelections.FIND('-');`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:77-78` — `REPORT.RUNMODAL(ReportSelections."Report ID",TRUE,FALSE,SalesHeader)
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
  - Evidence: `Codeunit414.txt:383-387` — `WITH SalesHeader DO BEGIN
        //----- 27 Juli 2018 HSL---------
        IF "Document Type" = "Document Type"::"Return Order" THEN
          IF CONFIRM('Apakah RSO ini memiliki COS Pengganti ?') THEN BEGIN
            SalesHeader1.SETRANGE(SalesHeader1."Document Type",SalesHeader1."Document Type"::Order);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:383-387` — `WITH SalesHeader DO BEGIN
        //----- 27 Juli 2018 HSL---------
        IF "Document Type" = "Document Type"::"Return Order" THEN
          IF CONFIRM('Apakah RSO ini memiliki COS Pengganti ?') THEN BEGIN
            SalesHeader1.SETRANGE(SalesHeader1."Document Type",SalesHeader1."Document Type"::Order);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:388` — `SalesHeader1.SETRANGE(SalesHeader1."Responsibility Center","Responsibility Center");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:391` — `SalesHeader1.SETRANGE(SalesHeader1."Ex.Faktur Pengganti",TRUE);`
- **exit** — IF (PAGE.RUNMODAL(PAGE::"Sales Order List",SalesHeader1)=ACTION::LookupOK) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:395` — `EXIT;`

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
  - Evidence: `Codeunit414.txt:209-211` — `WITH SalesHeader DO BEGIN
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
  - Evidence: `Codeunit414.txt:339` — `UserSetup.GET(USERID);`
- **exit** — IF (UserSetup."Unlimited Sales Approval") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:341` — `EXIT(TRUE);`
- **error** — IF (AppAmountLCY > UserSetup."Sales Amount Approval Limit") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:344` — `ERROR(Text002);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:346` — `EXIT(TRUE);`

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
| Table 414 | INSERT | 1 |
| Table 426 | INSERT | 1 |
| Table 36 | MODIFY | 1 |
| Table 98 | MODIFY | 1 |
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
  - Evidence: `Codeunit427.txt:123` — `GLSetup.MODIFY;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit427.txt:124` — `Customer.GET(SalesHeader."Sell-to Customer No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit427.txt:147` — `OutboxTransaction.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit427.txt:160-161` — `WITH ICOutBoxSalesLine DO BEGIN
        SalesLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit427.txt:162` — `SalesLine.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit427.txt:163` — `SalesLine.SETRANGE("Document No.",SalesHeader."No.");`
- **record_write** — IF (LinesCreated) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit427.txt:193` — `ICOutBoxSalesHeader.INSERT;`
- **record_write** — IF (LinesCreated) THEN → IF (NOT Post) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit427.txt:196` — `SalesHeader.MODIFY;`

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
  - Evidence: `Codeunit439.txt:319` — `ApprovalTemplate.SETCURRENTKEY("Table ID","Document Type",Enabled,"Department Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:322` — `ApprovalTemplate.SETRANGE("Table ID",DATABASE::"Sales Header");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:323` — `ApprovalTemplate.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:324` — `ApprovalTemplate.SETRANGE(Enabled,TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:326` — `ApprovalTemplate.SETRANGE("Department Code",SalesHeader."Shortcut Dimension 1 Code");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:328` — `EXIT(NOT ApprovalTemplate.ISEMPTY);`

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
  - Evidence: `Codeunit439.txt:375` — `AddApproversTemp.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:376` — `AddApproversTemp.DELETEALL;`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → IF (SalesHeader."Salesperson Code" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:384-385` — `ERROR(STRSUBSTNO(Text022,SalesHeader.FIELDCAPTION("Salesperson Code"),
                  FORMAT(SalesHeader."Document Type"),SalesHeader."No."));`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:391` — `UserSetup.SETCURRENTKEY("Salespers./Purch. Code");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:392` — `UserSetup.SETRANGE("Salespers./Purch. Code",SalesHeader."Salesperson Code");`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" → IF (NOT UserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:394-395` — `ERROR(Text008,UserSetup."User ID",UserSetup.FIELDCAPTION("Salespers./Purch. Code"),
                      UserSetup."Salespers./Purch. Code");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" → IF (NOT UserSetup."Unlimited Sales Approval" AND
                     ((ApprovalAmountLCY > UserSetup."Sales Amount Approval Limit") OR
                      (UserSetup."Sales Amount Approval Limit" = 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:406` — `UserSetup.RESET;`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" → IF (NOT UserSetup."Unlimited Sales Approval" AND
                     ((ApprovalAmountLCY > UserSetup."Sales Amount Approval Limit") OR
                      (UserSetup."Sales Amount Approval Limit" = 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:407` — `UserSetup.SETCURRENTKEY("User ID");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" → IF (NOT UserSetup."Unlimited Sales Approval" AND
                     ((ApprovalAmountLCY > UserSetup."Sales Amount Approval Limit") OR
                      (UserSetup."Sales Amount Approval Limit" = 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:408` — `UserSetup.SETRANGE("User ID",ApproverId);`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" → IF (NOT UserSetup."Unlimited Sales Approval" AND
                     ((ApprovalAmountLCY > UserSetup."Sales Amount Approval Limit") OR
                      (UserSetup."Sales Amount Approval Limit" = 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:409-411` — `REPEAT
                      IF NOT UserSetup.FINDFIRST THEN
                        ERROR(Text006,ApproverId);`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" → IF (NOT UserSetup."Unlimited Sales Approval" AND
                     ((ApprovalAmountLCY > UserSetup."Sales Amount Approval Limit") OR
                      (UserSetup."Sales Amount Approval Limit" = 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:416` — `UserSetup.SETRANGE("User ID",UserSetup."Approver ID");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:426` — `AddApproversTemp.SETCURRENTKEY("Sequence No.");`
- **record_lookup** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Credit Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:437` — `Cust.GET(SalesHeader."Bill-to Customer No.");`
- **record_calculation** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Credit Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:438` — `ApprovalTemplates.CALCFIELDS("Additional Approvers");`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Credit Limits" → IF (NOT ApprovalTemplates."Additional Approvers") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:440` — `ERROR(Text023);`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Credit Limits" → IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:449` — `UserSetup.SETCURRENTKEY("Salespers./Purch. Code");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Credit Limits" → IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:450` — `UserSetup.SETRANGE("Salespers./Purch. Code",SalesHeader."Salesperson Code");`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Credit Limits" → IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) ELSE → IF (NOT UserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:452-453` — `ERROR(Text008,UserSetup."User ID",UserSetup.FIELDCAPTION("Salespers./Purch. Code"),
                        UserSetup."Salespers./Purch. Code");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Credit Limits" → IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:459` — `AddApproversTemp.SETCURRENTKEY("Sequence No.");`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Request Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:469` — `ERROR(STRSUBSTNO(Text024,FORMAT(ApprovalTemplates."Limit Type")));`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"No Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:473` — `UserSetup.SETCURRENTKEY("Salespers./Purch. Code");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"No Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:474` — `UserSetup.SETRANGE("Salespers./Purch. Code",SalesHeader."Salesperson Code");`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"No Limits" → IF (NOT UserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:476-477` — `ERROR(Text008,UserSetup."User ID",UserSetup.FIELDCAPTION("Salespers./Purch. Code"),
                      UserSetup."Salespers./Purch. Code");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"No Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:485` — `AddApproversTemp.SETCURRENTKEY("Sequence No.");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:501` — `UserSetup.SETRANGE("User ID",USERID);`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" → IF (NOT UserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:503` — `ERROR(Text005,USERID);`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" → IF (NOT UserSetup."Unlimited Sales Approval" AND
                   ((ApprovalAmountLCY > UserSetup."Sales Amount Approval Limit") OR
                    (UserSetup."Sales Amount Approval Limit" = 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:512-513` — `REPEAT
                    UserSetup.SETRANGE("User ID",UserSetup."Approver ID");`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" → IF (NOT UserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:515` — `ERROR(Text005,UserSetup."Approver ID");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:527` — `AddApproversTemp.SETCURRENTKEY("Sequence No.");`
- **record_lookup** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Credit Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:538` — `Cust.GET(SalesHeader."Bill-to Customer No.");`
- **record_calculation** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Credit Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:540` — `ApprovalTemplates.CALCFIELDS("Additional Approvers");`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Credit Limits" → IF (NOT ApprovalTemplates."Additional Approvers") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:542` — `ERROR(Text023);`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Credit Limits" → IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:551` — `UserSetup.SETRANGE("User ID",USERID);`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Credit Limits" → IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) ELSE → IF (NOT UserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:553` — `ERROR(Text005,USERID);`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Credit Limits" → IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:559` — `AddApproversTemp.SETCURRENTKEY("Sequence No.");`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Request Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:569` — `ERROR(STRSUBSTNO(Text024,FORMAT(ApprovalTemplates."Limit Type")));`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"No Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:573` — `UserSetup.SETRANGE("User ID",USERID);`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"No Limits" → IF (NOT UserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:575` — `ERROR(Text005,USERID);`
- **record_lookup** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::" " (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:588` — `Cust.GET(SalesHeader."Bill-to Customer No.");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::" " → IF (NOT IsCreditLimits(ApprovalTemplates) OR InsertEntries) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:600` — `AddApproversTemp.SETCURRENTKEY("Sequence No.");`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::" " → IF (NOT IsCreditLimits(ApprovalTemplates) OR InsertEntries) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:608` — `ERROR(Text027);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:613` — `EXIT(TRUE);`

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
| Table 36 | MODIFY | 1 |
| Table 36 | READ | 1 |
| Table 36 | REF | 1 |
| Table 36 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (NOT IsOpenStatusSet) THEN → IF (DocReleased) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1659` — `SalesHeader.GET(SalesHeader."Document Type",SalesHeader."No.");`
- **record_write** — IF (DocReleased) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1672` — `SalesHeader.MODIFY(TRUE);`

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
  - Evidence: `Codeunit439.txt:1108` — `EXIT(TRUE);`
- **error** — IF (NOT (PurchaseHeader.Status IN [PurchaseHeader.Status::Released,PurchaseHeader.Status::"Pending Prepayment"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1110` — `ERROR(Text013,PurchaseHeader."Document Type",PurchaseHeader."No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1111` — `EXIT(TRUE);`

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
  - Evidence: `Codeunit439.txt:1099` — `EXIT(TRUE);`
- **error** — IF (NOT (SalesHeader.Status IN [SalesHeader.Status::Released,SalesHeader.Status::"Pending Prepayment"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1101` — `ERROR(Text013,SalesHeader."Document Type",SalesHeader."No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1102` — `EXIT(TRUE);`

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
  - Evidence: `Codeunit439.txt:352` — `SalesLines.SETCURRENTKEY("Document Type","Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:353` — `SalesLines.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:354` — `SalesLines.SETRANGE("Document No.",SalesHeader."No.");`
- **exit** — IF (SalesLines.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:356-358` — `REPEAT
          IF (SalesLines.Quantity <> 0) AND (SalesLines."Line Amount" <> 0) THEN
            EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:361` — `EXIT(FALSE);`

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
  - Evidence: `Codeunit439.txt:1546` — `ERROR(Text004);`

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
| Table 5107 | INSERT | 1 |
| Table 37 | READ | 4 |
| Table 36 | REF | 1 |
| Table 5107 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5063.txt:67` — `SalesHeaderArchive.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5063.txt:73` — `SalesLine.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5063.txt:74` — `SalesLine.SETRANGE("Document No.",SalesHeader."No.");`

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
  - Evidence: `Codeunit5700.txt:55` — `CompanyInfo.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:63` — `EXIT(SalesUserRespCenter);`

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
  - Evidence: `Codeunit5700.txt:184` — `EXIT('KPC DAERAH');`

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
  - Evidence: `Codeunit5752.txt:190-192` — `WITH SalesHeader DO BEGIN
        IF NOT ("Shipping Advice" = "Shipping Advice"::Complete) THEN
          EXIT(FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:194` — `SalesLine.SETCURRENTKEY("Document Type",Type,"No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:195` — `SalesLine.SETRANGE("Document Type","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:196` — `SalesLine.SETRANGE("Document No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:197` — `SalesLine.SETRANGE(Type,SalesLine.Type::Item);`
- **record_filter** — IF (SalesLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:200` — `SalesLine2.SETCURRENTKEY("Document Type","Document No.","Location Code");`
- **record_filter** — IF (SalesLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:201` — `SalesLine2.SETFILTER("Location Code",'<> %1',SalesLine."Location Code");`
- **error** — IF (SalesLine.FINDSET) THEN → IF (NOT SalesLine2.ISEMPTY) THEN → IF (ShowError) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:204-205` — `ERROR(Text001,FIELDCAPTION("Shipping Advice"),"Shipping Advice",
                SalesOrder.CAPTION,"No.",SalesLine.Type);`
- **exit** — IF (SalesLine.FINDSET) THEN → IF (NOT SalesLine2.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:206` — `EXIT(TRUE);`
- **record_lookup** — IF (SalesLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:210` — `TotalNoOfRecords := SalesLine.COUNT;`
- **exit** — IF (SalesLine.FINDSET) THEN → IF (EqualItemVariant(CurrItemVariant,SalesLine."No.",SalesLine."Variant Code")) ELSE → IF (CheckAvailability(
                   CurrItemVariant,QtyOutstandingBase,SalesLine."Location Code",
                   SalesOrder.CAPTION,DATABASE::"Sales Line","Document Type","No.",ShowError)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:220` — `EXIT(TRUE);`
- **exit** — IF (SalesLine.FINDSET) THEN → IF (RecordNo = TotalNoOfRecords) THEN → IF (CheckAvailability(
                   CurrItemVariant,QtyOutstandingBase,SalesLine."Location Code",
                   SalesOrder.CAPTION,DATABASE::"Sales Line","Document Type","No.",ShowError)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:229` — `EXIT(TRUE);`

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
  - Evidence: `Codeunit5752.txt:363` — `WhseRqst.SETFILTER("Location Code",LocationCode);`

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
  - Evidence: `Codeunit5752.txt:348` — `MESSAGE(Text004,WarehouseRequest.TABLECAPTION);`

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
  - Evidence: `Codeunit6620.txt:884-887` — `WITH ToSalesHeader DO
        CASE "Document Type" OF
          "Document Type"::Order:
            PAGE.RUN(PAGE::"Sales Order",ToSalesHeader);`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:888-889` — `"Document Type"::Invoice:
            PAGE.RUN(PAGE::"Sales Invoice",ToSalesHeader);`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:890-891` — `"Document Type"::"Return Order":
            PAGE.RUN(PAGE::"Sales Return Order",ToSalesHeader);`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:892-893` — `"Document Type"::"Credit Memo":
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
| Table 37 | INSERT | 1 |
| Table 170 | READ | 1 |
| Table 171 | READ | 3 |
| Table 37 | READ | 2 |
| Table 4 | READ | 1 |
| Table 37 | VALIDATE | 7 |
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (SalesHeader."Currency Code" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table172.txt:110` — `Currency.GET(SalesHeader."Currency Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table172.txt:112` — `StdCustSalesCode.TESTFIELD(Code);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table172.txt:113` — `StdCustSalesCode.TESTFIELD("Customer No.",SalesHeader."Sell-to Customer No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table172.txt:114` — `StdSalesCode.GET(StdCustSalesCode.Code);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table172.txt:115` — `StdSalesCode.TESTFIELD("Currency Code",SalesHeader."Currency Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table172.txt:116` — `StdSalesLine.SETRANGE("Standard Sales Code",StdCustSalesCode.Code);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table172.txt:119` — `SalesLine.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table172.txt:120` — `SalesLine.SETRANGE("Document No.",SalesHeader."No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table172.txt:131` — `SalesLine.VALIDATE(Type,StdSalesLine.Type);`
- **record_validation** — IF (StdSalesLine.Type = StdSalesLine.Type::" ") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table172.txt:133` — `SalesLine.VALIDATE("No.",StdSalesLine."No.");`
- **record_validation** — IF (StdSalesLine.Type = StdSalesLine.Type::" ") ELSE → IF (NOT StdSalesLine.EmptyLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table172.txt:137` — `StdSalesLine.TESTFIELD("No.");`
- **record_validation** — IF (StdSalesLine.Type = StdSalesLine.Type::" ") ELSE → IF (NOT StdSalesLine.EmptyLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table172.txt:138` — `SalesLine.VALIDATE("No.",StdSalesLine."No.");`
- **record_validation** — IF (StdSalesLine.Type = StdSalesLine.Type::" ") ELSE → IF (NOT StdSalesLine.EmptyLine) THEN → IF (StdSalesLine."Variant Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table172.txt:140` — `SalesLine.VALIDATE("Variant Code",StdSalesLine."Variant Code");`
- **record_validation** — IF (StdSalesLine.Type = StdSalesLine.Type::" ") ELSE → IF (NOT StdSalesLine.EmptyLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table172.txt:141` — `SalesLine.VALIDATE(Quantity,StdSalesLine.Quantity);`
- **record_validation** — IF (StdSalesLine.Type = StdSalesLine.Type::" ") ELSE → IF (NOT StdSalesLine.EmptyLine) THEN → IF (StdSalesLine."Unit of Measure Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table172.txt:143` — `SalesLine.VALIDATE("Unit of Measure Code",StdSalesLine."Unit of Measure Code");`
- **record_validation** — IF (StdSalesLine.Type = StdSalesLine.Type::" ") ELSE → IF (NOT StdSalesLine.EmptyLine) THEN → IF ((StdSalesLine.Type = StdSalesLine.Type::"G/L Account") OR
                 (StdSalesLine.Type = StdSalesLine.Type::"Charge (Item)")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table172.txt:148-151` — `SalesLine.VALIDATE(
                  "Unit Price",
                  ROUND(StdSalesLine."Amount Excl. VAT" *
                    (SalesLine."VAT %" / 100 * Factor + 1),Currency."Unit-Amount Rounding Precision"));`
- **record_write** — IF (StdSalesLine.InsertLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table172.txt:161` — `SalesLine.INSERT(TRUE);`

---

### Codeunit 229.SaveSalesHeaderReportAsPdf

- Depth: 3
- Call path: Page 42 → Codeunit 229.EmailSalesHeader → Codeunit 229.DoPrintSalesHeader → Codeunit 229.SaveSalesHeaderReportAsPdf
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **error** — IF (NOT EXISTS(ServerAttachmentFilePath)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:90` — `ERROR(ServerSaveAsPdfFailedErr);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:92` — `EXIT(ServerAttachmentFilePath);`

---

### Codeunit 260.EmailFileFromSalesHeader

- Depth: 3
- Call path: Page 42 → Codeunit 229.EmailSalesHeader → Codeunit 229.DoPrintSalesHeader → Codeunit 260.EmailFileFromSalesHeader
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 396.GetNextNo3

- Depth: 3
- Call path: Page 42.SetDocNoVisible → Codeunit 1400.SalesDocumentNoIsVisible → Codeunit 1400.ForceShowNoSeriesForDocNo → Codeunit 396.GetNextNo3
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 309 | MODIFY | 1 |
| Table 308 | READ | 1 |
| Table 309 | READ | 3 |
| Table 309 | VALIDATE | 1 |
| Table 309 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:247` — `NoSeries.GET(NoSeriesCode);`
- **exit** — IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) THEN → IF (NOT NoSeriesLine.FINDFIRST) THEN → IF (NoErrorsOrWarnings) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:251` — `EXIT('');`
- **record_filter** — IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) THEN → IF (NOT NoSeriesLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:252` — `NoSeriesLine.SETRANGE("Starting Date");`
- **error** — IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) THEN → IF (NOT NoSeriesLine.FINDFIRST) THEN → IF (NOT NoSeriesLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:254-256` — `ERROR(
              Text004,
              NoSeriesCode,SeriesDate);`
- **error** — IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) THEN → IF (NOT NoSeriesLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:257-259` — `ERROR(
            Text005,
            NoSeriesCode);`
- **exit** — IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) THEN → IF (NoErrorsOrWarnings) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:266` — `EXIT('');`
- **error** — IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:267-269` — `ERROR(
          Text006,
          NoSeries.Code,NoSeriesLine."Last Date Used");`
- **exit** — IF (NoSeriesLine."Last No. Used" = '') THEN → IF (NoErrorsOrWarnings AND (NoSeriesLine."Starting No." = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:274` — `EXIT('');`
- **record_validation** — IF (NoSeriesLine."Last No. Used" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:275` — `NoSeriesLine.TESTFIELD("Starting No.");`
- **exit** — IF ((NoSeriesLine."Ending No." <> '') AND
         (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending No.")) THEN → IF (NoErrorsOrWarnings) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:286` — `EXIT('');`
- **error** — IF ((NoSeriesLine."Ending No." <> '') AND
         (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:287-289` — `ERROR(
          Text007,
          NoSeriesLine."Ending No.",NoSeriesCode);`
- **exit** — IF ((NoSeriesLine."Ending No." <> '') AND
         (NoSeriesLine."Warning No." <> '') AND
         (NoSeriesLine."Last No. Used" >= NoSeriesLine."Warning No.") AND
         (NoSeriesCode <> WarningNoSeriesCode) AND
         (TryNoSeriesCode = '')) THEN → IF (NoErrorsOrWarnings) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:298` — `EXIT('');`
- **message** — IF ((NoSeriesLine."Ending No." <> '') AND
         (NoSeriesLine."Warning No." <> '') AND
         (NoSeriesLine."Last No. Used" >= NoSeriesLine."Warning No.") AND
         (NoSeriesCode <> WarningNoSeriesCode) AND
         (TryNoSeriesCode = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:300-302` — `MESSAGE(
          Text007,
          NoSeriesLine."Ending No.",NoSeriesCode);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:304` — `NoSeriesLine.VALIDATE(Open);`
- **record_write** — IF (ModifySeries) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:307` — `NoSeriesLine.MODIFY`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:310` — `EXIT(NoSeriesLine."Last No. Used");`

---

### Codeunit 400.AddCC

- Depth: 3
- Call path: Page 42 → Codeunit 439.CancelSalesApprovalRequest → Codeunit 440.SendSalesCancellationsMail → Codeunit 400.AddCC
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (Result <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit400.txt:95` — `ERROR(Text003,Result);`

---

### Codeunit 400.AppendBody

- Depth: 3
- Call path: Page 42 → Codeunit 439.CancelSalesApprovalRequest → Codeunit 440.SendSalesCancellationsMail → Codeunit 400.AppendBody
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (Result <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit400.txt:114` — `ERROR(Text003,Result);`

---

### Codeunit 400.CreateMessage

- Depth: 3
- Call path: Page 42 → Codeunit 439.CancelSalesApprovalRequest → Codeunit 440.SendSalesCancellationsMail → Codeunit 400.CreateMessage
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

- Depth: 3
- Call path: Page 42 → Codeunit 439.CancelSalesApprovalRequest → Codeunit 440.SendMail → Codeunit 400.Send
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (NOT TrySend) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit400.txt:75` — `ERROR(Text003,SendResult+' : '+RecipientList);`

---

### Codeunit 408.CopyDocDimtoICDocDim

- Depth: 3
- Call path: Page 42 → Codeunit 427.SendSalesDoc → Codeunit 427.CreateOutboxSalesDocTrans → Codeunit 408.CopyDocDimtoICDocDim
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 480 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1236` — `DimSetEntry.SETRANGE("Dimension Set ID",DimSetEntryID);`
- **record_write** — IF ((ICDim <> '') AND (ICDimValue <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1249` — `InOutBoxDocDim.INSERT;`

---

### Codeunit 414.ReopenATOs

- Depth: 3
- Call path: Page 42 → Codeunit 414.PerformManualReopen → Codeunit 414.Reopen → Codeunit 414.ReopenATOs
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:369` — `SalesLine.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:370` — `SalesLine.SETRANGE("Document No.",SalesHeader."No.");`

---

### Codeunit 427.GetGLSetup

- Depth: 3
- Call path: Page 42 → Codeunit 427.SendSalesDoc → Codeunit 427.CreateOutboxSalesDocTrans → Codeunit 427.GetGLSetup
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 98 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (NOT GLSetupFound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit427.txt:1496` — `GLSetup.GET;`

---

### Codeunit 427.UpdateICOutboxSalesLineReceiptShipment

- Depth: 3
- Call path: Page 42 → Codeunit 427.SendSalesDoc → Codeunit 427.CreateOutboxSalesDocTrans → Codeunit 427.UpdateICOutboxSalesLineReceiptShipment
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 110 | READ | 1 |
| Table 6660 | READ | 1 |

---

### Codeunit 439.ApproveApprovalRequest

- Depth: 3
- Call path: Page 42 → Codeunit 439.SendSalesApprovalRequest → Codeunit 439.FinishApprovalEntrySales → Codeunit 439.ApproveApprovalRequest
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 454 | MODIFY | 2 |
| Table 36 | READ | 3 |
| Table 38 | READ | 2 |
| Table 452 | READ | 1 |
| Table 454 | READ | 6 |
| Table 36 | REF | 3 |
| Table 454 | WRITE | 2 |

**Source-level effects by branch**

- **exit** — IF (ApprovalEntry."Table ID" <> 0) THEN → IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") THEN → IF (SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")) THEN → IF (NOT SalesHeader.CheckCustomerCreated(TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:952` — `EXIT(FALSE);`
- **record_write** — IF (ApprovalEntry."Table ID" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:956` — `ApprovalEntry.MODIFY;`
- **record_filter** — IF (ApprovalEntry."Table ID" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:957` — `NextApprovalEntry.SETCURRENTKEY("Table ID","Document Type","Document No.");`
- **record_filter** — IF (ApprovalEntry."Table ID" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:958` — `NextApprovalEntry.SETRANGE("Table ID",ApprovalEntry."Table ID");`
- **record_filter** — IF (ApprovalEntry."Table ID" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:959` — `NextApprovalEntry.SETRANGE("Document Type",ApprovalEntry."Document Type");`
- **record_filter** — IF (ApprovalEntry."Table ID" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:960` — `NextApprovalEntry.SETRANGE("Document No.",ApprovalEntry."Document No.");`
- **record_filter** — IF (ApprovalEntry."Table ID" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:961` — `NextApprovalEntry.SETFILTER(Status,'%1|%2',NextApprovalEntry.Status::Created,NextApprovalEntry.Status::Open);`
- **exit** — IF (ApprovalEntry."Table ID" <> 0) THEN → IF (NextApprovalEntry.FINDFIRST) THEN → IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:964` — `EXIT(FALSE);`
- **record_write** — IF (ApprovalEntry."Table ID" <> 0) THEN → IF (NextApprovalEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:970` — `NextApprovalEntry.MODIFY;`
- **exit** — IF (ApprovalEntry."Table ID" <> 0) THEN → IF (NextApprovalEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:980` — `EXIT(FALSE);`
- **exit** — IF (ApprovalEntry."Table ID" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:988` — `EXIT(TRUE);`

---

### Codeunit 439.CalcSalesDocAmount

- Depth: 3
- Call path: Page 42 → Codeunit 414.PerformManualRelease → Codeunit 414.TestApprovalLimit → Codeunit 439.CalcSalesDocAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 439.CheckAddApprovers

- Depth: 3
- Call path: Page 42 → Codeunit 439.SendSalesApprovalRequest → Codeunit 439.FindApproverSales → Codeunit 439.CheckAddApprovers
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 464 | READ | 1 |

**Source-level effects by branch**

- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1317` — `AppTemplate.CALCFIELDS("Additional Approvers");`

---

### Codeunit 439.CheckApprPurchaseDocument

- Depth: 3
- Call path: Page 42.ActionPostInvoiceClick → Codeunit 439.PrePostApprovalCheck → Codeunit 439.PrePostApprovalCheckPurch → Codeunit 439.CheckApprPurchaseDocument
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 464 | READ | 6 |
| Table 38 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:336` — `ApprovalTemplate.SETCURRENTKEY("Table ID","Document Type",Enabled,"Department Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:339` — `ApprovalTemplate.SETRANGE("Table ID",DATABASE::"Purchase Header");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:340` — `ApprovalTemplate.SETRANGE("Document Type",PurchaseHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:341` — `ApprovalTemplate.SETRANGE(Enabled,TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:343` — `ApprovalTemplate.SETRANGE("Department Code",PurchaseHeader."Shortcut Dimension 1 Code");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:345` — `EXIT(NOT ApprovalTemplate.ISEMPTY);`

---

### Codeunit 439.CheckCreditLimit

- Depth: 3
- Call path: Page 42 → Codeunit 439.SendSalesApprovalRequest → Codeunit 439.FindApproverSales → Codeunit 439.CheckCreditLimit
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 18 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (NOT Customer.GET(SalesHeader."Bill-to Customer No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1311` — `EXIT(0);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1312` — `EXIT(Customer.CalcAvailableCredit);`

---

### Codeunit 439.InsertAddApprovers

- Depth: 3
- Call path: Page 42 → Codeunit 439.SendSalesApprovalRequest → Codeunit 439.FindApproverSales → Codeunit 439.InsertAddApprovers
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 465 | READ | 7 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1294` — `AddApprovers.SETCURRENTKEY("Sequence No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1295` — `AddApprovers.SETRANGE("Approval Code",AppTemplate."Approval Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1296` — `AddApprovers.SETRANGE("Approval Type",AppTemplate."Approval Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1297` — `AddApprovers.SETRANGE("Document Type",AppTemplate."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1298` — `AddApprovers.SETRANGE("Limit Type",AppTemplate."Limit Type");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1302` — `AddApproversTemp.INSERT;`

---

### Codeunit 439.IsCreditLimits

- Depth: 3
- Call path: Page 42 → Codeunit 439.SendSalesApprovalRequest → Codeunit 439.FindApproverSales → Codeunit 439.IsCreditLimits
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1741` — `EXIT(ApprovalTemplates."Limit Type" = ApprovalTemplates."Limit Type"::"Credit Limits")`

---

### Codeunit 439.MakeSalesHeaderApprovalEntry

- Depth: 3
- Call path: Page 42 → Codeunit 439.SendSalesApprovalRequest → Codeunit 439.FindApproverSales → Codeunit 439.MakeSalesHeaderApprovalEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 36 | REF | 1 |

---

### Codeunit 440.FillSalesTemplate

- Depth: 3
- Call path: Page 42 → Codeunit 439.CancelSalesApprovalRequest → Codeunit 440.SendSalesCancellationsMail → Codeunit 440.FillSalesTemplate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 440.GetEmailAddress

- Depth: 3
- Call path: Page 42 → Codeunit 439.CancelSalesApprovalRequest → Codeunit 440.SendSalesCancellationsMail → Codeunit 440.GetEmailAddress
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 91 | READ | 3 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit440.txt:563` — `UserSetup.GET(AppEntry."Sender ID");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit440.txt:564` — `UserSetup.TESTFIELD("E-Mail");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit440.txt:566` — `UserSetup.GET(AppEntry."Approver ID");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit440.txt:567` — `UserSetup.TESTFIELD("E-Mail");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit440.txt:569` — `UserSetup.GET(USERID);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit440.txt:570` — `UserSetup.TESTFIELD("E-Mail");`

---

### Codeunit 440.SendSalesApprovalsMail

- Depth: 3
- Call path: Page 42 → Codeunit 439.SendSalesApprovalRequest → Codeunit 439.FinishApprovalEntrySales → Codeunit 440.SendSalesApprovalsMail
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 440.SetTemplate

- Depth: 3
- Call path: Page 42 → Codeunit 439.CancelSalesApprovalRequest → Codeunit 440.SendSalesCancellationsMail → Codeunit 440.SetTemplate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 452 | READ | 2 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit440.txt:742` — `AppSetup.GET;`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit440.txt:743` — `AppSetup.CALCFIELDS("Approval Template");`
- **error** — IF (NOT AppSetup."Approval Template".HASVALUE) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit440.txt:745` — `ERROR(Text040);`

---

### Codeunit 442.Code

- Depth: 3
- Call path: Page 42 → Codeunit 443.PostPrepmtCrMemoYN → Codeunit 442.CreditMemo → Codeunit 442.Code
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 20

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 461 | DELETEALL | 1 |
| Table 113 | INSERT | 1 |
| Table 115 | INSERT | 1 |
| Table 461 | MODIFY | 1 |
| Table 18 | READ | 2 |
| Table 21 | READ | 2 |
| Table 242 | READ | 1 |
| Table 311 | READ | 1 |
| Table 461 | READ | 8 |
| Table 98 | READ | 1 |
| Table 112 | REF | 1 |
| Table 113 | REF | 1 |
| Table 114 | REF | 1 |
| Table 115 | REF | 1 |
| Table 113 | WRITE | 1 |
| Table 115 | WRITE | 1 |
| Table 461 | WRITE | 2 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:97` — `GLSetup.GET;`
- **error** — IF (NOT CheckOpenPrepaymentLines(SalesHeader,DocumentType)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:108` — `ERROR(Text001);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:113` — `Cust.GET("Sell-to Customer No.");`
- **record_lookup** — IF ("Bill-to Customer No." <> "Sell-to Customer No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:116` — `Cust.GET("Bill-to Customer No.");`
- **commit** — CASE (DocumentType) = DocumentType::Invoice → IF ("Prepayment No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:131` — `COMMIT;`
- **commit** — CASE (DocumentType) = DocumentType::"Credit Memo" → IF ("Prepmt. Cr. Memo No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:144` — `COMMIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:159` — `SalesSetup.GET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:160` — `SourceCodeSetup.GET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:203` — `PrepmtInvBuffer.DELETEALL;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:208` — `PrepmtInvBuffer.FIND('-');`
- **record_write** — CASE (DocumentType) = DocumentType::Invoice (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:250` — `SalesInvLine.INSERT;`
- **record_write** — CASE (DocumentType) = DocumentType::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:286` — `SalesCrMemoLine.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:298` — `PrepmtInvBuffer.SETRANGE(Adjustment,FALSE);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:299` — `PrepmtInvBuffer.FINDSET(TRUE);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:309` — `PrepmtInvBuffer.MODIFY;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:312` — `PrepmtInvBuffer.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:313` — `PrepmtInvBuffer.SETCURRENTKEY(Adjustment);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:314` — `PrepmtInvBuffer.FIND('+');`
- **record_lookup** — IF ("Bal. Account No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:419` — `CustLedgEntry.FINDLAST;`
- **record_calculation** — IF ("Bal. Account No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:446` — `CustLedgEntry.CALCFIELDS(Amount);`

---

### Codeunit 443.PrintReport

- Depth: 3
- Call path: Page 42 → Codeunit 443.PostPrepmtCrMemoYN → Codeunit 443.GetReport → Codeunit 443.PrintReport
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 77 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit443.txt:88` — `ReportSelection.SETRANGE(Usage,ReportUsage);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit443.txt:89` — `ReportSelection.FIND('-');`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit443.txt:90-91` — `REPEAT
        ReportSelection.TESTFIELD("Report ID");`
- **object_run** — CASE (ReportUsage) = ReportSelection.Usage::"S.Invoice" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit443.txt:94` — `REPORT.RUN(ReportSelection."Report ID",FALSE,FALSE,SalesInvHeader);`
- **object_run** — CASE (ReportUsage) = ReportSelection.Usage::"S.Cr.Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit443.txt:96` — `REPORT.RUN(ReportSelection."Report ID",FALSE,FALSE,SalesCrMemoHeader);`

---

### Codeunit 447.CopyLinks

- Depth: 3
- Call path: Page 42 → Codeunit 5063.ArchiveSalesDocument → Codeunit 5063.StoreSalesDocument → Codeunit 447.CopyLinks
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5063.GetNextVersionNo

- Depth: 3
- Call path: Page 42 → Codeunit 5063.ArchiveSalesDocument → Codeunit 5063.StoreSalesDocument → Codeunit 5063.GetNextVersionNo
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5107 | READ | 4 |
| Table 5109 | READ | 4 |
| Table 36 | REF | 1 |
| Table 38 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — CASE (TableId) = DATABASE::"Sales Header" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5063.txt:330` — `SalesHeaderArchive.SETRANGE("Document Type",DocType);`
- **record_filter** — CASE (TableId) = DATABASE::"Sales Header" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5063.txt:331` — `SalesHeaderArchive.SETRANGE("No.",DocNo);`
- **record_filter** — CASE (TableId) = DATABASE::"Sales Header" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5063.txt:332` — `SalesHeaderArchive.SETRANGE("Doc. No. Occurrence",DocNoOccurrence);`
- **exit** — CASE (TableId) = DATABASE::"Sales Header" → IF (SalesHeaderArchive.FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5063.txt:334` — `EXIT(SalesHeaderArchive."Version No." + 1);`
- **exit** — CASE (TableId) = DATABASE::"Sales Header" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5063.txt:336` — `EXIT(1);`
- **record_filter** — CASE (TableId) = DATABASE::"Purchase Header" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5063.txt:341` — `PurchHeaderArchive.SETRANGE("Document Type",DocType);`
- **record_filter** — CASE (TableId) = DATABASE::"Purchase Header" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5063.txt:342` — `PurchHeaderArchive.SETRANGE("No.",DocNo);`
- **record_filter** — CASE (TableId) = DATABASE::"Purchase Header" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5063.txt:343` — `PurchHeaderArchive.SETRANGE("Doc. No. Occurrence",DocNoOccurrence);`
- **exit** — CASE (TableId) = DATABASE::"Purchase Header" → IF (PurchHeaderArchive.FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5063.txt:345` — `EXIT(PurchHeaderArchive."Version No." + 1);`
- **exit** — CASE (TableId) = DATABASE::"Purchase Header" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5063.txt:347` — `EXIT(1);`

---

### Codeunit 5063.StoreSalesDocumentComments

- Depth: 3
- Call path: Page 42 → Codeunit 5063.ArchiveSalesDocument → Codeunit 5063.StoreSalesDocument → Codeunit 5063.StoreSalesDocumentComments
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5126 | INSERT | 1 |
| Table 44 | READ | 4 |
| Table 5126 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5063.txt:371` — `SalesCommentLine.SETRANGE("Document Type",DocType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5063.txt:372` — `SalesCommentLine.SETRANGE("No.",DocNo);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5063.txt:379` — `SalesCommentLineArch.INSERT;`

---

### Codeunit 5752.CheckAvailability

- Depth: 3
- Call path: Page 42 → Codeunit 5752.CreateFromSalesOrder → Codeunit 5752.CheckSalesHeader → Codeunit 5752.CheckAvailability
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 11 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:293` — `ReservEntry.SETCURRENTKEY("Source ID","Source Ref. No.","Source Type","Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:294` — `ReservEntry.SETRANGE("Item No.",CurrItemVariant."Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:295` — `ReservEntry.SETRANGE("Location Code",LocationCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:296` — `ReservEntry.SETRANGE("Variant Code",CurrItemVariant.Code);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:297` — `ReservEntry.SETRANGE("Reservation Status",ReservEntry."Reservation Status"::Reservation);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:298` — `ReservEntry.SETRANGE("Source Type",SourceType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:299` — `ReservEntry.SETRANGE("Source Subtype",SourceSubType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:300` — `ReservEntry.SETRANGE("Source ID",SourceID);`
- **record_lookup** — IF (ReservEntry.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:302-303` — `REPEAT
            ReservEntry2.GET(ReservEntry."Entry No.",NOT ReservEntry.Positive);`
- **error** — IF (Inventory - ("Reserved Qty. on Inventory" - QtyReservedForOrder) < QtyBaseNeeded) THEN → IF (ShowError) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:309` — `ERROR(Text002,CurrItemVariant."Item No.",LocationCode,FormCaption,SourceID);`
- **exit** — IF (Inventory - ("Reserved Qty. on Inventory" - QtyReservedForOrder) < QtyBaseNeeded) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:310` — `EXIT(TRUE);`

---

### Codeunit 5752.EqualItemVariant

- Depth: 3
- Call path: Page 42 → Codeunit 5752.CreateFromSalesOrder → Codeunit 5752.CheckSalesHeader → Codeunit 5752.EqualItemVariant
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:375` — `EXIT((CurrItemVariant."Item No." = ItemNo) AND (CurrItemVariant.Code = VariantCode));`

---

### Codeunit 5752.SetItemVariant

- Depth: 3
- Call path: Page 42 → Codeunit 5752.CreateFromSalesOrder → Codeunit 5752.CheckSalesHeader → Codeunit 5752.SetItemVariant
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5771.Reopen

- Depth: 3
- Call path: Page 42 → Codeunit 414.PerformManualReopen → Codeunit 414.Reopen → Codeunit 5771.Reopen
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5765 | MODIFY | 1 |
| Table 5765 | READ | 8 |
| Table 37 | REF | 1 |
| Table 5765 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5771.txt:91` — `WhseRqst.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5771.txt:92` — `WhseRqst.SETCURRENTKEY("Source Type","Source Subtype","Source No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5771.txt:93` — `WhseRqst.SETRANGE(Type,WhseRqst.Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5771.txt:94` — `WhseRqst.SETRANGE("Source Type",DATABASE::"Sales Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5771.txt:95` — `WhseRqst.SETRANGE("Source Subtype","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5771.txt:96` — `WhseRqst.SETRANGE("Source No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5771.txt:97` — `WhseRqst.SETRANGE("Document Status",Status::Released);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5771.txt:102` — `WhseRqst.MODIFY;`

---

### Codeunit 7310.Release

- Depth: 3
- Call path: Page 42 → Codeunit 5752.CreateFromSalesOrder → Codeunit 5752.OpenWarehouseShipmentPage → Codeunit 7310.Release
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 19

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7325 | DELETEALL | 1 |
| Table 14 | READ | 1 |
| Table 7321 | READ | 4 |
| Table 7325 | READ | 3 |
| Table 901 | READ | 6 |
| Table 7325 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:31-33` — `WITH WhseShptHeader DO BEGIN
        IF Status = Status::Released THEN
          EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:35` — `WhseShptLine.SETRANGE("No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:36` — `WhseShptLine.SETFILTER(Quantity,'<>0');`
- **error** — IF (NOT WhseShptLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:38` — `ERROR(Text000,TABLECAPTION,"No.");`
- **record_lookup** — IF ("Location Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:41` — `Location.GET("Location Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:43-44` — `REPEAT
          WhseShptLine.TESTFIELD("Item No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:45` — `WhseShptLine.TESTFIELD("Unit of Measure Code");`
- **record_validation** — IF (Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:47` — `WhseShptLine.TESTFIELD("Zone Code");`
- **record_validation** — IF (Location."Bin Mandatory") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:49` — `WhseShptLine.TESTFIELD("Bin Code");`
- **record_filter** — IF (Location."Bin Mandatory") THEN → IF (WhseShptLine."Assemble to Order") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:52` — `AsmLine.SETCURRENTKEY("Document Type","Document No.",Type);`
- **record_filter** — IF (Location."Bin Mandatory") THEN → IF (WhseShptLine."Assemble to Order") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:53` — `AsmLine.SETRANGE("Document Type",ATOLink."Assembly Document Type");`
- **record_filter** — IF (Location."Bin Mandatory") THEN → IF (WhseShptLine."Assemble to Order") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:54` — `AsmLine.SETRANGE("Document No.",ATOLink."Assembly Document No.");`
- **record_filter** — IF (Location."Bin Mandatory") THEN → IF (WhseShptLine."Assemble to Order") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:55` — `AsmLine.SETRANGE(Type,AsmLine.Type::Item);`
- **record_validation** — IF (Location."Bin Mandatory") THEN → IF (WhseShptLine."Assemble to Order") THEN → IF (AsmLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:57-59` — `REPEAT
                  IF AsmLine.CalcQtyToPickBase > 0 THEN
                    AsmLine.TESTFIELD("Bin Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:70` — `WhsePickRqst.SETRANGE("Document Type",WhsePickRqst."Document Type"::Shipment);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:71` — `WhsePickRqst.SETRANGE("Document No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:72` — `WhsePickRqst.SETRANGE(Status,Status::Open);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:73` — `WhsePickRqst.DELETEALL(TRUE);`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:75` — `COMMIT;`

---

### Report 5753.GetLastShptHeader

- Depth: 3
- Call path: Page 42 → Codeunit 5752.CreateFromSalesOrder → Codeunit 5752.OpenWarehouseShipmentPage → Report 5753.GetLastShptHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 14.RequireShipment

- Depth: 3
- Call path: Page 42 → Codeunit 5752.CreateFromSalesOrder → Codeunit 5752.GetRequireShipRqst → Table 14.RequireShipment
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |
| Table 5769 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (Location.GET(LocationCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table14.txt:488` — `EXIT(Location."Require Shipment");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table14.txt:489` — `WhseSetup.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table14.txt:490` — `EXIT(WhseSetup."Require Shipment");`

---

### Table 171.EmptyLine

- Depth: 3
- Call path: Page 42 → Table 172.InsertSalesLines → Table 172.ApplyStdCodesToSalesLines → Table 171.EmptyLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table171.txt:193` — `EXIT(("No." = '') AND (Quantity = 0))`

---

### Table 171.InsertLine

- Depth: 3
- Call path: Page 42 → Table 172.InsertSalesLines → Table 172.ApplyStdCodesToSalesLines → Table 171.InsertLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table171.txt:198` — `EXIT((Type = Type::" ") OR (NOT EmptyLine));`

---

### Table 172.CombineDimensions

- Depth: 3
- Call path: Page 42 → Table 172.InsertSalesLines → Table 172.ApplyStdCodesToSalesLines → Table 172.CombineDimensions
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 172.GetNextLineNo

- Depth: 3
- Call path: Page 42 → Table 172.InsertSalesLines → Table 172.ApplyStdCodesToSalesLines → Table 172.GetNextLineNo
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table172.txt:191` — `SalesLine.SETRANGE("Document Type",SalesLine."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table172.txt:192` — `SalesLine.SETRANGE("Document No.",SalesLine."Document No.");`
- **exit** — IF (SalesLine.FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table172.txt:194` — `EXIT(SalesLine."Line No." + 10000);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table172.txt:196` — `EXIT(10000);`

---

### Table 172.InsertExtendedText

- Depth: 3
- Call path: Page 42 → Table 172.InsertSalesLines → Table 172.ApplyStdCodesToSalesLines → Table 172.InsertExtendedText
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 37.AutoAsmToOrder

- Depth: 3
- Call path: Page 42 → Table 172.InsertSalesLines → Table 172.ApplyStdCodesToSalesLines → Table 37.AutoAsmToOrder
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 4.InitRoundingPrecision

- Depth: 3
- Call path: Page 42 → Table 172.InsertSalesLines → Table 172.ApplyStdCodesToSalesLines → Table 4.InitRoundingPrecision
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 98 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table4.txt:324` — `GLSetup.GET;`

---

### Codeunit 11.DateNotAllowed

- Depth: 4
- Call path: Page 42 → Codeunit 443.PostPrepmtCrMemoYN → Codeunit 442.CreditMemo → Codeunit 442.Code → Codeunit 11.DateNotAllowed
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 91 | READ | 1 |
| Table 98 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) THEN → IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit11.txt:390` — `GLSetup.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit11.txt:397` — `EXIT((PostingDate < AllowPostingFrom) OR (PostingDate > AllowPostingTo));`

---

### Codeunit 12.RunWithCheck

- Depth: 4
- Call path: Page 42 → Codeunit 443.PostPrepmtCrMemoYN → Codeunit 442.CreditMemo → Codeunit 442.Code → Codeunit 12.RunWithCheck
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:108` — `EXIT(GLEntryNo);`

---

### Codeunit 260.EmailFile

- Depth: 4
- Call path: Page 42 → Codeunit 229.EmailSalesHeader → Codeunit 229.DoPrintSalesHeader → Codeunit 260.EmailFileFromSalesHeader → Codeunit 260.EmailFile
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 378.InsertSalesExtText

- Depth: 4
- Call path: Page 42 → Table 172.InsertSalesLines → Table 172.ApplyStdCodesToSalesLines → Table 172.InsertExtendedText → Codeunit 378.InsertSalesExtText
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | INSERT | 1 |
| Table 37 | READ | 3 |
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:233` — `ToSalesLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:234` — `ToSalesLine.SETRANGE("Document Type",SalesLine."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:235` — `ToSalesLine.SETRANGE("Document No.",SalesLine."Document No.");`
- **error** — IF (ToSalesLine.FIND('>')) THEN → IF (LineSpacing = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:242` — `ERROR(Text000);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:248` — `TmpExtTextLine.RESET;`
- **record_write** — IF (TmpExtTextLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:258` — `ToSalesLine.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:262` — `TmpExtTextLine.DELETEALL;`

---

### Codeunit 378.SalesCheckIfAnyExtText

- Depth: 4
- Call path: Page 42 → Table 172.InsertSalesLines → Table 172.ApplyStdCodesToSalesLines → Table 172.InsertExtendedText → Codeunit 378.SalesCheckIfAnyExtText
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 15 | READ | 1 |
| Table 156 | READ | 1 |
| Table 27 | READ | 1 |
| Table 279 | READ | 8 |
| Table 36 | READ | 1 |

**Source-level effects by branch**

- **record_validation** — IF (AutoText) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:63` — `SalesLine.TESTFIELD("Document No.");`
- **record_lookup** — IF (AutoText) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:64` — `SalesHeader.GET(SalesLine."Document Type",SalesLine."Document No.");`
- **record_filter** — IF (AutoText) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:65` — `ExtTextHeader.SETRANGE("Table Name",SalesLine.Type);`
- **record_filter** — IF (AutoText) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:66` — `ExtTextHeader.SETRANGE("No.",SalesLine."No.");`
- **record_filter** — IF (AutoText) THEN → CASE (SalesLine."Document Type") = SalesLine."Document Type"::Quote (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:69` — `ExtTextHeader.SETRANGE("Sales Quote",TRUE);`
- **record_filter** — IF (AutoText) THEN → CASE (SalesLine."Document Type") = SalesLine."Document Type"::"Blanket Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:71` — `ExtTextHeader.SETRANGE("Sales Blanket Order",TRUE);`
- **record_filter** — IF (AutoText) THEN → CASE (SalesLine."Document Type") = SalesLine."Document Type"::Order (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:73` — `ExtTextHeader.SETRANGE("Sales Order",TRUE);`
- **record_filter** — IF (AutoText) THEN → CASE (SalesLine."Document Type") = SalesLine."Document Type"::Invoice (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:75` — `ExtTextHeader.SETRANGE("Sales Invoice",TRUE);`
- **record_filter** — IF (AutoText) THEN → CASE (SalesLine."Document Type") = SalesLine."Document Type"::"Return Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:77` — `ExtTextHeader.SETRANGE("Sales Return Order",TRUE);`
- **record_filter** — IF (AutoText) THEN → CASE (SalesLine."Document Type") = SalesLine."Document Type"::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:79` — `ExtTextHeader.SETRANGE("Sales Credit Memo",TRUE);`
- **exit** — IF (AutoText) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:81` — `EXIT(ReadLines(ExtTextHeader,SalesHeader."Document Date",SalesHeader."Language Code"));`

---

### Codeunit 396.GetNextNo

- Depth: 4
- Call path: Page 42 → Codeunit 443.PostPrepmtCrMemoYN → Codeunit 442.CreditMemo → Codeunit 442.Code → Codeunit 396.GetNextNo
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:234` — `EXIT(GetNextNo3(NoSeriesCode,SeriesDate,ModifySeries,FALSE));`

---

### Codeunit 396.IncrementNoText

- Depth: 4
- Call path: Page 42.SetDocNoVisible → Codeunit 1400.SalesDocumentNoIsVisible → Codeunit 1400.ForceShowNoSeriesForDocNo → Codeunit 396.GetNextNo3 → Codeunit 396.IncrementNoText
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 396.SetNoSeriesLineFilter

- Depth: 4
- Call path: Page 42.SetDocNoVisible → Codeunit 1400.SalesDocumentNoIsVisible → Codeunit 1400.ForceShowNoSeriesForDocNo → Codeunit 396.GetNextNo3 → Codeunit 396.SetNoSeriesLineFilter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 309 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:343` — `NoSeriesLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:344` — `NoSeriesLine.SETCURRENTKEY("Series Code","Starting Date");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:345` — `NoSeriesLine.SETRANGE("Series Code",NoSeriesCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:346` — `NoSeriesLine.SETRANGE("Starting Date",0D,StartDate);`
- **record_filter** — IF (NoSeriesLine.FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:348` — `NoSeriesLine.SETRANGE("Starting Date",NoSeriesLine."Starting Date");`
- **record_filter** — IF (NoSeriesLine.FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:349` — `NoSeriesLine.SETRANGE(Open,TRUE);`

---

### Codeunit 397.FormatTextForHtml

- Depth: 4
- Call path: Page 42 → Codeunit 439.CancelSalesApprovalRequest → Codeunit 440.SendSalesCancellationsMail → Codeunit 400.CreateMessage → Codeunit 397.FormatTextForHtml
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

- Depth: 4
- Call path: Page 42 → Codeunit 439.CancelSalesApprovalRequest → Codeunit 440.SendSalesCancellationsMail → Codeunit 400.AddCC → Codeunit 400.CheckValidEmailAddresses
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 400.TrySend

- Depth: 4
- Call path: Page 42 → Codeunit 439.CancelSalesApprovalRequest → Codeunit 440.SendMail → Codeunit 400.Send → Codeunit 400.TrySend
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit400.txt:69` — `EXIT(SendResult = '');`

---

### Codeunit 408.ConvertDimtoICDim

- Depth: 4
- Call path: Page 42 → Codeunit 427.SendSalesDoc → Codeunit 427.CreateOutboxSalesDocTrans → Codeunit 408.CopyDocDimtoICDocDim → Codeunit 408.ConvertDimtoICDim
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 408.ConvertDimValuetoICDimVal

- Depth: 4
- Call path: Page 42 → Codeunit 427.SendSalesDoc → Codeunit 427.CreateOutboxSalesDocTrans → Codeunit 408.CopyDocDimtoICDocDim → Codeunit 408.ConvertDimValuetoICDimVal
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 408.GetCombinedDimensionSetID

- Depth: 4
- Call path: Page 42 → Table 172.InsertSalesLines → Table 172.ApplyStdCodesToSalesLines → Table 172.CombineDimensions → Codeunit 408.GetCombinedDimensionSetID
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 480 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:175` — `DimSetEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:176-178` — `FOR i := 1 TO 10 DO
        IF DimensionSetIDArr[i] <> 0 THEN BEGIN
          DimSetEntry.SETRANGE("Dimension Set ID",DimensionSetIDArr[i]);`
- **record_write** — IF (DimSetEntry.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:180-182` — `REPEAT
              IF TempDimSetEntry.GET(0,DimSetEntry."Dimension Code") THEN
                TempDimSetEntry.DELETE;`
- **record_lookup** — IF (DimSetEntry.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:180-182` — `REPEAT
              IF TempDimSetEntry.GET(0,DimSetEntry."Dimension Code") THEN
                TempDimSetEntry.DELETE;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:185` — `TempDimSetEntry.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:192` — `EXIT(GetDimensionSetID(TempDimSetEntry));`

---

### Codeunit 419.ServerTempFileName

- Depth: 4
- Call path: Page 42 → Codeunit 229.EmailSalesHeader → Codeunit 229.DoPrintSalesHeader → Codeunit 229.SaveSalesHeaderReportAsPdf → Codeunit 419.ServerTempFileName
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 439.MakeApprovalEntry

- Depth: 4
- Call path: Page 42 → Codeunit 439.SendSalesApprovalRequest → Codeunit 439.FindApproverSales → Codeunit 439.MakeSalesHeaderApprovalEntry → Codeunit 439.MakeApprovalEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 440.GetApprovalEntriesWebUri

- Depth: 4
- Call path: Page 42 → Codeunit 439.CancelSalesApprovalRequest → Codeunit 440.SendSalesCancellationsMail → Codeunit 440.FillSalesTemplate → Codeunit 440.GetApprovalEntriesWebUri
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit440.txt:853` — `EXIT(GETURL(CLIENTTYPE::Web,COMPANYNAME,OBJECTTYPE::Page,PAGE::"Approval Entries"));`

---

### Codeunit 440.GetApprovalEntriesWinUri

- Depth: 4
- Call path: Page 42 → Codeunit 439.CancelSalesApprovalRequest → Codeunit 440.SendSalesCancellationsMail → Codeunit 440.FillSalesTemplate → Codeunit 440.GetApprovalEntriesWinUri
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit440.txt:846` — `EXIT(GETURL(CLIENTTYPE::Windows,COMPANYNAME,OBJECTTYPE::Page,PAGE::"Approval Entries"));`

---

### Codeunit 440.SendPurchaseApprovalsMail

- Depth: 4
- Call path: Page 42 → Codeunit 439.SendSalesApprovalRequest → Codeunit 439.FinishApprovalEntrySales → Codeunit 439.ApproveApprovalRequest → Codeunit 440.SendPurchaseApprovalsMail
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 442.AdjustInvLineBuffers

- Depth: 4
- Call path: Page 42 → Codeunit 443.PostPrepmtCrMemoYN → Codeunit 442.CreditMemo → Codeunit 442.Code → Codeunit 442.AdjustInvLineBuffers
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 442.BuildInvLineBuffer

- Depth: 4
- Call path: Page 42 → Codeunit 443.PostPrepmtCrMemoYN → Codeunit 442.CreditMemo → Codeunit 442.Code → Codeunit 442.BuildInvLineBuffer
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 311 | READ | 1 |
| Table 37 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:536-537` — `WITH SalesHeader DO BEGIN
        TempPrepmtInvLineBuf.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:538` — `TempPrepmtInvLineBuf.DELETEALL;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:539` — `SalesSetup.GET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:541` — `SalesLine.SETRANGE("System-Created Entry",FALSE);`
- **record_validation** — IF (SalesLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:543-546` — `REPEAT
            IF PrepmtAmount(SalesLine,DocumentType) <> 0 THEN BEGIN
              IF SalesLine.Quantity < 0 THEN
                SalesLine.FIELDERROR(Quantity,STRSUBSTNO(Text018,FIELDCAPTION("Prepayment %")));`
- **record_validation** — IF (SalesLine."Unit Price" < 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:548` — `SalesLine.FIELDERROR("Unit Price",STRSUBSTNO(Text018,FIELDCAPTION("Prepayment %")));`

---

### Codeunit 442.CalcVATAmountLines

- Depth: 4
- Call path: Page 42 → Codeunit 443.PostPrepmtCrMemoYN → Codeunit 442.CreditMemo → Codeunit 442.Code → Codeunit 442.CalcVATAmountLines
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 290 | DELETEALL | 1 |
| Table 290 | INSERT | 1 |
| Table 290 | MODIFY | 1 |
| Table 290 | READ | 1 |
| Table 290 | WRITE | 3 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1065` — `VATAmountLine.DELETEALL;`
- **record_write** — IF (NewAmount <> 0) THEN → IF (NOT VATAmountLine.GET(
                   "Prepayment VAT Identifier",
                   "Prepmt. VAT Calc. Type","Prepayment Tax Group Code",
                   FALSE,NewAmount >= 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1092` — `VATAmountLine.INSERT;`
- **record_write** — IF (NewAmount <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1100` — `VATAmountLine.MODIFY;`

---

### Codeunit 442.CheckDim

- Depth: 4
- Call path: Page 42 → Codeunit 443.PostPrepmtCrMemoYN → Codeunit 442.CreditMemo → Codeunit 442.Code → Codeunit 442.CheckDim
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 5 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1299` — `SalesLine.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1300` — `SalesLine.SETRANGE("Document No.",SalesHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1301` — `SalesLine.SETFILTER(Type,'<>%1',SalesLine.Type::" ");`

---

### Codeunit 442.CheckOpenPrepaymentLines

- Depth: 4
- Call path: Page 42 → Codeunit 443.PostPrepmtCrMemoYN → Codeunit 442.CreditMemo → Codeunit 442.Code → Codeunit 442.CheckOpenPrepaymentLines
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:486-488` — `REPEAT
            IF PrepmtAmount(SalesLine,DocumentType) <> 0 THEN
              EXIT(TRUE);`

---

### Codeunit 442.CompressInvLineBuffer

- Depth: 4
- Call path: Page 42 → Codeunit 443.PostPrepmtCrMemoYN → Codeunit 442.CreditMemo → Codeunit 442.Code → Codeunit 442.CompressInvLineBuffer
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 461 | DELETEALL | 1 |
| Table 461 | INSERT | 1 |
| Table 461 | READ | 2 |
| Table 461 | WRITE | 2 |

**Source-level effects by branch**

- **exit** — IF (SalesHeader."Compress Prepayment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:858` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:860-861` — `WITH PrepmtInvBuffer2 DO BEGIN
        PrepmtInvBuffer.FIND('-');`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:872` — `PrepmtInvBuffer.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:877` — `PrepmtInvBuffer.INSERT;`

---

### Codeunit 442.CopyCommentLines

- Depth: 4
- Call path: Page 42 → Codeunit 443.PostPrepmtCrMemoYN → Codeunit 442.CreditMemo → Codeunit 442.Code → Codeunit 442.CopyCommentLines
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 44 | INSERT | 1 |
| Table 112 | REF | 1 |
| Table 114 | REF | 1 |
| Table 44 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:902` — `SalesCommentLine2.INSERT;`

---

### Codeunit 442.GetCalcPmtDiscOnCrMemos

- Depth: 4
- Call path: Page 42 → Codeunit 443.PostPrepmtCrMemoYN → Codeunit 442.CreditMemo → Codeunit 442.Code → Codeunit 442.GetCalcPmtDiscOnCrMemos
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 3 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (PrepmtPmtTermsCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1606` — `EXIT(FALSE);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1607` — `PaymentTerms.GET(PrepmtPmtTermsCode);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1608` — `EXIT(PaymentTerms."Calc. Pmt. Disc. on Cr. Memos");`

---

### Codeunit 442.GetSalesLinesToDeduct

- Depth: 4
- Call path: Page 42 → Codeunit 443.PostPrepmtCrMemoYN → Codeunit 442.CreditMemo → Codeunit 442.Code → Codeunit 442.GetSalesLinesToDeduct
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | INSERT | 1 |
| Table 37 | READ | 2 |
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1475` — `SalesLines.INSERT;`

---

### Codeunit 442.InsertExtendedText

- Depth: 4
- Call path: Page 42 → Codeunit 443.PostPrepmtCrMemoYN → Codeunit 442.CreditMemo → Codeunit 442.Code → Codeunit 442.InsertExtendedText
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 113 | INSERT | 1 |
| Table 115 | INSERT | 1 |
| Table 113 | REF | 1 |
| Table 115 | REF | 1 |
| Table 113 | WRITE | 1 |
| Table 115 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — IF (TempExtTextLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:925` — `SalesInvLine.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:932` — `SalesCrMemoLine.INSERT;`

---

### Codeunit 442.InsertSalesCrMemoHeader

- Depth: 4
- Call path: Page 42 → Codeunit 443.PostPrepmtCrMemoYN → Codeunit 442.CreditMemo → Codeunit 442.Code → Codeunit 442.InsertSalesCrMemoHeader
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 114 | INSERT | 1 |
| Table 114 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1597` — `SalesCrMemoHeader.INSERT;`

---

### Codeunit 442.InsertSalesInvHeader

- Depth: 4
- Call path: Page 42 → Codeunit 443.PostPrepmtCrMemoYN → Codeunit 442.CreditMemo → Codeunit 442.Code → Codeunit 442.InsertSalesInvHeader
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 112 | INSERT | 1 |
| Table 112 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1570` — `SalesInvHeader.INSERT;`

---

### Codeunit 442.PrepmtDocTypeToDocType

- Depth: 4
- Call path: Page 42 → Codeunit 443.PostPrepmtCrMemoYN → Codeunit 442.CreditMemo → Codeunit 442.Code → Codeunit 442.PrepmtDocTypeToDocType
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — CASE (DocumentType) = DocumentType::Invoice (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1459` — `EXIT(2);`
- **exit** — CASE (DocumentType) = DocumentType::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1461` — `EXIT(3);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1463` — `EXIT(2);`

---

### Codeunit 442.RoundAmounts

- Depth: 4
- Call path: Page 42 → Codeunit 443.PostPrepmtCrMemoYN → Codeunit 442.CreditMemo → Codeunit 442.Code → Codeunit 442.RoundAmounts
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 442.RunGenJnlPostLine

- Depth: 4
- Call path: Page 42 → Codeunit 443.PostPrepmtCrMemoYN → Codeunit 442.CreditMemo → Codeunit 442.Code → Codeunit 442.RunGenJnlPostLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 442.UpdateSalesDocument

- Depth: 4
- Call path: Page 42 → Codeunit 443.PostPrepmtCrMemoYN → Codeunit 442.CreditMemo → Codeunit 442.Code → Codeunit 442.UpdateSalesDocument
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | MODIFY | 2 |
| Table 37 | READ | 8 |
| Table 37 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1507-1508` — `WITH SalesHeader DO BEGIN
        SalesLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1509` — `SalesLine.SETRANGE("Document Type","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1510` — `SalesLine.SETRANGE("Document No.","No.");`
- **record_filter** — IF (DocumentType = DocumentType::Invoice) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1514` — `SalesLine.SETFILTER("Prepmt. Line Amount",'<>0');`
- **record_write** — IF (DocumentType = DocumentType::Invoice) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1524` — `SalesLine.MODIFY;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1530` — `SalesLine.SETFILTER("Prepmt. Amt. Inv.",'<>0');`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1546` — `SalesLine.MODIFY;`

---

### Codeunit 442.UpdateVATOnLines

- Depth: 4
- Call path: Page 42 → Codeunit 443.PostPrepmtCrMemoYN → Codeunit 442.CreditMemo → Codeunit 442.Code → Codeunit 442.UpdateVATOnLines
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 290 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (PrepmtAmt <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:964-969` — `VATAmountLine.GET(
                "Prepayment VAT Identifier",
                "Prepmt. VAT Calc. Type",
                "Prepayment Tax Group Code",
                FALSE,
                PrepmtAmt >= 0);`
- **record_write** — IF (PrepmtAmt <> 0) THEN → IF (VATAmountLine.Modified) THEN → IF (NOT TempVATAmountLineRemainder.GET(
                     "Prepayment VAT Identifier",
                     "Prepmt. VAT Calc. Type",
                     "Prepayment Tax Group Code",
                     FALSE,
                     PrepmtAmt >= 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:980` — `TempVATAmountLineRemainder.INSERT;`
- **record_write** — IF (PrepmtAmt <> 0) THEN → IF (VATAmountLine.Modified) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1048` — `TempVATAmountLineRemainder.MODIFY;`

---

### Codeunit 442.ValidatePaymentMethod

- Depth: 4
- Call path: Page 42 → Codeunit 443.PostPrepmtCrMemoYN → Codeunit 442.CreditMemo → Codeunit 442.Code → Codeunit 442.ValidatePaymentMethod
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 289 | READ | 1 |

**Source-level effects by branch**

- **record_validation** — IF (SalesHeader."Payment Method Code" <> '') THEN → IF (PaymentMethod.GET(SalesHeader."Payment Method Code")) THEN → IF (PaymentMethod."Payment Processor" = PaymentMethod."Payment Processor"::"Dynamics Online") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1487` — `PaymentMethod.FIELDERROR("Payment Processor");`

---

### Codeunit 447.ResetNotifyOnLinks

- Depth: 4
- Call path: Page 42 → Codeunit 5063.ArchiveSalesDocument → Codeunit 5063.StoreSalesDocument → Codeunit 447.CopyLinks → Codeunit 447.ResetNotifyOnLinks
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 2000000068 | MODIFYALL | 1 |
| Table 2000000068 | READ | 3 |
| Table 2000000068 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit447.txt:80` — `RecordLink.SETRANGE("Record ID",RecRef.RECORDID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit447.txt:81` — `RecordLink.SETRANGE(Notify,TRUE);`
- **record_write** — IF (NOT RecordLink.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit447.txt:83` — `RecordLink.MODIFYALL(Notify,FALSE);`

---

### Codeunit 7310.CreateWhsePickRqst

- Depth: 4
- Call path: Page 42 → Codeunit 5752.CreateFromSalesOrder → Codeunit 5752.OpenWarehouseShipmentPage → Codeunit 7310.Release → Codeunit 7310.CreateWhsePickRqst
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7325 | INSERT | 1 |
| Table 7325 | MODIFY | 1 |
| Table 7325 | WRITE | 2 |

**Source-level effects by branch**

- **record_write** — IF (NOT WhsePickRqst.INSERT) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:134` — `WhsePickRqst.MODIFY;`

---

### Codeunit 80.GetSalesLines

- Depth: 4
- Call path: Page 42 → Codeunit 414.PerformManualRelease → Codeunit 414.TestApprovalLimit → Codeunit 439.CalcSalesDocAmount → Codeunit 80.GetSalesLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 80.SumSalesLinesTemp

- Depth: 4
- Call path: Page 42 → Codeunit 414.PerformManualRelease → Codeunit 414.TestApprovalLimit → Codeunit 439.CalcSalesDocAmount → Codeunit 80.SumSalesLinesTemp
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 903.Reopen

- Depth: 4
- Call path: Page 42 → Codeunit 414.PerformManualReopen → Codeunit 414.Reopen → Codeunit 414.ReopenATOs → Codeunit 903.Reopen
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit903.txt:54-56` — `WITH AssemblyHeader DO BEGIN
        IF Status = Status::Open THEN
          EXIT;`

---

### Table 18.CalcAvailableCredit

- Depth: 4
- Call path: Page 42 → Codeunit 439.SendSalesApprovalRequest → Codeunit 439.FindApproverSales → Codeunit 439.CheckCreditLimit → Table 18.CalcAvailableCredit
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table18.txt:1554` — `EXIT(CalcAvailableCreditCommon(FALSE));`

---

### Table 18.CheckBlockedCustOnDocs

- Depth: 4
- Call path: Page 42 → Codeunit 443.PostPrepmtCrMemoYN → Codeunit 442.CreditMemo → Codeunit 442.Code → Table 18.CheckBlockedCustOnDocs
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 36.CheckCustomerCreated

- Depth: 4
- Call path: Page 42 → Codeunit 439.SendSalesApprovalRequest → Codeunit 439.FinishApprovalEntrySales → Codeunit 439.ApproveApprovalRequest → Table 36.CheckCustomerCreated
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5050 | READ | 2 |

**Source-level effects by branch**

- **exit** — IF (("Bill-to Customer No." <> '') AND ("Sell-to Customer No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table36.txt:3267` — `EXIT(TRUE);`
- **exit** — IF (Prompt) THEN → IF (NOT CONFIRM(Text035,TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table36.txt:3271` — `EXIT(FALSE);`
- **record_lookup** — IF ("Sell-to Customer No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table36.txt:3276` — `Cont.GET("Sell-to Contact No.");`
- **commit** — IF ("Sell-to Customer No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table36.txt:3278` — `COMMIT;`
- **record_lookup** — IF ("Bill-to Customer No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table36.txt:3285` — `Cont.GET("Bill-to Contact No.");`
- **commit** — IF ("Bill-to Customer No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table36.txt:3287` — `COMMIT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table36.txt:3291` — `EXIT(("Bill-to Customer No." <> '') AND ("Sell-to Customer No." <> ''));`

---

### Table 37.AsmToOrderExists

- Depth: 4
- Call path: Page 42 → Codeunit 414.PerformManualReopen → Codeunit 414.Reopen → Codeunit 414.ReopenATOs → Table 37.AsmToOrderExists
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 900 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (NOT ATOLink.AsmExistsForSalesLine(Rec)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:4902` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table37.txt:4903` — `EXIT(AsmHeader.GET(ATOLink."Assembly Document Type",ATOLink."Assembly Document No."));`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table37.txt:4903` — `EXIT(AsmHeader.GET(ATOLink."Assembly Document Type",ATOLink."Assembly Document No."));`

---

### Table 461.ReverseAmounts

- Depth: 4
- Call path: Page 42 → Codeunit 443.PostPrepmtCrMemoYN → Codeunit 442.CreditMemo → Codeunit 442.Code → Table 461.ReverseAmounts
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 901.CalcQtyToPickBase

- Depth: 4
- Call path: Page 42 → Codeunit 5752.CreateFromSalesOrder → Codeunit 5752.OpenWarehouseShipmentPage → Codeunit 7310.Release → Table 901.CalcQtyToPickBase
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table901.txt:1315` — `EXIT("Remaining Quantity (Base)" - (CalcQtyPickedNotConsumedBase + "Pick Qty. (Base)"));`

---

### Table 904.AsmExistsForWhseShptLine

- Depth: 4
- Call path: Page 42 → Codeunit 5752.CreateFromSalesOrder → Codeunit 5752.OpenWarehouseShipmentPage → Codeunit 7310.Release → Table 904.AsmExistsForWhseShptLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 1 |
| Table 37 | REF | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:965` — `WhseShptLine.TESTFIELD("Assemble to Order",TRUE);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:966` — `WhseShptLine.TESTFIELD("Source Type",DATABASE::"Sales Line");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:967` — `SalesLine.GET(WhseShptLine."Source Subtype",WhseShptLine."Source No.",WhseShptLine."Source Line No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:968` — `EXIT(AsmExistsForSalesLine(SalesLine));`

---

### Table 904.UpdateAsmFromSalesLine

- Depth: 4
- Call path: Page 42 → Table 172.InsertSalesLines → Table 172.ApplyStdCodesToSalesLines → Table 37.AutoAsmToOrder → Table 904.UpdateAsmFromSalesLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 900 | MODIFY | 1 |
| Table 37 | READ | 1 |
| Table 900 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — IF (AsmExistsForSalesLine(NewSalesLine)) THEN → IF (NOT NewSalesLine.IsAsmToOrderAllowed) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table904.txt:67` — `EXIT;`
- **exit** — IF (AsmExistsForSalesLine(NewSalesLine)) THEN → IF (NewSalesLine."Qty. to Assemble to Order" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table904.txt:72` — `EXIT;`
- **exit** — IF (AsmExistsForSalesLine(NewSalesLine)) THEN → IF (NOT GetAsmHeader) ELSE → IF (NOT NeedsSynchronization(NewSalesLine)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table904.txt:79` — `EXIT;`
- **exit** — IF (AsmExistsForSalesLine(NewSalesLine)) ELSE → IF (NewSalesLine."Qty. to Assemble to Order" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table904.txt:85` — `EXIT;`
- **exit** — IF (AsmExistsForSalesLine(NewSalesLine)) ELSE → IF (NOT SalesLine2.GET(NewSalesLine."Document Type",NewSalesLine."Document No.",NewSalesLine."Line No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table904.txt:87` — `EXIT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:103` — `AsmHeader.MODIFY(TRUE);`

---

### Codeunit 12.Code

- Depth: 5
- Call path: Page 42 → Codeunit 443.PostPrepmtCrMemoYN → Codeunit 442.CreditMemo → Codeunit 442.Code → Codeunit 12.RunWithCheck → Codeunit 12.Code
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:126` — `EXIT;`

---

### Codeunit 260.GetToAddressFromCustomer

- Depth: 5
- Call path: Page 42 → Codeunit 229.EmailSalesHeader → Codeunit 229.DoPrintSalesHeader → Codeunit 260.EmailFileFromSalesHeader → Codeunit 260.EmailFile → Codeunit 260.GetToAddressFromCustomer
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 18 | READ | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit260.txt:105` — `EXIT(ToAddress);`

---

### Codeunit 378.DeleteSalesLines

- Depth: 5
- Call path: Page 42 → Table 172.InsertSalesLines → Table 172.ApplyStdCodesToSalesLines → Table 172.InsertExtendedText → Codeunit 378.SalesCheckIfAnyExtText → Codeunit 378.DeleteSalesLines
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | DELETE | 1 |
| Table 37 | READ | 5 |
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:377` — `SalesLine2.SETRANGE("Document Type",SalesLine."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:378` — `SalesLine2.SETRANGE("Document No.",SalesLine."Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:379` — `SalesLine2.SETRANGE("Attached to Line No.",SalesLine."Line No.");`
- **record_write** — IF (SalesLine2.FIND('>')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:382-383` — `REPEAT
          SalesLine2.DELETE(TRUE);`
- **exit** — IF (SalesLine2.FIND('>')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:385` — `EXIT(TRUE);`

---

### Codeunit 378.PrepmtGetAnyExtText

- Depth: 5
- Call path: Page 42 → Codeunit 443.PostPrepmtCrMemoYN → Codeunit 442.CreditMemo → Codeunit 442.Code → Codeunit 442.InsertExtendedText → Codeunit 378.PrepmtGetAnyExtText
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 280 | DELETEALL | 1 |
| Table 280 | INSERT | 1 |
| Table 15 | READ | 1 |
| Table 279 | READ | 6 |
| Table 113 | REF | 1 |
| Table 115 | REF | 1 |
| Table 123 | REF | 1 |
| Table 125 | REF | 1 |
| Table 280 | WRITE | 2 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:202` — `ExtTextLine.DELETEALL;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:204` — `GLAcc.GET(GLAccNo);`
- **exit** — IF (NOT GLAcc."Automatic Ext. Texts") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:206` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:208` — `ExtTextHeader.SETRANGE("Table Name",ExtTextHeader."Table Name"::"G/L Account");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:209` — `ExtTextHeader.SETRANGE("No.",GLAccNo);`
- **record_filter** — CASE (TabNo) = DATABASE::"Sales Invoice Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:212` — `ExtTextHeader.SETRANGE("Prepmt. Sales Invoice",TRUE);`
- **record_filter** — CASE (TabNo) = DATABASE::"Sales Cr.Memo Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:214` — `ExtTextHeader.SETRANGE("Prepmt. Sales Credit Memo",TRUE);`
- **record_filter** — CASE (TabNo) = DATABASE::"Purch. Inv. Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:216` — `ExtTextHeader.SETRANGE("Prepmt. Purchase Invoice",TRUE);`
- **record_filter** — CASE (TabNo) = DATABASE::"Purch. Cr. Memo Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:218` — `ExtTextHeader.SETRANGE("Prepmt. Purchase Credit Memo",TRUE);`
- **record_lookup** — IF (ReadLines(ExtTextHeader,DocumentDate,LanguageCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:221` — `TmpExtTextLine.FIND('-');`
- **record_write** — IF (ReadLines(ExtTextHeader,DocumentDate,LanguageCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:224` — `ExtTextLine.INSERT;`

---

### Codeunit 378.ReadLines

- Depth: 5
- Call path: Page 42 → Table 172.InsertSalesLines → Table 172.ApplyStdCodesToSalesLines → Table 172.InsertExtendedText → Codeunit 378.SalesCheckIfAnyExtText → Codeunit 378.ReadLines
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 279 | READ | 10 |
| Table 280 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:444-445` — `ExtTextHeader.SETCURRENTKEY(
        "Table Name","No.","Language Code","All Language Codes","Starting Date","Ending Date");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:446` — `ExtTextHeader.SETRANGE("Starting Date",0D,DocDate);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:447` — `ExtTextHeader.SETFILTER("Ending Date",'%1..|%2',DocDate,0D);`
- **record_filter** — IF (LanguageCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:449` — `ExtTextHeader.SETRANGE("Language Code",'');`
- **exit** — IF (LanguageCode = '') THEN → IF (NOT ExtTextHeader.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:451` — `EXIT;`
- **record_filter** — IF (LanguageCode = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:453` — `ExtTextHeader.SETRANGE("Language Code",LanguageCode);`
- **record_filter** — IF (LanguageCode = '') ELSE → IF (NOT ExtTextHeader.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:455` — `ExtTextHeader.SETRANGE("All Language Codes",TRUE);`
- **record_filter** — IF (LanguageCode = '') ELSE → IF (NOT ExtTextHeader.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:456` — `ExtTextHeader.SETRANGE("Language Code",'');`
- **exit** — IF (LanguageCode = '') ELSE → IF (NOT ExtTextHeader.FIND('+')) THEN → IF (NOT ExtTextHeader.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:458` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:462` — `ExtTextLine.SETRANGE("Table Name",ExtTextHeader."Table Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:463` — `ExtTextLine.SETRANGE("No.",ExtTextHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:464` — `ExtTextLine.SETRANGE("Language Code",ExtTextHeader."Language Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:465` — `ExtTextLine.SETRANGE("Text No.",ExtTextHeader."Text No.");`
- **record_write** — IF (ExtTextLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:467` — `TmpExtTextLine.DELETEALL;`
- **record_write** — IF (ExtTextLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:470` — `TmpExtTextLine.INSERT;`
- **exit** — IF (ExtTextLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:472` — `EXIT(TRUE);`

---

### Codeunit 396.GetIntegerPos

- Depth: 5
- Call path: Page 42.SetDocNoVisible → Codeunit 1400.SalesDocumentNoIsVisible → Codeunit 1400.ForceShowNoSeriesForDocNo → Codeunit 396.GetNextNo3 → Codeunit 396.IncrementNoText → Codeunit 396.GetIntegerPos
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 396.ReplaceNoText

- Depth: 5
- Call path: Page 42.SetDocNoVisible → Codeunit 1400.SalesDocumentNoIsVisible → Codeunit 1400.ForceShowNoSeriesForDocNo → Codeunit 396.GetNextNo3 → Codeunit 396.IncrementNoText → Codeunit 396.ReplaceNoText
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (STRLEN(StartNo) + STRLEN(ZeroNo) + STRLEN(NewNo) + STRLEN(EndNo) > 20) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:445-447` — `ERROR(
          Text010,
          No);`

---

### Codeunit 398.CalculateTax

- Depth: 5
- Call path: Page 42 → Codeunit 443.PostPrepmtCrMemoYN → Codeunit 442.CreditMemo → Codeunit 442.Code → Codeunit 442.CalcVATAmountLines → Codeunit 398.CalculateTax
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 12

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 319 | READ | 4 |
| Table 322 | READ | 9 |

**Source-level effects by branch**

- **exit** — IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR
         ((Amount = 0) AND (Quantity = 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:46` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:55` — `TaxAreaLine.SETCURRENTKEY("Tax Area","Calculation Order");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:56` — `TaxAreaLine.SETRANGE("Tax Area",TaxAreaCode);`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:66` — `TaxDetail.RESET;`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:67` — `TaxDetail.SETRANGE("Tax Jurisdiction Code",TaxAreaLine."Tax Jurisdiction Code");`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (TaxGroupCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:69` — `TaxDetail.SETFILTER("Tax Group Code",'%1',TaxGroupCode)`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (TaxGroupCode = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:71` — `TaxDetail.SETFILTER("Tax Group Code",'%1|%2','',TaxGroupCode);`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (Date = 0D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:73` — `TaxDetail.SETFILTER("Effective Date",'<=%1',WORKDATE)`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (Date = 0D) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:75` — `TaxDetail.SETFILTER("Effective Date",'<=%1',Date);`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:76` — `TaxDetail.SETRANGE("Tax Type",TaxDetail."Tax Type"::"Sales Tax");`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:94` — `TaxDetail.SETRANGE("Tax Type",TaxDetail."Tax Type"::"Excise Tax");`
- **error** — IF (TaxAreaLine.FIND('+')) THEN → IF (TaxOnTaxCalculated AND CalculationOrderViolation) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:111-114` — `ERROR(
            Text000,
            TaxAreaLine.FIELDCAPTION("Calculation Order"),TaxArea.TABLECAPTION,TaxAreaLine."Tax Area",
            TaxDetail.FIELDCAPTION("Calculate Tax on Tax"),CalculationOrderViolation);`

---

### Codeunit 398.ReverseCalculateTax

- Depth: 5
- Call path: Page 42 → Codeunit 443.PostPrepmtCrMemoYN → Codeunit 442.CreditMemo → Codeunit 442.Code → Codeunit 442.CalcVATAmountLines → Codeunit 398.ReverseCalculateTax
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 12

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 319 | READ | 4 |
| Table 322 | READ | 9 |

**Source-level effects by branch**

- **exit** — IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR
         ((Amount = 0) AND (Quantity = 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:140` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:149` — `TaxAreaLine.SETCURRENTKEY("Tax Area","Calculation Order");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:150` — `TaxAreaLine.SETRANGE("Tax Area",TaxAreaCode);`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:164` — `TaxDetail.RESET;`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:165` — `TaxDetail.SETRANGE("Tax Jurisdiction Code",TaxAreaLine."Tax Jurisdiction Code");`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (TaxGroupCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:167` — `TaxDetail.SETFILTER("Tax Group Code",'%1',TaxGroupCode)`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (TaxGroupCode = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:169` — `TaxDetail.SETFILTER("Tax Group Code",'%1|%2','',TaxGroupCode);`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (Date = 0D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:171` — `TaxDetail.SETFILTER("Effective Date",'<=%1',WORKDATE)`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (Date = 0D) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:173` — `TaxDetail.SETFILTER("Effective Date",'<=%1',Date);`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:174` — `TaxDetail.SETRANGE("Tax Type",TaxDetail."Tax Type"::"Sales Tax");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:266` — `TaxDetail.SETRANGE("Tax Type",TaxDetail."Tax Type"::"Excise Tax");`
- **error** — IF (TaxOnTaxCalculated AND CalculationOrderViolation) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:286-289` — `ERROR(
            Text000,
            TaxAreaLine.FIELDCAPTION("Calculation Order"),TaxArea.TABLECAPTION,TaxAreaLine."Tax Area",
            TaxDetail.FIELDCAPTION("Calculate Tax on Tax"),CalculationOrderViolation);`

---

### Codeunit 408.GetDimensionSetID

- Depth: 5
- Call path: Page 42 → Table 172.InsertSalesLines → Table 172.ApplyStdCodesToSalesLines → Table 172.CombineDimensions → Codeunit 408.GetCombinedDimensionSetID → Codeunit 408.GetDimensionSetID
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:63` — `EXIT(DimSetEntry.GetDimensionSetID(DimSetEntry2));`

---

### Codeunit 408.GetGLSetup

- Depth: 5
- Call path: Page 42 → Table 172.InsertSalesLines → Table 172.ApplyStdCodesToSalesLines → Table 172.CombineDimensions → Codeunit 408.GetCombinedDimensionSetID → Codeunit 408.GetGLSetup
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_lookup** — IF (NOT HasGotGLSetup) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:245` — `GLSetup.GET;`

---

### Codeunit 419.CreateFileNameWithExtension

- Depth: 5
- Call path: Page 42 → Codeunit 229.EmailSalesHeader → Codeunit 229.DoPrintSalesHeader → Codeunit 229.SaveSalesHeaderReportAsPdf → Codeunit 419.ServerTempFileName → Codeunit 419.CreateFileNameWithExtension
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 440.FillPurchaseTemplate

- Depth: 5
- Call path: Page 42 → Codeunit 439.SendSalesApprovalRequest → Codeunit 439.FinishApprovalEntrySales → Codeunit 439.ApproveApprovalRequest → Codeunit 440.SendPurchaseApprovalsMail → Codeunit 440.FillPurchaseTemplate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 442.AmountToLCY

- Depth: 5
- Call path: Page 42 → Codeunit 443.PostPrepmtCrMemoYN → Codeunit 442.CreditMemo → Codeunit 442.Code → Codeunit 442.RoundAmounts → Codeunit 442.AmountToLCY
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:522-526` — `WITH SalesHeader DO
        EXIT(
          ROUND(
            CurrExchRate.ExchangeAmtFCYToLCY("Posting Date","Currency Code",TotalAmt,"Currency Factor")) -
          PrevTotalAmt);`

---

### Codeunit 442.ApplyFilter

- Depth: 5
- Call path: Page 42 → Codeunit 443.PostPrepmtCrMemoYN → Codeunit 442.CreditMemo → Codeunit 442.Code → Codeunit 442.BuildInvLineBuffer → Codeunit 442.ApplyFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 442.CalcPrepmtAmtInvLCYInLines

- Depth: 5
- Call path: Page 42 → Codeunit 443.PostPrepmtCrMemoYN → Codeunit 442.CreditMemo → Codeunit 442.Code → Codeunit 442.AdjustInvLineBuffers → Codeunit 442.CalcPrepmtAmtInvLCYInLines
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | MODIFY | 1 |
| Table 37 | READ | 1 |
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:604` — `TempPrepmtInvLineBuf.CALCSUMS(Amount,"Amount Incl. VAT");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:617` — `SalesLine.GET(SalesHeader."Document Type",SalesHeader."No.",TempPrepmtInvLineBuf."Line No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:629` — `SalesLine.MODIFY;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:631` — `TempPrepmtInvLineBuf.DELETEALL;`

---

### Codeunit 442.CheckDimComb

- Depth: 5
- Call path: Page 42 → Codeunit 443.PostPrepmtCrMemoYN → Codeunit 442.CreditMemo → Codeunit 442.Code → Codeunit 442.CheckDim → Codeunit 442.CheckDimComb
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **error** — IF (SalesLine."Line No." = 0) THEN → IF (NOT DimMgt.CheckDimIDComb(SalesHeader."Dimension Set ID")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1342` — `ERROR(Text007,SalesHeader."Document Type",SalesHeader."No.",DimMgt.GetDimCombErr);`
- **error** — IF (SalesLine."Line No." <> 0) THEN → IF (NOT DimMgt.CheckDimIDComb(SalesLine."Dimension Set ID")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1346` — `ERROR(Text008,SalesHeader."Document Type",SalesHeader."No.",SalesLine."Line No.",DimMgt.GetDimCombErr);`

---

### Codeunit 442.CheckDimValuePosting

- Depth: 5
- Call path: Page 42 → Codeunit 443.PostPrepmtCrMemoYN → Codeunit 442.CreditMemo → Codeunit 442.Code → Codeunit 442.CheckDim → Codeunit 442.CheckDimValuePosting
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 13 | REF | 1 |
| Table 167 | REF | 2 |
| Table 18 | REF | 1 |
| Table 5071 | REF | 1 |
| Table 5714 | REF | 1 |

**Source-level effects by branch**

- **error** — IF (SalesLine."Line No." = 0) THEN → IF (NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,SalesHeader."Dimension Set ID")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1367-1369` — `ERROR(
            Text009,
            SalesHeader."Document Type",SalesHeader."No.",DimMgt.GetDimValuePostingErr);`
- **error** — IF (SalesLine."Line No." = 0) ELSE → IF (NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,SalesLine."Dimension Set ID")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1376-1378` — `ERROR(
            Text010,
            SalesHeader."Document Type",SalesHeader."No.",SalesLine."Line No.",DimMgt.GetDimValuePostingErr);`

---

### Codeunit 442.FillInvLineBuffer

- Depth: 5
- Call path: Page 42 → Codeunit 443.PostPrepmtCrMemoYN → Codeunit 442.CreditMemo → Codeunit 442.Code → Codeunit 442.BuildInvLineBuffer → Codeunit 442.FillInvLineBuffer
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 442.GetCurrencyAmountRoundingPrecision

- Depth: 5
- Call path: Page 42 → Codeunit 443.PostPrepmtCrMemoYN → Codeunit 442.CreditMemo → Codeunit 442.Code → Codeunit 442.UpdateSalesDocument → Codeunit 442.GetCurrencyAmountRoundingPrecision
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:730` — `Currency.TESTFIELD("Amount Rounding Precision");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:731` — `EXIT(Currency."Amount Rounding Precision");`

---

### Codeunit 442.InsertCorrInvLineBuffer

- Depth: 5
- Call path: Page 42 → Codeunit 443.PostPrepmtCrMemoYN → Codeunit 442.CreditMemo → Codeunit 442.Code → Codeunit 442.AdjustInvLineBuffers → Codeunit 442.InsertCorrInvLineBuffer
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 442.InsertInvoiceRounding

- Depth: 5
- Call path: Page 42 → Codeunit 443.PostPrepmtCrMemoYN → Codeunit 442.CreditMemo → Codeunit 442.Code → Codeunit 442.BuildInvLineBuffer → Codeunit 442.InsertInvoiceRounding
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:807` — `EXIT(TRUE);`

---

### Codeunit 442.PrepmtAmount

- Depth: 5
- Call path: Page 42 → Codeunit 443.PostPrepmtCrMemoYN → Codeunit 442.CreditMemo → Codeunit 442.Code → Codeunit 442.BuildInvLineBuffer → Codeunit 442.PrepmtAmount
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1325-1328` — `WITH SalesLine DO
        CASE DocumentType OF
          DocumentType::Statistic:
            EXIT("Prepmt. Line Amount");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1329-1330` — `DocumentType::Invoice:
            EXIT("Prepmt. Line Amount" - "Prepmt. Amt. Inv.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1332` — `EXIT("Prepmt. Amt. Inv." - "Prepmt Amt Deducted");`

---

### Codeunit 442.PrepmtVATDiffAmount

- Depth: 5
- Call path: Page 42 → Codeunit 443.PostPrepmtCrMemoYN → Codeunit 442.CreditMemo → Codeunit 442.Code → Codeunit 442.CalcVATAmountLines → Codeunit 442.PrepmtVATDiffAmount
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1494-1497` — `WITH SalesLine DO
        CASE DocumentType OF
          DocumentType::Statistic:
            EXIT("Prepayment VAT Difference");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1498-1499` — `DocumentType::Invoice:
            EXIT("Prepayment VAT Difference");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1501` — `EXIT("Prepmt VAT Diff. to Deduct");`

---

### Codeunit 80.CreatePrepaymentLines

- Depth: 5
- Call path: Page 42 → Codeunit 414.PerformManualRelease → Codeunit 414.TestApprovalLimit → Codeunit 439.CalcSalesDocAmount → Codeunit 80.GetSalesLines → Codeunit 80.CreatePrepaymentLines
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 17

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | INSERT | 2 |
| Table 37 | MODIFY | 1 |
| Table 15 | READ | 1 |
| Table 252 | READ | 1 |
| Table 37 | READ | 3 |
| Table 113 | REF | 1 |
| Table 37 | VALIDATE | 7 |
| Table 37 | WRITE | 3 |

**Source-level effects by branch**

- **exit** — IF (NOT FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5420` — `EXIT;`
- **record_lookup** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR
                 ("Gen. Prod. Posting Group" <> GenPostingSetup."Gen. Prod. Posting Group")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5466` — `GenPostingSetup.GET("Gen. Bus. Posting Group","Gen. Prod. Posting Group");`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR
                 ("Gen. Prod. Posting Group" <> GenPostingSetup."Gen. Prod. Posting Group")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5467` — `GenPostingSetup.TESTFIELD("Sales Prepayments Account");`
- **record_lookup** — IF ("Prepmt Amt to Deduct" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5469` — `GLAcc.GET(GenPostingSetup."Sales Prepayments Account");`
- **record_filter** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (SalesHeader."Compress Prepayment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5472` — `TempPrepmtSalesLine.SETRANGE("No.",GLAcc."No.");`
- **record_filter** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (SalesHeader."Compress Prepayment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5473` — `TempPrepmtSalesLine.SETRANGE("Dimension Set ID","Dimension Set ID");`
- **record_lookup** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (SalesHeader."Compress Prepayment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5474` — `TempLineFound := TempPrepmtSalesLine.FINDFIRST;`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5481-5482` — `TempPrepmtSalesLine.VALIDATE(
                  "Unit Price",TempPrepmtSalesLine."Unit Price" + "Prepmt Amt to Deduct");`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5483` — `TempPrepmtSalesLine.VALIDATE("VAT Difference",VATDifference - "Prepmt VAT Diff. to Deduct");`
- **record_write** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5487` — `TempPrepmtSalesLine.MODIFY;`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE → IF (CompleteFunctionality) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5495` — `TempPrepmtSalesLine.VALIDATE(Type,TempPrepmtSalesLine.Type::"G/L Account")`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5498` — `TempPrepmtSalesLine.VALIDATE("No.",GenPostingSetup."Sales Prepayments Account");`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5500` — `TempPrepmtSalesLine.VALIDATE(Quantity,-1);`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5504` — `TempPrepmtSalesLine.VALIDATE("Unit Price","Prepmt Amt to Deduct");`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5505` — `TempPrepmtSalesLine.VALIDATE("VAT Difference",-"Prepmt VAT Diff. to Deduct");`
- **record_write** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5514` — `TempPrepmtSalesLine.INSERT;`
- **record_write** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5527` — `TempPrepmtSalesLine.INSERT;`

---

### Codeunit 80.MergeSaleslines

- Depth: 5
- Call path: Page 42 → Codeunit 414.PerformManualRelease → Codeunit 414.TestApprovalLimit → Codeunit 439.CalcSalesDocAmount → Codeunit 80.GetSalesLines → Codeunit 80.MergeSaleslines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | INSERT | 2 |
| Table 37 | WRITE | 2 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5851` — `MergedSalesline.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5860` — `MergedSalesline.INSERT;`

---

### Codeunit 80.SumSalesLines2

- Depth: 5
- Call path: Page 42 → Codeunit 414.PerformManualRelease → Codeunit 414.TestApprovalLimit → Codeunit 439.CalcSalesDocAmount → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | INSERT | 1 |
| Table 311 | READ | 1 |
| Table 37 | READ | 4 |
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3899` — `TempVATAmountLineRemainder.DELETEALL;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3903` — `SalesSetup.GET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3905` — `OldSalesLine.SETRANGE("Document Type","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3906` — `OldSalesLine.SETRANGE("Document No.","No.");`
- **record_write** — IF (InsertSalesLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3947` — `NewSalesLine.INSERT;`

---

### Codeunit 904.Reopen

- Depth: 5
- Call path: Page 42 → Codeunit 414.PerformManualReopen → Codeunit 414.Reopen → Codeunit 414.ReopenATOs → Codeunit 903.Reopen → Codeunit 904.Reopen
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 12

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5765 | MODIFY | 1 |
| Table 7325 | MODIFY | 1 |
| Table 5765 | READ | 8 |
| Table 7325 | READ | 5 |
| Table 901 | REF | 1 |
| Table 5765 | WRITE | 1 |
| Table 7325 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit904.txt:57` — `WhseRqst.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit904.txt:58` — `WhseRqst.SETCURRENTKEY("Source Type","Source Subtype","Source No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit904.txt:59` — `WhseRqst.SETRANGE(Type,WhseRqst.Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit904.txt:60` — `WhseRqst.SETRANGE("Source Type",DATABASE::"Assembly Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit904.txt:61` — `WhseRqst.SETRANGE("Source Subtype","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit904.txt:62` — `WhseRqst.SETRANGE("Source No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit904.txt:63` — `WhseRqst.SETRANGE("Document Status",Status::Released);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit904.txt:68` — `WhseRqst.MODIFY;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit904.txt:71` — `WhsePickRqst.SETRANGE("Document Type",WhsePickRqst."Document Type"::Assembly);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit904.txt:72` — `WhsePickRqst.SETRANGE("Document No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit904.txt:73` — `WhsePickRqst.SETRANGE(Status,Status::Released);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit904.txt:77` — `WhsePickRqst.MODIFY;`

---

### Codeunit 9520.CheckValidEmailAddresses

- Depth: 5
- Call path: Page 42 → Codeunit 439.CancelSalesApprovalRequest → Codeunit 440.SendSalesCancellationsMail → Codeunit 400.AddCC → Codeunit 400.CheckValidEmailAddresses → Codeunit 9520.CheckValidEmailAddresses
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (Recipients = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit9520.txt:112` — `ERROR(InvalidEmailAddressErr,Recipients);`

---

### Table 14.RequirePicking

- Depth: 5
- Call path: Page 42 → Codeunit 5752.CreateFromSalesOrder → Codeunit 5752.OpenWarehouseShipmentPage → Codeunit 7310.Release → Codeunit 7310.CreateWhsePickRqst → Table 14.RequirePicking
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |
| Table 5769 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (Location.GET(LocationCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table14.txt:496` — `EXIT(Location."Require Pick");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table14.txt:497` — `WhseSetup.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table14.txt:498` — `EXIT(WhseSetup."Require Pick");`

---

### Table 18.CalcAvailableCreditCommon

- Depth: 5
- Call path: Page 42 → Codeunit 439.SendSalesApprovalRequest → Codeunit 439.FindApproverSales → Codeunit 439.CheckCreditLimit → Table 18.CalcAvailableCredit → Table 18.CalcAvailableCreditCommon
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF ("Credit Limit (LCY)" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table18.txt:1565` — `EXIT(0);`
- **exit** — IF (CalledFromUI) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table18.txt:1567` — `EXIT("Credit Limit (LCY)" - GetTotalAmountLCYUI);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table18.txt:1568` — `EXIT("Credit Limit (LCY)" - GetTotalAmountLCY);`

---

### Table 18.CustBlockedErrorMessage

- Depth: 5
- Call path: Page 42 → Codeunit 443.PostPrepmtCrMemoYN → Codeunit 442.CreditMemo → Codeunit 442.Code → Table 18.CheckBlockedCustOnDocs → Table 18.CustBlockedErrorMessage
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table18.txt:1489` — `ERROR(Text006,Action,Cust2."No.",Cust2.Blocked);`

---

### Table 37.CalcPrepaymentToDeduct

- Depth: 5
- Call path: Page 42 → Codeunit 443.PostPrepmtCrMemoYN → Codeunit 442.CreditMemo → Codeunit 442.Code → Codeunit 442.UpdateSalesDocument → Table 37.CalcPrepaymentToDeduct
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 37.IsAsmToOrderAllowed

- Depth: 5
- Call path: Page 42 → Table 172.InsertSalesLines → Table 172.ApplyStdCodesToSalesLines → Table 37.AutoAsmToOrder → Table 904.UpdateAsmFromSalesLine → Table 37.IsAsmToOrderAllowed
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Source-level effects by branch**

- **exit** — IF (NOT ("Document Type" IN ["Document Type"::Quote,"Document Type"::"Blanket Order","Document Type"::Order])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:4951` — `EXIT(FALSE);`
- **exit** — IF (Quantity < 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:4953` — `EXIT(FALSE);`
- **exit** — IF (Type <> Type::Item) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:4955` — `EXIT(FALSE);`
- **exit** — IF ("No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:4957` — `EXIT(FALSE);`
- **exit** — IF ("Drop Shipment" OR "Special Order") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:4959` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table37.txt:4960` — `EXIT(TRUE)`

---

### Table 4.Initialize

- Depth: 5
- Call path: Page 42 → Codeunit 443.PostPrepmtCrMemoYN → Codeunit 442.CreditMemo → Codeunit 442.Code → Codeunit 442.CalcVATAmountLines → Table 4.Initialize
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 4.VATRoundingDirection

- Depth: 5
- Call path: Page 42 → Codeunit 443.PostPrepmtCrMemoYN → Codeunit 442.CreditMemo → Codeunit 442.Code → Codeunit 442.CalcVATAmountLines → Table 4.VATRoundingDirection
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — CASE ("VAT Rounding Type") = "VAT Rounding Type"::Nearest (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table4.txt:353` — `EXIT('=');`
- **exit** — CASE ("VAT Rounding Type") = "VAT Rounding Type"::Up (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table4.txt:355` — `EXIT('>');`
- **exit** — CASE ("VAT Rounding Type") = "VAT Rounding Type"::Down (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table4.txt:357` — `EXIT('<');`

---

### Table 461.AdjustVATBase

- Depth: 5
- Call path: Page 42 → Codeunit 443.PostPrepmtCrMemoYN → Codeunit 442.CreditMemo → Codeunit 442.Code → Codeunit 442.AdjustInvLineBuffers → Table 461.AdjustVATBase
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 461.IncrAmounts

- Depth: 5
- Call path: Page 42 → Codeunit 443.PostPrepmtCrMemoYN → Codeunit 442.CreditMemo → Codeunit 442.Code → Codeunit 442.RoundAmounts → Table 461.IncrAmounts
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 461.InsertInvLineBuffer

- Depth: 5
- Call path: Page 42 → Codeunit 443.PostPrepmtCrMemoYN → Codeunit 442.CreditMemo → Codeunit 442.Code → Codeunit 442.BuildInvLineBuffer → Table 461.InsertInvLineBuffer
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 5050.CreateCustomer

- Depth: 5
- Call path: Page 42 → Codeunit 439.SendSalesApprovalRequest → Codeunit 439.FinishApprovalEntrySales → Codeunit 439.ApproveApprovalRequest → Table 36.CheckCustomerCreated → Table 5050.CreateCustomer
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 21

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 18 | INSERT | 1 |
| Table 352 | INSERT | 1 |
| Table 5054 | INSERT | 1 |
| Table 18 | MODIFY | 2 |
| Table 18 | READ | 1 |
| Table 352 | READ | 4 |
| Table 5050 | READ | 1 |
| Table 5054 | READ | 3 |
| Table 5079 | READ | 1 |
| Table 5105 | READ | 1 |
| Table 18 | REF | 1 |
| Table 5105 | REF | 1 |
| Table 18 | VALIDATE | 1 |
| Table 352 | VALIDATE | 3 |
| Table 18 | WRITE | 3 |
| Table 352 | WRITE | 1 |
| Table 5054 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5050.txt:901` — `RMSetup.GET;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5050.txt:902` — `RMSetup.TESTFIELD("Bus. Rel. Code for Customers");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5050.txt:904` — `ContBusRel.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5050.txt:905` — `ContBusRel.SETRANGE("Contact No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5050.txt:906` — `ContBusRel.SETRANGE("Link to Table",ContBusRel."Link to Table"::Customer);`
- **error** — IF (ContBusRel.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5050.txt:908-910` — `ERROR(
          Text019,
          TABLECAPTION,"No.",ContBusRel.TABLECAPTION,ContBusRel."Link to Table",ContBusRel."No.");`
- **record_lookup** — IF (CustomerTemplate <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5050.txt:913` — `CustTemplate.GET(CustomerTemplate);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5050.txt:917` — `Cust.INSERT(TRUE);`
- **record_lookup** — IF (Type = Type::Company) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5050.txt:923` — `ContComp.GET("Company No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5050.txt:929` — `ContBusRel.INSERT(TRUE);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5050.txt:933` — `Cust.GET(ContBusRel."No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5050.txt:934` — `Cust.VALIDATE(Name,"Company Name");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5050.txt:935` — `Cust.MODIFY;`
- **record_write** — IF (CustTemplate.Code <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5050.txt:951` — `Cust.MODIFY;`
- **record_filter** — IF (CustTemplate.Code <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5050.txt:953` — `DefaultDim.SETRANGE("Table ID",DATABASE::"Customer Template");`
- **record_filter** — IF (CustTemplate.Code <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5050.txt:954` — `DefaultDim.SETRANGE("No.",CustTemplate.Code);`
- **record_validation** — IF (CustTemplate.Code <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5050.txt:959` — `DefaultDim2.VALIDATE("Table ID",DATABASE::Customer);`
- **record_validation** — IF (CustTemplate.Code <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5050.txt:961` — `DefaultDim2.VALIDATE("Dimension Code",DefaultDim."Dimension Code");`
- **record_validation** — IF (CustTemplate.Code <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5050.txt:962` — `DefaultDim2.VALIDATE("Dimension Value Code",DefaultDim."Dimension Value Code");`
- **record_write** — IF (CustTemplate.Code <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5050.txt:964` — `DefaultDim2.INSERT(TRUE);`
- **message** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5050.txt:970` — `MESSAGE(Text009,Cust.TABLECAPTION,Cust."No.");`

---

### Table 901.CalcQtyPickedNotConsumedBase

- Depth: 5
- Call path: Page 42 → Codeunit 5752.CreateFromSalesOrder → Codeunit 5752.OpenWarehouseShipmentPage → Codeunit 7310.Release → Table 901.CalcQtyToPickBase → Table 901.CalcQtyPickedNotConsumedBase
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table901.txt:1325` — `EXIT("Qty. Picked (Base)" - "Consumed Quantity (Base)");`

---

### Table 904.AsmExistsForSalesLine

- Depth: 5
- Call path: Page 42 → Codeunit 414.PerformManualReopen → Codeunit 414.Reopen → Codeunit 414.ReopenATOs → Table 37.AsmToOrderExists → Table 904.AsmExistsForSalesLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:958` — `EXIT(FINDFIRST);`

---

### Table 904.AsmReopenIfReleased

- Depth: 5
- Call path: Page 42 → Table 172.InsertSalesLines → Table 172.ApplyStdCodesToSalesLines → Table 37.AutoAsmToOrder → Table 904.UpdateAsmFromSalesLine → Table 904.AsmReopenIfReleased
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (AsmHeader.Status <> AsmHeader.Status::Released) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table904.txt:1083` — `EXIT;`

---

### Table 904.DeleteAsmFromSalesLine

- Depth: 5
- Call path: Page 42 → Table 172.InsertSalesLines → Table 172.ApplyStdCodesToSalesLines → Table 37.AutoAsmToOrder → Table 904.UpdateAsmFromSalesLine → Table 904.DeleteAsmFromSalesLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 900 | DELETE | 1 |
| Table 900 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — IF (AsmExistsForSalesLine(SalesLine)) THEN → IF (GetAsmHeader) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table904.txt:230` — `AsmHeader.DELETE(TRUE);`

---

### Table 904.GetAsmHeader

- Depth: 5
- Call path: Page 42 → Table 172.InsertSalesLines → Table 172.ApplyStdCodesToSalesLines → Table 37.AutoAsmToOrder → Table 904.UpdateAsmFromSalesLine → Table 904.GetAsmHeader
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 900 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF ((AsmHeader."Document Type" = "Assembly Document Type") AND
         (AsmHeader."No." = "Assembly Document No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table904.txt:988` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:989` — `EXIT(AsmHeader.GET("Assembly Document Type","Assembly Document No."));`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:989` — `EXIT(AsmHeader.GET("Assembly Document Type","Assembly Document No."));`

---

### Table 904.InsertAsmHeader

- Depth: 5
- Call path: Page 42 → Table 172.InsertSalesLines → Table 172.ApplyStdCodesToSalesLines → Table 37.AutoAsmToOrder → Table 904.UpdateAsmFromSalesLine → Table 904.InsertAsmHeader
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 900 | INSERT | 1 |
| Table 900 | VALIDATE | 2 |
| Table 900 | WRITE | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:239` — `AsmHeader.VALIDATE("Document Type",NewDocType);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:240` — `AsmHeader.VALIDATE("No.",NewDocNo);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:241` — `AsmHeader.INSERT(TRUE);`

---

### Table 904.NeedsSynchronization

- Depth: 5
- Call path: Page 42 → Table 172.InsertSalesLines → Table 172.ApplyStdCodesToSalesLines → Table 37.AutoAsmToOrder → Table 904.UpdateAsmFromSalesLine → Table 904.NeedsSynchronization
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 900 | READ | 1 |

**Source-level effects by branch**

- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:328` — `AsmHeader.CALCFIELDS("Reserved Qty. (Base)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:329-340` — `EXIT(
        (SalesLine."No." <> AsmHeader."Item No.") OR
        (SalesLine."Location Code" <> AsmHeader."Location Code") OR
        (SalesLine."Shipment Date" <> AsmHeader."Due Date") OR
        (SalesLine."Variant Code" <> AsmHeader."Variant Code") OR
        (SalesLine."Bin Code" <> AsmHeader."Bin Code") OR
        (SalesLine."Dimension Set ID" <> AsmHeader."Dimension Set ID") OR
        (SalesLine."Qty. to Asm. to Order (Base)" <> AsmHeader."Quantity (Base)") OR
        (SalesLine."Unit of Measure Code" <> AsmHeader."Unit of Measure Code") OR
        (AsmHeader."Planning Flexibility" <> AsmHeader."Planning Flexibility"::None) OR
        ((SalesLine."Document Type" = SalesLine."Document Type"::Order) AND
         (AsmHeader."Remaining Quantity (Base)" <> AsmHeader."Reserved Qty. (Base)")));`

---

### Table 904.SynchronizeAsmFromSalesLine

- Depth: 5
- Call path: Page 42 → Table 172.InsertSalesLines → Table 172.ApplyStdCodesToSalesLines → Table 37.AutoAsmToOrder → Table 904.UpdateAsmFromSalesLine → Table 904.SynchronizeAsmFromSalesLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 900 | MODIFY | 1 |
| Table 36 | READ | 1 |
| Table 900 | WRITE | 1 |

**Source-level effects by branch**

- **error** — IF (NewSalesLine."Qty. to Asm. to Order (Base)" < QtyTrackedBase) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table904.txt:259-265` — `ERROR(Text003,
          AsmHeader."Document Type",
          AsmHeader."No.",
          NewSalesLine.FIELDCAPTION("Qty. to Assemble to Order"),
          NewSalesLine."Document Type",
          NewSalesLine."Document No.",
          NewSalesLine."Line No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:269` — `SalesHeader.GET(NewSalesLine."Document Type",NewSalesLine."Document No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:283` — `AsmHeader.MODIFY(TRUE);`

---

## 4. Condition-to-data lineage

### Page 42.ActionPostInvoiceClick

IF condition: tCust.GET("Sell-to Customer No.")
- Source: Page42.txt:1950
- Table field references:
  - Rec -> Table 36 (Sales Header).Sell-to Customer No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (tCust."VAT Bus. Posting Group" = 'BUMN')
- Source: Page42.txt:1951
- Table field references:
  - tCust -> Table 18 (Customer).VAT Bus. Posting Group [Field 110, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (tCust.GET("Sell-to Customer No.")) = True
    - Unresolved incoming values: tCust."VAT Bus. Posting Group"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tSL.FINDFIRST
- Source: Page42.txt:1955
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (tCust.GET("Sell-to Customer No.")) = True -> IF ((tCust."VAT Bus. Posting Group" = 'BUMN')) = True
    - Unresolved incoming values: tSL.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (tmpTotalNilai <= 10000000)
- Source: Page42.txt:1965
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tCust.GET("Sell-to Customer No.")) = True -> IF ((tCust."VAT Bus. Posting Group" = 'BUMN')) = True -> IF (tSL.FINDFIRST) = True
    - tmpTotalNilai := ROUND(tmpTotalNilai,0.01) (source line 1964)
      - Depends on tmpTotalNilai assigned ROUND(tmpTotalNilai,0.01) at line 1964
  - Incoming path 2: IF (tCust.GET("Sell-to Customer No.")) = True -> IF ((tCust."VAT Bus. Posting Group" = 'BUMN')) = True -> IF (tSL.FINDFIRST) = False
    - tmpTotalNilai := ROUND(tmpTotalNilai,0.01) (source line 1964)
      - Depends on tmpTotalNilai assigned ROUND(tmpTotalNilai,0.01) at line 1964
  - Incoming path 3: IF (tCust.GET("Sell-to Customer No.")) = True -> IF ((tCust."VAT Bus. Posting Group" = 'BUMN')) = False
    - tmpTotalNilai := ROUND(tmpTotalNilai,0.01) (source line 1964)
      - Depends on tmpTotalNilai assigned ROUND(tmpTotalNilai,0.01) at line 1964
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Code Transaction" <> '04'
- Source: Page42.txt:1967
- Table field references:
  - Rec -> Table 36 (Sales Header).Code Transaction [Field 50026, Code2]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tCust.GET("Sell-to Customer No.")) = True -> IF ((tCust."VAT Bus. Posting Group" = 'BUMN')) = True -> IF (tSL.FINDFIRST) = True -> IF ((tmpTotalNilai <= 10000000)) = True
  - Incoming path 2: IF (tCust.GET("Sell-to Customer No.")) = True -> IF ((tCust."VAT Bus. Posting Group" = 'BUMN')) = True -> IF (tSL.FINDFIRST) = False -> IF ((tmpTotalNilai <= 10000000)) = True
  - Incoming path 3: IF (tCust.GET("Sell-to Customer No.")) = True -> IF ((tCust."VAT Bus. Posting Group" = 'BUMN')) = False -> IF ((tmpTotalNilai <= 10000000)) = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Code Transaction" <> '03'
- Source: Page42.txt:1972
- Table field references:
  - Rec -> Table 36 (Sales Header).Code Transaction [Field 50026, Code2]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tCust.GET("Sell-to Customer No.")) = True -> IF ((tCust."VAT Bus. Posting Group" = 'BUMN')) = True -> IF (tSL.FINDFIRST) = True -> IF ((tmpTotalNilai <= 10000000)) = False
  - Incoming path 2: IF (tCust.GET("Sell-to Customer No.")) = True -> IF ((tCust."VAT Bus. Posting Group" = 'BUMN')) = True -> IF (tSL.FINDFIRST) = False -> IF ((tmpTotalNilai <= 10000000)) = False
  - Incoming path 3: IF (tCust.GET("Sell-to Customer No.")) = True -> IF ((tCust."VAT Bus. Posting Group" = 'BUMN')) = False -> IF ((tmpTotalNilai <= 10000000)) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("No." <> '')
- Source: Page42.txt:1979
- Table field references:
  - Rec -> Table 36 (Sales Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tCust.GET("Sell-to Customer No.")) = True -> IF ((tCust."VAT Bus. Posting Group" = 'BUMN')) = True -> IF (tSL.FINDFIRST) = True -> IF ((tmpTotalNilai <= 10000000)) = True -> IF ("Code Transaction" <> '04') = True
  - Incoming path 2: IF (tCust.GET("Sell-to Customer No.")) = True -> IF ((tCust."VAT Bus. Posting Group" = 'BUMN')) = True -> IF (tSL.FINDFIRST) = False -> IF ((tmpTotalNilai <= 10000000)) = True -> IF ("Code Transaction" <> '04') = True
  - Incoming path 3: IF (tCust.GET("Sell-to Customer No.")) = True -> IF ((tCust."VAT Bus. Posting Group" = 'BUMN')) = False -> IF ((tmpTotalNilai <= 10000000)) = True -> IF ("Code Transaction" <> '04') = True
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tSL.FINDFIRST
- Source: Page42.txt:1984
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
- Source: Page42.txt:1991
- Table field references:
  - Rec -> Table 36 (Sales Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((tCust."VAT Bus. Posting Group" = 'BUMN')) = True -> IF (tSL.FINDFIRST) = True -> IF ((tmpTotalNilai <= 10000000)) = True -> IF ("Code Transaction" <> '04') = True -> IF (("No." <> '')) = True -> IF (tSL.FINDFIRST) = True
  - Incoming path 2: IF ((tCust."VAT Bus. Posting Group" = 'BUMN')) = True -> IF (tSL.FINDFIRST) = False -> IF ((tmpTotalNilai <= 10000000)) = True -> IF ("Code Transaction" <> '04') = True -> IF (("No." <> '')) = True -> IF (tSL.FINDFIRST) = True
  - Incoming path 3: IF (tCust.GET("Sell-to Customer No.")) = True -> IF ((tCust."VAT Bus. Posting Group" = 'BUMN')) = False -> IF ((tmpTotalNilai <= 10000000)) = True -> IF ("Code Transaction" <> '04') = True -> IF (("No." <> '')) = True -> IF (tSL.FINDFIRST) = True
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tSL.FINDFIRST
- Source: Page42.txt:1996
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
- Source: Page42.txt:2003
- Table field references:
  - Rec -> Table 36 (Sales Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tCust.GET("Sell-to Customer No.")) = True -> IF ((tCust."VAT Bus. Posting Group" = 'BUMN')) = True -> CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: IF (tCust.GET("Sell-to Customer No.")) = True -> IF ((tCust."VAT Bus. Posting Group" = 'BUMN')) = True -> CASE 
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tSL.FINDFIRST
- Source: Page42.txt:2007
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
- Source: Page42.txt:2015
- Table field references:
  - Rec -> Table 36 (Sales Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
  - Incoming path 2: CASE  -> CASE 
  - Incoming path 3: CASE  -> CASE 
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tSL.FINDFIRST
- Source: Page42.txt:2019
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
- Source: Page42.txt:2027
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
- Source: Page42.txt:2028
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
- Source: Page42.txt:2031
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
- Source: Page42.txt:2044
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (ApprovalMgt.PrePostApprovalCheck(Rec, PurchaseHeader)) = True -> IF (ApprovalMgt.TestSalesPrepayment(Rec)) = True -> CASE  -> CASE 
  - Incoming path 2: CASE  -> CASE  -> IF (ApprovalMgt.PrePostApprovalCheck(Rec, PurchaseHeader)) = True -> IF (ApprovalMgt.TestSalesPrepayment(Rec)) = True -> CASE  -> CASE 
  - Incoming path 3: CASE  -> CASE 
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 42.ActionPostShipClick

IF condition: ("No." <> '')
- Source: Page42.txt:2087
- Table field references:
  - Rec -> Table 36 (Sales Header).No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tSL.FINDFIRST
- Source: Page42.txt:2092
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (("No." <> '')) = True
    - Unresolved incoming values: tSL.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("No." <> '')
- Source: Page42.txt:2099
- Table field references:
  - Rec -> Table 36 (Sales Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("No." <> '')) = True -> IF (tSL.FINDFIRST) = True
  - Incoming path 2: IF (("No." <> '')) = True -> IF (tSL.FINDFIRST) = False
  - Incoming path 3: IF (("No." <> '')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tSL.FINDFIRST
- Source: Page42.txt:2104
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("No." <> '')) = True -> IF (tSL.FINDFIRST) = True -> IF (("No." <> '')) = True
    - Unresolved incoming values: tSL.FINDFIRST
  - Incoming path 2: IF (("No." <> '')) = True -> IF (tSL.FINDFIRST) = False -> IF (("No." <> '')) = True
    - Unresolved incoming values: tSL.FINDFIRST
  - Incoming path 3: IF (("No." <> '')) = False -> IF (("No." <> '')) = True
    - Unresolved incoming values: tSL.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ( vSL."Location Code" = 'PLG')
- Source: Page42.txt:2111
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
- Source: Page42.txt:2116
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
- Source: Page42.txt:2120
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
- Source: Page42.txt:2127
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
- Source: Page42.txt:2128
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
- Source: Page42.txt:2131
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
- Source: Page42.txt:2347
- Table field references:
  - Rec -> Table 36 (Sales Header).No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CreateWhseShipment
- Source: Page42.txt:2356
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (("No." <> '')) = True
    - Unresolved incoming values: CreateWhseShipment
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine.FINDFIRST
- Source: Page42.txt:2360
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("No." <> '')) = True -> IF (CreateWhseShipment) = True
    - Unresolved incoming values: SalesLine.FINDFIRST
  - Incoming path 2: IF (("No." <> '')) = True -> IF (CreateWhseShipment) = False
    - Unresolved incoming values: SalesLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine."Location Code" = 'PTCx'
- Source: Page42.txt:2397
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
- Source: Page42.txt:2399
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
- Source: Page42.txt:2408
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
- Source: Page42.txt:2410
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
- Source: Page42.txt:2426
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
- Source: Page42.txt:2437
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
- Source: Page42.txt:2446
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
- Source: Page42.txt:2466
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
- Source: Page42.txt:2247
- Table field references:
  - Rec -> Table 36 (Sales Header).Shortcut Dimension 1 Code [Field 29, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ("No." IN ['371-16-01582'])
- Source: Page42.txt:2250
- Table field references:
  - Rec -> Table 36 (Sales Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Shortcut Dimension 1 Code" = '')) = True
  - Incoming path 2: IF (("Shortcut Dimension 1 Code" = '')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Responsibility Center" IN ['MAS JKT','KPC DAERAH','HYPER','E-COMM'])
- Source: Page42.txt:2285
- Table field references:
  - Rec -> Table 36 (Sales Header).Responsibility Center [Field 5700, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Shortcut Dimension 1 Code" = '')) = True -> IF (NOT ("No." IN ['371-16-01582'])) = True
  - Incoming path 2: IF (("Shortcut Dimension 1 Code" = '')) = False -> IF (NOT ("No." IN ['371-16-01582'])) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Posting Date" > 010119D)                 AND                 ("Shortcut Dimension 1 Code" IN ['411','412','426','431','434','447','456','457','459','481'])
- Source: Page42.txt:2287
- Table field references:
  - Rec -> Table 36 (Sales Header).Posting Date [Field 20, Date]
  - Rec -> Table 36 (Sales Header).Shortcut Dimension 1 Code [Field 29, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Shortcut Dimension 1 Code" = '')) = True -> IF (NOT ("No." IN ['371-16-01582'])) = True -> IF (("Responsibility Center" IN ['MAS JKT','KPC DAERAH','HYPER','E-COMM'])) = True
  - Incoming path 2: IF (("Shortcut Dimension 1 Code" = '')) = False -> IF (NOT ("No." IN ['371-16-01582'])) = True -> IF (("Responsibility Center" IN ['MAS JKT','KPC DAERAH','HYPER','E-COMM'])) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Posting Date" > 010117D)                 AND                 (("Shortcut Dimension 1 Code" >= '301') AND ("Shortcut Dimension 1 Code" <= '399'))
- Source: Page42.txt:2293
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
- Source: Page42.txt:2485
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TODAY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 42.CheckTipeFranco

IF condition: ("Tipe Franco" = "Tipe Franco"::Jabodetabek) OR ("Tipe Franco" = "Tipe Franco"::"Franco Jkt")
- Source: Page42.txt:2332
- Table field references:
  - Rec -> Table 36 (Sales Header).Tipe Franco [Field 50037, Option]
- Option member: Tipe Franco::Jabodetabek - resolved; allowed values: [, Jabodetabek, Franco Jkt, Franco Tujuan, Franco Gudang]
- Option member: Tipe Franco::Franco Jkt - resolved; allowed values: [, Jabodetabek, Franco Jkt, Franco Tujuan, Franco Gudang]
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Ship-to Post Code" = '00000')
- Source: Page42.txt:2335
- Table field references:
  - Rec -> Table 36 (Sales Header).Ship-to Post Code [Field 91, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Tipe Franco" = "Tipe Franco"::Jabodetabek) OR ("Tipe Franco" = "Tipe Franco"::"Franco Jkt")) = True
  - Incoming path 2: IF (("Tipe Franco" = "Tipe Franco"::Jabodetabek) OR ("Tipe Franco" = "Tipe Franco"::"Franco Jkt")) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 42.CheckVatKurs

IF condition: "Posting Date" > D
- Source: Page42.txt:1914
- Table field references:
  - Rec -> Table 36 (Sales Header).Posting Date [Field 20, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - D := DMY2DATE(Day, Month, Year) (source line 1912)
      - Upstream Day has no tracked assignment on this path
      - Upstream Month has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Currency Code" <> '')
- Source: Page42.txt:1915
- Table field references:
  - Rec -> Table 36 (Sales Header).Currency Code [Field 32, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Posting Date" > D) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: recCurrExch.FINDFIRST
- Source: Page42.txt:1918
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Posting Date" > D) = True -> IF (("Currency Code" <> '')) = True
    - Unresolved incoming values: recCurrExch.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (recCurrExch."VAT Relational Exch Rate Amt" = 0)
- Source: Page42.txt:1919
- Table field references:
  - recCurrExch -> Table 330 (Currency Exchange Rate).VAT Relational Exch Rate Amt [Field 50000, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Posting Date" > D) = True -> IF (("Currency Code" <> '')) = True -> IF (recCurrExch.FINDFIRST) = True
    - Unresolved incoming values: recCurrExch."VAT Relational Exch Rate Amt"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("KMK No." = '') OR ("KMK Date" = 0D)
- Source: Page42.txt:1923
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
- Source: Page42.txt:2215
- Table field references:
  - Rec -> Table 36 (Sales Header).No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Posting Date" < DateFilter)
- Source: Page42.txt:2218
- Table field references:
  - Rec -> Table 36 (Sales Header).Posting Date [Field 20, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (("No." <> '')) = True
    - DateFilter := 010117D (source line 2217)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (proses = 'whs')
- Source: Page42.txt:2225
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (("No." <> '')) = True -> IF (("Posting Date" < DateFilter)) = True
    - Unresolved incoming values: proses
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (proses = 'nwhs')
- Source: Page42.txt:2227
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("No." <> '')) = True -> IF (("Posting Date" < DateFilter)) = True -> IF ((proses = 'whs')) = True
    - Unresolved incoming values: proses
  - Incoming path 2: IF (("No." <> '')) = True -> IF (("Posting Date" < DateFilter)) = True -> IF ((proses = 'whs')) = False
    - Unresolved incoming values: proses
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tSL.FINDFIRST
- Source: Page42.txt:2230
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
- Source: Page42.txt:1888
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: recCurrExch.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 42.LastReceiptDate

IF condition: SalesShipmentHeader.FINDFIRST
- Source: Page42.txt:2318
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesShipmentHeader.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 42.Post

IF condition: "Job Queue Status" = "Job Queue Status"::"Scheduled for Posting"
- Source: Page42.txt:1800
- Table field references:
  - Rec -> Table 36 (Sales Header).Job Queue Status [Field 160, Option]
- Option member: Job Queue Status::Scheduled for Posting - resolved; allowed values: [, Scheduled for Posting, Error, Posting]
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 42.SetKomisiSemesteran

IF condition: UserMgt.GetSalesFilter IN ['MAS JKT','KPC DAERAH']
- Source: Page42.txt:2203
- Table field references:
  - UserMgt.GetSalesFilter IN: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: UserMgt.GetSalesFilter IN
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 42.UpdateAllowed

IF condition: CurrPage.EDITABLE = FALSE
- Source: Page42.txt:1807
- Table field references:
  - CurrPage.EDITABLE: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrPage.EDITABLE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 42.UpdateKodeTransaksiCustomer

IF condition: LCustomer.GET(PCode)
- Source: Page42.txt:2148
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CONFIRM('Kode transaksi di Master Customer akan diupdate juga. Lanjutkan ?')
- Source: Page42.txt:2150
- Table field references:
  - juga.Lanjutkan: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LCustomer.GET(PCode)) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 42.ValidateKodeTransaksiStatus

CASE condition: PItemVariantType
- Source: Page42.txt:2166
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATBusinessPostingGroup.GET("VAT Bus. Posting Group")
- Source: Page42.txt:2171
- Table field references:
  - Rec -> Table 36 (Sales Header).VAT Bus. Posting Group [Field 116, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE PItemVariantType IN (1)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATBusinessPostingGroup."Tax Type" <> 0
- Source: Page42.txt:2173
- Table field references:
  - VATBusinessPostingGroup -> Table 323 (VAT Business Posting Group).Tax Type [Field 50000, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE PItemVariantType IN (1) -> IF (VATBusinessPostingGroup.GET("VAT Bus. Posting Group")) = True
    - Unresolved incoming values: VATBusinessPostingGroup."Tax Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemVariantTransaksi.GET('',PCode)
- Source: Page42.txt:2174
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE PItemVariantType IN (1) -> IF (VATBusinessPostingGroup.GET("VAT Bus. Posting Group")) = True -> IF (VATBusinessPostingGroup."Tax Type" <> 0) = True
    - Unresolved incoming values: PCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemVariantStatus.GET('',PCode)
- Source: Page42.txt:2180
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE PItemVariantType IN (2)
    - Unresolved incoming values: PCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 1400.SalesDocumentNoIsVisible

IF condition: DocNo <> ''
- Source: Codeunit1400.txt:24
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DocNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT NoSeries.GET(DocNoSeries)
- Source: Codeunit1400.txt:29
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DocNo <> '') = True
    - DocNoSeries := DetermineSalesSeriesNo(DocType) (source line 27)
      - Upstream DocType has no tracked assignment on this path
  - Incoming path 2: IF (DocNo <> '') = False
    - DocNoSeries := DetermineSalesSeriesNo(DocType) (source line 27)
      - Upstream DocType has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT NoSeries.GET(DocNoSeries)
- Source: Codeunit1400.txt:33
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DocNo <> '') = True -> IF (NOT NoSeries.GET(DocNoSeries)) = True
    - DocNoSeries := DetermineSalesSeriesNo(DocType) (source line 32)
      - Upstream DocType has no tracked assignment on this path
  - Incoming path 2: IF (DocNo <> '') = False -> IF (NOT NoSeries.GET(DocNoSeries)) = True
    - DocNoSeries := DetermineSalesSeriesNo(DocType) (source line 32)
      - Upstream DocType has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 228.PrintSalesHeader

IF condition: SalesSetup."Calc. Inv. Discount"
- Source: Codeunit228.txt:164
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Calc. Inv. Discount [Field 24, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesSetup."Calc. Inv. Discount"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 229.PrintSalesOrder

IF condition: SalesHeader."Document Type" <> SalesHeader."Document Type"::Order
- Source: Codeunit229.txt:253
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesSetup."Calc. Inv. Discount"
- Source: Codeunit229.txt:258
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Calc. Inv. Discount [Field 24, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Document Type" <> SalesHeader."Document Type"::Order) = True
    - Unresolved incoming values: SalesSetup."Calc. Inv. Discount"
  - Incoming path 2: IF (SalesHeader."Document Type" <> SalesHeader."Document Type"::Order) = False
    - Unresolved incoming values: SalesSetup."Calc. Inv. Discount"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: Usage
- Source: Codeunit229.txt:268
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 414.PerformManualRelease

IF condition: SlsLine.FIND('-')
- Source: Codeunit414.txt:242
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalManagement.TestSalesPrepayment(SalesHeader)
- Source: Codeunit414.txt:249
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SlsLine.FIND('-')) = True
    - Unresolved incoming values: SalesHeader
  - Incoming path 2: IF (SlsLine.FIND('-')) = False
    - Unresolved incoming values: SalesHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestSalesPayment(SalesHeader)
- Source: Codeunit414.txt:251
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
- Source: Codeunit414.txt:252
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
- Source: Codeunit414.txt:260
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
- Source: Codeunit414.txt:261
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalEntry.FINDSET
- Source: Codeunit414.txt:274
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SlsLine.FIND('-')) = False -> IF (ApprovalManagement.TestSalesPrepayment(SalesHeader)) = False -> IF (("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestSalesPayment(SalesHeader)) = False -> IF (ApprovalManagement.CheckApprSalesDocument(SalesHeader)) = True -> CASE Status IN (Status::Open)
    - Unresolved incoming values: ApprovalEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovedOnly AND TestApprovalLimit(SalesHeader)
- Source: Codeunit414.txt:280
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SlsLine.FIND('-')) = False -> IF (ApprovalManagement.TestSalesPrepayment(SalesHeader)) = False -> IF (("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestSalesPayment(SalesHeader)) = False -> IF (ApprovalManagement.CheckApprSalesDocument(SalesHeader)) = True -> CASE Status IN (Status::Open) -> IF (ApprovalEntry.FINDSET) = True
    - Unresolved incoming values: ApprovedOnly, SalesHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Status<>Status::Released
- Source: Codeunit414.txt:293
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
- Source: Codeunit427.txt:75
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Sell-to IC Partner Code [Field 125, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader."Sell-to IC Partner Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ICPartner."Inbox Type" = ICPartner."Inbox Type"::"No IC Transfer"
- Source: Codeunit427.txt:79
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
- Source: Codeunit427.txt:80
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Sell-to IC Partner Code" <> '') = True -> IF (ICPartner."Inbox Type" = ICPartner."Inbox Type"::"No IC Transfer") = True
    - Unresolved incoming values: Post
  - Incoming path 2: IF (SalesHeader."Sell-to IC Partner Code" <> '') = False -> IF (ICPartner."Inbox Type" = ICPartner."Inbox Type"::"No IC Transfer") = True
    - Unresolved incoming values: Post
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Post
- Source: Codeunit427.txt:85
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
- Source: Codeunit427.txt:87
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
- Source: Codeunit439.txt:153
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Status [Field 120, Option]
- Option member: Status::Released - resolved; allowed values: Open, Released, Pending Approval, Pending Prepaymen
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader.Status
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ApprovalSetup.GET
- Source: Codeunit439.txt:154
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader.Status <> SalesHeader.Status::Released) = True
    - Unresolved incoming values: ApprovalSetup.GET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalEntry.FIND('-')
- Source: Codeunit439.txt:164
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader.Status <> SalesHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = True
  - Incoming path 2: IF (SalesHeader.Status <> SalesHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalSetup.Cancellations AND ShowMessage AND SendMail
- Source: Codeunit439.txt:174
- Table field references:
  - ApprovalSetup.Cancellations AND ShowMessage AND SendMail: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader.Status <> SalesHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = True -> IF (ApprovalEntry.FIND('-')) = True
    - Unresolved incoming values: ApprovalSetup.Cancellations AND ShowMessage AND SendMail
  - Incoming path 2: IF (SalesHeader.Status <> SalesHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = False -> IF (ApprovalEntry.FIND('-')) = True
    - Unresolved incoming values: ApprovalSetup.Cancellations AND ShowMessage AND SendMail
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MailCreated
- Source: Codeunit439.txt:180
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader.Status <> SalesHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = True -> IF (ApprovalEntry.FIND('-')) = True -> IF (ApprovalSetup.Cancellations AND ShowMessage AND SendMail) = True
    - MailCreated := TRUE (source line 176)
  - Incoming path 2: IF (SalesHeader.Status <> SalesHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = False -> IF (ApprovalEntry.FIND('-')) = True -> IF (ApprovalSetup.Cancellations AND ShowMessage AND SendMail) = True
    - MailCreated := TRUE (source line 176)
  - Incoming path 3: IF (SalesHeader.Status <> SalesHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = True -> IF (ApprovalEntry.FIND('-')) = True -> IF (ApprovalSetup.Cancellations AND ShowMessage AND SendMail) = False
    - Unresolved incoming values: MailCreated
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ManualCancel OR (NOT ManualCancel AND NOT (Status = Status::Released))
- Source: Codeunit439.txt:186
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
- Source: Codeunit439.txt:190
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
- Source: Codeunit439.txt:1091
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.SendSalesApprovalRequest

IF condition: NOT ApprovalSetup.GET
- Source: Codeunit439.txt:90
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ApprovalSetup.GET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SalesLinesExist
- Source: Codeunit439.txt:93
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ApprovalSetup.GET) = True
    - Unresolved incoming values: SalesLinesExist
  - Incoming path 2: IF (NOT ApprovalSetup.GET) = False
    - Unresolved incoming values: SalesLinesExist
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TemplateRec.FIND('-')
- Source: Codeunit439.txt:108
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ApprovalSetup.GET) = True -> IF (NOT SalesLinesExist) = True
  - Incoming path 2: IF (NOT ApprovalSetup.GET) = False -> IF (NOT SalesLinesExist) = True
  - Incoming path 3: IF (NOT ApprovalSetup.GET) = True -> IF (NOT SalesLinesExist) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: MessageType
- Source: Codeunit439.txt:114
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TestSalesPrepayment(SalesHeader)
- Source: Codeunit439.txt:116
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ApprovalSetup.GET) = False -> IF (NOT SalesLinesExist) = False -> IF (TemplateRec.FIND('-')) = True -> CASE MessageType IN (MessageType::AutomaticPrePayment)
    - Unresolved incoming values: SalesHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TestSalesPayment(SalesHeader)
- Source: Codeunit439.txt:125
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ApprovalSetup.GET) = False -> IF (NOT SalesLinesExist) = False -> IF (TemplateRec.FIND('-')) = True -> CASE MessageType IN (MessageType::AutomaticPayment)
    - Unresolved incoming values: SalesHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.TestSalesPayment

IF condition: SalesSetup."Check Prepmt. when Posting"
- Source: Codeunit439.txt:1558
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Check Prepmt. when Posting [Field 32, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesSetup."Check Prepmt. when Posting"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesInvHeader.FIND('-')
- Source: Codeunit439.txt:1562
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesSetup."Check Prepmt. when Posting") = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustLedgerEntry.FINDFIRST
- Source: Codeunit439.txt:1568
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesSetup."Check Prepmt. when Posting") = True -> IF (SalesInvHeader.FIND('-')) = True
    - Unresolved incoming values: CustLedgerEntry.FINDFIRST
  - Incoming path 2: IF (SalesSetup."Check Prepmt. when Posting") = True -> IF (SalesInvHeader.FIND('-')) = False
    - Unresolved incoming values: CustLedgerEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: EntryFound
- Source: Codeunit439.txt:1572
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
- Source: Codeunit439.txt:1520
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 443.PostPrepmtCrMemoYN

IF condition: Print
- Source: Codeunit443.txt:55
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Print
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 443.PostPrepmtInvoiceYN

IF condition: Print
- Source: Codeunit443.txt:35
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Print
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50107.BlockStocktakeSalesHeader

IF condition: (SalesHeader."No." <> '')
- Source: Codeunit50107.txt:74
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CreateWhseShipment
- Source: Codeunit50107.txt:81
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((SalesHeader."No." <> '')) = True
    - Unresolved incoming values: CreateWhseShipment
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Document Type" = SalesHeader."Document Type"::Order
- Source: Codeunit50107.txt:84
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((SalesHeader."No." <> '')) = True -> IF (CreateWhseShipment) = False
    - Unresolved incoming values: SalesHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Document Type" = SalesHeader."Document Type"::"Return Order"
- Source: Codeunit50107.txt:86
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((SalesHeader."No." <> '')) = True -> IF (CreateWhseShipment) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = False
    - Unresolved incoming values: SalesHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SalesLine.FINDFIRST
- Source: Codeunit50107.txt:92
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
- Source: Codeunit50107.txt:97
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
- Source: Codeunit50107.txt:99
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
- Source: Codeunit50107.txt:102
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
- Source: Codeunit50107.txt:109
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
- Source: Codeunit50107.txt:111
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
- Source: Codeunit50107.txt:113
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
- Source: Codeunit50107.txt:115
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
- Source: Codeunit50107.txt:117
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
- Source: Codeunit5063.txt:31
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
  - SalesHeader -> Table 36 (Sales Header).No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Text007, SalesHeader."Document Type", SalesHeader."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5700.GetUserKpcStatus

IF condition: (GetSalesFilter = SetRespCtrFilterUserKpc)
- Source: Codeunit5700.txt:175
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GetSalesFilter, SetRespCtrFilterUserKpc
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (GetUserKpcZone <> '')
- Source: Codeunit5700.txt:176
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((GetSalesFilter = SetRespCtrFilterUserKpc)) = True
    - Unresolved incoming values: GetUserKpcZone
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5700.GetUserKpcZone

IF condition: tKpcZone.FINDFIRST
- Source: Codeunit5700.txt:194
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: tKpcZone.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5752.CreateFromSalesOrder

IF condition: WhseShpmntConflict("Document Type","No.","Shipping Advice")
- Source: Codeunit5752.txt:87
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: gDoc_WHShipmentNo <> ''
- Source: Codeunit5752.txt:100
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseShpmntConflict("Document Type","No.","Shipping Advice")) = True
    - Unresolved incoming values: gDoc_WHShipmentNo
  - Incoming path 2: IF (WhseShpmntConflict("Document Type","No.","Shipping Advice")) = False
    - Unresolved incoming values: gDoc_WHShipmentNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhsShptHeader.FINDFIRST
- Source: Codeunit5752.txt:108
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
- Source: Codeunit80.txt:7365
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tipe = 2
- Source: Codeunit80.txt:7382
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine.FIND('-')) = True
    - Unresolved incoming values: tipe
  - Incoming path 2: IF (SalesLine.FIND('-')) = False
    - Unresolved incoming values: tipe
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.CalcSlsChrgLineAmt

IF condition: SalesLine.FIND('-')
- Source: Codeunit80.txt:7179
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine.Quantity <> 0
- Source: Codeunit80.txt:7186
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
- Source: Codeunit80.txt:7268
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 511.GetParameter

IF condition: UseExchRate OR NOT FAUsed
- Source: Page511.txt:201
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: UseExchRate, FAUsed
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 658.Setfilters

IF condition: TableId <> 0
- Source: Page658.txt:277
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TableId
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DocumentNo <> ''
- Source: Page658.txt:282
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TableId <> 0) = True
    - Unresolved incoming values: DocumentNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 6699.ShowDocument

IF condition: ToSalesHeader.FIND
- Source: Report6699.txt:128
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToSalesHeader.FIND
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CONFIRM(Text001,TRUE,ToSalesHeader."Document Type",ToSalesHeader."No.")
- Source: Report6699.txt:129
- Table field references:
  - ToSalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
  - ToSalesHeader -> Table 36 (Sales Header).No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ToSalesHeader.FIND) = True
    - Unresolved incoming values: Text001, ToSalesHeader."Document Type", ToSalesHeader."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 172.InsertSalesLines

IF condition: StdCustSalesCodes.RUNMODAL = ACTION::LookupOK
- Source: Table172.txt:90
- Table field references:
  - StdCustSalesCodes.RUNMODAL: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: StdCustSalesCodes.RUNMODAL, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: StdCustSalesCode.FINDSET
- Source: Table172.txt:92
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (StdCustSalesCodes.RUNMODAL = ACTION::LookupOK) = True
    - Unresolved incoming values: StdCustSalesCode.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 904.ShowAsmOrders

IF condition: FINDSET
- Source: Table904.txt:1173
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 1400.DetermineSalesSeriesNo

CASE condition: DocType
- Source: Codeunit1400.txt:67
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 1400.ForceShowNoSeriesForDocNo

IF condition: NOT NoSeriesRelationship.ISEMPTY
- Source: Codeunit1400.txt:119
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NoSeriesRelationship.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoSeries."Manual Nos." OR (NoSeries."Default Nos." = FALSE)
- Source: Codeunit1400.txt:122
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
- Source: Codeunit228.txt:59
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 229.DoPrintSalesHeader

IF condition: SalesSetup."Calc. Inv. Discount"
- Source: Codeunit229.txt:49
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Calc. Inv. Discount [Field 24, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesSetup."Calc. Inv. Discount"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SalesHeader."Document Type"
- Source: Codeunit229.txt:58
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 414.CheckSO

IF condition: PAGE.RUNMODAL(PAGE::"Sales Order List",SalesHeader1)=ACTION::LookupOK
- Source: Codeunit414.txt:392
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PAGE, SalesHeader1, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Flag
- Source: Codeunit414.txt:399
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PAGE.RUNMODAL(PAGE::"Sales Order List",SalesHeader1)=ACTION::LookupOK) = True
    - Flag := TRUE (source line 393)
  - Incoming path 2: IF (PAGE.RUNMODAL(PAGE::"Sales Order List",SalesHeader1)=ACTION::LookupOK) = False
    - Unresolved incoming values: Flag
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 414.Reopen

IF condition: "Document Type" <> "Document Type"::Order
- Source: Codeunit414.txt:214
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::Order,"Document Type"::"Return Order"]
- Source: Codeunit414.txt:222
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Type" <> "Document Type"::Order) = True
  - Incoming path 2: IF ("Document Type" <> "Document Type"::Order) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 414.TestApprovalLimit

IF condition: UserSetup."Unlimited Sales Approval"
- Source: Codeunit414.txt:340
- Table field references:
  - UserSetup -> Table 91 (User Setup).Unlimited Sales Approval [Field 14, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: UserSetup."Unlimited Sales Approval"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AppAmountLCY > UserSetup."Sales Amount Approval Limit"
- Source: Codeunit414.txt:343
- Table field references:
  - UserSetup -> Table 91 (User Setup).Sales Amount Approval Limit [Field 12, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (UserSetup."Unlimited Sales Approval") = True
    - Unresolved incoming values: AppAmountLCY, UserSetup."Sales Amount Approval Limit"
  - Incoming path 2: IF (UserSetup."Unlimited Sales Approval") = False
    - AppAmountLCY := TotalSalesLineLCY.Amount (source line 338)
      - Upstream TotalSalesLineLCY.Amount has no tracked assignment on this path
    - Unresolved incoming values: UserSetup."Sales Amount Approval Limit"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 427.CreateOutboxSalesDocTrans

CASE condition: "Document Type"
- Source: Codeunit427.txt:130
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rejection
- Source: Codeunit427.txt:143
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
- Source: Codeunit427.txt:150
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
- Source: Codeunit427.txt:155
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
- Source: Codeunit427.txt:164
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE "Document Type" IN ("Document Type"::Order) -> IF (Rejection) = True -> IF (OutboxTransaction."Document Type" = OutboxTransaction."Document Type"::Order) = True -> IF (ICOutBoxSalesHeader."Currency Code" = '') = True
  - Incoming path 2: CASE "Document Type" IN ("Document Type"::Invoice) -> IF (Rejection) = True -> IF (OutboxTransaction."Document Type" = OutboxTransaction."Document Type"::Order) = True -> IF (ICOutBoxSalesHeader."Currency Code" = '') = True
  - Incoming path 3: CASE "Document Type" IN ("Document Type"::"Credit Memo") -> IF (Rejection) = True -> IF (OutboxTransaction."Document Type" = OutboxTransaction."Document Type"::Order) = True -> IF (ICOutBoxSalesHeader."Currency Code" = '') = True
  - 37 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SalesLine."Document Type"
- Source: Codeunit427.txt:168
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine.Type = SalesLine.Type::" "
- Source: Codeunit427.txt:182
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
- Source: Codeunit427.txt:187
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
  - Incoming path 2: CASE  -> IF (SalesLine.Type = SalesLine.Type::" ") = True -> CASE 
  - Incoming path 3: CASE 
  - 97 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LinesCreated
- Source: Codeunit427.txt:192
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - LinesCreated := TRUE (source line 188)
  - Incoming path 2: CASE 
    - LinesCreated := TRUE (source line 188)
  - Incoming path 3: CASE  -> IF (INSERT(TRUE)) = True -> CASE 
    - LinesCreated := TRUE (source line 188)
  - 97 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Post
- Source: Codeunit427.txt:194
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
- Source: Codeunit439.txt:380
- Table field references:
  - ApprovalTemplates -> Table 464 (Approval Templates).Approval Type [Field 3, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Salesperson Code" = ''
- Source: Codeunit439.txt:383
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Salesperson Code [Field 43, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser")
    - Unresolved incoming values: SalesHeader."Salesperson Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ApprovalTemplates."Limit Type"
- Source: Codeunit439.txt:387
- Table field references:
  - ApprovalTemplates -> Table 464 (Approval Templates).Limit Type [Field 5, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup.FINDFIRST
- Source: Codeunit439.txt:393
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (SalesHeader."Salesperson Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits")
    - Unresolved incoming values: UserSetup.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup."Unlimited Sales Approval" AND                      ((ApprovalAmountLCY > UserSetup."Sales Amount Approval Limit") OR                       (UserSetup."Sales Amount Approval Limit" = 0))
- Source: Codeunit439.txt:402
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
- Source: Codeunit439.txt:427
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
- Source: Codeunit439.txt:439
- Table field references:
  - ApprovalTemplates -> Table 464 (Approval Templates).Additional Approvers [Field 6, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (SalesHeader."Salesperson Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Credit Limits")
    - Unresolved incoming values: ApprovalTemplates."Additional Approvers"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)
- Source: Codeunit439.txt:443
- Table field references:
  - Cust -> Table 18 (Customer).Credit Limit (LCY) [Field 20, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (SalesHeader."Salesperson Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Credit Limits") -> IF (NOT ApprovalTemplates."Additional Approvers") = True
    - Unresolved incoming values: AboveCreditLimitAmountLCY, Cust."Credit Limit (LCY)"
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (SalesHeader."Salesperson Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Credit Limits") -> IF (NOT ApprovalTemplates."Additional Approvers") = False
    - Unresolved incoming values: AboveCreditLimitAmountLCY, Cust."Credit Limit (LCY)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup.FINDFIRST
- Source: Codeunit439.txt:451
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (SalesHeader."Salesperson Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Credit Limits") -> IF (NOT ApprovalTemplates."Additional Approvers") = True -> IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) = False
    - Unresolved incoming values: UserSetup.FINDFIRST
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (SalesHeader."Salesperson Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Credit Limits") -> IF (NOT ApprovalTemplates."Additional Approvers") = False -> IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) = False
    - Unresolved incoming values: UserSetup.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddApproversTemp.FINDSET
- Source: Codeunit439.txt:460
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
- Source: Codeunit439.txt:475
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (SalesHeader."Salesperson Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"No Limits")
    - Unresolved incoming values: UserSetup.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddApproversTemp.FINDSET
- Source: Codeunit439.txt:486
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (SalesHeader."Salesperson Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"No Limits") -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (SalesHeader."Salesperson Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"No Limits") -> IF (NOT UserSetup.FINDFIRST) = False
    - Unresolved incoming values: AddApproversTemp.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ApprovalTemplates."Limit Type"
- Source: Codeunit439.txt:497
- Table field references:
  - ApprovalTemplates -> Table 464 (Approval Templates).Limit Type [Field 5, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup.FINDFIRST
- Source: Codeunit439.txt:502
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits")
    - Unresolved incoming values: UserSetup.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup."Unlimited Sales Approval" AND                    ((ApprovalAmountLCY > UserSetup."Sales Amount Approval Limit") OR                     (UserSetup."Sales Amount Approval Limit" = 0))
- Source: Codeunit439.txt:508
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
- Source: Codeunit439.txt:514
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
- Source: Codeunit439.txt:528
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
- Source: Codeunit439.txt:541
- Table field references:
  - ApprovalTemplates -> Table 464 (Approval Templates).Additional Approvers [Field 6, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Credit Limits")
    - Unresolved incoming values: ApprovalTemplates."Additional Approvers"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)
- Source: Codeunit439.txt:545
- Table field references:
  - Cust -> Table 18 (Customer).Credit Limit (LCY) [Field 20, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Credit Limits") -> IF (NOT ApprovalTemplates."Additional Approvers") = True
    - Unresolved incoming values: AboveCreditLimitAmountLCY, Cust."Credit Limit (LCY)"
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Credit Limits") -> IF (NOT ApprovalTemplates."Additional Approvers") = False
    - Unresolved incoming values: AboveCreditLimitAmountLCY, Cust."Credit Limit (LCY)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup.FINDFIRST
- Source: Codeunit439.txt:552
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Credit Limits") -> IF (NOT ApprovalTemplates."Additional Approvers") = True -> IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) = False
    - Unresolved incoming values: UserSetup.FINDFIRST
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Credit Limits") -> IF (NOT ApprovalTemplates."Additional Approvers") = False -> IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) = False
    - Unresolved incoming values: UserSetup.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddApproversTemp.FINDSET
- Source: Codeunit439.txt:560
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
- Source: Codeunit439.txt:574
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"No Limits")
    - Unresolved incoming values: UserSetup.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApproverId = ''
- Source: Codeunit439.txt:577
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"No Limits") -> IF (NOT UserSetup.FINDFIRST) = True
    - ApproverId := UserSetup."Approver ID" (source line 576)
      - Upstream UserSetup."Approver ID" has no tracked assignment on this path
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"No Limits") -> IF (NOT UserSetup.FINDFIRST) = False
    - ApproverId := UserSetup."Approver ID" (source line 576)
      - Upstream UserSetup."Approver ID" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsCreditLimits(ApprovalTemplates)
- Source: Codeunit439.txt:589
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::" ")
    - Unresolved incoming values: ApprovalTemplates
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)
- Source: Codeunit439.txt:590
- Table field references:
  - Cust -> Table 18 (Customer).Credit Limit (LCY) [Field 20, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::" ") -> IF (IsCreditLimits(ApprovalTemplates)) = True
    - AboveCreditLimitAmountLCY := CheckCreditLimit(SalesHeader) (source line 586)
      - Upstream SalesHeader has no tracked assignment on this path
    - Unresolved incoming values: Cust."Credit Limit (LCY)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IsCreditLimits(ApprovalTemplates) OR InsertEntries
- Source: Codeunit439.txt:598
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::" ") -> IF (IsCreditLimits(ApprovalTemplates)) = True -> IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) = True
    - Unresolved incoming values: ApprovalTemplates, InsertEntries
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::" ") -> IF (IsCreditLimits(ApprovalTemplates)) = True -> IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) = False
    - InsertEntries := TRUE (source line 596)
    - Unresolved incoming values: ApprovalTemplates
  - Incoming path 3: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::" ") -> IF (IsCreditLimits(ApprovalTemplates)) = False
    - InsertEntries := FALSE (source line 587)
    - Unresolved incoming values: ApprovalTemplates
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddApproversTemp.FINDSET
- Source: Codeunit439.txt:601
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
- Source: Codeunit439.txt:1639
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IsOpenStatusSet
- Source: Codeunit439.txt:1645
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET(TRUE,FALSE)) = True
    - Unresolved incoming values: IsOpenStatusSet
  - Incoming path 2: IF (FINDSET(TRUE,FALSE)) = False
    - Unresolved incoming values: IsOpenStatusSet
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalSetup.Approvals
- Source: Codeunit439.txt:1649
- Table field references:
  - ApprovalSetup -> Table 452 (Approval Setup).Approvals [Field 6, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET(TRUE,FALSE)) = True -> IF (NOT IsOpenStatusSet) = True
    - Unresolved incoming values: ApprovalSetup.Approvals
  - Incoming path 2: IF (FINDSET(TRUE,FALSE)) = False -> IF (NOT IsOpenStatusSet) = True
    - Unresolved incoming values: ApprovalSetup.Approvals
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IsOpenStatusSet
- Source: Codeunit439.txt:1654
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET(TRUE,FALSE)) = True -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True
    - Unresolved incoming values: IsOpenStatusSet
  - Incoming path 2: IF (FINDSET(TRUE,FALSE)) = False -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True
    - Unresolved incoming values: IsOpenStatusSet
  - Incoming path 3: IF (FINDSET(TRUE,FALSE)) = True -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = False
    - IsOpenStatusSet := TRUE (source line 1648)
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DocReleased
- Source: Codeunit439.txt:1658
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET(TRUE,FALSE)) = True -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True -> IF (NOT IsOpenStatusSet) = True
    - DocReleased := ApproveApprovalRequest(ApprovalEntry) (source line 1657)
      - Upstream ApprovalEntry has no tracked assignment on this path
  - Incoming path 2: IF (FINDSET(TRUE,FALSE)) = False -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True -> IF (NOT IsOpenStatusSet) = True
    - DocReleased := ApproveApprovalRequest(ApprovalEntry) (source line 1657)
      - Upstream ApprovalEntry has no tracked assignment on this path
  - Incoming path 3: IF (FINDSET(TRUE,FALSE)) = True -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = False -> IF (NOT IsOpenStatusSet) = True
    - DocReleased := ApproveApprovalRequest(ApprovalEntry) (source line 1657)
      - Upstream ApprovalEntry has no tracked assignment on this path
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DocReleased
- Source: Codeunit439.txt:1662
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET(TRUE,FALSE)) = True -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True
    - DocReleased := ApproveApprovalRequest(ApprovalEntry) (source line 1657)
      - Upstream ApprovalEntry has no tracked assignment on this path
  - Incoming path 2: IF (FINDSET(TRUE,FALSE)) = False -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True
    - DocReleased := ApproveApprovalRequest(ApprovalEntry) (source line 1657)
      - Upstream ApprovalEntry has no tracked assignment on this path
  - Incoming path 3: IF (FINDSET(TRUE,FALSE)) = True -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = False -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True
    - DocReleased := ApproveApprovalRequest(ApprovalEntry) (source line 1657)
      - Upstream ApprovalEntry has no tracked assignment on this path
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Document Type" = SalesHeader."Document Type"::Order
- Source: Codeunit439.txt:1664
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
- Source: Codeunit439.txt:1665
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
- Source: Codeunit439.txt:1668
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
- Source: Codeunit439.txt:1107
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchaseHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (PurchaseHeader.Status IN [PurchaseHeader.Status::Released,PurchaseHeader.Status::"Pending Prepayment"])
- Source: Codeunit439.txt:1109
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
- Source: Codeunit439.txt:1098
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (SalesHeader.Status IN [SalesHeader.Status::Released,SalesHeader.Status::"Pending Prepayment"])
- Source: Codeunit439.txt:1100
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
- Source: Codeunit439.txt:355
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLines.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.TestSetup

IF condition: NOT ApprovalSetup.GET
- Source: Codeunit439.txt:1545
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ApprovalSetup.GET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 440.SendSalesCancellationsMail

IF condition: MailCreated
- Source: Codeunit440.txt:145
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: MailCreated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Recipient <> SenderAddress
- Source: Codeunit440.txt:147
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (MailCreated) = True
    - Unresolved incoming values: Recipient, SenderAddress
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Recipient <> SenderAddress
- Source: Codeunit440.txt:155
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (MailCreated) = False
    - Unresolved incoming values: Recipient, SenderAddress
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InSReadChar = '%'
- Source: Codeunit440.txt:162
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MailCreated) = False -> IF (Recipient <> SenderAddress) = True
    - Unresolved incoming values: InSReadChar
  - Incoming path 2: IF (MailCreated) = False -> IF (Recipient <> SenderAddress) = False
    - Unresolved incoming values: InSReadChar
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InStreamTemplate.READTEXT(InSReadChar,1) <> 0
- Source: Codeunit440.txt:165
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MailCreated) = False -> IF (Recipient <> SenderAddress) = True -> IF (InSReadChar = '%') = True
    - Unresolved incoming values: InSReadChar
  - Incoming path 2: IF (MailCreated) = False -> IF (Recipient <> SenderAddress) = False -> IF (InSReadChar = '%') = True
    - Unresolved incoming values: InSReadChar
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (InSReadChar >= '0') AND (InSReadChar <= '9')
- Source: Codeunit440.txt:166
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
- Source: Codeunit440.txt:171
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
- Source: Codeunit440.txt:182
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MailCreated) = True -> IF (Recipient <> SenderAddress) = True
    - I := I + 1 (source line 181)
      - Depends on I assigned I + 1 at line 181
  - Incoming path 2: IF (MailCreated) = True -> IF (Recipient <> SenderAddress) = False
    - I := I + 1 (source line 181)
      - Depends on I assigned I + 1 at line 181
  - Incoming path 3: IF (MailCreated) = False -> IF (Recipient <> SenderAddress) = True -> IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True
    - I := I + 1 (source line 181)
      - Depends on I assigned I + 1 at line 181
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5063.StoreSalesDocument

IF condition: SalesLine.FINDSET
- Source: Codeunit5063.txt:75
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5700.GetSalesFilter2

IF condition: NOT HasGotSalesUserSetup
- Source: Codeunit5700.txt:54
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HasGotSalesUserSetup
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup.GET(UserCode) AND (UserCode <> '')
- Source: Codeunit5700.txt:58
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HasGotSalesUserSetup) = True
    - Unresolved incoming values: UserCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup."Sales Resp. Ctr. Filter" <> ''
- Source: Codeunit5700.txt:59
- Table field references:
  - UserSetup -> Table 91 (User Setup).Sales Resp. Ctr. Filter [Field 5700, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HasGotSalesUserSetup) = True -> IF (UserSetup.GET(UserCode) AND (UserCode <> '')) = True
    - Unresolved incoming values: UserSetup."Sales Resp. Ctr. Filter"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5752.CheckSalesHeader

IF condition: SalesLine.FINDSET
- Source: Codeunit5752.txt:198
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SalesLine2.ISEMPTY
- Source: Codeunit5752.txt:202
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine.FINDSET) = True
    - Unresolved incoming values: SalesLine2.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowError
- Source: Codeunit5752.txt:203
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine.FINDSET) = True -> IF (NOT SalesLine2.ISEMPTY) = True
    - Unresolved incoming values: ShowError
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: EqualItemVariant(CurrItemVariant,SalesLine."No.",SalesLine."Variant Code")
- Source: Codeunit5752.txt:213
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
- Source: Codeunit5752.txt:216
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
- Source: Codeunit5752.txt:224
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine.FINDSET) = True -> IF (NOT SalesLine2.ISEMPTY) = True -> IF (ShowError) = True -> IF (EqualItemVariant(CurrItemVariant,SalesLine."No.",SalesLine."Variant Code")) = True
    - TotalNoOfRecords := SalesLine.COUNT (source line 210)
      - Upstream SalesLine.COUNT has no tracked assignment on this path
    - Unresolved incoming values: RecordNo
  - Incoming path 2: IF (SalesLine.FINDSET) = True -> IF (NOT SalesLine2.ISEMPTY) = True -> IF (ShowError) = False -> IF (EqualItemVariant(CurrItemVariant,SalesLine."No.",SalesLine."Variant Code")) = True
    - TotalNoOfRecords := SalesLine.COUNT (source line 210)
      - Upstream SalesLine.COUNT has no tracked assignment on this path
    - Unresolved incoming values: RecordNo
  - Incoming path 3: IF (SalesLine.FINDSET) = True -> IF (NOT SalesLine2.ISEMPTY) = False -> IF (EqualItemVariant(CurrItemVariant,SalesLine."No.",SalesLine."Variant Code")) = True
    - TotalNoOfRecords := SalesLine.COUNT (source line 210)
      - Upstream SalesLine.COUNT has no tracked assignment on this path
    - Unresolved incoming values: RecordNo
  - 6 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CheckAvailability(                    CurrItemVariant,QtyOutstandingBase,SalesLine."Location Code",                    SalesOrder.CAPTION,DATABASE::"Sales Line","Document Type","No.",ShowError)
- Source: Codeunit5752.txt:225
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
- Source: Codeunit5752.txt:356
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseRqst.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LocationCode <> ''
- Source: Codeunit5752.txt:361
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (WhseRqst.FINDSET) = True
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5752.OpenWarehouseShipmentPage

IF condition: WarehouseRequest.FINDFIRST
- Source: Codeunit5752.txt:336
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WarehouseRequest.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: gRec_WSH.GET(WarehouseShipmentHeader."No.")
- Source: Codeunit5752.txt:343
- Table field references:
  - WarehouseShipmentHeader -> Table 7320 (Warehouse Shipment Header).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (WarehouseRequest.FINDFIRST) = True
    - Unresolved incoming values: WarehouseShipmentHeader."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 172.ApplyStdCodesToSalesLines

IF condition: SalesHeader."Currency Code" = ''
- Source: Table172.txt:107
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Currency Code [Field 32, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Prices Including VAT"
- Source: Table172.txt:121
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" = '') = True
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - Incoming path 2: IF (SalesHeader."Currency Code" = '') = False
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: StdSalesLine.FIND('-')
- Source: Table172.txt:127
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" = '') = True -> IF (SalesHeader."Prices Including VAT") = True
  - Incoming path 2: IF (SalesHeader."Currency Code" = '') = False -> IF (SalesHeader."Prices Including VAT") = True
  - Incoming path 3: IF (SalesHeader."Currency Code" = '') = True -> IF (SalesHeader."Prices Including VAT") = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: StdSalesLine.Type = StdSalesLine.Type::" "
- Source: Table172.txt:132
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
- Source: Table172.txt:136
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
- Source: Table172.txt:139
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
- Source: Table172.txt:142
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
- Source: Table172.txt:145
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
- Source: Table172.txt:159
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

### Codeunit 229.SaveSalesHeaderReportAsPdf

IF condition: NOT EXISTS(ServerAttachmentFilePath)
- Source: Codeunit229.txt:89
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServerAttachmentFilePath
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 396.GetNextNo3

IF condition: SeriesDate = 0D
- Source: Codeunit396.txt:241
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SeriesDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifySeries OR (LastNoSeriesLine."Series Code" = '')
- Source: Codeunit396.txt:244
- Table field references:
  - LastNoSeriesLine -> Table 309 (No. Series Line).Series Code [Field 1, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True
    - Unresolved incoming values: ModifySeries, LastNoSeriesLine."Series Code"
  - Incoming path 2: IF (SeriesDate = 0D) = False
    - Unresolved incoming values: ModifySeries, LastNoSeriesLine."Series Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifySeries
- Source: Codeunit396.txt:245
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True
    - Unresolved incoming values: ModifySeries
  - Incoming path 2: IF (SeriesDate = 0D) = False -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True
    - Unresolved incoming values: ModifySeries
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT NoSeriesLine.FINDFIRST
- Source: Codeunit396.txt:249
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True
    - Unresolved incoming values: NoSeriesLine.FINDFIRST
  - Incoming path 2: IF (SeriesDate = 0D) = False -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True
    - Unresolved incoming values: NoSeriesLine.FINDFIRST
  - Incoming path 3: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = False
    - Unresolved incoming values: NoSeriesLine.FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoErrorsOrWarnings
- Source: Codeunit396.txt:250
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 2: IF (SeriesDate = 0D) = False -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 3: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = False -> IF (NOT NoSeriesLine.FINDFIRST) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT NoSeriesLine.ISEMPTY
- Source: Codeunit396.txt:253
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True
    - Unresolved incoming values: NoSeriesLine.ISEMPTY
  - Incoming path 2: IF (SeriesDate = 0D) = False -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True
    - Unresolved incoming values: NoSeriesLine.ISEMPTY
  - Incoming path 3: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = False -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True
    - Unresolved incoming values: NoSeriesLine.ISEMPTY
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")
- Source: Codeunit396.txt:264
- Table field references:
  - NoSeries -> Table 308 (No. Series).Date Order [Field 5, Boolean]
  - NoSeriesLine -> Table 309 (No. Series Line).Last Date Used [Field 10, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True
    - Unresolved incoming values: NoSeries."Date Order", SeriesDate, NoSeriesLine."Last Date Used"
  - Incoming path 2: IF (SeriesDate = 0D) = False -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True
    - Unresolved incoming values: NoSeries."Date Order", SeriesDate, NoSeriesLine."Last Date Used"
  - Incoming path 3: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = False -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True
    - Unresolved incoming values: NoSeries."Date Order", SeriesDate, NoSeriesLine."Last Date Used"
  - 19 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoErrorsOrWarnings
- Source: Codeunit396.txt:265
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 2: IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 3: IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = False -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - 19 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoSeriesLine."Last No. Used" = ''
- Source: Codeunit396.txt:272
- Table field references:
  - NoSeriesLine -> Table 309 (No. Series Line).Last No. Used [Field 8, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True
    - Unresolved incoming values: NoSeriesLine."Last No. Used"
  - Incoming path 2: IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True
    - Unresolved incoming values: NoSeriesLine."Last No. Used"
  - Incoming path 3: IF (ModifySeries) = False -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True
    - Unresolved incoming values: NoSeriesLine."Last No. Used"
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoErrorsOrWarnings AND (NoSeriesLine."Starting No." = '')
- Source: Codeunit396.txt:273
- Table field references:
  - NoSeriesLine -> Table 309 (No. Series Line).Starting No. [Field 4, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True -> IF (NoSeriesLine."Last No. Used" = '') = True
    - Unresolved incoming values: NoErrorsOrWarnings, NoSeriesLine."Starting No."
  - Incoming path 2: IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True -> IF (NoSeriesLine."Last No. Used" = '') = True
    - Unresolved incoming values: NoErrorsOrWarnings, NoSeriesLine."Starting No."
  - Incoming path 3: IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True -> IF (NoSeriesLine."Last No. Used" = '') = True
    - Unresolved incoming values: NoErrorsOrWarnings, NoSeriesLine."Starting No."
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoSeriesLine."Increment-by No." <= 1
- Source: Codeunit396.txt:278
- Table field references:
  - NoSeriesLine -> Table 309 (No. Series Line).Increment-by No. [Field 7, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True -> IF (NoSeriesLine."Last No. Used" = '') = False
    - Unresolved incoming values: NoSeriesLine."Increment-by No."
  - Incoming path 2: IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True -> IF (NoSeriesLine."Last No. Used" = '') = False
    - Unresolved incoming values: NoSeriesLine."Increment-by No."
  - Incoming path 3: IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True -> IF (NoSeriesLine."Last No. Used" = '') = False
    - Unresolved incoming values: NoSeriesLine."Increment-by No."
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending No.")
- Source: Codeunit396.txt:282
- Table field references:
  - NoSeriesLine -> Table 309 (No. Series Line).Ending No. [Field 5, Code20]
  - NoSeriesLine -> Table 309 (No. Series Line).Last No. Used [Field 8, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - NoSeriesLine."Last No. Used" := NoSeriesLine."Starting No." (source line 276)
      - Upstream NoSeriesLine."Starting No." has no tracked assignment on this path
    - Unresolved incoming values: NoSeriesLine."Ending No."
  - Incoming path 2: CASE  -> CASE 
    - NoSeriesLine."Last No. Used" := NoSeriesLine."Starting No." (source line 276)
      - Upstream NoSeriesLine."Starting No." has no tracked assignment on this path
    - Unresolved incoming values: NoSeriesLine."Ending No."
  - Incoming path 3: CASE  -> CASE 
    - NoSeriesLine."Last No. Used" := NoSeriesLine."Starting No." (source line 276)
      - Upstream NoSeriesLine."Starting No." has no tracked assignment on this path
    - Unresolved incoming values: NoSeriesLine."Ending No."
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoErrorsOrWarnings
- Source: Codeunit396.txt:285
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 2: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 3: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoSeriesLine."Last No. Used" >= NoSeriesLine."Warning No.") AND          (NoSeriesCode <> WarningNoSeriesCode) AND          (TryNoSeriesCode = …
- Source: Codeunit396.txt:291
- Table field references:
  - NoSeriesLine -> Table 309 (No. Series Line).Ending No. [Field 5, Code20]
  - NoSeriesLine -> Table 309 (No. Series Line).Warning No. [Field 6, Code20]
  - NoSeriesLine -> Table 309 (No. Series Line).Last No. Used [Field 8, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE 
    - Unresolved incoming values: NoSeriesLine."Ending No.", NoSeriesLine."Warning No.", NoSeriesLine."Last No. Used", NoSeriesCode, WarningNoSeriesCode, TryNoSeriesCode
  - Incoming path 2: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE 
    - Unresolved incoming values: NoSeriesLine."Ending No.", NoSeriesLine."Warning No.", NoSeriesLine."Last No. Used", NoSeriesCode, WarningNoSeriesCode, TryNoSeriesCode
  - Incoming path 3: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE 
    - Unresolved incoming values: NoSeriesLine."Ending No.", NoSeriesLine."Warning No.", NoSeriesLine."Last No. Used", NoSeriesCode, WarningNoSeriesCode, TryNoSeriesCode
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoErrorsOrWarnings
- Source: Codeunit396.txt:297
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoS…) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 2: CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoS…) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 3: CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoS…) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifySeries
- Source: Codeunit396.txt:306
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoS…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE 
    - Unresolved incoming values: ModifySeries
  - Incoming path 2: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoS…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE 
    - Unresolved incoming values: ModifySeries
  - Incoming path 3: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoS…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE 
    - Unresolved incoming values: ModifySeries
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 400.AddCC

IF condition: Result <> ''
- Source: Codeunit400.txt:94
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Result := Mail.AddCC(Recipients) (source line 93)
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

### Codeunit 408.CopyDocDimtoICDocDim

IF condition: DimSetEntry.FINDSET
- Source: Codeunit408.txt:1237
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimSetEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ICDim <> '') AND (ICDimValue <> '')
- Source: Codeunit408.txt:1241
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimSetEntry.FINDSET) = True
    - ICDimValue := ConvertDimValuetoICDimVal(DimSetEntry."Dimension Code",DimSetEntry."Dimension Value Code") (source line 1240)
      - Upstream DimSetEntry."Dimension Code" has no tracked assignment on this path
      - Upstream DimSetEntry."Dimension Value Code" has no tracked assignment on this path
    - Unresolved incoming values: ICDim
  - Incoming path 2: IF (DimSetEntry.FINDSET) = False
    - ICDimValue := ConvertDimValuetoICDimVal(DimSetEntry."Dimension Code",DimSetEntry."Dimension Value Code") (source line 1240)
      - Upstream DimSetEntry."Dimension Code" has no tracked assignment on this path
      - Upstream DimSetEntry."Dimension Value Code" has no tracked assignment on this path
    - Unresolved incoming values: ICDim
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 414.ReopenATOs

IF condition: SalesLine.FINDSET
- Source: Codeunit414.txt:371
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 427.GetGLSetup

IF condition: NOT GLSetupFound
- Source: Codeunit427.txt:1495
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLSetupFound
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 427.UpdateICOutboxSalesLineReceiptShipment

IF condition: SalesShipmentHeader.GET("Shipment No.")
- Source: Codeunit427.txt:2260
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReturnReceiptHeader.GET("Return Receipt No.")
- Source: Codeunit427.txt:2268
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesShipmentHeader.GET("Shipment No.")) = True
  - Incoming path 2: IF (SalesShipmentHeader.GET("Shipment No.")) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.ApproveApprovalRequest

IF condition: ApprovalEntry."Table ID" <> 0
- Source: Codeunit439.txt:948
- Table field references:
  - ApprovalEntry -> Table 454 (Approval Entry).Table ID [Field 1, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ApprovalEntry."Table ID"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalEntry."Table ID" = DATABASE::"Sales Header"
- Source: Codeunit439.txt:949
- Table field references:
  - ApprovalEntry -> Table 454 (Approval Entry).Table ID [Field 1, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ApprovalEntry."Table ID" <> 0) = True
    - Unresolved incoming values: ApprovalEntry."Table ID", DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")
- Source: Codeunit439.txt:950
- Table field references:
  - ApprovalEntry -> Table 454 (Approval Entry).Document Type [Field 2, Option]
  - ApprovalEntry -> Table 454 (Approval Entry).Document No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ApprovalEntry."Table ID" <> 0) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True
    - Unresolved incoming values: ApprovalEntry."Document Type", ApprovalEntry."Document No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SalesHeader.CheckCustomerCreated(TRUE)
- Source: Codeunit439.txt:951
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ApprovalEntry."Table ID" <> 0) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NextApprovalEntry.FINDFIRST
- Source: Codeunit439.txt:962
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ApprovalEntry."Table ID" <> 0) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")) = True -> IF (NOT SalesHeader.CheckCustomerCreated(TRUE)) = True
    - Unresolved incoming values: NextApprovalEntry.FINDFIRST
  - Incoming path 2: IF (ApprovalEntry."Table ID" <> 0) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")) = True -> IF (NOT SalesHeader.CheckCustomerCreated(TRUE)) = False
    - Unresolved incoming values: NextApprovalEntry.FINDFIRST
  - Incoming path 3: IF (ApprovalEntry."Table ID" <> 0) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")) = False
    - Unresolved incoming values: NextApprovalEntry.FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NextApprovalEntry.Status = NextApprovalEntry.Status::Open
- Source: Codeunit439.txt:963
- Table field references:
  - NextApprovalEntry -> Table 454 (Approval Entry).Status [Field 9, Option]
- Option member: Status::Open - resolved; allowed values: Created, Open, Canceled, Rejected, Approved
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ApprovalEntry."Table ID" <> 0) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")) = True -> IF (NOT SalesHeader.CheckCustomerCreated(TRUE)) = True -> IF (NextApprovalEntry.FINDFIRST) = True
    - Unresolved incoming values: NextApprovalEntry.Status
  - Incoming path 2: IF (ApprovalEntry."Table ID" <> 0) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")) = True -> IF (NOT SalesHeader.CheckCustomerCreated(TRUE)) = False -> IF (NextApprovalEntry.FINDFIRST) = True
    - Unresolved incoming values: NextApprovalEntry.Status
  - Incoming path 3: IF (ApprovalEntry."Table ID" <> 0) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")) = False -> IF (NextApprovalEntry.FINDFIRST) = True
    - Unresolved incoming values: NextApprovalEntry.Status
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalSetup.GET
- Source: Codeunit439.txt:971
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ApprovalEntry."Table ID" <> 0) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")) = True -> IF (NOT SalesHeader.CheckCustomerCreated(TRUE)) = True -> IF (NextApprovalEntry.FINDFIRST) = True -> IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True
    - Unresolved incoming values: ApprovalSetup.GET
  - Incoming path 2: IF (ApprovalEntry."Table ID" <> 0) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")) = True -> IF (NOT SalesHeader.CheckCustomerCreated(TRUE)) = False -> IF (NextApprovalEntry.FINDFIRST) = True -> IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True
    - Unresolved incoming values: ApprovalSetup.GET
  - Incoming path 3: IF (ApprovalEntry."Table ID" <> 0) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")) = False -> IF (NextApprovalEntry.FINDFIRST) = True -> IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True
    - Unresolved incoming values: ApprovalSetup.GET
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalSetup.Approvals
- Source: Codeunit439.txt:972
- Table field references:
  - ApprovalSetup -> Table 452 (Approval Setup).Approvals [Field 6, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")) = True -> IF (NOT SalesHeader.CheckCustomerCreated(TRUE)) = True -> IF (NextApprovalEntry.FINDFIRST) = True -> IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True
    - Unresolved incoming values: ApprovalSetup.Approvals
  - Incoming path 2: IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")) = True -> IF (NOT SalesHeader.CheckCustomerCreated(TRUE)) = False -> IF (NextApprovalEntry.FINDFIRST) = True -> IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True
    - Unresolved incoming values: ApprovalSetup.Approvals
  - Incoming path 3: IF (ApprovalEntry."Table ID" <> 0) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")) = False -> IF (NextApprovalEntry.FINDFIRST) = True -> IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True
    - Unresolved incoming values: ApprovalSetup.Approvals
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalEntry."Table ID" = DATABASE::"Sales Header"
- Source: Codeunit439.txt:973
- Table field references:
  - ApprovalEntry -> Table 454 (Approval Entry).Table ID [Field 1, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")) = True -> IF (NOT SalesHeader.CheckCustomerCreated(TRUE)) = True -> IF (NextApprovalEntry.FINDFIRST) = True -> IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True -> IF (ApprovalSetup.Approvals) = True
    - Unresolved incoming values: ApprovalEntry."Table ID", DATABASE
  - Incoming path 2: IF (SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")) = True -> IF (NOT SalesHeader.CheckCustomerCreated(TRUE)) = False -> IF (NextApprovalEntry.FINDFIRST) = True -> IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True -> IF (ApprovalSetup.Approvals) = True
    - Unresolved incoming values: ApprovalEntry."Table ID", DATABASE
  - Incoming path 3: IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")) = False -> IF (NextApprovalEntry.FINDFIRST) = True -> IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True -> IF (ApprovalSetup.Approvals) = True
    - Unresolved incoming values: ApprovalEntry."Table ID", DATABASE
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader.GET(NextApprovalEntry."Document Type",NextApprovalEntry."Document No.")
- Source: Codeunit439.txt:974
- Table field references:
  - NextApprovalEntry -> Table 454 (Approval Entry).Document Type [Field 2, Option]
  - NextApprovalEntry -> Table 454 (Approval Entry).Document No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT SalesHeader.CheckCustomerCreated(TRUE)) = True -> IF (NextApprovalEntry.FINDFIRST) = True -> IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True -> IF (ApprovalSetup.Approvals) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True
    - Unresolved incoming values: NextApprovalEntry."Document Type", NextApprovalEntry."Document No."
  - Incoming path 2: IF (NOT SalesHeader.CheckCustomerCreated(TRUE)) = False -> IF (NextApprovalEntry.FINDFIRST) = True -> IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True -> IF (ApprovalSetup.Approvals) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True
    - Unresolved incoming values: NextApprovalEntry."Document Type", NextApprovalEntry."Document No."
  - Incoming path 3: IF (SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")) = False -> IF (NextApprovalEntry.FINDFIRST) = True -> IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True -> IF (ApprovalSetup.Approvals) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True
    - Unresolved incoming values: NextApprovalEntry."Document Type", NextApprovalEntry."Document No."
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchaseHeader.GET(NextApprovalEntry."Document Type",NextApprovalEntry."Document No.")
- Source: Codeunit439.txt:977
- Table field references:
  - NextApprovalEntry -> Table 454 (Approval Entry).Document Type [Field 2, Option]
  - NextApprovalEntry -> Table 454 (Approval Entry).Document No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT SalesHeader.CheckCustomerCreated(TRUE)) = True -> IF (NextApprovalEntry.FINDFIRST) = True -> IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True -> IF (ApprovalSetup.Approvals) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = False
    - Unresolved incoming values: NextApprovalEntry."Document Type", NextApprovalEntry."Document No."
  - Incoming path 2: IF (NOT SalesHeader.CheckCustomerCreated(TRUE)) = False -> IF (NextApprovalEntry.FINDFIRST) = True -> IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True -> IF (ApprovalSetup.Approvals) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = False
    - Unresolved incoming values: NextApprovalEntry."Document Type", NextApprovalEntry."Document No."
  - Incoming path 3: IF (SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")) = False -> IF (NextApprovalEntry.FINDFIRST) = True -> IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True -> IF (ApprovalSetup.Approvals) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = False
    - Unresolved incoming values: NextApprovalEntry."Document Type", NextApprovalEntry."Document No."
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalEntry."Table ID" = DATABASE::"Sales Header"
- Source: Codeunit439.txt:982
- Table field references:
  - ApprovalEntry -> Table 454 (Approval Entry).Table ID [Field 1, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NextApprovalEntry.FINDFIRST) = True -> IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True -> IF (ApprovalSetup.Approvals) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(NextApprovalEntry."Document Type",NextApprovalEntry."Document No.")) = True
    - Unresolved incoming values: ApprovalEntry."Table ID", DATABASE
  - Incoming path 2: IF (NextApprovalEntry.FINDFIRST) = True -> IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True -> IF (ApprovalSetup.Approvals) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(NextApprovalEntry."Document Type",NextApprovalEntry."Document No.")) = True
    - Unresolved incoming values: ApprovalEntry."Table ID", DATABASE
  - Incoming path 3: IF (NextApprovalEntry.FINDFIRST) = True -> IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True -> IF (ApprovalSetup.Approvals) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(NextApprovalEntry."Document Type",NextApprovalEntry."Document No.")) = True
    - Unresolved incoming values: ApprovalEntry."Table ID", DATABASE
  - 49 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")
- Source: Codeunit439.txt:983
- Table field references:
  - ApprovalEntry -> Table 454 (Approval Entry).Document Type [Field 2, Option]
  - ApprovalEntry -> Table 454 (Approval Entry).Document No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True -> IF (ApprovalSetup.Approvals) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(NextApprovalEntry."Document Type",NextApprovalEntry."Document No.")) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True
    - Unresolved incoming values: ApprovalEntry."Document Type", ApprovalEntry."Document No."
  - Incoming path 2: IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True -> IF (ApprovalSetup.Approvals) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(NextApprovalEntry."Document Type",NextApprovalEntry."Document No.")) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True
    - Unresolved incoming values: ApprovalEntry."Document Type", ApprovalEntry."Document No."
  - Incoming path 3: IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True -> IF (ApprovalSetup.Approvals) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(NextApprovalEntry."Document Type",NextApprovalEntry."Document No.")) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True
    - Unresolved incoming values: ApprovalEntry."Document Type", ApprovalEntry."Document No."
  - 49 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchaseHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")
- Source: Codeunit439.txt:986
- Table field references:
  - ApprovalEntry -> Table 454 (Approval Entry).Document Type [Field 2, Option]
  - ApprovalEntry -> Table 454 (Approval Entry).Document No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True -> IF (ApprovalSetup.Approvals) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(NextApprovalEntry."Document Type",NextApprovalEntry."Document No.")) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = False
    - Unresolved incoming values: ApprovalEntry."Document Type", ApprovalEntry."Document No."
  - Incoming path 2: IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True -> IF (ApprovalSetup.Approvals) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(NextApprovalEntry."Document Type",NextApprovalEntry."Document No.")) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = False
    - Unresolved incoming values: ApprovalEntry."Document Type", ApprovalEntry."Document No."
  - Incoming path 3: IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True -> IF (ApprovalSetup.Approvals) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(NextApprovalEntry."Document Type",NextApprovalEntry."Document No.")) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = False
    - Unresolved incoming values: ApprovalEntry."Document Type", ApprovalEntry."Document No."
  - 49 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.CheckAddApprovers

IF condition: AppTemplate."Additional Approvers"
- Source: Codeunit439.txt:1318
- Table field references:
  - AppTemplate -> Table 464 (Approval Templates).Additional Approvers [Field 6, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AppTemplate."Additional Approvers"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.CheckCreditLimit

IF condition: NOT Customer.GET(SalesHeader."Bill-to Customer No.")
- Source: Codeunit439.txt:1310
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Bill-to Customer No. [Field 4, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader."Bill-to Customer No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.InsertAddApprovers

IF condition: AddApprovers.FIND('-')
- Source: Codeunit439.txt:1299
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 440.FillSalesTemplate

CASE condition: FieldNo
- Source: Codeunit440.txt:612
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: CalledFrom
- Source: Codeunit440.txt:618
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalledFrom IN [CalledFrom::Approve,CalledFrom::Cancel,CalledFrom::Reject,CalledFrom::Delegate]
- Source: Codeunit440.txt:629
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE FieldNo IN ('4')
    - Unresolved incoming values: CalledFrom
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 440.SendSalesApprovalsMail

IF condition: InSReadChar = '%'
- Source: Codeunit440.txt:70
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: InSReadChar
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InStreamTemplate.READTEXT(InSReadChar,1) <> 0
- Source: Codeunit440.txt:73
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (InSReadChar = '%') = True
    - Unresolved incoming values: InSReadChar
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (InSReadChar >= '0') AND (InSReadChar <= '9')
- Source: Codeunit440.txt:74
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True
    - Unresolved incoming values: InSReadChar
  - Incoming path 2: IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = False
    - Unresolved incoming values: InSReadChar
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (InSReadChar >= '0') AND (InSReadChar <= '9')
- Source: Codeunit440.txt:79
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True
    - Unresolved incoming values: InSReadChar
  - Incoming path 2: IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = False -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True
    - Unresolved incoming values: InSReadChar
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: I = 500
- Source: Codeunit440.txt:90
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True
    - I := I + 1 (source line 89)
      - Depends on I assigned I + 1 at line 89
  - Incoming path 2: IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = False -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True
    - I := I + 1 (source line 89)
      - Depends on I assigned I + 1 at line 89
  - Incoming path 3: IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = False
    - I := I + 1 (source line 89)
      - Depends on I assigned I + 1 at line 89
  - 4 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 440.SetTemplate

IF condition: NOT AppSetup."Approval Template".HASVALUE
- Source: Codeunit440.txt:744
- Table field references:
  - AppSetup -> Table 452 (Approval Setup).Approval Template [Field 13, BLOB]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NAVFIELDREF0.HASVALUE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 442.Code

IF condition: GenJnlCheckLine.DateNotAllowed("Posting Date")
- Source: Codeunit442.txt:104
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CheckOpenPrepaymentLines(SalesHeader,DocumentType)
- Source: Codeunit442.txt:107
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlCheckLine.DateNotAllowed("Posting Date")) = True
    - Unresolved incoming values: SalesHeader, DocumentType
  - Incoming path 2: IF (GenJnlCheckLine.DateNotAllowed("Posting Date")) = False
    - Unresolved incoming values: SalesHeader, DocumentType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Bill-to Customer No." <> "Sell-to Customer No."
- Source: Codeunit442.txt:115
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlCheckLine.DateNotAllowed("Posting Date")) = True -> IF (NOT CheckOpenPrepaymentLines(SalesHeader,DocumentType)) = True
  - Incoming path 2: IF (GenJnlCheckLine.DateNotAllowed("Posting Date")) = False -> IF (NOT CheckOpenPrepaymentLines(SalesHeader,DocumentType)) = True
  - Incoming path 3: IF (GenJnlCheckLine.DateNotAllowed("Posting Date")) = True -> IF (NOT CheckOpenPrepaymentLines(SalesHeader,DocumentType)) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: DocumentType
- Source: Codeunit442.txt:121
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepayment No." = ''
- Source: Codeunit442.txt:126
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlCheckLine.DateNotAllowed("Posting Date")) = False -> IF (NOT CheckOpenPrepaymentLines(SalesHeader,DocumentType)) = False -> IF ("Bill-to Customer No." <> "Sell-to Customer No.") = False -> CASE DocumentType IN (DocumentType::Invoice)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepmt. Cr. Memo No." = ''
- Source: Codeunit442.txt:139
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlCheckLine.DateNotAllowed("Posting Date")) = False -> IF (NOT CheckOpenPrepaymentLines(SalesHeader,DocumentType)) = False -> IF ("Bill-to Customer No." <> "Sell-to Customer No.") = False -> CASE DocumentType IN (DocumentType::"Credit Memo")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepmt. Posting Description" <> ''
- Source: Codeunit442.txt:162
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlCheckLine.DateNotAllowed("Posting Date")) = True -> IF (NOT CheckOpenPrepaymentLines(SalesHeader,DocumentType)) = True -> IF ("Bill-to Customer No." <> "Sell-to Customer No.") = True -> CASE DocumentType IN (DocumentType::Invoice) -> IF ("Prepayment No." = '') = True
  - Incoming path 2: IF (GenJnlCheckLine.DateNotAllowed("Posting Date")) = True -> IF (NOT CheckOpenPrepaymentLines(SalesHeader,DocumentType)) = True -> IF ("Bill-to Customer No." <> "Sell-to Customer No.") = True -> CASE DocumentType IN (DocumentType::Invoice) -> IF ("Prepayment No." = '') = False
  - Incoming path 3: IF (GenJnlCheckLine.DateNotAllowed("Posting Date")) = True -> IF (NOT CheckOpenPrepaymentLines(SalesHeader,DocumentType)) = True -> IF ("Bill-to Customer No." <> "Sell-to Customer No.") = True -> CASE DocumentType IN (DocumentType::"Credit Memo") -> IF ("Prepmt. Cr. Memo No." = '') = True
  - 37 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesSetup."Ext. Doc. No. Mandatory"
- Source: Codeunit442.txt:171
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Ext. Doc. No. Mandatory [Field 8, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlCheckLine.DateNotAllowed("Posting Date")) = True -> IF (NOT CheckOpenPrepaymentLines(SalesHeader,DocumentType)) = True -> IF ("Bill-to Customer No." <> "Sell-to Customer No.") = True -> CASE DocumentType IN (DocumentType::Invoice) -> IF ("Prepayment No." = '') = True -> IF ("Prepmt. Posting Description" <> '') = True
    - Unresolved incoming values: SalesSetup."Ext. Doc. No. Mandatory"
  - Incoming path 2: IF (GenJnlCheckLine.DateNotAllowed("Posting Date")) = True -> IF (NOT CheckOpenPrepaymentLines(SalesHeader,DocumentType)) = True -> IF ("Bill-to Customer No." <> "Sell-to Customer No.") = True -> CASE DocumentType IN (DocumentType::Invoice) -> IF ("Prepayment No." = '') = False -> IF ("Prepmt. Posting Description" <> '') = True
    - Unresolved incoming values: SalesSetup."Ext. Doc. No. Mandatory"
  - Incoming path 3: IF (GenJnlCheckLine.DateNotAllowed("Posting Date")) = True -> IF (NOT CheckOpenPrepaymentLines(SalesHeader,DocumentType)) = True -> IF ("Bill-to Customer No." <> "Sell-to Customer No.") = True -> CASE DocumentType IN (DocumentType::"Credit Memo") -> IF ("Prepmt. Cr. Memo No." = '') = True -> IF ("Prepmt. Posting Description" <> '') = True
    - Unresolved incoming values: SalesSetup."Ext. Doc. No. Mandatory"
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: DocumentType
- Source: Codeunit442.txt:173
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesSetup."Copy Comments Order to Invoice"
- Source: Codeunit442.txt:192
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Copy Comments Order to Invoice [Field 27, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlCheckLine.DateNotAllowed("Posting Date")) = True -> IF (NOT CheckOpenPrepaymentLines(SalesHeader,DocumentType)) = True -> IF ("Bill-to Customer No." <> "Sell-to Customer No.") = True -> CASE DocumentType IN (DocumentType::Invoice) -> CASE  -> CASE 
    - Unresolved incoming values: SalesSetup."Copy Comments Order to Invoice"
  - Incoming path 2: IF (GenJnlCheckLine.DateNotAllowed("Posting Date")) = True -> IF (NOT CheckOpenPrepaymentLines(SalesHeader,DocumentType)) = True -> IF ("Bill-to Customer No." <> "Sell-to Customer No.") = True -> CASE 
    - Unresolved incoming values: SalesSetup."Copy Comments Order to Invoice"
  - Incoming path 3: IF (GenJnlCheckLine.DateNotAllowed("Posting Date")) = True -> IF (NOT CheckOpenPrepaymentLines(SalesHeader,DocumentType)) = True -> IF ("Bill-to Customer No." <> "Sell-to Customer No.") = True -> CASE DocumentType IN (DocumentType::"Credit Memo") -> CASE  -> CASE 
    - Unresolved incoming values: SalesSetup."Copy Comments Order to Invoice"
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DocumentType = DocumentType::Invoice
- Source: Codeunit442.txt:196
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlCheckLine.DateNotAllowed("Posting Date")) = True -> IF (NOT CheckOpenPrepaymentLines(SalesHeader,DocumentType)) = True -> IF ("Bill-to Customer No." <> "Sell-to Customer No.") = True -> CASE 
    - Unresolved incoming values: DocumentType
  - Incoming path 2: CASE 
    - Unresolved incoming values: DocumentType
  - Incoming path 3: CASE 
    - Unresolved incoming values: DocumentType
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempSalesLines.ISEMPTY
- Source: Codeunit442.txt:198
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlCheckLine.DateNotAllowed("Posting Date")) = True -> IF (NOT CheckOpenPrepaymentLines(SalesHeader,DocumentType)) = True -> IF ("Bill-to Customer No." <> "Sell-to Customer No.") = True -> CASE  -> IF (DocumentType = DocumentType::Invoice) = True
    - Unresolved incoming values: TempSalesLines.ISEMPTY
  - Incoming path 2: CASE  -> IF (DocumentType = DocumentType::Invoice) = True
    - Unresolved incoming values: TempSalesLines.ISEMPTY
  - Incoming path 3: CASE  -> IF (DocumentType = DocumentType::Invoice) = True
    - Unresolved incoming values: TempSalesLines.ISEMPTY
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PrepmtInvBuffer."Line No." <> 0
- Source: Codeunit442.txt:212
- Table field references:
  - PrepmtInvBuffer -> Table 461 (Prepayment Inv. Line Buffer).Line No. [Field 2, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: PrepmtInvBuffer."Line No."
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: PrepmtInvBuffer."Line No."
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: PrepmtInvBuffer."Line No."
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: DocumentType
- Source: Codeunit442.txt:216
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prices Including VAT"
- Source: Codeunit442.txt:232
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE DocumentType IN (DocumentType::Invoice)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prices Including VAT"
- Source: Codeunit442.txt:268
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE DocumentType IN (DocumentType::"Credit Memo")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Currency Code" = ''
- Source: Codeunit442.txt:304
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
  - Incoming path 2: CASE  -> CASE 
  - Incoming path 3: CASE  -> CASE 
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT PrepmtInvBuffer.Adjustment
- Source: Codeunit442.txt:334
- Table field references:
  - PrepmtInvBuffer -> Table 461 (Prepayment Inv. Line Buffer).Adjustment [Field 28, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF ("Currency Code" = '') = True -> CASE 
    - Unresolved incoming values: PrepmtInvBuffer.Adjustment
  - Incoming path 2: CASE  -> CASE  -> IF ("Currency Code" = '') = True -> CASE 
    - Unresolved incoming values: PrepmtInvBuffer.Adjustment
  - Incoming path 3: CASE 
    - Unresolved incoming values: PrepmtInvBuffer.Adjustment
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Currency Code" = ''
- Source: Codeunit442.txt:388
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF ("Currency Code" = '') = True -> CASE  -> IF (NOT PrepmtInvBuffer.Adjustment) = True -> CASE 
  - Incoming path 2: CASE  -> IF (NOT PrepmtInvBuffer.Adjustment) = True -> CASE 
  - Incoming path 3: CASE 
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (DocumentType = DocumentType::Invoice) OR            CalcPmtDiscOnCrMemos
- Source: Codeunit442.txt:402
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: DocumentType, CalcPmtDiscOnCrMemos
  - Incoming path 2: CASE 
    - Unresolved incoming values: DocumentType, CalcPmtDiscOnCrMemos
  - Incoming path 3: CASE 
    - Unresolved incoming values: DocumentType, CalcPmtDiscOnCrMemos
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Bal. Account No." <> ''
- Source: Codeunit442.txt:417
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((DocumentType = DocumentType::Invoice) OR            CalcPmtDiscOnCrMemos) = True -> CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLineDocType = GenJnlLine."Document Type"::"Credit Memo"
- Source: Codeunit442.txt:430
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Document Type [Field 6, Option]
- Option member: Document Type::Credit Memo - resolved; allowed values: [, Payment, Invoice, Credit Memo, Finance Charge Memo, Reminder, Refund]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((DocumentType = DocumentType::Invoice) OR            CalcPmtDiscOnCrMemos) = True -> CASE  -> IF ("Bal. Account No." <> '') = True
    - Unresolved incoming values: GenJnlLineDocType, GenJnlLine."Document Type"
  - Incoming path 2: CASE  -> IF ("Bal. Account No." <> '') = True
    - Unresolved incoming values: GenJnlLineDocType, GenJnlLine."Document Type"
  - Incoming path 3: CASE  -> IF ("Bal. Account No." <> '') = True
    - Unresolved incoming values: GenJnlLineDocType, GenJnlLine."Document Type"
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Bal. Account Type" = "Bal. Account Type"::"Bank Account"
- Source: Codeunit442.txt:436
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustLedgEntry.Amount = 0
- Source: Codeunit442.txt:447
- Table field references:
  - CustLedgEntry -> Table 21 (Cust. Ledger Entry).Amount [Field 13, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: CustLedgEntry.Amount
  - Incoming path 2: CASE 
    - Unresolved incoming values: CustLedgEntry.Amount
  - Incoming path 3: CASE 
    - Unresolved incoming values: CustLedgEntry.Amount
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Currency Code" = ''
- Source: Codeunit442.txt:454
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (CustLedgEntry.Amount = 0) = True -> CASE 
  - Incoming path 2: CASE  -> IF (CustLedgEntry.Amount = 0) = True -> CASE 
  - Incoming path 3: CASE  -> IF (CustLedgEntry.Amount = 0) = True -> CASE 
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Status <> Status::"Pending Prepayment"
- Source: Codeunit442.txt:471
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: Status
  - Incoming path 2: CASE 
    - Unresolved incoming values: Status
  - Incoming path 3: CASE 
    - Unresolved incoming values: Status
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 443.PrintReport

CASE condition: ReportUsage
- Source: Codeunit443.txt:92
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5063.GetNextVersionNo

CASE condition: TableId
- Source: Codeunit5063.txt:326
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeaderArchive.FINDLAST
- Source: Codeunit5063.txt:333
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE TableId IN (DATABASE::"Sales Header")
    - Unresolved incoming values: SalesHeaderArchive.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeaderArchive.FINDLAST
- Source: Codeunit5063.txt:344
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE TableId IN (DATABASE::"Purchase Header")
    - Unresolved incoming values: PurchHeaderArchive.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5063.StoreSalesDocumentComments

IF condition: SalesCommentLine.FINDSET
- Source: Codeunit5063.txt:373
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesCommentLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5752.CheckAvailability

IF condition: ReservEntry.FINDSET
- Source: Codeunit5752.txt:301
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Inventory - ("Reserved Qty. on Inventory" - QtyReservedForOrder) < QtyBaseNeeded
- Source: Codeunit5752.txt:307
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.FINDSET) = True
    - Unresolved incoming values: Inventory, QtyReservedForOrder, QtyBaseNeeded
  - Incoming path 2: IF (ReservEntry.FINDSET) = False
    - Unresolved incoming values: Inventory, QtyReservedForOrder, QtyBaseNeeded
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowError
- Source: Codeunit5752.txt:308
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.FINDSET) = True -> IF (Inventory - ("Reserved Qty. on Inventory" - QtyReservedForOrder) < QtyBaseNeeded) = True
    - Unresolved incoming values: ShowError
  - Incoming path 2: IF (ReservEntry.FINDSET) = False -> IF (Inventory - ("Reserved Qty. on Inventory" - QtyReservedForOrder) < QtyBaseNeeded) = True
    - Unresolved incoming values: ShowError
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5771.Reopen

IF condition: WhseRqst.FINDSET
- Source: Codeunit5771.txt:99
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseRqst.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7310.Release

IF condition: NOT WhseShptLine.FIND('-')
- Source: Codeunit7310.txt:37
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Location Code" <> ''
- Source: Codeunit7310.txt:40
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WhseShptLine.FIND('-')) = True
  - Incoming path 2: IF (NOT WhseShptLine.FIND('-')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: Codeunit7310.txt:46
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WhseShptLine.FIND('-')) = True -> IF ("Location Code" <> '') = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF (NOT WhseShptLine.FIND('-')) = False -> IF ("Location Code" <> '') = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 3: IF (NOT WhseShptLine.FIND('-')) = True -> IF ("Location Code" <> '') = False
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Bin Mandatory"
- Source: Codeunit7310.txt:48
- Table field references:
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WhseShptLine.FIND('-')) = True -> IF ("Location Code" <> '') = True -> IF (Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: Location."Bin Mandatory"
  - Incoming path 2: IF (NOT WhseShptLine.FIND('-')) = False -> IF ("Location Code" <> '') = True -> IF (Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: Location."Bin Mandatory"
  - Incoming path 3: IF (NOT WhseShptLine.FIND('-')) = True -> IF ("Location Code" <> '') = False -> IF (Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: Location."Bin Mandatory"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShptLine."Assemble to Order"
- Source: Codeunit7310.txt:50
- Table field references:
  - WhseShptLine -> Table 7321 (Warehouse Shipment Line).Assemble to Order [Field 900, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WhseShptLine.FIND('-')) = True -> IF ("Location Code" <> '') = True -> IF (Location."Directed Put-away and Pick") = True -> IF (Location."Bin Mandatory") = True
    - Unresolved incoming values: WhseShptLine."Assemble to Order"
  - Incoming path 2: IF (NOT WhseShptLine.FIND('-')) = False -> IF ("Location Code" <> '') = True -> IF (Location."Directed Put-away and Pick") = True -> IF (Location."Bin Mandatory") = True
    - Unresolved incoming values: WhseShptLine."Assemble to Order"
  - Incoming path 3: IF (NOT WhseShptLine.FIND('-')) = True -> IF ("Location Code" <> '') = False -> IF (Location."Directed Put-away and Pick") = True -> IF (Location."Bin Mandatory") = True
    - Unresolved incoming values: WhseShptLine."Assemble to Order"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AsmLine.FINDSET
- Source: Codeunit7310.txt:56
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WhseShptLine.FIND('-')) = True -> IF ("Location Code" <> '') = True -> IF (Location."Directed Put-away and Pick") = True -> IF (Location."Bin Mandatory") = True -> IF (WhseShptLine."Assemble to Order") = True
    - Unresolved incoming values: AsmLine.FINDSET
  - Incoming path 2: IF (NOT WhseShptLine.FIND('-')) = False -> IF ("Location Code" <> '') = True -> IF (Location."Directed Put-away and Pick") = True -> IF (Location."Bin Mandatory") = True -> IF (WhseShptLine."Assemble to Order") = True
    - Unresolved incoming values: AsmLine.FINDSET
  - Incoming path 3: IF (NOT WhseShptLine.FIND('-')) = True -> IF ("Location Code" <> '') = False -> IF (Location."Directed Put-away and Pick") = True -> IF (Location."Bin Mandatory") = True -> IF (WhseShptLine."Assemble to Order") = True
    - Unresolved incoming values: AsmLine.FINDSET
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 14.RequireShipment

IF condition: Location.GET(LocationCode)
- Source: Table14.txt:487
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 172.GetNextLineNo

IF condition: SalesLine.FINDLAST
- Source: Table172.txt:193
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 172.InsertExtendedText

IF condition: TransferExtendedText.SalesCheckIfAnyExtText(SalesLine,FALSE)
- Source: Table172.txt:185
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 4.InitRoundingPrecision

IF condition: GLSetup."Amount Rounding Precision" <> 0
- Source: Table4.txt:325
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Amount Rounding Precision [Field 73, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLSetup."Amount Rounding Precision"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLSetup."Unit-Amount Rounding Precision" <> 0
- Source: Table4.txt:329
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Unit-Amount Rounding Precision [Field 74, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GLSetup."Amount Rounding Precision" <> 0) = True
    - Unresolved incoming values: GLSetup."Unit-Amount Rounding Precision"
  - Incoming path 2: IF (GLSetup."Amount Rounding Precision" <> 0) = False
    - Unresolved incoming values: GLSetup."Unit-Amount Rounding Precision"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 11.DateNotAllowed

IF condition: (AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)
- Source: Codeunit11.txt:383
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AllowPostingFrom, AllowPostingTo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: USERID <> ''
- Source: Codeunit11.txt:384
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True
    - Unresolved incoming values: USERID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup.GET(USERID)
- Source: Codeunit11.txt:385
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True -> IF (USERID <> '') = True
    - Unresolved incoming values: USERID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)
- Source: Codeunit11.txt:389
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True -> IF (USERID <> '') = True -> IF (UserSetup.GET(USERID)) = True
    - AllowPostingFrom := UserSetup."Allow Posting From" (source line 386)
      - Upstream UserSetup."Allow Posting From" has no tracked assignment on this path
    - AllowPostingTo := UserSetup."Allow Posting To" (source line 387)
      - Upstream UserSetup."Allow Posting To" has no tracked assignment on this path
  - Incoming path 2: IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True -> IF (USERID <> '') = True -> IF (UserSetup.GET(USERID)) = False
    - Unresolved incoming values: AllowPostingFrom, AllowPostingTo
  - Incoming path 3: IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True -> IF (USERID <> '') = False
    - Unresolved incoming values: AllowPostingFrom, AllowPostingTo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AllowPostingTo = 0D
- Source: Codeunit11.txt:394
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True -> IF (USERID <> '') = True -> IF (UserSetup.GET(USERID)) = True -> IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True
    - AllowPostingTo := GLSetup."Allow Posting To" (source line 392)
      - Upstream GLSetup."Allow Posting To" has no tracked assignment on this path
  - Incoming path 2: IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True -> IF (USERID <> '') = True -> IF (UserSetup.GET(USERID)) = False -> IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True
    - AllowPostingTo := GLSetup."Allow Posting To" (source line 392)
      - Upstream GLSetup."Allow Posting To" has no tracked assignment on this path
  - Incoming path 3: IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True -> IF (USERID <> '') = False -> IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True
    - AllowPostingTo := GLSetup."Allow Posting To" (source line 392)
      - Upstream GLSetup."Allow Posting To" has no tracked assignment on this path
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 378.InsertSalesExtText

IF condition: ToSalesLine.FIND('>')
- Source: Codeunit378.txt:237
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LineSpacing = 0
- Source: Codeunit378.txt:241
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ToSalesLine.FIND('>')) = True
    - LineSpacing := (ToSalesLine."Line No." - SalesLine."Line No.") DIV           (1 + TmpExtTextLine.COUNT) (source line 238)
      - Upstream ToSalesLine."Line No." has no tracked assignment on this path
      - Upstream SalesLine."Line No." has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TmpExtTextLine.FIND('-')
- Source: Codeunit378.txt:249
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToSalesLine.FIND('>')) = True -> IF (LineSpacing = 0) = True
  - Incoming path 2: IF (ToSalesLine.FIND('>')) = True -> IF (LineSpacing = 0) = False
  - Incoming path 3: IF (ToSalesLine.FIND('>')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 378.SalesCheckIfAnyExtText

IF condition: SalesLine."Line No." <> 0
- Source: Codeunit378.txt:34
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Line No. [Field 4, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine."Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Unconditionally
- Source: Codeunit378.txt:39
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Line No." <> 0) = True
    - Unresolved incoming values: Unconditionally
  - Incoming path 2: IF (SalesLine."Line No." <> 0) = False
    - Unresolved incoming values: Unconditionally
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SalesLine.Type
- Source: Codeunit378.txt:42
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Type [Field 5, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLAcc.GET(SalesLine."No.")
- Source: Codeunit378.txt:47
- Table field references:
  - SalesLine -> Table 37 (Sales Line).No. [Field 6, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Line No." <> 0) = False -> IF (Unconditionally) = False -> CASE SalesLine.Type IN (SalesLine.Type::"G/L Account")
    - Unresolved incoming values: SalesLine."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item.GET(SalesLine."No.")
- Source: Codeunit378.txt:52
- Table field references:
  - SalesLine -> Table 37 (Sales Line).No. [Field 6, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Line No." <> 0) = False -> IF (Unconditionally) = False -> CASE SalesLine.Type IN (SalesLine.Type::Item)
    - Unresolved incoming values: SalesLine."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Res.GET(SalesLine."No.")
- Source: Codeunit378.txt:57
- Table field references:
  - SalesLine -> Table 37 (Sales Line).No. [Field 6, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Line No." <> 0) = False -> IF (Unconditionally) = False -> CASE SalesLine.Type IN (SalesLine.Type::Resource)
    - Unresolved incoming values: SalesLine."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AutoText
- Source: Codeunit378.txt:62
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Line No." <> 0) = True -> IF (Unconditionally) = True
    - AutoText := TRUE (source line 40)
  - Incoming path 2: IF (SalesLine."Line No." <> 0) = False -> IF (Unconditionally) = True
    - AutoText := TRUE (source line 40)
  - Incoming path 3: IF (SalesLine."Line No." <> 0) = True -> IF (Unconditionally) = False -> CASE SalesLine.Type IN (SalesLine.Type::" ")
    - AutoText := TRUE (source line 44)
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SalesLine."Document Type"
- Source: Codeunit378.txt:67
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 396.SetNoSeriesLineFilter

IF condition: StartDate = 0D
- Source: Codeunit396.txt:341
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: StartDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoSeriesLine.FINDLAST
- Source: Codeunit396.txt:347
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (StartDate = 0D) = True
    - Unresolved incoming values: NoSeriesLine.FINDLAST
  - Incoming path 2: IF (StartDate = 0D) = False
    - Unresolved incoming values: NoSeriesLine.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 397.FormatTextForHtml

IF condition: Text <> ''
- Source: Codeunit397.txt:277
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Text
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.ConvertDimtoICDim

IF condition: Dim.GET(FromDim)
- Source: Codeunit408.txt:1335
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FromDim
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.ConvertDimValuetoICDimVal

IF condition: DimValue.GET(FromDim,FromDimValue)
- Source: Codeunit408.txt:1343
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FromDim, FromDimValue
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.GetCombinedDimensionSetID

IF condition: DimSetEntry.FINDSET
- Source: Codeunit408.txt:179
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimSetEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLSetupShortcutDimCode[1] = TempDimSetEntry."Dimension Code"
- Source: Codeunit408.txt:186
- Table field references:
  - TempDimSetEntry -> Table 480 (Dimension Set Entry).Dimension Code [Field 2, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimSetEntry.FINDSET) = True
    - Unresolved incoming values: GLSetupShortcutDimCode, TempDimSetEntry."Dimension Code"
  - Incoming path 2: IF (DimSetEntry.FINDSET) = False
    - Unresolved incoming values: GLSetupShortcutDimCode, TempDimSetEntry."Dimension Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLSetupShortcutDimCode[2] = TempDimSetEntry."Dimension Code"
- Source: Codeunit408.txt:188
- Table field references:
  - TempDimSetEntry -> Table 480 (Dimension Set Entry).Dimension Code [Field 2, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimSetEntry.FINDSET) = True -> IF (GLSetupShortcutDimCode[1] = TempDimSetEntry."Dimension Code") = True
    - Unresolved incoming values: GLSetupShortcutDimCode, TempDimSetEntry."Dimension Code"
  - Incoming path 2: IF (DimSetEntry.FINDSET) = False -> IF (GLSetupShortcutDimCode[1] = TempDimSetEntry."Dimension Code") = True
    - Unresolved incoming values: GLSetupShortcutDimCode, TempDimSetEntry."Dimension Code"
  - Incoming path 3: IF (DimSetEntry.FINDSET) = True -> IF (GLSetupShortcutDimCode[1] = TempDimSetEntry."Dimension Code") = False
    - Unresolved incoming values: GLSetupShortcutDimCode, TempDimSetEntry."Dimension Code"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.MakeApprovalEntry

IF condition: FINDLAST
- Source: Codeunit439.txt:908
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApproverId = USERID
- Source: Codeunit439.txt:923
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDLAST) = True
    - Unresolved incoming values: ApproverId, USERID
  - Incoming path 2: IF (FINDLAST) = False
    - Unresolved incoming values: ApproverId, USERID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 440.SendPurchaseApprovalsMail

IF condition: InSReadChar = '%'
- Source: Codeunit440.txt:112
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: InSReadChar
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InStreamTemplate.READTEXT(InSReadChar,1) <> 0
- Source: Codeunit440.txt:115
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (InSReadChar = '%') = True
    - Unresolved incoming values: InSReadChar
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (InSReadChar >= '0') AND (InSReadChar <= '9')
- Source: Codeunit440.txt:116
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True
    - Unresolved incoming values: InSReadChar
  - Incoming path 2: IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = False
    - Unresolved incoming values: InSReadChar
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (InSReadChar >= '0') AND (InSReadChar <= '9')
- Source: Codeunit440.txt:121
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True
    - Unresolved incoming values: InSReadChar
  - Incoming path 2: IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = False -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True
    - Unresolved incoming values: InSReadChar
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: I = 500
- Source: Codeunit440.txt:132
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True
    - I := I + 1 (source line 131)
      - Depends on I assigned I + 1 at line 131
  - Incoming path 2: IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = False -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True
    - I := I + 1 (source line 131)
      - Depends on I assigned I + 1 at line 131
  - Incoming path 3: IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = False
    - I := I + 1 (source line 131)
      - Depends on I assigned I + 1 at line 131
  - 4 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 442.AdjustInvLineBuffers

IF condition: ABS(VATAdjustment[VAT::Base]) > GLSetup."Amount Rounding Precision"
- Source: Codeunit442.txt:579
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Amount Rounding Precision [Field 73, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: VATAdjustment, VAT, GLSetup."Amount Rounding Precision"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (VATAdjustment[VAT::Base] <> 0) OR (VATAdjustment[VAT::Amount] <> 0)
- Source: Codeunit442.txt:582
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ABS(VATAdjustment[VAT::Base]) > GLSetup."Amount Rounding Precision") = False
    - Unresolved incoming values: VATAdjustment, VAT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 442.BuildInvLineBuffer

IF condition: SalesLine.FIND('-')
- Source: Codeunit442.txt:542
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine."Unit Price" < 0
- Source: Codeunit442.txt:547
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Unit Price [Field 22, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine.FIND('-')) = True
    - Unresolved incoming values: SalesLine."Unit Price"
  - Incoming path 2: IF (SalesLine.FIND('-')) = False
    - Unresolved incoming values: SalesLine."Unit Price"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UpdateLines
- Source: Codeunit442.txt:551
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine.FIND('-')) = True -> IF (SalesLine."Unit Price" < 0) = True
    - Unresolved incoming values: UpdateLines
  - Incoming path 2: IF (SalesLine.FIND('-')) = False -> IF (SalesLine."Unit Price" < 0) = True
    - Unresolved incoming values: UpdateLines
  - Incoming path 3: IF (SalesLine.FIND('-')) = True -> IF (SalesLine."Unit Price" < 0) = False
    - Unresolved incoming values: UpdateLines
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesSetup."Invoice Rounding"
- Source: Codeunit442.txt:554
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Invoice Rounding [Field 7, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine.FIND('-')) = True -> IF (SalesLine."Unit Price" < 0) = True -> IF (UpdateLines) = True
    - Unresolved incoming values: SalesSetup."Invoice Rounding"
  - Incoming path 2: IF (SalesLine.FIND('-')) = False -> IF (SalesLine."Unit Price" < 0) = True -> IF (UpdateLines) = True
    - Unresolved incoming values: SalesSetup."Invoice Rounding"
  - Incoming path 3: IF (SalesLine.FIND('-')) = True -> IF (SalesLine."Unit Price" < 0) = False -> IF (UpdateLines) = True
    - Unresolved incoming values: SalesSetup."Invoice Rounding"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesSetup."Invoice Rounding"
- Source: Codeunit442.txt:559
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Invoice Rounding [Field 7, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine.FIND('-')) = True -> IF (SalesLine."Unit Price" < 0) = True -> IF (UpdateLines) = True -> IF (SalesSetup."Invoice Rounding") = True
    - Unresolved incoming values: SalesSetup."Invoice Rounding"
  - Incoming path 2: IF (SalesLine.FIND('-')) = False -> IF (SalesLine."Unit Price" < 0) = True -> IF (UpdateLines) = True -> IF (SalesSetup."Invoice Rounding") = True
    - Unresolved incoming values: SalesSetup."Invoice Rounding"
  - Incoming path 3: IF (SalesLine.FIND('-')) = True -> IF (SalesLine."Unit Price" < 0) = False -> IF (UpdateLines) = True -> IF (SalesSetup."Invoice Rounding") = True
    - Unresolved incoming values: SalesSetup."Invoice Rounding"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InsertInvoiceRounding(                SalesHeader,PrepmtInvBuf2,TotalPrepmtInvLineBuffer,SalesLine."Line No.")
- Source: Codeunit442.txt:560
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Line No. [Field 4, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine.FIND('-')) = True -> IF (SalesLine."Unit Price" < 0) = True -> IF (UpdateLines) = True -> IF (SalesSetup."Invoice Rounding") = True -> IF (SalesSetup."Invoice Rounding") = True
    - Unresolved incoming values: SalesHeader, PrepmtInvBuf2, TotalPrepmtInvLineBuffer, SalesLine."Line No."
  - Incoming path 2: IF (SalesLine.FIND('-')) = False -> IF (SalesLine."Unit Price" < 0) = True -> IF (UpdateLines) = True -> IF (SalesSetup."Invoice Rounding") = True -> IF (SalesSetup."Invoice Rounding") = True
    - Unresolved incoming values: SalesHeader, PrepmtInvBuf2, TotalPrepmtInvLineBuffer, SalesLine."Line No."
  - Incoming path 3: IF (SalesLine.FIND('-')) = True -> IF (SalesLine."Unit Price" < 0) = False -> IF (UpdateLines) = True -> IF (SalesSetup."Invoice Rounding") = True -> IF (SalesSetup."Invoice Rounding") = True
    - Unresolved incoming values: SalesHeader, PrepmtInvBuf2, TotalPrepmtInvLineBuffer, SalesLine."Line No."
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 442.CalcVATAmountLines

IF condition: FIND('-')
- Source: Codeunit442.txt:1069
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NewAmount <> 0
- Source: Codeunit442.txt:1072
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True
    - Unresolved incoming values: NewAmount
  - Incoming path 2: IF (FIND('-')) = False
    - Unresolved incoming values: NewAmount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DocumentType = DocumentType::Invoice
- Source: Codeunit442.txt:1073
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF (NewAmount <> 0) = True
    - Unresolved incoming values: DocumentType
  - Incoming path 2: IF (FIND('-')) = False -> IF (NewAmount <> 0) = True
    - Unresolved incoming values: DocumentType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepmt. VAT Calc. Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calculation Type"::"Sales Tax"]
- Source: Codeunit442.txt:1075
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF (NewAmount <> 0) = True -> IF (DocumentType = DocumentType::Invoice) = True
  - Incoming path 2: IF (FIND('-')) = False -> IF (NewAmount <> 0) = True -> IF (DocumentType = DocumentType::Invoice) = True
  - Incoming path 3: IF (FIND('-')) = True -> IF (NewAmount <> 0) = True -> IF (DocumentType = DocumentType::Invoice) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT VATAmountLine.GET(                    "Prepayment VAT Identifier",                    "Prepmt. VAT Calc. Type","Prepayment Tax Group Code",                    FALSE,NewAmount >= 0)
- Source: Codeunit442.txt:1079
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF (NewAmount <> 0) = True -> IF (DocumentType = DocumentType::Invoice) = True -> IF ("Prepmt. VAT Calc. Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Cal…) = True
    - NewAmount := "Prepmt. Line Amount" (source line 1074)
  - Incoming path 2: IF (FIND('-')) = False -> IF (NewAmount <> 0) = True -> IF (DocumentType = DocumentType::Invoice) = True -> IF ("Prepmt. VAT Calc. Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Cal…) = True
    - NewAmount := "Prepmt. Line Amount" (source line 1074)
  - Incoming path 3: IF (FIND('-')) = True -> IF (NewAmount <> 0) = True -> IF (DocumentType = DocumentType::Invoice) = False -> IF ("Prepmt. VAT Calc. Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Cal…) = True
    - Unresolved incoming values: NewAmount
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DocumentType = DocumentType::Invoice
- Source: Codeunit442.txt:1096
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF (NewAmount <> 0) = True -> IF (DocumentType = DocumentType::Invoice) = True -> IF ("Prepmt. VAT Calc. Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Cal…) = True -> IF (NOT VATAmountLine.GET(                    "Prepayment VAT Identifier",                    "Prepmt. …) = True
    - Unresolved incoming values: DocumentType
  - Incoming path 2: IF (FIND('-')) = False -> IF (NewAmount <> 0) = True -> IF (DocumentType = DocumentType::Invoice) = True -> IF ("Prepmt. VAT Calc. Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Cal…) = True -> IF (NOT VATAmountLine.GET(                    "Prepayment VAT Identifier",                    "Prepmt. …) = True
    - Unresolved incoming values: DocumentType
  - Incoming path 3: IF (FIND('-')) = True -> IF (NewAmount <> 0) = True -> IF (DocumentType = DocumentType::Invoice) = False -> IF ("Prepmt. VAT Calc. Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Cal…) = True -> IF (NOT VATAmountLine.GET(                    "Prepayment VAT Identifier",                    "Prepmt. …) = True
    - Unresolved incoming values: DocumentType
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Prices Including VAT"
- Source: Codeunit442.txt:1114
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF (NewAmount <> 0) = True -> IF (DocumentType = DocumentType::Invoice) = True -> IF ("Prepmt. VAT Calc. Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Cal…) = True -> IF (NOT VATAmountLine.GET(                    "Prepayment VAT Identifier",                    "Prepmt. …) = True -> IF (DocumentType = DocumentType::Invoice) = True
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - Incoming path 2: IF (FIND('-')) = False -> IF (NewAmount <> 0) = True -> IF (DocumentType = DocumentType::Invoice) = True -> IF ("Prepmt. VAT Calc. Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Cal…) = True -> IF (NOT VATAmountLine.GET(                    "Prepayment VAT Identifier",                    "Prepmt. …) = True -> IF (DocumentType = DocumentType::Invoice) = True
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - Incoming path 3: IF (FIND('-')) = True -> IF (NewAmount <> 0) = True -> IF (DocumentType = DocumentType::Invoice) = False -> IF ("Prepmt. VAT Calc. Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Cal…) = True -> IF (NOT VATAmountLine.GET(                    "Prepayment VAT Identifier",                    "Prepmt. …) = True -> IF (DocumentType = DocumentType::Invoice) = True
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - 31 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "VAT Calculation Type"
- Source: Codeunit442.txt:1115
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Positive
- Source: Codeunit442.txt:1131
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = False -> IF (NewAmount <> 0) = False -> IF (SalesHeader."Prices Including VAT") = True -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Normal VAT",                 "VAT Calculation T…
    - Unresolved incoming values: Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Base" = 0
- Source: Codeunit442.txt:1159
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = False -> IF (NewAmount <> 0) = False -> IF (SalesHeader."Prices Including VAT") = True -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Sales Tax")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "VAT Calculation Type"
- Source: Codeunit442.txt:1166
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Positive
- Source: Codeunit442.txt:1178
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = False -> IF (NewAmount <> 0) = False -> IF (SalesHeader."Prices Including VAT") = False -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Normal VAT",                 "VAT Calculation T…
    - Unresolved incoming values: Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Base" = 0
- Source: Codeunit442.txt:1202
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = False -> IF (NewAmount <> 0) = False -> IF (SalesHeader."Prices Including VAT") = False -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Sales Tax")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 442.CheckDim

IF condition: SalesLine.FIND('-')
- Source: Codeunit442.txt:1302
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 442.CheckOpenPrepaymentLines

IF condition: FIND('-')
- Source: Codeunit442.txt:485
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 442.CompressInvLineBuffer

IF condition: SalesHeader."Compress Prepayment"
- Source: Codeunit442.txt:857
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Compress Prepayment [Field 132, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader."Compress Prepayment"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND
- Source: Codeunit442.txt:865
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Compress Prepayment") = True
    - Unresolved incoming values: FIND
  - Incoming path 2: IF (SalesHeader."Compress Prepayment") = False
    - Unresolved incoming values: FIND
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 442.CopyCommentLines

IF condition: FIND('-')
- Source: Codeunit442.txt:890
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ToDocType
- Source: Codeunit442.txt:893
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 442.GetCalcPmtDiscOnCrMemos

IF condition: PrepmtPmtTermsCode = ''
- Source: Codeunit442.txt:1605
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PrepmtPmtTermsCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 442.GetSalesLinesToDeduct

IF condition: SalesLine.FINDSET
- Source: Codeunit442.txt:1471
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 442.InsertExtendedText

IF condition: TempExtTextLine.FIND('-')
- Source: Codeunit442.txt:916
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 442.InsertSalesCrMemoHeader

IF condition: ("Prepmt. Payment Terms Code" <> '') AND NOT CalcPmtDiscOnCrMemos
- Source: Codeunit442.txt:1582
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CalcPmtDiscOnCrMemos
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 442.PrepmtDocTypeToDocType

CASE condition: DocumentType
- Source: Codeunit442.txt:1457
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 442.RoundAmounts

IF condition: SalesHeader."Currency Code" <> ''
- Source: Codeunit442.txt:499
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Currency Code [Field 32, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VAT
- Source: Codeunit442.txt:505
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" <> '') = True
    - Unresolved incoming values: VAT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PrepmtInvLineBuf."VAT Base Amount" <> 0
- Source: Codeunit442.txt:510
- Table field references:
  - PrepmtInvLineBuf -> Table 461 (Prepayment Inv. Line Buffer).VAT Base Amount [Field 11, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" <> '') = True -> IF (VAT) = True
    - Unresolved incoming values: PrepmtInvLineBuf."VAT Base Amount"
  - Incoming path 2: IF (SalesHeader."Currency Code" <> '') = True -> IF (VAT) = False
    - Unresolved incoming values: PrepmtInvLineBuf."VAT Base Amount"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 442.UpdateSalesDocument

IF condition: DocumentType = DocumentType::Invoice
- Source: Codeunit442.txt:1511
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DocumentType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine.FINDSET(TRUE)
- Source: Codeunit442.txt:1515
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (DocumentType = DocumentType::Invoice) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine.FINDSET(TRUE)
- Source: Codeunit442.txt:1531
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DocumentType = DocumentType::Invoice) = True -> IF (SalesLine.FINDSET(TRUE)) = True
  - Incoming path 2: IF (DocumentType = DocumentType::Invoice) = True -> IF (SalesLine.FINDSET(TRUE)) = False
  - Incoming path 3: IF (DocumentType = DocumentType::Invoice) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prices Including VAT"
- Source: Codeunit442.txt:1534
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DocumentType = DocumentType::Invoice) = True -> IF (SalesLine.FINDSET(TRUE)) = True -> IF (SalesLine.FINDSET(TRUE)) = True
  - Incoming path 2: IF (DocumentType = DocumentType::Invoice) = True -> IF (SalesLine.FINDSET(TRUE)) = False -> IF (SalesLine.FINDSET(TRUE)) = True
  - Incoming path 3: IF (DocumentType = DocumentType::Invoice) = False -> IF (SalesLine.FINDSET(TRUE)) = True
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 442.UpdateVATOnLines

IF condition: FINDSET
- Source: Codeunit442.txt:960
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PrepmtAmt <> 0
- Source: Codeunit442.txt:963
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True
    - Unresolved incoming values: PrepmtAmt
  - Incoming path 2: IF (FINDSET) = False
    - Unresolved incoming values: PrepmtAmt
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATAmountLine.Modified
- Source: Codeunit442.txt:970
- Table field references:
  - VATAmountLine -> Table 290 (VAT Amount Line).Modified [Field 12, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True -> IF (PrepmtAmt <> 0) = True
    - Unresolved incoming values: VATAmountLine.Modified
  - Incoming path 2: IF (FINDSET) = False -> IF (PrepmtAmt <> 0) = True
    - Unresolved incoming values: VATAmountLine.Modified
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempVATAmountLineRemainder.GET(                      "Prepayment VAT Identifier",                      "Prepmt. VAT Calc. Type",                      "Prepayment Tax Group Code",                      FALSE,                      PrepmtA…
- Source: Codeunit442.txt:971
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True -> IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True
    - Unresolved incoming values: PrepmtAmt
  - Incoming path 2: IF (FINDSET) = False -> IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True
    - Unresolved incoming values: PrepmtAmt
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Prices Including VAT"
- Source: Codeunit442.txt:983
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True -> IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "Prepayment VAT Identifier",              …) = True
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - Incoming path 2: IF (FINDSET) = False -> IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "Prepayment VAT Identifier",              …) = True
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - Incoming path 3: IF (FINDSET) = True -> IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "Prepayment VAT Identifier",              …) = False
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PrepmtAmt = 0
- Source: Codeunit442.txt:984
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True -> IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "Prepayment VAT Identifier",              …) = True -> IF (SalesHeader."Prices Including VAT") = True
    - Unresolved incoming values: PrepmtAmt
  - Incoming path 2: IF (FINDSET) = False -> IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "Prepayment VAT Identifier",              …) = True -> IF (SalesHeader."Prices Including VAT") = True
    - Unresolved incoming values: PrepmtAmt
  - Incoming path 3: IF (FINDSET) = True -> IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "Prepayment VAT Identifier",              …) = False -> IF (SalesHeader."Prices Including VAT") = True
    - Unresolved incoming values: PrepmtAmt
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Calculation Type" = "VAT Calculation Type"::"Full VAT"
- Source: Codeunit442.txt:1003
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True -> IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "Prepayment VAT Identifier",              …) = True -> IF (SalesHeader."Prices Including VAT") = False
  - Incoming path 2: IF (FINDSET) = False -> IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "Prepayment VAT Identifier",              …) = True -> IF (SalesHeader."Prices Including VAT") = False
  - Incoming path 3: IF (FINDSET) = True -> IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "Prepayment VAT Identifier",              …) = False -> IF (SalesHeader."Prices Including VAT") = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATAmountLine."VAT Base" = 0
- Source: Codeunit442.txt:1013
- Table field references:
  - VATAmountLine -> Table 290 (VAT Amount Line).VAT Base [Field 2, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True -> IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "Prepayment VAT Identifier",              …) = True -> IF (SalesHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False
    - Unresolved incoming values: VATAmountLine."VAT Base"
  - Incoming path 2: IF (FINDSET) = False -> IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "Prepayment VAT Identifier",              …) = True -> IF (SalesHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False
    - Unresolved incoming values: VATAmountLine."VAT Base"
  - Incoming path 3: IF (FINDSET) = True -> IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "Prepayment VAT Identifier",              …) = False -> IF (SalesHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False
    - Unresolved incoming values: VATAmountLine."VAT Base"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (VATAmountLine."Line Amount" - VATAmountLine."Invoice Discount Amount") = 0
- Source: Codeunit442.txt:1028
- Table field references:
  - VATAmountLine -> Table 290 (VAT Amount Line).Line Amount [Field 6, Decimal]
  - VATAmountLine -> Table 290 (VAT Amount Line).Invoice Discount Amount [Field 8, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True -> IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "Prepayment VAT Identifier",              …) = True -> IF (SalesHeader."Prices Including VAT") = True -> IF (PrepmtAmt = 0) = True
    - Unresolved incoming values: VATAmountLine."Line Amount", VATAmountLine."Invoice Discount Amount"
  - Incoming path 2: IF (FINDSET) = False -> IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "Prepayment VAT Identifier",              …) = True -> IF (SalesHeader."Prices Including VAT") = True -> IF (PrepmtAmt = 0) = True
    - Unresolved incoming values: VATAmountLine."Line Amount", VATAmountLine."Invoice Discount Amount"
  - Incoming path 3: IF (FINDSET) = True -> IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "Prepayment VAT Identifier",              …) = False -> IF (SalesHeader."Prices Including VAT") = True -> IF (PrepmtAmt = 0) = True
    - Unresolved incoming values: VATAmountLine."Line Amount", VATAmountLine."Invoice Discount Amount"
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PrepmtAmtToInvTotal = 0
- Source: Codeunit442.txt:1031
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "Prepayment VAT Identifier",              …) = True -> IF (SalesHeader."Prices Including VAT") = True -> IF (PrepmtAmt = 0) = True -> IF ((VATAmountLine."Line Amount" - VATAmountLine."Invoice Discount Amount") = 0) = False
    - Unresolved incoming values: PrepmtAmtToInvTotal
  - Incoming path 2: IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "Prepayment VAT Identifier",              …) = True -> IF (SalesHeader."Prices Including VAT") = True -> IF (PrepmtAmt = 0) = True -> IF ((VATAmountLine."Line Amount" - VATAmountLine."Invoice Discount Amount") = 0) = False
    - Unresolved incoming values: PrepmtAmtToInvTotal
  - Incoming path 3: IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "Prepayment VAT Identifier",              …) = False -> IF (SalesHeader."Prices Including VAT") = True -> IF (PrepmtAmt = 0) = True -> IF ((VATAmountLine."Line Amount" - VATAmountLine."Invoice Discount Amount") = 0) = False
    - Unresolved incoming values: PrepmtAmtToInvTotal
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 442.ValidatePaymentMethod

IF condition: SalesHeader."Payment Method Code" <> ''
- Source: Codeunit442.txt:1484
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Payment Method Code [Field 104, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader."Payment Method Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PaymentMethod.GET(SalesHeader."Payment Method Code")
- Source: Codeunit442.txt:1485
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Payment Method Code [Field 104, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Payment Method Code" <> '') = True
    - Unresolved incoming values: SalesHeader."Payment Method Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PaymentMethod."Payment Processor" = PaymentMethod."Payment Processor"::"Dynamics Online"
- Source: Codeunit442.txt:1486
- Table field references:
  - PaymentMethod -> Table 289 (Payment Method).Payment Processor [Field 5, Option]
- Option member: Payment Processor::Dynamics Online - unverified; allowed values: [, Dynamics Online]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Payment Method Code" <> '') = True -> IF (PaymentMethod.GET(SalesHeader."Payment Method Code")) = True
    - Unresolved incoming values: PaymentMethod."Payment Processor"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 447.ResetNotifyOnLinks

IF condition: NOT RecordLink.ISEMPTY
- Source: Codeunit447.txt:82
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: RecordLink.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7310.CreateWhsePickRqst

IF condition: NOT WhsePickRqst.INSERT
- Source: Codeunit7310.txt:133
- Table field references:
  - WhsePickRqst.INSERT: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhsePickRqst.INSERT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.GetSalesLines

IF condition: QtyType = QtyType::Invoicing
- Source: Codeunit80.txt:3844
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.SumSalesLinesTemp

IF condition: TotalSalesLineLCY.Amount = 0
- Source: Codeunit80.txt:3878
- Table field references:
  - TotalSalesLineLCY -> Table 37 (Sales Line).Amount [Field 29, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TotalSalesLineLCY.Amount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalSalesLine."VAT %" = 0
- Source: Codeunit80.txt:3883
- Table field references:
  - TotalSalesLine -> Table 37 (Sales Line).VAT % [Field 25, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TotalSalesLineLCY.Amount = 0) = True
    - Unresolved incoming values: TotalSalesLine."VAT %"
  - Incoming path 2: IF (TotalSalesLineLCY.Amount = 0) = False
    - Unresolved incoming values: TotalSalesLine."VAT %"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 903.Reopen

IF condition: "Document Type" = "Document Type"::Order
- Source: Codeunit903.txt:61
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 36.CheckCustomerCreated

IF condition: ("Bill-to Customer No." <> '') AND ("Sell-to Customer No." <> '')
- Source: Table36.txt:3266
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Prompt
- Source: Table36.txt:3269
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Bill-to Customer No." <> '') AND ("Sell-to Customer No." <> '')) = True
    - Unresolved incoming values: Prompt
  - Incoming path 2: IF (("Bill-to Customer No." <> '') AND ("Sell-to Customer No." <> '')) = False
    - Unresolved incoming values: Prompt
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CONFIRM(Text035,TRUE)
- Source: Table36.txt:3270
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Bill-to Customer No." <> '') AND ("Sell-to Customer No." <> '')) = True -> IF (Prompt) = True
    - Unresolved incoming values: Text035
  - Incoming path 2: IF (("Bill-to Customer No." <> '') AND ("Sell-to Customer No." <> '')) = False -> IF (Prompt) = True
    - Unresolved incoming values: Text035
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Sell-to Customer No." = ''
- Source: Table36.txt:3273
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Bill-to Customer No." <> '') AND ("Sell-to Customer No." <> '')) = True -> IF (Prompt) = True -> IF (NOT CONFIRM(Text035,TRUE)) = True
  - Incoming path 2: IF (("Bill-to Customer No." <> '') AND ("Sell-to Customer No." <> '')) = False -> IF (Prompt) = True -> IF (NOT CONFIRM(Text035,TRUE)) = True
  - Incoming path 3: IF (("Bill-to Customer No." <> '') AND ("Sell-to Customer No." <> '')) = True -> IF (Prompt) = True -> IF (NOT CONFIRM(Text035,TRUE)) = False
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Bill-to Customer No." = ''
- Source: Table36.txt:3282
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Bill-to Customer No." <> '') AND ("Sell-to Customer No." <> '')) = True -> IF (Prompt) = True -> IF (NOT CONFIRM(Text035,TRUE)) = True -> IF ("Sell-to Customer No." = '') = True
  - Incoming path 2: IF (("Bill-to Customer No." <> '') AND ("Sell-to Customer No." <> '')) = False -> IF (Prompt) = True -> IF (NOT CONFIRM(Text035,TRUE)) = True -> IF ("Sell-to Customer No." = '') = True
  - Incoming path 3: IF (("Bill-to Customer No." <> '') AND ("Sell-to Customer No." <> '')) = True -> IF (Prompt) = True -> IF (NOT CONFIRM(Text035,TRUE)) = False -> IF ("Sell-to Customer No." = '') = True
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.AsmToOrderExists

IF condition: NOT ATOLink.AsmExistsForSalesLine(Rec)
- Source: Table37.txt:4901
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Rec
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 904.UpdateAsmFromSalesLine

IF condition: AsmExistsForSalesLine(NewSalesLine)
- Source: Table904.txt:64
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NewSalesLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT NewSalesLine.IsAsmToOrderAllowed
- Source: Table904.txt:65
- Table field references:
  - NewSalesLine.IsAsmToOrderAllowed: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AsmExistsForSalesLine(NewSalesLine)) = True
    - Unresolved incoming values: NewSalesLine.IsAsmToOrderAllowed
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NewSalesLine."Qty. to Assemble to Order" = 0
- Source: Table904.txt:69
- Table field references:
  - NewSalesLine -> Table 37 (Sales Line).Qty. to Assemble to Order [Field 900, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AsmExistsForSalesLine(NewSalesLine)) = True -> IF (NOT NewSalesLine.IsAsmToOrderAllowed) = True
    - Unresolved incoming values: NewSalesLine."Qty. to Assemble to Order"
  - Incoming path 2: IF (AsmExistsForSalesLine(NewSalesLine)) = True -> IF (NOT NewSalesLine.IsAsmToOrderAllowed) = False
    - Unresolved incoming values: NewSalesLine."Qty. to Assemble to Order"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT GetAsmHeader
- Source: Table904.txt:74
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AsmExistsForSalesLine(NewSalesLine)) = True -> IF (NOT NewSalesLine.IsAsmToOrderAllowed) = True -> IF (NewSalesLine."Qty. to Assemble to Order" = 0) = True
    - Unresolved incoming values: GetAsmHeader
  - Incoming path 2: IF (AsmExistsForSalesLine(NewSalesLine)) = True -> IF (NOT NewSalesLine.IsAsmToOrderAllowed) = False -> IF (NewSalesLine."Qty. to Assemble to Order" = 0) = True
    - Unresolved incoming values: GetAsmHeader
  - Incoming path 3: IF (AsmExistsForSalesLine(NewSalesLine)) = True -> IF (NOT NewSalesLine.IsAsmToOrderAllowed) = True -> IF (NewSalesLine."Qty. to Assemble to Order" = 0) = False
    - Unresolved incoming values: GetAsmHeader
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT NeedsSynchronization(NewSalesLine)
- Source: Table904.txt:78
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AsmExistsForSalesLine(NewSalesLine)) = True -> IF (NOT NewSalesLine.IsAsmToOrderAllowed) = True -> IF (NewSalesLine."Qty. to Assemble to Order" = 0) = True -> IF (NOT GetAsmHeader) = False
    - Unresolved incoming values: NewSalesLine
  - Incoming path 2: IF (AsmExistsForSalesLine(NewSalesLine)) = True -> IF (NOT NewSalesLine.IsAsmToOrderAllowed) = False -> IF (NewSalesLine."Qty. to Assemble to Order" = 0) = True -> IF (NOT GetAsmHeader) = False
    - Unresolved incoming values: NewSalesLine
  - Incoming path 3: IF (AsmExistsForSalesLine(NewSalesLine)) = True -> IF (NOT NewSalesLine.IsAsmToOrderAllowed) = True -> IF (NewSalesLine."Qty. to Assemble to Order" = 0) = False -> IF (NOT GetAsmHeader) = False
    - Unresolved incoming values: NewSalesLine
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NewSalesLine."Qty. to Assemble to Order" = 0
- Source: Table904.txt:84
- Table field references:
  - NewSalesLine -> Table 37 (Sales Line).Qty. to Assemble to Order [Field 900, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AsmExistsForSalesLine(NewSalesLine)) = False
    - Unresolved incoming values: NewSalesLine."Qty. to Assemble to Order"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SalesLine2.GET(NewSalesLine."Document Type",NewSalesLine."Document No.",NewSalesLine."Line No.")
- Source: Table904.txt:86
- Table field references:
  - NewSalesLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
  - NewSalesLine -> Table 37 (Sales Line).Document No. [Field 3, Code20]
  - NewSalesLine -> Table 37 (Sales Line).Line No. [Field 4, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AsmExistsForSalesLine(NewSalesLine)) = False -> IF (NewSalesLine."Qty. to Assemble to Order" = 0) = True
    - Unresolved incoming values: NewSalesLine."Document Type", NewSalesLine."Document No.", NewSalesLine."Line No."
  - Incoming path 2: IF (AsmExistsForSalesLine(NewSalesLine)) = False -> IF (NewSalesLine."Qty. to Assemble to Order" = 0) = False
    - Unresolved incoming values: NewSalesLine."Document Type", NewSalesLine."Document No.", NewSalesLine."Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.Code

IF condition: CheckLine
- Source: Codeunit12.txt:129
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CheckLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OverrideDimErr
- Source: Codeunit12.txt:130
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (CheckLine) = True
    - Unresolved incoming values: OverrideDimErr
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Bill-to/Pay-to No." = ''
- Source: Codeunit12.txt:137
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CheckLine) = True -> IF (OverrideDimErr) = True
  - Incoming path 2: IF (CheckLine) = True -> IF (OverrideDimErr) = False
  - Incoming path 3: IF (CheckLine) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TRUE
- Source: Codeunit12.txt:138
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Date" = 0D
- Source: Codeunit12.txt:144
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CheckLine) = True -> IF (OverrideDimErr) = True -> IF ("Bill-to/Pay-to No." = '') = True -> CASE TRUE IN ("Account Type" IN ["Account Type"::Customer,"Account Type"::Vendor])
  - Incoming path 2: IF (CheckLine) = True -> IF (OverrideDimErr) = True -> IF ("Bill-to/Pay-to No." = '') = True -> CASE TRUE IN ("Bal. Account Type" IN ["Bal. Account Type"::Customer,"Bal. Account Type"::Vendor])
  - Incoming path 3: IF (CheckLine) = True -> IF (OverrideDimErr) = True -> IF ("Bill-to/Pay-to No." = '') = True -> CASE TRUE unmatched
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Due Date" = 0D
- Source: Codeunit12.txt:146
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CheckLine) = True -> IF (OverrideDimErr) = True -> IF ("Bill-to/Pay-to No." = '') = True -> CASE TRUE IN ("Account Type" IN ["Account Type"::Customer,"Account Type"::Vendor]) -> IF ("Document Date" = 0D) = True
  - Incoming path 2: IF (CheckLine) = True -> IF (OverrideDimErr) = True -> IF ("Bill-to/Pay-to No." = '') = True -> CASE TRUE IN ("Bal. Account Type" IN ["Bal. Account Type"::Customer,"Bal. Account Type"::Vendor]) -> IF ("Document Date" = 0D) = True
  - Incoming path 3: IF (CheckLine) = True -> IF (OverrideDimErr) = True -> IF ("Bill-to/Pay-to No." = '') = True -> CASE TRUE unmatched -> IF ("Document Date" = 0D) = True
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NextEntryNo = 0
- Source: Codeunit12.txt:153
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CheckLine) = True -> IF (OverrideDimErr) = True -> IF ("Bill-to/Pay-to No." = '') = True -> CASE TRUE IN ("Account Type" IN ["Account Type"::Customer,"Account Type"::Vendor]) -> IF ("Document Date" = 0D) = True -> IF ("Due Date" = 0D) = True
    - Unresolved incoming values: NextEntryNo
  - Incoming path 2: IF (CheckLine) = True -> IF (OverrideDimErr) = True -> IF ("Bill-to/Pay-to No." = '') = True -> CASE TRUE IN ("Bal. Account Type" IN ["Bal. Account Type"::Customer,"Bal. Account Type"::Vendor]) -> IF ("Document Date" = 0D) = True -> IF ("Due Date" = 0D) = True
    - Unresolved incoming values: NextEntryNo
  - Incoming path 3: IF (CheckLine) = True -> IF (OverrideDimErr) = True -> IF ("Bill-to/Pay-to No." = '') = True -> CASE TRUE unmatched -> IF ("Document Date" = 0D) = True -> IF ("Due Date" = 0D) = True
    - Unresolved incoming values: NextEntryNo
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Account No." <> ''
- Source: Codeunit12.txt:158
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OverrideDimErr) = True -> IF ("Bill-to/Pay-to No." = '') = True -> CASE TRUE IN ("Account Type" IN ["Account Type"::Customer,"Account Type"::Vendor]) -> IF ("Document Date" = 0D) = True -> IF ("Due Date" = 0D) = True -> IF (NextEntryNo = 0) = True
  - Incoming path 2: IF (OverrideDimErr) = True -> IF ("Bill-to/Pay-to No." = '') = True -> CASE TRUE IN ("Bal. Account Type" IN ["Bal. Account Type"::Customer,"Bal. Account Type"::Vendor]) -> IF ("Document Date" = 0D) = True -> IF ("Due Date" = 0D) = True -> IF (NextEntryNo = 0) = True
  - Incoming path 3: IF (OverrideDimErr) = True -> IF ("Bill-to/Pay-to No." = '') = True -> CASE TRUE unmatched -> IF ("Document Date" = 0D) = True -> IF ("Due Date" = 0D) = True -> IF (NextEntryNo = 0) = True
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Bal. Account No." <> '') AND              (NOT "System-Created Entry") AND              ("Account Type" IN               ["Account Type"::Customer,                "Account Type"::Vendor,                "Account Type"::"Fixed Asset"])
- Source: Codeunit12.txt:159
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Bill-to/Pay-to No." = '') = True -> CASE TRUE IN ("Account Type" IN ["Account Type"::Customer,"Account Type"::Vendor]) -> IF ("Document Date" = 0D) = True -> IF ("Due Date" = 0D) = True -> IF (NextEntryNo = 0) = True -> IF ("Account No." <> '') = True
  - Incoming path 2: IF ("Bill-to/Pay-to No." = '') = True -> CASE TRUE IN ("Bal. Account Type" IN ["Bal. Account Type"::Customer,"Bal. Account Type"::Vendor]) -> IF ("Document Date" = 0D) = True -> IF ("Due Date" = 0D) = True -> IF (NextEntryNo = 0) = True -> IF ("Account No." <> '') = True
  - Incoming path 3: IF ("Bill-to/Pay-to No." = '') = True -> CASE TRUE unmatched -> IF ("Document Date" = 0D) = True -> IF ("Due Date" = 0D) = True -> IF (NextEntryNo = 0) = True -> IF ("Account No." <> '') = True
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Bal. Account No." <> ''
- Source: Codeunit12.txt:170
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CheckLine) = True -> CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE  -> CASE 
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 260.GetToAddressFromCustomer

IF condition: Customer.GET(BillToCustomerNo)
- Source: Codeunit260.txt:102
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: BillToCustomerNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 378.DeleteSalesLines

IF condition: SalesLine2.FIND('>')
- Source: Codeunit378.txt:381
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 378.PrepmtGetAnyExtText

IF condition: NOT GLAcc."Automatic Ext. Texts"
- Source: Codeunit378.txt:205
- Table field references:
  - GLAcc -> Table 15 (G/L Account).Automatic Ext. Texts [Field 49, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLAcc."Automatic Ext. Texts"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TabNo
- Source: Codeunit378.txt:210
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReadLines(ExtTextHeader,DocumentDate,LanguageCode)
- Source: Codeunit378.txt:220
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GLAcc."Automatic Ext. Texts") = True -> CASE TabNo IN (DATABASE::"Sales Invoice Line")
    - Unresolved incoming values: ExtTextHeader, DocumentDate, LanguageCode
  - Incoming path 2: IF (NOT GLAcc."Automatic Ext. Texts") = True -> CASE TabNo IN (DATABASE::"Sales Cr.Memo Line")
    - Unresolved incoming values: ExtTextHeader, DocumentDate, LanguageCode
  - Incoming path 3: IF (NOT GLAcc."Automatic Ext. Texts") = True -> CASE TabNo IN (DATABASE::"Purch. Inv. Line")
    - Unresolved incoming values: ExtTextHeader, DocumentDate, LanguageCode
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 378.ReadLines

IF condition: LanguageCode = ''
- Source: Codeunit378.txt:448
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LanguageCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ExtTextHeader.FIND('+')
- Source: Codeunit378.txt:450
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LanguageCode = '') = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ExtTextHeader.FIND('+')
- Source: Codeunit378.txt:454
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LanguageCode = '') = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ExtTextHeader.FIND('+')
- Source: Codeunit378.txt:457
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LanguageCode = '') = False -> IF (NOT ExtTextHeader.FIND('+')) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ExtTextLine.FIND('-')
- Source: Codeunit378.txt:466
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LanguageCode = '') = True -> IF (NOT ExtTextHeader.FIND('+')) = True
  - Incoming path 2: IF (LanguageCode = '') = True -> IF (NOT ExtTextHeader.FIND('+')) = False
  - Incoming path 3: IF (LanguageCode = '') = False -> IF (NOT ExtTextHeader.FIND('+')) = True -> IF (NOT ExtTextHeader.FIND('+')) = True
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 396.GetIntegerPos

IF condition: No <> ''
- Source: Codeunit396.txt:468
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: No
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsDigit
- Source: Codeunit396.txt:472
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (No <> '') = True
    - Unresolved incoming values: IsDigit
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: EndPos = 0
- Source: Codeunit396.txt:473
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (No <> '') = True -> IF (IsDigit) = True
    - Unresolved incoming values: EndPos
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 396.ReplaceNoText

IF condition: StartPos > 1
- Source: Codeunit396.txt:434
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: StartPos
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: EndPos < STRLEN(No)
- Source: Codeunit396.txt:436
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (StartPos > 1) = True
    - Unresolved incoming values: EndPos, No
  - Incoming path 2: IF (StartPos > 1) = False
    - Unresolved incoming values: EndPos, No
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FixedLength > OldLength
- Source: Codeunit396.txt:440
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (StartPos > 1) = True -> IF (EndPos < STRLEN(No)) = True
    - OldLength := EndPos - StartPos + 1 (source line 439)
      - Upstream EndPos has no tracked assignment on this path
      - Upstream StartPos has no tracked assignment on this path
    - Unresolved incoming values: FixedLength
  - Incoming path 2: IF (StartPos > 1) = False -> IF (EndPos < STRLEN(No)) = True
    - OldLength := EndPos - StartPos + 1 (source line 439)
      - Upstream EndPos has no tracked assignment on this path
      - Upstream StartPos has no tracked assignment on this path
    - Unresolved incoming values: FixedLength
  - Incoming path 3: IF (StartPos > 1) = True -> IF (EndPos < STRLEN(No)) = False
    - OldLength := EndPos - StartPos + 1 (source line 439)
      - Upstream EndPos has no tracked assignment on this path
      - Upstream StartPos has no tracked assignment on this path
    - Unresolved incoming values: FixedLength
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldLength > NewLength
- Source: Codeunit396.txt:442
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (StartPos > 1) = True -> IF (EndPos < STRLEN(No)) = True -> IF (FixedLength > OldLength) = True
    - OldLength := FixedLength (source line 441)
      - Upstream FixedLength has no tracked assignment on this path
    - NewLength := STRLEN(NewNo) (source line 438)
      - Upstream NewNo has no tracked assignment on this path
  - Incoming path 2: IF (StartPos > 1) = False -> IF (EndPos < STRLEN(No)) = True -> IF (FixedLength > OldLength) = True
    - OldLength := FixedLength (source line 441)
      - Upstream FixedLength has no tracked assignment on this path
    - NewLength := STRLEN(NewNo) (source line 438)
      - Upstream NewNo has no tracked assignment on this path
  - Incoming path 3: IF (StartPos > 1) = True -> IF (EndPos < STRLEN(No)) = False -> IF (FixedLength > OldLength) = True
    - OldLength := FixedLength (source line 441)
      - Upstream FixedLength has no tracked assignment on this path
    - NewLength := STRLEN(NewNo) (source line 438)
      - Upstream NewNo has no tracked assignment on this path
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: STRLEN(StartNo) + STRLEN(ZeroNo) + STRLEN(NewNo) + STRLEN(EndNo) > 20
- Source: Codeunit396.txt:444
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (StartPos > 1) = True -> IF (EndPos < STRLEN(No)) = True -> IF (FixedLength > OldLength) = True -> IF (OldLength > NewLength) = True
    - ZeroNo := PADSTR('',OldLength - NewLength,'0') (source line 443)
      - Upstream OldLength has no tracked assignment on this path
      - Upstream NewLength has no tracked assignment on this path
    - Unresolved incoming values: StartNo, NewNo, EndNo
  - Incoming path 2: IF (StartPos > 1) = False -> IF (EndPos < STRLEN(No)) = True -> IF (FixedLength > OldLength) = True -> IF (OldLength > NewLength) = True
    - ZeroNo := PADSTR('',OldLength - NewLength,'0') (source line 443)
      - Upstream OldLength has no tracked assignment on this path
      - Upstream NewLength has no tracked assignment on this path
    - Unresolved incoming values: StartNo, NewNo, EndNo
  - Incoming path 3: IF (StartPos > 1) = True -> IF (EndPos < STRLEN(No)) = False -> IF (FixedLength > OldLength) = True -> IF (OldLength > NewLength) = True
    - ZeroNo := PADSTR('',OldLength - NewLength,'0') (source line 443)
      - Upstream OldLength has no tracked assignment on this path
      - Upstream NewLength has no tracked assignment on this path
    - Unresolved incoming values: StartNo, NewNo, EndNo
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 398.CalculateTax

IF condition: NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity = 0))
- Source: Codeunit398.txt:43
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TaxLiable, TaxAreaCode, TaxGroupCode, Amount, Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ExchangeRate = 0
- Source: Codeunit398.txt:48
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True
    - Unresolved incoming values: ExchangeRate
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False
    - Unresolved incoming values: ExchangeRate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxAreaLine.FIND('+')
- Source: Codeunit398.txt:57
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxGroupCode = ''
- Source: Codeunit398.txt:68
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True
    - Unresolved incoming values: TaxGroupCode
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True
    - Unresolved incoming values: TaxGroupCode
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False -> IF (TaxAreaLine.FIND('+')) = True
    - Unresolved incoming values: TaxGroupCode
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Date = 0D
- Source: Codeunit398.txt:72
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True
    - Unresolved incoming values: Date
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True
    - Unresolved incoming values: Date
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True
    - Unresolved incoming values: Date
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxDetail.FINDLAST
- Source: Codeunit398.txt:77
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True
    - Unresolved incoming values: TaxDetail.FINDLAST
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True
    - Unresolved incoming values: TaxDetail.FINDLAST
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True
    - Unresolved incoming values: TaxDetail.FINDLAST
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxDetail."Calculate Tax on Tax"
- Source: Codeunit398.txt:79
- Table field references:
  - TaxDetail -> Table 322 (Tax Detail).Calculate Tax on Tax [Field 8, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: TaxDetail."Calculate Tax on Tax"
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: TaxDetail."Calculate Tax on Tax"
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: TaxDetail."Calculate Tax on Tax"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ABS(TaxBaseAmount) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty." = 0)
- Source: Codeunit398.txt:83
- Table field references:
  - TaxDetail -> Table 322 (Tax Detail).Maximum Amount/Qty. [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True -> IF (TaxDetail."Calculate Tax on Tax") = True
    - TaxBaseAmount := Amount + TaxAmount (source line 80)
      - Depends on Amount assigned Amount / ExchangeFactor at line 53
      - Depends on TaxAmount assigned 0 at line 41
    - Unresolved incoming values: TaxDetail."Maximum Amount/Qty."
  - Incoming path 2: IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True -> IF (TaxDetail."Calculate Tax on Tax") = True
    - TaxBaseAmount := Amount + TaxAmount (source line 80)
      - Depends on Amount assigned Amount / ExchangeFactor at line 53
      - Depends on TaxAmount assigned 0 at line 41
    - Unresolved incoming values: TaxDetail."Maximum Amount/Qty."
  - Incoming path 3: IF (ExchangeRate = 0) = False -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True -> IF (TaxDetail."Calculate Tax on Tax") = True
    - TaxBaseAmount := Amount + TaxAmount (source line 80)
      - Depends on Amount assigned Amount / ExchangeFactor at line 53
      - Depends on TaxAmount assigned 0 at line 41
    - Unresolved incoming values: TaxDetail."Maximum Amount/Qty."
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxDetail.FINDLAST
- Source: Codeunit398.txt:95
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF ((ABS(TaxBaseAmount) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amoun…) = True
    - Unresolved incoming values: TaxDetail.FINDLAST
  - Incoming path 2: IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF ((ABS(TaxBaseAmount) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amoun…) = True
    - Unresolved incoming values: TaxDetail.FINDLAST
  - Incoming path 3: IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF ((ABS(TaxBaseAmount) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amoun…) = True
    - Unresolved incoming values: TaxDetail.FINDLAST
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ABS(Quantity) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty." = 0)
- Source: Codeunit398.txt:96
- Table field references:
  - TaxDetail -> Table 322 (Tax Detail).Maximum Amount/Qty. [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF ((ABS(TaxBaseAmount) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amoun…) = True -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: Quantity, TaxDetail."Maximum Amount/Qty."
  - Incoming path 2: IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF ((ABS(TaxBaseAmount) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amoun…) = True -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: Quantity, TaxDetail."Maximum Amount/Qty."
  - Incoming path 3: IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF ((ABS(TaxBaseAmount) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amoun…) = True -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: Quantity, TaxDetail."Maximum Amount/Qty."
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxOnTaxCalculated AND CalculationOrderViolation
- Source: Codeunit398.txt:110
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: TaxOnTaxCalculated, CalculationOrderViolation
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: TaxOnTaxCalculated, CalculationOrderViolation
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: TaxOnTaxCalculated, CalculationOrderViolation
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 398.ReverseCalculateTax

IF condition: NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity = 0))
- Source: Codeunit398.txt:137
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Amount := TotalAmount (source line 135)
      - Upstream TotalAmount has no tracked assignment on this path
    - Unresolved incoming values: TaxLiable, TaxAreaCode, TaxGroupCode, Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ExchangeRate = 0
- Source: Codeunit398.txt:142
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True
    - Unresolved incoming values: ExchangeRate
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False
    - Unresolved incoming values: ExchangeRate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxAreaLine.FIND('+')
- Source: Codeunit398.txt:155
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxGroupCode = ''
- Source: Codeunit398.txt:166
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True
    - Unresolved incoming values: TaxGroupCode
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True
    - Unresolved incoming values: TaxGroupCode
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False -> IF (TaxAreaLine.FIND('+')) = True
    - Unresolved incoming values: TaxGroupCode
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Date = 0D
- Source: Codeunit398.txt:170
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True
    - Unresolved incoming values: Date
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True
    - Unresolved incoming values: Date
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True
    - Unresolved incoming values: Date
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxDetail.FINDLAST
- Source: Codeunit398.txt:175
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True
    - Unresolved incoming values: TaxDetail.FINDLAST
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True
    - Unresolved incoming values: TaxDetail.FINDLAST
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True
    - Unresolved incoming values: TaxDetail.FINDLAST
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxDetail."Maximum Amount/Qty." = 0
- Source: Codeunit398.txt:180
- Table field references:
  - TaxDetail -> Table 322 (Tax Detail).Maximum Amount/Qty. [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: TaxDetail."Maximum Amount/Qty."
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: TaxDetail."Maximum Amount/Qty."
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: TaxDetail."Maximum Amount/Qty."
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxDetail."Calculate Tax on Tax"
- Source: Codeunit398.txt:188
- Table field references:
  - TaxDetail -> Table 322 (Tax Detail).Calculate Tax on Tax [Field 8, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = False
    - Unresolved incoming values: TaxDetail."Calculate Tax on Tax"
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = False
    - Unresolved incoming values: TaxDetail."Calculate Tax on Tax"
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = False
    - Unresolved incoming values: TaxDetail."Calculate Tax on Tax"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(TaxDetail."Maximum Amount/Qty.") < MaxTaxAmount
- Source: Codeunit398.txt:196
- Table field references:
  - TaxDetail -> Table 322 (Tax Detail).Maximum Amount/Qty. [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = False -> IF (TaxDetail."Calculate Tax on Tax") = True
    - Unresolved incoming values: TaxDetail."Maximum Amount/Qty.", MaxTaxAmount
  - Incoming path 2: IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = False -> IF (TaxDetail."Calculate Tax on Tax") = True
    - Unresolved incoming values: TaxDetail."Maximum Amount/Qty.", MaxTaxAmount
  - Incoming path 3: IF (ExchangeRate = 0) = False -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = False -> IF (TaxDetail."Calculate Tax on Tax") = True
    - Unresolved incoming values: TaxDetail."Maximum Amount/Qty.", MaxTaxAmount
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Found
- Source: Codeunit398.txt:205
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = False -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF (ABS(TaxDetail."Maximum Amount/Qty.") < MaxTaxAmount) = True
    - Found := TRUE (source line 201)
  - Incoming path 2: IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = False -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF (ABS(TaxDetail."Maximum Amount/Qty.") < MaxTaxAmount) = True
    - Found := TRUE (source line 201)
  - Incoming path 3: IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = False -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF (ABS(TaxDetail."Maximum Amount/Qty.") < MaxTaxAmount) = True
    - Found := TRUE (source line 201)
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxDetail."Calculate Tax on Tax"
- Source: Codeunit398.txt:252
- Table field references:
  - TaxDetail -> Table 322 (Tax Detail).Calculate Tax on Tax [Field 8, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: TaxDetail."Calculate Tax on Tax"
  - Incoming path 2: CASE 
    - Unresolved incoming values: TaxDetail."Calculate Tax on Tax"
  - Incoming path 3: CASE 
    - Unresolved incoming values: TaxDetail."Calculate Tax on Tax"
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxDetail.FINDLAST
- Source: Codeunit398.txt:267
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (TaxDetail."Calculate Tax on Tax") = True -> CASE 
    - Unresolved incoming values: TaxDetail.FINDLAST
  - Incoming path 2: CASE  -> IF (TaxDetail."Calculate Tax on Tax") = True -> CASE 
    - Unresolved incoming values: TaxDetail.FINDLAST
  - Incoming path 3: CASE  -> IF (TaxDetail."Calculate Tax on Tax") = True -> CASE 
    - Unresolved incoming values: TaxDetail.FINDLAST
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ABS(Quantity) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty." = 0)
- Source: Codeunit398.txt:268
- Table field references:
  - TaxDetail -> Table 322 (Tax Detail).Maximum Amount/Qty. [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (TaxDetail."Calculate Tax on Tax") = True -> CASE  -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: Quantity, TaxDetail."Maximum Amount/Qty."
  - Incoming path 2: CASE  -> IF (TaxDetail."Calculate Tax on Tax") = True -> CASE  -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: Quantity, TaxDetail."Maximum Amount/Qty."
  - Incoming path 3: CASE  -> IF (TaxDetail."Calculate Tax on Tax") = True -> CASE  -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: Quantity, TaxDetail."Maximum Amount/Qty."
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxOnTaxCalculated AND CalculationOrderViolation
- Source: Codeunit398.txt:285
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TaxDetail."Calculate Tax on Tax") = True -> CASE  -> IF (TaxDetail.FINDLAST) = True -> IF ((ABS(Quantity) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty…) = True -> CASE  -> CASE 
    - Unresolved incoming values: TaxOnTaxCalculated, CalculationOrderViolation
  - Incoming path 2: IF (TaxDetail."Calculate Tax on Tax") = True -> CASE  -> IF (TaxDetail.FINDLAST) = True -> IF ((ABS(Quantity) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty…) = True -> CASE  -> CASE 
    - Unresolved incoming values: TaxOnTaxCalculated, CalculationOrderViolation
  - Incoming path 3: IF (TaxDetail."Calculate Tax on Tax") = True -> CASE  -> IF (TaxDetail.FINDLAST) = True -> IF ((ABS(Quantity) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty…) = True -> CASE  -> CASE 
    - Unresolved incoming values: TaxOnTaxCalculated, CalculationOrderViolation
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(TotalAmount) < MaxTaxAmount
- Source: Codeunit398.txt:296
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TaxDetail.FINDLAST) = True -> IF ((ABS(Quantity) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty…) = True -> CASE  -> CASE  -> IF (TaxOnTaxCalculated AND CalculationOrderViolation) = True -> CASE 
    - Unresolved incoming values: TotalAmount, MaxTaxAmount
  - Incoming path 2: IF (TaxDetail.FINDLAST) = True -> IF ((ABS(Quantity) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty…) = True -> CASE  -> CASE  -> IF (TaxOnTaxCalculated AND CalculationOrderViolation) = True -> CASE 
    - Unresolved incoming values: TotalAmount, MaxTaxAmount
  - Incoming path 3: IF (TaxDetail.FINDLAST) = True -> IF ((ABS(Quantity) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty…) = True -> CASE  -> CASE  -> IF (TaxOnTaxCalculated AND CalculationOrderViolation) = True -> CASE 
    - Unresolved incoming values: TotalAmount, MaxTaxAmount
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalAmount = 0
- Source: Codeunit398.txt:297
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ABS(Quantity) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty…) = True -> CASE  -> CASE  -> IF (TaxOnTaxCalculated AND CalculationOrderViolation) = True -> CASE  -> IF (ABS(TotalAmount) < MaxTaxAmount) = True
    - Unresolved incoming values: TotalAmount
  - Incoming path 2: IF ((ABS(Quantity) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty…) = True -> CASE  -> CASE  -> IF (TaxOnTaxCalculated AND CalculationOrderViolation) = True -> CASE  -> IF (ABS(TotalAmount) < MaxTaxAmount) = True
    - Unresolved incoming values: TotalAmount
  - Incoming path 3: IF ((ABS(Quantity) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty…) = True -> CASE  -> CASE  -> IF (TaxOnTaxCalculated AND CalculationOrderViolation) = True -> CASE  -> IF (ABS(TotalAmount) < MaxTaxAmount) = True
    - Unresolved incoming values: TotalAmount
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Found
- Source: Codeunit398.txt:309
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TaxOnTaxCalculated AND CalculationOrderViolation) = True -> CASE  -> IF (ABS(TotalAmount) < MaxTaxAmount) = True -> IF (TotalAmount = 0) = True -> CASE  -> CASE 
    - Found := TRUE (source line 304)
  - Incoming path 2: CASE  -> CASE 
    - Found := TRUE (source line 304)
  - Incoming path 3: CASE  -> CASE 
    - Found := TRUE (source line 304)
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalAmount = 0
- Source: Codeunit398.txt:310
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ABS(TotalAmount) < MaxTaxAmount) = True -> IF (TotalAmount = 0) = True -> CASE  -> CASE  -> IF (NOT Found) = True
    - Unresolved incoming values: TotalAmount
  - Incoming path 2: CASE  -> CASE  -> IF (NOT Found) = True
    - Unresolved incoming values: TotalAmount
  - Incoming path 3: CASE  -> CASE  -> IF (NOT Found) = True
    - Unresolved incoming values: TotalAmount
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.GetGLSetup

IF condition: NOT HasGotGLSetup
- Source: Codeunit408.txt:244
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HasGotGLSetup
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 419.CreateFileNameWithExtension

IF condition: Extension <> ''
- Source: Codeunit419.txt:690
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Extension
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Extension[1] <> '.'
- Source: Codeunit419.txt:691
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Extension <> '') = True
    - Unresolved incoming values: Extension
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 440.FillPurchaseTemplate

CASE condition: FieldNo
- Source: Codeunit440.txt:672
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: CalledFrom
- Source: Codeunit440.txt:678
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalledFrom IN [CalledFrom::Approve,CalledFrom::Cancel,CalledFrom::Reject,CalledFrom::Delegate]
- Source: Codeunit440.txt:689
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE FieldNo IN ('4')
    - Unresolved incoming values: CalledFrom
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AppEntry."Limit Type" = AppEntry."Limit Type"::"Request Limits"
- Source: Codeunit440.txt:717
- Table field references:
  - AppEntry -> Table 454 (Approval Entry).Limit Type [Field 19, Option]
- Option member: Limit Type::Request Limits - resolved; allowed values: Approval Limits, Credit Limits, Request Limits, No Limits
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE FieldNo IN ('17')
    - Unresolved incoming values: AppEntry."Limit Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AppEntry."Limit Type" = AppEntry."Limit Type"::"Request Limits"
- Source: Codeunit440.txt:724
- Table field references:
  - AppEntry -> Table 454 (Approval Entry).Limit Type [Field 19, Option]
- Option member: Limit Type::Request Limits - resolved; allowed values: Approval Limits, Credit Limits, Request Limits, No Limits
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE FieldNo IN ('18')
    - Unresolved incoming values: AppEntry."Limit Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 442.ApplyFilter

IF condition: DocumentType IN [DocumentType::Invoice,DocumentType::Statistic]
- Source: Codeunit442.txt:1316
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DocumentType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 442.CalcPrepmtAmtInvLCYInLines

IF condition: DocumentType = DocumentType::Invoice
- Source: Codeunit442.txt:600
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DocumentType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempPrepmtInvLineBuf.FINDSET
- Source: Codeunit442.txt:611
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DocumentType = DocumentType::Invoice) = True
    - Unresolved incoming values: TempPrepmtInvLineBuf.FINDSET
  - Incoming path 2: IF (DocumentType = DocumentType::Invoice) = False
    - Unresolved incoming values: TempPrepmtInvLineBuf.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DocumentType = DocumentType::"Credit Memo"
- Source: Codeunit442.txt:618
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DocumentType = DocumentType::Invoice) = True -> IF (TempPrepmtInvLineBuf.FINDSET) = True
    - Unresolved incoming values: DocumentType
  - Incoming path 2: IF (DocumentType = DocumentType::Invoice) = False -> IF (TempPrepmtInvLineBuf.FINDSET) = True
    - Unresolved incoming values: DocumentType
  - Incoming path 3: IF (DocumentType = DocumentType::Invoice) = True -> IF (TempPrepmtInvLineBuf.FINDSET) = False
    - Unresolved incoming values: DocumentType
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 442.CheckDimComb

IF condition: SalesLine."Line No." = 0
- Source: Codeunit442.txt:1340
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Line No. [Field 4, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine."Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimMgt.CheckDimIDComb(SalesHeader."Dimension Set ID")
- Source: Codeunit442.txt:1341
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Dimension Set ID [Field 480, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Line No." = 0) = True
    - Unresolved incoming values: SalesHeader."Dimension Set ID"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine."Line No." <> 0
- Source: Codeunit442.txt:1344
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Line No. [Field 4, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Line No." = 0) = True -> IF (NOT DimMgt.CheckDimIDComb(SalesHeader."Dimension Set ID")) = True
    - Unresolved incoming values: SalesLine."Line No."
  - Incoming path 2: IF (SalesLine."Line No." = 0) = True -> IF (NOT DimMgt.CheckDimIDComb(SalesHeader."Dimension Set ID")) = False
    - Unresolved incoming values: SalesLine."Line No."
  - Incoming path 3: IF (SalesLine."Line No." = 0) = False
    - Unresolved incoming values: SalesLine."Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimMgt.CheckDimIDComb(SalesLine."Dimension Set ID")
- Source: Codeunit442.txt:1345
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Dimension Set ID [Field 480, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Line No." = 0) = True -> IF (NOT DimMgt.CheckDimIDComb(SalesHeader."Dimension Set ID")) = True -> IF (SalesLine."Line No." <> 0) = True
    - Unresolved incoming values: SalesLine."Dimension Set ID"
  - Incoming path 2: IF (SalesLine."Line No." = 0) = True -> IF (NOT DimMgt.CheckDimIDComb(SalesHeader."Dimension Set ID")) = False -> IF (SalesLine."Line No." <> 0) = True
    - Unresolved incoming values: SalesLine."Dimension Set ID"
  - Incoming path 3: IF (SalesLine."Line No." = 0) = False -> IF (SalesLine."Line No." <> 0) = True
    - Unresolved incoming values: SalesLine."Dimension Set ID"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 442.CheckDimValuePosting

IF condition: SalesLine."Line No." = 0
- Source: Codeunit442.txt:1355
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Line No. [Field 4, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine."Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,SalesHeader."Dimension Set ID")
- Source: Codeunit442.txt:1366
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Dimension Set ID [Field 480, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Line No." = 0) = True
    - Unresolved incoming values: TableIDArr, NumberArr, SalesHeader."Dimension Set ID"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,SalesLine."Dimension Set ID")
- Source: Codeunit442.txt:1375
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Dimension Set ID [Field 480, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Line No." = 0) = False
    - Unresolved incoming values: TableIDArr, NumberArr, SalesLine."Dimension Set ID"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 442.FillInvLineBuffer

IF condition: NOT SalesHeader."Compress Prepayment"
- Source: Codeunit442.txt:740
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Compress Prepayment [Field 132, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader."Compress Prepayment"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 442.InsertCorrInvLineBuffer

IF condition: SalesHeader."Currency Code" = ''
- Source: Codeunit442.txt:659
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Currency Code [Field 32, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 442.InsertInvoiceRounding

IF condition: InitInvoiceRoundingLine(SalesHeader,TotalPrepmtInvBuf."Amount Incl. VAT",SalesLine)
- Source: Codeunit442.txt:779
- Table field references:
  - TotalPrepmtInvBuf -> Table 461 (Prepayment Inv. Line Buffer).Amount Incl. VAT [Field 22, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader, TotalPrepmtInvBuf."Amount Incl. VAT", SalesLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.CreatePrepaymentLines

IF condition: NOT FIND('+')
- Source: Codeunit80.txt:5419
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: Codeunit80.txt:5425
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True
  - Incoming path 2: IF (NOT FIND('+')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepayment %" <> 100
- Source: Codeunit80.txt:5434
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True
  - Incoming path 2: IF (NOT FIND('+')) = False -> IF (FIND('-')) = True
  - Incoming path 3: IF (NOT FIND('+')) = True -> IF (FIND('-')) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TRUE
- Source: Codeunit80.txt:5435
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT PrePmtTestRun
- Source: Codeunit80.txt:5457
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     ("Prepmt Amt to Deduct" > ROUND(Frac…
    - Unresolved incoming values: PrePmtTestRun
  - Incoming path 2: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C…
    - Unresolved incoming values: PrePmtTestRun
  - Incoming path 3: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE unmatched
    - Unresolved incoming values: PrePmtTestRun
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepmt Amt to Deduct" <> 0
- Source: Codeunit80.txt:5462
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     ("Prepmt Amt to Deduct" > ROUND(Frac… -> IF (NOT PrePmtTestRun) = True
  - Incoming path 2: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C… -> IF (NOT PrePmtTestRun) = True
  - Incoming path 3: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE unmatched -> IF (NOT PrePmtTestRun) = True
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen. Prod. Posting Group" <> GenPostingSetup."Gen. Prod. Posting Group")
- Source: Codeunit80.txt:5463
- Table field references:
  - GenPostingSetup -> Table 252 (General Posting Setup).Gen. Bus. Posting Group [Field 1, Code10]
  - GenPostingSetup -> Table 252 (General Posting Setup).Gen. Prod. Posting Group [Field 2, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     ("Prepmt Amt to Deduct" > ROUND(Frac… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True
    - Unresolved incoming values: GenPostingSetup."Gen. Bus. Posting Group", GenPostingSetup."Gen. Prod. Posting Group"
  - Incoming path 2: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True
    - Unresolved incoming values: GenPostingSetup."Gen. Bus. Posting Group", GenPostingSetup."Gen. Prod. Posting Group"
  - Incoming path 3: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE unmatched -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True
    - Unresolved incoming values: GenPostingSetup."Gen. Bus. Posting Group", GenPostingSetup."Gen. Prod. Posting Group"
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Compress Prepayment"
- Source: Codeunit80.txt:5471
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Compress Prepayment [Field 132, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     ("Prepmt Amt to Deduct" > ROUND(Frac… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True
    - Unresolved incoming values: SalesHeader."Compress Prepayment"
  - Incoming path 2: IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True
    - Unresolved incoming values: SalesHeader."Compress Prepayment"
  - Incoming path 3: IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE unmatched -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True
    - Unresolved incoming values: SalesHeader."Compress Prepayment"
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempLineFound
- Source: Codeunit80.txt:5476
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     ("Prepmt Amt to Deduct" > ROUND(Frac… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (SalesHeader."Compress Prepayment") = True
    - TempLineFound := TempPrepmtSalesLine.FINDFIRST (source line 5474)
      - Upstream TempPrepmtSalesLine.FINDFIRST has no tracked assignment on this path
  - Incoming path 2: IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (SalesHeader."Compress Prepayment") = True
    - TempLineFound := TempPrepmtSalesLine.FINDFIRST (source line 5474)
      - Upstream TempPrepmtSalesLine.FINDFIRST has no tracked assignment on this path
  - Incoming path 3: IF ("Prepayment %" <> 100) = True -> CASE TRUE unmatched -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (SalesHeader."Compress Prepayment") = True
    - TempLineFound := TempPrepmtSalesLine.FINDFIRST (source line 5474)
      - Upstream TempPrepmtSalesLine.FINDFIRST has no tracked assignment on this path
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepayment %" < TempPrepmtSalesLine."Prepayment %"
- Source: Codeunit80.txt:5485
- Table field references:
  - TempPrepmtSalesLine -> Table 37 (Sales Line).Prepayment % [Field 109, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     ("Prepmt Amt to Deduct" > ROUND(Frac… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (SalesHeader."Compress Prepayment") = True -> IF (TempLineFound) = True
    - Unresolved incoming values: TempPrepmtSalesLine."Prepayment %"
  - Incoming path 2: CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (SalesHeader."Compress Prepayment") = True -> IF (TempLineFound) = True
    - Unresolved incoming values: TempPrepmtSalesLine."Prepayment %"
  - Incoming path 3: CASE TRUE unmatched -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (SalesHeader."Compress Prepayment") = True -> IF (TempLineFound) = True
    - Unresolved incoming values: TempPrepmtSalesLine."Prepayment %"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CompleteFunctionality
- Source: Codeunit80.txt:5494
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     ("Prepmt Amt to Deduct" > ROUND(Frac… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (SalesHeader."Compress Prepayment") = True -> IF (TempLineFound) = False
    - Unresolved incoming values: CompleteFunctionality
  - Incoming path 2: CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (SalesHeader."Compress Prepayment") = True -> IF (TempLineFound) = False
    - Unresolved incoming values: CompleteFunctionality
  - Incoming path 3: CASE TRUE unmatched -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (SalesHeader."Compress Prepayment") = True -> IF (TempLineFound) = False
    - Unresolved incoming values: CompleteFunctionality
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempExtTextLine.FIND('-')
- Source: Codeunit80.txt:5519
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: IF (NOT FIND('+')) = False -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE 
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.MergeSaleslines

IF condition: FIND('-')
- Source: Codeunit80.txt:5848
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: Codeunit80.txt:5857
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True
  - Incoming path 2: IF (FIND('-')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.SumSalesLines2

IF condition: OldSalesLine.FINDSET
- Source: Codeunit80.txt:3908
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OldSalesLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: QtyType
- Source: Codeunit80.txt:3912
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]
- Source: Codeunit80.txt:3919
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (OldSalesLine.FINDSET) = False -> CASE QtyType IN (QtyType::Shipping)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLineQty <> 0
- Source: Codeunit80.txt:3927
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::General)
    - Unresolved incoming values: SalesLineQty
  - Incoming path 2: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Invoicing)
    - Unresolved incoming values: SalesLineQty
  - Incoming path 3: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
    - Unresolved incoming values: SalesLineQty
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (SalesLine.Amount <> 0) AND NOT RoundingLineInserted
- Source: Codeunit80.txt:3928
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Amount [Field 29, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::General) -> IF (SalesLineQty <> 0) = True
    - Unresolved incoming values: SalesLine.Amount, RoundingLineInserted
  - Incoming path 2: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Invoicing) -> IF (SalesLineQty <> 0) = True
    - Unresolved incoming values: SalesLine.Amount, RoundingLineInserted
  - Incoming path 3: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (SalesLineQty <> 0) = True
    - Unresolved incoming values: SalesLine.Amount, RoundingLineInserted
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalSalesLine.Amount = 0
- Source: Codeunit80.txt:3929
- Table field references:
  - TotalSalesLine -> Table 37 (Sales Line).Amount [Field 29, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::General) -> IF (SalesLineQty <> 0) = True -> IF ((SalesLine.Amount <> 0) AND NOT RoundingLineInserted) = True
    - Unresolved incoming values: TotalSalesLine.Amount
  - Incoming path 2: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Invoicing) -> IF (SalesLineQty <> 0) = True -> IF ((SalesLine.Amount <> 0) AND NOT RoundingLineInserted) = True
    - Unresolved incoming values: TotalSalesLine.Amount
  - Incoming path 3: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (SalesLineQty <> 0) = True -> IF ((SalesLine.Amount <> 0) AND NOT RoundingLineInserted) = True
    - Unresolved incoming values: TotalSalesLine.Amount
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalSalesLine."VAT %" <> SalesLine."VAT %"
- Source: Codeunit80.txt:3932
- Table field references:
  - TotalSalesLine.VAT % VAT %: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::General) -> IF (SalesLineQty <> 0) = True -> IF ((SalesLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalSalesLine.Amount = 0) = False
    - Unresolved incoming values: TotalSalesLine."VAT %", SalesLine."VAT %"
  - Incoming path 2: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Invoicing) -> IF (SalesLineQty <> 0) = True -> IF ((SalesLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalSalesLine.Amount = 0) = False
    - Unresolved incoming values: TotalSalesLine."VAT %", SalesLine."VAT %"
  - Incoming path 3: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (SalesLineQty <> 0) = True -> IF ((SalesLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalSalesLine.Amount = 0) = False
    - Unresolved incoming values: TotalSalesLine."VAT %", SalesLine."VAT %"
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (QtyType IN [QtyType::General,QtyType::Invoicing]) AND                  NOT InsertSalesLine AND CalcAdCostLCY
- Source: Codeunit80.txt:3936
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::General) -> IF (SalesLineQty <> 0) = True -> IF ((SalesLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalSalesLine.Amount = 0) = True
    - Unresolved incoming values: QtyType, InsertSalesLine, CalcAdCostLCY
  - Incoming path 2: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Invoicing) -> IF (SalesLineQty <> 0) = True -> IF ((SalesLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalSalesLine.Amount = 0) = True
    - Unresolved incoming values: QtyType, InsertSalesLine, CalcAdCostLCY
  - Incoming path 3: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (SalesLineQty <> 0) = True -> IF ((SalesLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalSalesLine.Amount = 0) = True
    - Unresolved incoming values: QtyType, InsertSalesLine, CalcAdCostLCY
  - 37 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InsertSalesLine
- Source: Codeunit80.txt:3945
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::General) -> IF (SalesLineQty <> 0) = True -> IF ((SalesLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalSalesLine.Amount = 0) = True -> IF ((QtyType IN [QtyType::General,QtyType::Invoicing]) AND                  NOT InsertSalesLine AND Cal…) = True
    - Unresolved incoming values: InsertSalesLine
  - Incoming path 2: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Invoicing) -> IF (SalesLineQty <> 0) = True -> IF ((SalesLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalSalesLine.Amount = 0) = True -> IF ((QtyType IN [QtyType::General,QtyType::Invoicing]) AND                  NOT InsertSalesLine AND Cal…) = True
    - Unresolved incoming values: InsertSalesLine
  - Incoming path 3: CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (SalesLineQty <> 0) = True -> IF ((SalesLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalSalesLine.Amount = 0) = True -> IF ((QtyType IN [QtyType::General,QtyType::Invoicing]) AND                  NOT InsertSalesLine AND Cal…) = True
    - Unresolved incoming values: InsertSalesLine
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RoundingLineInserted
- Source: Codeunit80.txt:3949
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldSalesLine.FINDSET) = True -> CASE 
    - Unresolved incoming values: RoundingLineInserted
  - Incoming path 2: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Shipping) -> CASE 
    - Unresolved incoming values: RoundingLineInserted
  - Incoming path 3: CASE 
    - Unresolved incoming values: RoundingLineInserted
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LastLineRetrieved AND SalesSetup."Invoice Rounding"
- Source: Codeunit80.txt:3954
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Invoice Rounding [Field 7, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldSalesLine.FINDSET) = True -> CASE  -> IF (RoundingLineInserted) = False
    - LastLineRetrieved := OldSalesLine.NEXT = 0 (source line 3953)
      - Upstream OldSalesLine.NEXT has no tracked assignment on this path
    - Unresolved incoming values: SalesSetup."Invoice Rounding"
  - Incoming path 2: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Shipping) -> CASE  -> IF (RoundingLineInserted) = False
    - LastLineRetrieved := OldSalesLine.NEXT = 0 (source line 3953)
      - Upstream OldSalesLine.NEXT has no tracked assignment on this path
    - Unresolved incoming values: SalesSetup."Invoice Rounding"
  - Incoming path 3: CASE  -> IF (RoundingLineInserted) = False
    - LastLineRetrieved := OldSalesLine.NEXT = 0 (source line 3953)
      - Upstream OldSalesLine.NEXT has no tracked assignment on this path
    - Unresolved incoming values: SalesSetup."Invoice Rounding"
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 904.Reopen

IF condition: WhseRqst.FINDSET
- Source: Codeunit904.txt:65
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseRqst.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhsePickRqst.FIND('-')
- Source: Codeunit904.txt:74
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseRqst.FINDSET) = True
  - Incoming path 2: IF (WhseRqst.FINDSET) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 9520.CheckValidEmailAddresses

IF condition: Recipients = ''
- Source: Codeunit9520.txt:111
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Recipients
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 14.RequirePicking

IF condition: Location.GET(LocationCode)
- Source: Table14.txt:495
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 18.CalcAvailableCreditCommon

IF condition: "Credit Limit (LCY)" = 0
- Source: Table18.txt:1564
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalledFromUI
- Source: Table18.txt:1566
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Credit Limit (LCY)" = 0) = True
    - Unresolved incoming values: CalledFromUI
  - Incoming path 2: IF ("Credit Limit (LCY)" = 0) = False
    - Unresolved incoming values: CalledFromUI
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 18.CustBlockedErrorMessage

IF condition: Transaction
- Source: Table18.txt:1485
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Transaction
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.CalcPrepaymentToDeduct

IF condition: ("Qty. to Invoice" <> 0) AND ("Prepmt. Amt. Inv." <> 0)
- Source: Table37.txt:4676
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Prepayment %" = 100) AND NOT IsFinalInvoice
- Source: Table37.txt:4678
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (("Qty. to Invoice" <> 0) AND ("Prepmt. Amt. Inv." <> 0)) = True
    - Unresolved incoming values: IsFinalInvoice
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.IsAsmToOrderAllowed

IF condition: NOT ("Document Type" IN ["Document Type"::Quote,"Document Type"::"Blanket Order","Document Type"::Order])
- Source: Table37.txt:4950
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Quantity < 0
- Source: Table37.txt:4952
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ("Document Type" IN ["Document Type"::Quote,"Document Type"::"Blanket Order","Document Type"::O…) = True
    - Unresolved incoming values: Quantity
  - Incoming path 2: IF (NOT ("Document Type" IN ["Document Type"::Quote,"Document Type"::"Blanket Order","Document Type"::O…) = False
    - Unresolved incoming values: Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Type <> Type::Item
- Source: Table37.txt:4954
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ("Document Type" IN ["Document Type"::Quote,"Document Type"::"Blanket Order","Document Type"::O…) = True -> IF (Quantity < 0) = True
    - Unresolved incoming values: Type
  - Incoming path 2: IF (NOT ("Document Type" IN ["Document Type"::Quote,"Document Type"::"Blanket Order","Document Type"::O…) = False -> IF (Quantity < 0) = True
    - Unresolved incoming values: Type
  - Incoming path 3: IF (NOT ("Document Type" IN ["Document Type"::Quote,"Document Type"::"Blanket Order","Document Type"::O…) = True -> IF (Quantity < 0) = False
    - Unresolved incoming values: Type
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "No." = ''
- Source: Table37.txt:4956
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ("Document Type" IN ["Document Type"::Quote,"Document Type"::"Blanket Order","Document Type"::O…) = True -> IF (Quantity < 0) = True -> IF (Type <> Type::Item) = True
  - Incoming path 2: IF (NOT ("Document Type" IN ["Document Type"::Quote,"Document Type"::"Blanket Order","Document Type"::O…) = False -> IF (Quantity < 0) = True -> IF (Type <> Type::Item) = True
  - Incoming path 3: IF (NOT ("Document Type" IN ["Document Type"::Quote,"Document Type"::"Blanket Order","Document Type"::O…) = True -> IF (Quantity < 0) = False -> IF (Type <> Type::Item) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Drop Shipment" OR "Special Order"
- Source: Table37.txt:4958
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ("Document Type" IN ["Document Type"::Quote,"Document Type"::"Blanket Order","Document Type"::O…) = True -> IF (Quantity < 0) = True -> IF (Type <> Type::Item) = True -> IF ("No." = '') = True
  - Incoming path 2: IF (NOT ("Document Type" IN ["Document Type"::Quote,"Document Type"::"Blanket Order","Document Type"::O…) = False -> IF (Quantity < 0) = True -> IF (Type <> Type::Item) = True -> IF ("No." = '') = True
  - Incoming path 3: IF (NOT ("Document Type" IN ["Document Type"::Quote,"Document Type"::"Blanket Order","Document Type"::O…) = True -> IF (Quantity < 0) = False -> IF (Type <> Type::Item) = True -> IF ("No." = '') = True
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 4.Initialize

IF condition: CurrencyCode <> ''
- Source: Table4.txt:409
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 4.VATRoundingDirection

CASE condition: "VAT Rounding Type"
- Source: Table4.txt:351
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 461.AdjustVATBase

IF condition: Amount <> "Amount Incl. VAT"
- Source: Table461.txt:168
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Amount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 461.InsertInvLineBuffer

IF condition: FIND
- Source: Table461.txt:111
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FIND
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 5050.CreateCustomer

IF condition: ContBusRel.FINDFIRST
- Source: Table5050.txt:907
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ContBusRel.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustomerTemplate <> ''
- Source: Table5050.txt:912
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ContBusRel.FINDFIRST) = True
    - Unresolved incoming values: CustomerTemplate
  - Incoming path 2: IF (ContBusRel.FINDFIRST) = False
    - Unresolved incoming values: CustomerTemplate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Type = Type::Company
- Source: Table5050.txt:920
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ContBusRel.FINDFIRST) = True -> IF (CustomerTemplate <> '') = True
    - Unresolved incoming values: Type
  - Incoming path 2: IF (ContBusRel.FINDFIRST) = False -> IF (CustomerTemplate <> '') = True
    - Unresolved incoming values: Type
  - Incoming path 3: IF (ContBusRel.FINDFIRST) = True -> IF (CustomerTemplate <> '') = False
    - Unresolved incoming values: Type
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustTemplate.Code <> ''
- Source: Table5050.txt:937
- Table field references:
  - CustTemplate -> Table 5105 (Customer Template).Code [Field 1, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ContBusRel.FINDFIRST) = True -> IF (CustomerTemplate <> '') = True -> IF (Type = Type::Company) = True
    - Unresolved incoming values: CustTemplate.Code
  - Incoming path 2: IF (ContBusRel.FINDFIRST) = False -> IF (CustomerTemplate <> '') = True -> IF (Type = Type::Company) = True
    - Unresolved incoming values: CustTemplate.Code
  - Incoming path 3: IF (ContBusRel.FINDFIRST) = True -> IF (CustomerTemplate <> '') = False -> IF (Type = Type::Company) = True
    - Unresolved incoming values: CustTemplate.Code
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim.FIND('-')
- Source: Table5050.txt:955
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ContBusRel.FINDFIRST) = True -> IF (CustomerTemplate <> '') = True -> IF (Type = Type::Company) = True -> IF (CustTemplate.Code <> '') = True
  - Incoming path 2: IF (ContBusRel.FINDFIRST) = False -> IF (CustomerTemplate <> '') = True -> IF (Type = Type::Company) = True -> IF (CustTemplate.Code <> '') = True
  - Incoming path 3: IF (ContBusRel.FINDFIRST) = True -> IF (CustomerTemplate <> '') = False -> IF (Type = Type::Company) = True -> IF (CustTemplate.Code <> '') = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 904.AsmReopenIfReleased

IF condition: AsmHeader.Status <> AsmHeader.Status::Released
- Source: Table904.txt:1082
- Table field references:
  - AsmHeader -> Table 900 (Assembly Header).Status [Field 120, Option]
- Option member: Status::Released - resolved; allowed values: Open, Released
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AsmHeader.Status
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CONFIRM(Text006,FALSE,AsmHeader.Status::Open)
- Source: Table904.txt:1084
- Table field references:
  - AsmHeader -> Table 900 (Assembly Header).Status [Field 120, Option]
- Option member: Status::Open - resolved; allowed values: Open, Released
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AsmHeader.Status <> AsmHeader.Status::Released) = True
    - Unresolved incoming values: Text006, AsmHeader.Status
  - Incoming path 2: IF (AsmHeader.Status <> AsmHeader.Status::Released) = False
    - Unresolved incoming values: Text006, AsmHeader.Status
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 904.DeleteAsmFromSalesLine

IF condition: AsmExistsForSalesLine(SalesLine)
- Source: Table904.txt:224
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" = "Document Type"::Order
- Source: Table904.txt:226
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AsmExistsForSalesLine(SalesLine)) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GetAsmHeader
- Source: Table904.txt:229
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AsmExistsForSalesLine(SalesLine)) = True -> IF ("Document Type" = "Document Type"::Order) = True
    - Unresolved incoming values: GetAsmHeader
  - Incoming path 2: IF (AsmExistsForSalesLine(SalesLine)) = True -> IF ("Document Type" = "Document Type"::Order) = False
    - Unresolved incoming values: GetAsmHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 904.GetAsmHeader

IF condition: (AsmHeader."Document Type" = "Assembly Document Type") AND          (AsmHeader."No." = "Assembly Document No.")
- Source: Table904.txt:985
- Table field references:
  - AsmHeader -> Table 900 (Assembly Header).Document Type [Field 1, Option]
  - AsmHeader -> Table 900 (Assembly Header).No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AsmHeader."Document Type", AsmHeader."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 904.SynchronizeAsmFromSalesLine

IF condition: NewSalesLine."Qty. to Asm. to Order (Base)" < QtyTrackedBase
- Source: Table904.txt:258
- Table field references:
  - NewSalesLine -> Table 37 (Sales Line).Qty. to Asm. to Order (Base) [Field 901, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NewSalesLine."Qty. to Asm. to Order (Base)", QtyTrackedBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 296 — Reminder Line | DELETE | 1 | 0 |
| Table 303 — Finance Charge Memo Line | DELETE | 1 | 0 |
| Table 352 — Default Dimension | DELETE | 1 | 0 |
| Table 36 — Sales Header | DELETE | 1 | 0 |
| Table 37 — Sales Line | DELETE | 2 | 0 |
| Table 39 — Purchase Line | DELETE | 1 | 0 |
| Table 414 — IC Outbox Transaction | DELETE | 1 | 0 |
| Table 415 — IC Outbox Jnl. Line | DELETE | 1 | 0 |
| Table 416 — Handled IC Outbox Trans. | DELETE | 3 | 0 |
| Table 420 — Handled IC Inbox Trans. | DELETE | 3 | 0 |
| Table 423 — IC Inbox/Outbox Jnl. Line Dim. | DELETE | 2 | 0 |
| Table 424 — IC Comment Line | DELETE | 2 | 0 |
| Table 426 — IC Outbox Sales Header | DELETE | 1 | 0 |
| Table 427 — IC Outbox Sales Line | DELETE | 1 | 0 |
| Table 428 — IC Outbox Purchase Header | DELETE | 1 | 0 |
| Table 429 — IC Outbox Purchase Line | DELETE | 1 | 0 |
| Table 430 — Handled IC Outbox Sales Header | DELETE | 1 | 0 |
| Table 431 — Handled IC Outbox Sales Line | DELETE | 1 | 0 |
| Table 432 — Handled IC Outbox Purch. Hdr | DELETE | 1 | 0 |
| Table 433 — Handled IC Outbox Purch. Line | DELETE | 1 | 0 |
| Table 438 — Handled IC Inbox Sales Header | DELETE | 1 | 0 |
| Table 439 — Handled IC Inbox Sales Line | DELETE | 1 | 0 |
| Table 440 — Handled IC Inbox Purch. Header | DELETE | 1 | 0 |
| Table 441 — Handled IC Inbox Purch. Line | DELETE | 1 | 0 |
| Table 442 — IC Document Dimension | DELETE | 4 | 0 |
| Table 5050 — Contact | DELETE | 1 | 0 |
| Table 5830 — Availability Calc. Overview | DELETE | 1 | 0 |
| Table 5902 — Service Line | DELETE | 1 | 0 |
| Table 900 — Assembly Header | DELETE | 1 | 0 |
| Table 904 — Assemble-to-Order Link | DELETE | 2 | 0 |
| Table 97 — Comment Line | DELETE | 1 | 1 |
| Table 172 — Standard Customer Sales Code | DELETEALL | 1 | 0 |
| Table 222 — Ship-to Address | DELETEALL | 1 | 0 |
| Table 246 — Requisition Line | DELETEALL | 1 | 0 |
| Table 280 — Extended Text Line | DELETEALL | 1 | 0 |
| Table 287 — Customer Bank Account | DELETEALL | 1 | 0 |
| Table 290 — VAT Amount Line | DELETEALL | 2 | 0 |
| Table 32 — Item Ledger Entry | DELETEALL | 1 | 0 |
| Table 330 — Currency Exchange Rate | DELETEALL | 1 | 0 |
| Table 336 — Tracking Specification | DELETEALL | 2 | 0 |
| Table 337 — Reservation Entry | DELETEALL | 7 | 0 |
| Table 352 — Default Dimension | DELETEALL | 1 | 0 |
| Table 37 — Sales Line | DELETEALL | 8 | 0 |
| Table 383 — Detailed CV Ledg. Entry Buffer | DELETEALL | 2 | 0 |
| Table 39 — Purchase Line | DELETEALL | 5 | 0 |
| Table 44 — Sales Comment Line | DELETEALL | 3 | 0 |
| Table 454 — Approval Entry | DELETEALL | 1 | 0 |
| Table 455 — Approval Comment Line | DELETEALL | 1 | 0 |
| Table 456 — Posted Approval Entry | DELETEALL | 1 | 0 |
| Table 457 — Posted Approval Comment Line | DELETEALL | 1 | 0 |
| Table 459 — Sales Prepayment % | DELETEALL | 1 | 0 |
| Table 461 — Prepayment Inv. Line Buffer | DELETEALL | 2 | 0 |
| Table 480 — Dimension Set Entry | DELETEALL | 1 | 0 |
| Table 50004 — Proforma Inv. Line | DELETEALL | 1 | 1 |
| Table 50010 — External Document Line | DELETEALL | 1 | 1 |
| Table 50027 — Gen. Jnl. Line Comment Line | DELETEALL | 1 | 1 |
| Table 5051 — Contact Alt. Address | DELETEALL | 1 | 0 |
| Table 5052 — Contact Alt. Addr. Date Range | DELETEALL | 1 | 0 |
| Table 5054 — Contact Business Relation | DELETEALL | 1 | 0 |
| Table 5056 — Contact Mailing Group | DELETEALL | 1 | 0 |
| Table 5058 — Contact Industry Group | DELETEALL | 1 | 0 |
| Table 5060 — Contact Web Source | DELETEALL | 1 | 0 |
| Table 5061 — Rlshp. Mgt. Comment Line | DELETEALL | 1 | 0 |
| Table 5067 — Contact Job Responsibility | DELETEALL | 1 | 0 |
| Table 5089 — Contact Profile Answer | DELETEALL | 1 | 0 |
| Table 5100 — Communication Method | DELETEALL | 1 | 0 |
| Table 5717 — Item Cross Reference | DELETEALL | 1 | 0 |
| Table 5741 — Transfer Line | DELETEALL | 1 | 1 |
| Table 5742 — Transfer Route | DELETEALL | 2 | 0 |
| Table 5765 — Warehouse Request | DELETEALL | 5 | 0 |
| Table 5770 — Warehouse Comment Line | DELETEALL | 1 | 1 |
| Table 5809 — Item Charge Assignment (Sales) | DELETEALL | 5 | 0 |
| Table 5830 — Availability Calc. Overview | DELETEALL | 1 | 0 |
| Table 7002 — Sales Price | DELETEALL | 1 | 0 |
| Table 7004 — Sales Line Discount | DELETEALL | 1 | 0 |
| Table 7300 — Zone | DELETEALL | 1 | 0 |
| Table 7301 — Warehouse Employee | DELETEALL | 1 | 0 |
| Table 7302 — Bin Content | DELETEALL | 1 | 0 |
| Table 7325 — Whse. Pick Request | DELETEALL | 2 | 0 |
| Table 7354 — Bin | DELETEALL | 1 | 0 |
| Table 823 — Name/Value Buffer | DELETEALL | 1 | 0 |
| Table 871 — Social Listening Search Topic | DELETEALL | 1 | 0 |
| Table 97 — Comment Line | DELETEALL | 1 | 0 |
| Table 1022 — Job Planning Line Invoice | INSERT | 1 | 0 |
| Table 110 — Sales Shipment Header | INSERT | 2 | 0 |
| Table 111 — Sales Shipment Line | INSERT | 2 | 0 |
| Table 112 — Sales Invoice Header | INSERT | 4 | 0 |
| Table 113 — Sales Invoice Line | INSERT | 5 | 0 |
| Table 114 — Sales Cr.Memo Header | INSERT | 4 | 0 |
| Table 115 — Sales Cr.Memo Line | INSERT | 5 | 0 |
| Table 120 — Purch. Rcpt. Header | INSERT | 1 | 0 |
| Table 121 — Purch. Rcpt. Line | INSERT | 1 | 0 |
| Table 17 — G/L Entry | INSERT | 1 | 0 |
| Table 18 — Customer | INSERT | 1 | 0 |
| Table 21 — Cust. Ledger Entry | INSERT | 1 | 0 |
| Table 23 — Vendor | INSERT | 1 | 0 |
| Table 246 — Requisition Line | INSERT | 1 | 0 |
| Table 25 — Vendor Ledger Entry | INSERT | 1 | 0 |
| Table 254 — VAT Entry | INSERT | 4 | 0 |
| Table 270 — Bank Account | INSERT | 1 | 0 |
| Table 271 — Bank Account Ledger Entry | INSERT | 1 | 0 |
| Table 272 — Check Ledger Entry | INSERT | 1 | 0 |
| Table 280 — Extended Text Line | INSERT | 1 | 0 |
| Table 290 — VAT Amount Line | INSERT | 2 | 0 |
| Table 296 — Reminder Line | INSERT | 1 | 0 |
| Table 303 — Finance Charge Memo Line | INSERT | 1 | 0 |
| Table 32 — Item Ledger Entry | INSERT | 1 | 0 |
| Table 336 — Tracking Specification | INSERT | 2 | 0 |
| Table 337 — Reservation Entry | INSERT | 2 | 0 |
| Table 352 — Default Dimension | INSERT | 3 | 1 |
| Table 36 — Sales Header | INSERT | 6 | 0 |
| Table 37 — Sales Line | INSERT | 19 | 0 |
| Table 38 — Purchase Header | INSERT | 2 | 0 |
| Table 39 — Purchase Line | INSERT | 10 | 0 |
| Table 414 — IC Outbox Transaction | INSERT | 7 | 0 |
| Table 415 — IC Outbox Jnl. Line | INSERT | 4 | 0 |
| Table 416 — Handled IC Outbox Trans. | INSERT | 1 | 0 |
| Table 417 — Handled IC Outbox Jnl. Line | INSERT | 1 | 0 |
| Table 418 — IC Inbox Transaction | INSERT | 2 | 0 |
| Table 419 — IC Inbox Jnl. Line | INSERT | 2 | 0 |
| Table 420 — Handled IC Inbox Trans. | INSERT | 1 | 0 |
| Table 421 — Handled IC Inbox Jnl. Line | INSERT | 2 | 0 |
| Table 423 — IC Inbox/Outbox Jnl. Line Dim. | INSERT | 4 | 0 |
| Table 424 — IC Comment Line | INSERT | 3 | 0 |
| Table 426 — IC Outbox Sales Header | INSERT | 5 | 0 |
| Table 427 — IC Outbox Sales Line | INSERT | 2 | 0 |
| Table 428 — IC Outbox Purchase Header | INSERT | 3 | 0 |
| Table 429 — IC Outbox Purchase Line | INSERT | 2 | 0 |
| Table 43 — Purch. Comment Line | INSERT | 1 | 0 |
| Table 430 — Handled IC Outbox Sales Header | INSERT | 1 | 0 |
| Table 431 — Handled IC Outbox Sales Line | INSERT | 1 | 0 |
| Table 432 — Handled IC Outbox Purch. Hdr | INSERT | 1 | 0 |
| Table 433 — Handled IC Outbox Purch. Line | INSERT | 1 | 0 |
| Table 434 — IC Inbox Sales Header | INSERT | 2 | 0 |
| Table 435 — IC Inbox Sales Line | INSERT | 2 | 0 |
| Table 436 — IC Inbox Purchase Header | INSERT | 2 | 0 |
| Table 437 — IC Inbox Purchase Line | INSERT | 2 | 0 |
| Table 438 — Handled IC Inbox Sales Header | INSERT | 2 | 0 |
| Table 439 — Handled IC Inbox Sales Line | INSERT | 2 | 0 |
| Table 44 — Sales Comment Line | INSERT | 5 | 1 |
| Table 440 — Handled IC Inbox Purch. Header | INSERT | 2 | 0 |
| Table 441 — Handled IC Inbox Purch. Line | INSERT | 2 | 0 |
| Table 442 — IC Document Dimension | INSERT | 6 | 0 |
| Table 45 — G/L Register | INSERT | 1 | 0 |
| Table 453 — Approval Code | INSERT | 1 | 0 |
| Table 454 — Approval Entry | INSERT | 1 | 0 |
| Table 455 — Approval Comment Line | INSERT | 1 | 0 |
| Table 456 — Posted Approval Entry | INSERT | 1 | 0 |
| Table 457 — Posted Approval Comment Line | INSERT | 1 | 0 |
| Table 458 — Overdue Notification Entry | INSERT | 1 | 0 |
| Table 461 — Prepayment Inv. Line Buffer | INSERT | 1 | 0 |
| Table 464 — Approval Templates | INSERT | 14 | 0 |
| Table 480 — Dimension Set Entry | INSERT | 2 | 0 |
| Table 50004 — Proforma Inv. Line | INSERT | 1 | 1 |
| Table 50010 — External Document Line | INSERT | 1 | 1 |
| Table 50016 — Sales Item Customer Register | INSERT | 1 | 1 |
| Table 50028 — G/L Entry Comment Line | INSERT | 1 | 1 |
| Table 5054 — Contact Business Relation | INSERT | 3 | 0 |
| Table 5107 — Sales Header Archive | INSERT | 1 | 0 |
| Table 5109 — Purchase Header Archive | INSERT | 1 | 0 |
| Table 5125 — Purch. Comment Line Archive | INSERT | 1 | 0 |
| Table 5126 — Sales Comment Line Archive | INSERT | 1 | 0 |
| Table 5637 — FA G/L Posting Buffer | INSERT | 1 | 0 |
| Table 5741 — Transfer Line | INSERT | 1 | 1 |
| Table 5765 — Warehouse Request | INSERT | 2 | 0 |
| Table 5770 — Warehouse Comment Line | INSERT | 3 | 1 |
| Table 5809 — Item Charge Assignment (Sales) | INSERT | 2 | 0 |
| Table 5830 — Availability Calc. Overview | INSERT | 1 | 0 |
| Table 5902 — Service Line | INSERT | 1 | 0 |
| Table 5964 — Service Contract Line | INSERT | 1 | 0 |
| Table 6507 — Item Entry Relation | INSERT | 3 | 0 |
| Table 6508 — Value Entry Relation | INSERT | 1 | 0 |
| Table 6660 — Return Receipt Header | INSERT | 2 | 0 |
| Table 6661 — Return Receipt Line | INSERT | 2 | 0 |
| Table 7316 — Warehouse Receipt Header | INSERT | 1 | 0 |
| Table 7320 — Warehouse Shipment Header | INSERT | 1 | 0 |
| Table 7325 — Whse. Pick Request | INSERT | 2 | 0 |
| Table 823 — Name/Value Buffer | INSERT | 1 | 0 |
| Table 900 — Assembly Header | INSERT | 2 | 0 |
| Table 901 — Assembly Line | INSERT | 5 | 0 |
| Table 904 — Assemble-to-Order Link | INSERT | 1 | 0 |
| Table 906 — Assembly Comment Line | INSERT | 1 | 0 |
| Table 914 — Posted Assemble-to-Order Link | INSERT | 1 | 0 |
| Table 1003 — Job Planning Line | MODIFY | 1 | 0 |
| Table 112 — Sales Invoice Header | MODIFY | 4 | 1 |
| Table 113 — Sales Invoice Line | MODIFY | 4 | 1 |
| Table 114 — Sales Cr.Memo Header | MODIFY | 4 | 1 |
| Table 115 — Sales Cr.Memo Line | MODIFY | 4 | 1 |
| Table 18 — Customer | MODIFY | 10 | 1 |
| Table 21 — Cust. Ledger Entry | MODIFY | 3 | 0 |
| Table 23 — Vendor | MODIFY | 1 | 0 |
| Table 25 — Vendor Ledger Entry | MODIFY | 3 | 0 |
| Table 254 — VAT Entry | MODIFY | 1 | 0 |
| Table 272 — Check Ledger Entry | MODIFY | 1 | 0 |
| Table 290 — VAT Amount Line | MODIFY | 5 | 0 |
| Table 309 — No. Series Line | MODIFY | 3 | 1 |
| Table 336 — Tracking Specification | MODIFY | 1 | 0 |
| Table 337 — Reservation Entry | MODIFY | 1 | 0 |
| Table 352 — Default Dimension | MODIFY | 2 | 1 |
| Table 36 — Sales Header | MODIFY | 47 | 1 |
| Table 37 — Sales Line | MODIFY | 30 | 1 |
| Table 379 — Detailed Cust. Ledg. Entry | MODIFY | 1 | 0 |
| Table 38 — Purchase Header | MODIFY | 7 | 0 |
| Table 380 — Detailed Vendor Ledg. Entry | MODIFY | 1 | 0 |
| Table 39 — Purchase Line | MODIFY | 3 | 0 |
| Table 413 — IC Partner | MODIFY | 2 | 0 |
| Table 420 — Handled IC Inbox Trans. | MODIFY | 1 | 0 |
| Table 45 — G/L Register | MODIFY | 1 | 0 |
| Table 454 — Approval Entry | MODIFY | 7 | 0 |
| Table 461 — Prepayment Inv. Line Buffer | MODIFY | 1 | 0 |
| Table 50003 — Proforma Inv. Header | MODIFY | 2 | 1 |
| Table 50016 — Sales Item Customer Register | MODIFY | 1 | 1 |
| Table 5050 — Contact | MODIFY | 1 | 0 |
| Table 5065 — Interaction Log Entry | MODIFY | 1 | 0 |
| Table 5080 — To-do | MODIFY | 1 | 0 |
| Table 5092 — Opportunity | MODIFY | 5 | 0 |
| Table 5093 — Opportunity Entry | MODIFY | 1 | 0 |
| Table 5740 — Transfer Header | MODIFY | 3 | 1 |
| Table 5741 — Transfer Line | MODIFY | 1 | 1 |
| Table 5765 — Warehouse Request | MODIFY | 4 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | MODIFY | 5 | 0 |
| Table 5941 — Service Item Component | MODIFY | 1 | 0 |
| Table 6661 — Return Receipt Line | MODIFY | 1 | 0 |
| Table 7316 — Warehouse Receipt Header | MODIFY | 3 | 1 |
| Table 7320 — Warehouse Shipment Header | MODIFY | 6 | 1 |
| Table 7325 — Whse. Pick Request | MODIFY | 4 | 0 |
| Table 900 — Assembly Header | MODIFY | 7 | 0 |
| Table 901 — Assembly Line | MODIFY | 1 | 0 |
| Table 98 — General Ledger Setup | MODIFY | 5 | 0 |
| Table 99000754 — Work Center | MODIFY | 1 | 0 |
| Table 2000000068 — Record Link | MODIFYALL | 1 | 0 |
| Table 36 — Sales Header | MODIFYALL | 1 | 0 |
| Table 37 — Sales Line | MODIFYALL | 4 | 0 |
| Table 5065 — Interaction Log Entry | MODIFYALL | 3 | 0 |
| Table 5080 — To-do | MODIFYALL | 3 | 0 |
| Table 5092 — Opportunity | MODIFYALL | 3 | 0 |
| Table 5093 — Opportunity Entry | MODIFYALL | 2 | 0 |
| Table 5940 — Service Item | MODIFYALL | 1 | 0 |
| Table 5965 — Service Contract Header | MODIFYALL | 2 | 0 |
| Table 1003 — Job Planning Line | READ | 6 | 0 |
| Table 110 — Sales Shipment Header | READ | 20 | 1 |
| Table 1108 — Cost Accounting Setup | READ | 2 | 0 |
| Table 111 — Sales Shipment Line | READ | 28 | 0 |
| Table 112 — Sales Invoice Header | READ | 27 | 1 |
| Table 113 — Sales Invoice Line | READ | 23 | 1 |
| Table 114 — Sales Cr.Memo Header | READ | 14 | 1 |
| Table 115 — Sales Cr.Memo Line | READ | 23 | 1 |
| Table 120 — Purch. Rcpt. Header | READ | 2 | 0 |
| Table 121 — Purch. Rcpt. Line | READ | 2 | 0 |
| Table 122 — Purch. Inv. Header | READ | 7 | 0 |
| Table 123 — Purch. Inv. Line | READ | 3 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | READ | 2 | 0 |
| Table 125 — Purch. Cr. Memo Line | READ | 3 | 0 |
| Table 13 — Salesperson/Purchaser | READ | 10 | 1 |
| Table 14 — Location | READ | 25 | 0 |
| Table 15 — G/L Account | READ | 23 | 1 |
| Table 156 — Resource | READ | 9 | 1 |
| Table 167 — Job | READ | 3 | 0 |
| Table 17 — G/L Entry | READ | 14 | 1 |
| Table 170 — Standard Sales Code | READ | 5 | 0 |
| Table 171 — Standard Sales Line | READ | 3 | 0 |
| Table 172 — Standard Customer Sales Code | READ | 4 | 0 |
| Table 18 — Customer | READ | 119 | 1 |
| Table 19 — Cust. Invoice Disc. | READ | 2 | 0 |
| Table 200 — Work Type | READ | 1 | 0 |
| Table 2000000068 — Record Link | READ | 3 | 0 |
| Table 2000000110 — Active Session | READ | 3 | 0 |
| Table 2000000120 — User | READ | 4 | 0 |
| Table 204 — Unit of Measure | READ | 1 | 0 |
| Table 205 — Resource Unit of Measure | READ | 1 | 0 |
| Table 206 — Res. Journal Template | READ | 2 | 0 |
| Table 207 — Res. Journal Line | READ | 2 | 0 |
| Table 209 — Job Journal Template | READ | 2 | 0 |
| Table 21 — Cust. Ledger Entry | READ | 91 | 0 |
| Table 210 — Job Journal Line | READ | 2 | 0 |
| Table 222 — Ship-to Address | READ | 3 | 0 |
| Table 225 — Post Code | READ | 7 | 1 |
| Table 23 — Vendor | READ | 13 | 0 |
| Table 230 — Source Code | READ | 1 | 0 |
| Table 232 — Gen. Journal Batch | READ | 1 | 0 |
| Table 233 — Item Journal Batch | READ | 1 | 0 |
| Table 236 — Res. Journal Batch | READ | 1 | 0 |
| Table 237 — Job Journal Batch | READ | 1 | 0 |
| Table 242 — Source Code Setup | READ | 7 | 0 |
| Table 246 — Requisition Line | READ | 6 | 0 |
| Table 25 — Vendor Ledger Entry | READ | 51 | 0 |
| Table 252 — General Posting Setup | READ | 11 | 0 |
| Table 254 — VAT Entry | READ | 54 | 0 |
| Table 255 — VAT Statement Template | READ | 2 | 0 |
| Table 256 — VAT Statement Line | READ | 2 | 0 |
| Table 257 — VAT Statement Name | READ | 1 | 0 |
| Table 261 — Intrastat Jnl. Template | READ | 1 | 0 |
| Table 263 — Intrastat Jnl. Line | READ | 3 | 0 |
| Table 27 — Item | READ | 55 | 1 |
| Table 270 — Bank Account | READ | 3 | 0 |
| Table 272 — Check Ledger Entry | READ | 11 | 0 |
| Table 273 — Bank Acc. Reconciliation | READ | 1 | 0 |
| Table 275 — Bank Account Statement | READ | 1 | 0 |
| Table 277 — Bank Account Posting Group | READ | 1 | 0 |
| Table 279 — Extended Text Header | READ | 52 | 0 |
| Table 280 — Extended Text Line | READ | 6 | 0 |
| Table 287 — Customer Bank Account | READ | 4 | 0 |
| Table 289 — Payment Method | READ | 3 | 0 |
| Table 290 — VAT Amount Line | READ | 5 | 0 |
| Table 295 — Reminder Header | READ | 1 | 0 |
| Table 296 — Reminder Line | READ | 6 | 0 |
| Table 3 — Payment Terms | READ | 7 | 0 |
| Table 30 — Item Translation | READ | 1 | 0 |
| Table 302 — Finance Charge Memo Header | READ | 1 | 0 |
| Table 303 — Finance Charge Memo Line | READ | 6 | 0 |
| Table 308 — No. Series | READ | 23 | 1 |
| Table 309 — No. Series Line | READ | 23 | 1 |
| Table 310 — No. Series Relationship | READ | 10 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 59 | 1 |
| Table 312 — Purchases & Payables Setup | READ | 9 | 1 |
| Table 313 — Inventory Setup | READ | 9 | 1 |
| Table 319 — Tax Area Line | READ | 12 | 0 |
| Table 32 — Item Ledger Entry | READ | 94 | 1 |
| Table 320 — Tax Jurisdiction | READ | 8 | 0 |
| Table 322 — Tax Detail | READ | 27 | 0 |
| Table 323 — VAT Business Posting Group | READ | 8 | 1 |
| Table 325 — VAT Posting Setup | READ | 17 | 1 |
| Table 330 — Currency Exchange Rate | READ | 7 | 1 |
| Table 336 — Tracking Specification | READ | 5 | 0 |
| Table 337 — Reservation Entry | READ | 78 | 0 |
| Table 339 — Item Application Entry | READ | 4 | 0 |
| Table 349 — Dimension Value | READ | 5 | 1 |
| Table 351 — Dimension Value Combination | READ | 1 | 0 |
| Table 352 — Default Dimension | READ | 36 | 1 |
| Table 36 — Sales Header | READ | 159 | 1 |
| Table 37 — Sales Line | READ | 745 | 1 |
| Table 379 — Detailed Cust. Ledg. Entry | READ | 14 | 0 |
| Table 38 — Purchase Header | READ | 22 | 0 |
| Table 380 — Detailed Vendor Ledg. Entry | READ | 14 | 0 |
| Table 383 — Detailed CV Ledg. Entry Buffer | READ | 14 | 0 |
| Table 39 — Purchase Line | READ | 77 | 1 |
| Table 4 — Currency | READ | 19 | 0 |
| Table 409 — SMTP Mail Setup | READ | 3 | 1 |
| Table 410 — IC G/L Account | READ | 4 | 0 |
| Table 413 — IC Partner | READ | 35 | 0 |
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
| Table 43 — Purch. Comment Line | READ | 13 | 1 |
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
| Table 44 — Sales Comment Line | READ | 29 | 1 |
| Table 440 — Handled IC Inbox Purch. Header | READ | 1 | 0 |
| Table 441 — Handled IC Inbox Purch. Line | READ | 5 | 0 |
| Table 442 — IC Document Dimension | READ | 48 | 0 |
| Table 45 — G/L Register | READ | 1 | 0 |
| Table 452 — Approval Setup | READ | 15 | 0 |
| Table 453 — Approval Code | READ | 3 | 0 |
| Table 454 — Approval Entry | READ | 75 | 0 |
| Table 455 — Approval Comment Line | READ | 30 | 0 |
| Table 456 — Posted Approval Entry | READ | 3 | 0 |
| Table 457 — Posted Approval Comment Line | READ | 3 | 0 |
| Table 459 — Sales Prepayment % | READ | 3 | 0 |
| Table 461 — Prepayment Inv. Line Buffer | READ | 12 | 0 |
| Table 464 — Approval Templates | READ | 29 | 0 |
| Table 465 — Additional Approvers | READ | 7 | 0 |
| Table 480 — Dimension Set Entry | READ | 51 | 1 |
| Table 50 — Accounting Period | READ | 6 | 0 |
| Table 50002 — Stamp Duty Setup | READ | 3 | 1 |
| Table 50004 — Proforma Inv. Line | READ | 10 | 1 |
| Table 50010 — External Document Line | READ | 5 | 1 |
| Table 50016 — Sales Item Customer Register | READ | 1 | 1 |
| Table 50022 — KPC Zone | READ | 4 | 1 |
| Table 50027 — Gen. Jnl. Line Comment Line | READ | 12 | 1 |
| Table 50031 — Penerimaan Barang Header | READ | 2 | 1 |
| Table 50063 — Setting Blocked Stocktake | READ | 22 | 1 |
| Table 5050 — Contact | READ | 54 | 0 |
| Table 5051 — Contact Alt. Address | READ | 2 | 0 |
| Table 5052 — Contact Alt. Addr. Date Range | READ | 12 | 0 |
| Table 5054 — Contact Business Relation | READ | 77 | 0 |
| Table 5056 — Contact Mailing Group | READ | 1 | 0 |
| Table 5058 — Contact Industry Group | READ | 1 | 0 |
| Table 5060 — Contact Web Source | READ | 1 | 0 |
| Table 5061 — Rlshp. Mgt. Comment Line | READ | 3 | 0 |
| Table 5065 — Interaction Log Entry | READ | 17 | 0 |
| Table 5067 — Contact Job Responsibility | READ | 1 | 0 |
| Table 5069 — Salutation Formula | READ | 1 | 0 |
| Table 5077 — Segment Line | READ | 6 | 0 |
| Table 5079 — Marketing Setup | READ | 14 | 0 |
| Table 5080 — To-do | READ | 22 | 0 |
| Table 5089 — Contact Profile Answer | READ | 1 | 0 |
| Table 5092 — Opportunity | READ | 33 | 0 |
| Table 5093 — Opportunity Entry | READ | 10 | 0 |
| Table 5100 — Communication Method | READ | 1 | 0 |
| Table 5105 — Customer Template | READ | 11 | 0 |
| Table 5107 — Sales Header Archive | READ | 13 | 0 |
| Table 5108 — Sales Line Archive | READ | 6 | 0 |
| Table 5109 — Purchase Header Archive | READ | 13 | 0 |
| Table 5126 — Sales Comment Line Archive | READ | 6 | 0 |
| Table 5401 — Item Variant | READ | 3 | 0 |
| Table 5402 — Unit of Measure Translation | READ | 3 | 0 |
| Table 5404 — Item Unit of Measure | READ | 1 | 0 |
| Table 5405 — Production Order | READ | 1 | 0 |
| Table 5406 — Prod. Order Line | READ | 1 | 0 |
| Table 5600 — Fixed Asset | READ | 3 | 0 |
| Table 5603 — FA Setup | READ | 1 | 0 |
| Table 5606 — FA Posting Group | READ | 1 | 0 |
| Table 5611 — Depreciation Book | READ | 1 | 0 |
| Table 5612 — FA Depreciation Book | READ | 2 | 0 |
| Table 5619 — FA Journal Template | READ | 2 | 0 |
| Table 5620 — FA Journal Batch | READ | 1 | 0 |
| Table 5621 — FA Journal Line | READ | 2 | 0 |
| Table 5633 — Insurance Journal Template | READ | 2 | 0 |
| Table 5634 — Insurance Journal Batch | READ | 1 | 0 |
| Table 5635 — Insurance Journal Line | READ | 2 | 0 |
| Table 5700 — Stockkeeping Unit | READ | 3 | 0 |
| Table 5714 — Responsibility Center | READ | 3 | 1 |
| Table 5717 — Item Cross Reference | READ | 32 | 0 |
| Table 5721 — Purchasing | READ | 1 | 0 |
| Table 5722 — Item Category | READ | 1 | 0 |
| Table 5723 — Product Group | READ | 2 | 1 |
| Table 5740 — Transfer Header | READ | 3 | 1 |
| Table 5741 — Transfer Line | READ | 27 | 1 |
| Table 5742 — Transfer Route | READ | 2 | 0 |
| Table 5746 — Transfer Receipt Header | READ | 1 | 1 |
| Table 5747 — Transfer Receipt Line | READ | 7 | 1 |
| Table 5748 — Inventory Comment Line | READ | 4 | 1 |
| Table 5765 — Warehouse Request | READ | 70 | 0 |
| Table 5766 — Warehouse Activity Header | READ | 16 | 0 |
| Table 5767 — Warehouse Activity Line | READ | 22 | 0 |
| Table 5769 — Warehouse Setup | READ | 8 | 1 |
| Table 5770 — Warehouse Comment Line | READ | 9 | 1 |
| Table 5771 — Warehouse Source Filter | READ | 1 | 0 |
| Table 5790 — Shipping Agent Services | READ | 4 | 0 |
| Table 5800 — Item Charge | READ | 2 | 0 |
| Table 5802 — Value Entry | READ | 18 | 1 |
| Table 5805 — Item Charge Assignment (Purch) | READ | 6 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | READ | 83 | 0 |
| Table 5814 — Inventory Period | READ | 1 | 0 |
| Table 5830 — Availability Calc. Overview | READ | 12 | 0 |
| Table 5900 — Service Header | READ | 11 | 0 |
| Table 5902 — Service Line | READ | 14 | 0 |
| Table 5904 — Service Item Group | READ | 1 | 0 |
| Table 5905 — Service Cost | READ | 2 | 0 |
| Table 5911 — Service Mgt. Setup | READ | 1 | 1 |
| Table 5940 — Service Item | READ | 3 | 0 |
| Table 5941 — Service Item Component | READ | 1 | 0 |
| Table 5964 — Service Contract Line | READ | 12 | 0 |
| Table 5965 — Service Contract Header | READ | 9 | 0 |
| Table 6502 — Item Tracking Code | READ | 2 | 0 |
| Table 6507 — Item Entry Relation | READ | 2 | 0 |
| Table 6635 — Return Reason | READ | 1 | 0 |
| Table 6650 — Return Shipment Header | READ | 2 | 0 |
| Table 6651 — Return Shipment Line | READ | 2 | 0 |
| Table 6660 — Return Receipt Header | READ | 8 | 0 |
| Table 6661 — Return Receipt Line | READ | 21 | 0 |
| Table 7 — Standard Text | READ | 2 | 0 |
| Table 7002 — Sales Price | READ | 2 | 0 |
| Table 7004 — Sales Line Discount | READ | 2 | 0 |
| Table 7030 — Campaign Target Group | READ | 4 | 0 |
| Table 7300 — Zone | READ | 1 | 0 |
| Table 7301 — Warehouse Employee | READ | 7 | 1 |
| Table 7302 — Bin Content | READ | 2 | 0 |
| Table 7309 — Warehouse Journal Template | READ | 5 | 0 |
| Table 7310 — Warehouse Journal Batch | READ | 1 | 0 |
| Table 7311 — Warehouse Journal Line | READ | 8 | 0 |
| Table 7312 — Warehouse Entry | READ | 17 | 0 |
| Table 7316 — Warehouse Receipt Header | READ | 15 | 0 |
| Table 7317 — Warehouse Receipt Line | READ | 23 | 1 |
| Table 7320 — Warehouse Shipment Header | READ | 21 | 1 |
| Table 7321 — Warehouse Shipment Line | READ | 23 | 0 |
| Table 7325 — Whse. Pick Request | READ | 21 | 0 |
| Table 7326 — Whse. Worksheet Line | READ | 4 | 0 |
| Table 7327 — Whse. Worksheet Name | READ | 1 | 0 |
| Table 7354 — Bin | READ | 2 | 0 |
| Table 7601 — Base Calendar Change | READ | 8 | 1 |
| Table 77 — Report Selections | READ | 66 | 0 |
| Table 79 — Company Information | READ | 7 | 1 |
| Table 80 — Gen. Journal Template | READ | 4 | 0 |
| Table 800 — Online Map Setup | READ | 3 | 0 |
| Table 81 — Gen. Journal Line | READ | 2 | 0 |
| Table 82 — Item Journal Template | READ | 2 | 0 |
| Table 827 — DO Payment Credit Card | READ | 1 | 0 |
| Table 829 — DO Payment Trans. Log Entry | READ | 4 | 0 |
| Table 83 — Item Journal Line | READ | 2 | 0 |
| Table 871 — Social Listening Search Topic | READ | 1 | 0 |
| Table 90 — BOM Component | READ | 5 | 0 |
| Table 900 — Assembly Header | READ | 12 | 0 |
| Table 901 — Assembly Line | READ | 66 | 0 |
| Table 904 — Assemble-to-Order Link | READ | 7 | 0 |
| Table 905 — Assembly Setup | READ | 2 | 0 |
| Table 906 — Assembly Comment Line | READ | 4 | 0 |
| Table 91 — User Setup | READ | 74 | 1 |
| Table 911 — Posted Assembly Line | READ | 7 | 0 |
| Table 914 — Posted Assemble-to-Order Link | READ | 2 | 0 |
| Table 92 — Customer Posting Group | READ | 16 | 1 |
| Table 93 — Vendor Posting Group | READ | 4 | 0 |
| Table 97 — Comment Line | READ | 9 | 0 |
| Table 98 — General Ledger Setup | READ | 21 | 1 |
| Table 99 — Item Vendor | READ | 4 | 0 |
| Table 99000754 — Work Center | READ | 3 | 0 |
| Table 1003 — Job Planning Line | REF | 1 | 0 |
| Table 110 — Sales Shipment Header | REF | 1 | 0 |
| Table 111 — Sales Shipment Line | REF | 1 | 0 |
| Table 112 — Sales Invoice Header | REF | 3 | 0 |
| Table 113 — Sales Invoice Line | REF | 4 | 0 |
| Table 114 — Sales Cr.Memo Header | REF | 3 | 0 |
| Table 115 — Sales Cr.Memo Line | REF | 3 | 0 |
| Table 120 — Purch. Rcpt. Header | REF | 1 | 0 |
| Table 121 — Purch. Rcpt. Line | REF | 1 | 0 |
| Table 123 — Purch. Inv. Line | REF | 1 | 0 |
| Table 125 — Purch. Cr. Memo Line | REF | 1 | 0 |
| Table 13 — Salesperson/Purchaser | REF | 13 | 1 |
| Table 14 — Location | REF | 7 | 0 |
| Table 15 — G/L Account | REF | 10 | 0 |
| Table 152 — Resource Group | REF | 1 | 0 |
| Table 156 — Resource | REF | 7 | 0 |
| Table 167 — Job | REF | 15 | 0 |
| Table 18 — Customer | REF | 18 | 0 |
| Table 23 — Vendor | REF | 3 | 0 |
| Table 246 — Requisition Line | REF | 1 | 0 |
| Table 27 — Item | REF | 7 | 0 |
| Table 270 — Bank Account | REF | 2 | 0 |
| Table 32 — Item Ledger Entry | REF | 2 | 0 |
| Table 36 — Sales Header | REF | 22 | 0 |
| Table 360 — Dimension Buffer | REF | 2 | 0 |
| Table 37 — Sales Line | REF | 44 | 1 |
| Table 38 — Purchase Header | REF | 11 | 0 |
| Table 39 — Purchase Line | REF | 9 | 1 |
| Table 413 — IC Partner | REF | 2 | 0 |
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
| Table 5050 — Contact | REF | 2 | 0 |
| Table 5071 — Campaign | REF | 11 | 0 |
| Table 5105 — Customer Template | REF | 8 | 0 |
| Table 5200 — Employee | REF | 1 | 0 |
| Table 5406 — Prod. Order Line | REF | 2 | 0 |
| Table 5407 — Prod. Order Component | REF | 1 | 0 |
| Table 5600 — Fixed Asset | REF | 3 | 0 |
| Table 5628 — Insurance | REF | 1 | 0 |
| Table 5714 — Responsibility Center | REF | 15 | 0 |
| Table 5723 — Product Group | REF | 1 | 1 |
| Table 5741 — Transfer Line | REF | 8 | 1 |
| Table 5800 — Item Charge | REF | 2 | 0 |
| Table 5902 — Service Line | REF | 3 | 0 |
| Table 5903 — Service Order Type | REF | 1 | 0 |
| Table 5904 — Service Item Group | REF | 1 | 0 |
| Table 5905 — Service Cost | REF | 1 | 0 |
| Table 5940 — Service Item | REF | 1 | 0 |
| Table 5965 — Service Contract Header | REF | 1 | 0 |
| Table 5968 — Service Contract Template | REF | 1 | 0 |
| Table 6660 — Return Receipt Header | REF | 1 | 0 |
| Table 6661 — Return Receipt Line | REF | 1 | 0 |
| Table 849 — Cash Flow Manual Revenue | REF | 1 | 0 |
| Table 850 — Cash Flow Manual Expense | REF | 1 | 0 |
| Table 900 — Assembly Header | REF | 2 | 0 |
| Table 901 — Assembly Line | REF | 7 | 0 |
| Table 99000754 — Work Center | REF | 1 | 0 |
| Table 10 — Shipment Method | RELATION | 2 | 0 |
| Table 1001 — Job Task | RELATION | 2 | 0 |
| Table 110 — Sales Shipment Header | RELATION | 1 | 0 |
| Table 112 — Sales Invoice Header | RELATION | 2 | 0 |
| Table 114 — Sales Cr.Memo Header | RELATION | 1 | 0 |
| Table 1230 — SEPA Direct Debit Mandate | RELATION | 2 | 0 |
| Table 130 — Incoming Document | RELATION | 1 | 0 |
| Table 14 — Location | RELATION | 24 | 0 |
| Table 15 — G/L Account | RELATION | 15 | 0 |
| Table 156 — Resource | RELATION | 10 | 0 |
| Table 167 — Job | RELATION | 6 | 1 |
| Table 170 — Standard Sales Code | RELATION | 2 | 0 |
| Table 18 — Customer | RELATION | 19 | 0 |
| Table 200 — Work Type | RELATION | 1 | 0 |
| Table 2000000006 — Company | RELATION | 1 | 0 |
| Table 204 — Unit of Measure | RELATION | 2 | 0 |
| Table 205 — Resource Unit of Measure | RELATION | 2 | 0 |
| Table 222 — Ship-to Address | RELATION | 2 | 0 |
| Table 225 — Post Code | RELATION | 19 | 0 |
| Table 23 — Vendor | RELATION | 1 | 0 |
| Table 231 — Reason Code | RELATION | 1 | 0 |
| Table 250 — Gen. Business Posting Group | RELATION | 4 | 0 |
| Table 251 — Gen. Product Posting Group | RELATION | 3 | 0 |
| Table 258 — Transaction Type | RELATION | 2 | 0 |
| Table 259 — Transport Method | RELATION | 2 | 0 |
| Table 27 — Item | RELATION | 32 | 0 |
| Table 270 — Bank Account | RELATION | 1 | 0 |
| Table 282 — Entry/Exit Point | RELATION | 2 | 0 |
| Table 284 — Area | RELATION | 2 | 0 |
| Table 285 — Transaction Specification | RELATION | 2 | 0 |
| Table 286 — Territory | RELATION | 2 | 0 |
| Table 287 — Customer Bank Account | RELATION | 1 | 0 |
| Table 289 — Payment Method | RELATION | 3 | 0 |
| Table 291 — Shipping Agent | RELATION | 3 | 0 |
| Table 292 — Reminder Terms | RELATION | 1 | 0 |
| Table 3 — Payment Terms | RELATION | 5 | 0 |
| Table 308 — No. Series | RELATION | 9 | 0 |
| Table 318 — Tax Area | RELATION | 5 | 0 |
| Table 321 — Tax Group | RELATION | 3 | 0 |
| Table 323 — VAT Business Posting Group | RELATION | 4 | 0 |
| Table 324 — VAT Product Posting Group | RELATION | 2 | 0 |
| Table 340 — Customer Discount Group | RELATION | 3 | 0 |
| Table 348 — Dimension | RELATION | 19 | 0 |
| Table 349 — Dimension Value | RELATION | 19 | 0 |
| Table 36 — Sales Header | RELATION | 2 | 0 |
| Table 37 — Sales Line | RELATION | 3 | 0 |
| Table 38 — Purchase Header | RELATION | 2 | 0 |
| Table 39 — Purchase Line | RELATION | 2 | 0 |
| Table 4 — Currency | RELATION | 5 | 0 |
| Table 413 — IC Partner | RELATION | 4 | 0 |
| Table 480 — Dimension Set Entry | RELATION | 5 | 0 |
| Table 5 — Finance Charge Terms | RELATION | 1 | 0 |
| Table 5050 — Contact | RELATION | 9 | 0 |
| Table 5068 — Salutation | RELATION | 1 | 0 |
| Table 5070 — Organizational Level | RELATION | 1 | 0 |
| Table 5071 — Campaign | RELATION | 2 | 0 |
| Table 5083 — Team | RELATION | 1 | 0 |
| Table 5090 — Sales Cycle | RELATION | 1 | 0 |
| Table 5091 — Sales Cycle Stage | RELATION | 1 | 0 |
| Table 5092 — Opportunity | RELATION | 2 | 0 |
| Table 5094 — Close Opportunity Code | RELATION | 1 | 0 |
| Table 5105 — Customer Template | RELATION | 2 | 0 |
| Table 5401 — Item Variant | RELATION | 4 | 0 |
| Table 5404 — Item Unit of Measure | RELATION | 4 | 0 |
| Table 560 — VAT Clause | RELATION | 1 | 0 |
| Table 5600 — Fixed Asset | RELATION | 2 | 0 |
| Table 5606 — FA Posting Group | RELATION | 1 | 0 |
| Table 5611 — Depreciation Book | RELATION | 2 | 0 |
| Table 5714 — Responsibility Center | RELATION | 3 | 0 |
| Table 5721 — Purchasing | RELATION | 1 | 0 |
| Table 5722 — Item Category | RELATION | 1 | 0 |
| Table 5723 — Product Group | RELATION | 2 | 0 |
| Table 5790 — Shipping Agent Services | RELATION | 3 | 0 |
| Table 5800 — Item Charge | RELATION | 2 | 0 |
| Table 5957 — Service Zone | RELATION | 1 | 0 |
| Table 6 — Customer Price Group | RELATION | 3 | 0 |
| Table 6635 — Return Reason | RELATION | 4 | 1 |
| Table 6660 — Return Receipt Header | RELATION | 1 | 0 |
| Table 7 — Standard Text | RELATION | 2 | 0 |
| Table 7302 — Bin Content | RELATION | 2 | 0 |
| Table 7307 — Put-away Template Header | RELATION | 1 | 0 |
| Table 7354 — Bin | RELATION | 13 | 0 |
| Table 7600 — Base Calendar | RELATION | 2 | 0 |
| Table 8 — Language | RELATION | 3 | 0 |
| Table 827 — DO Payment Credit Card | RELATION | 1 | 0 |
| Table 900 — Assembly Header | RELATION | 2 | 0 |
| Table 91 — User Setup | RELATION | 1 | 0 |
| Table 92 — Customer Posting Group | RELATION | 2 | 0 |
| Table 94 — Inventory Posting Group | RELATION | 2 | 0 |
| Table 172 — Standard Customer Sales Code | SOURCE | 1 | 0 |
| Table 311 — Sales & Receivables Setup | SOURCE | 1 | 0 |
| Table 36 — Sales Header | SOURCE | 4 | 0 |
| Table 37 — Sales Line | SOURCE | 9 | 1 |
| Table 38 — Purchase Header | SOURCE | 1 | 0 |
| Table 39 — Purchase Line | SOURCE | 1 | 0 |
| Table 454 — Approval Entry | SOURCE | 1 | 0 |
| Table 5740 — Transfer Header | SOURCE | 1 | 0 |
| Table 5741 — Transfer Line | SOURCE | 1 | 0 |
| Table 5765 — Warehouse Request | SOURCE | 1 | 0 |
| Table 5830 — Availability Calc. Overview | SOURCE | 1 | 0 |
| Table 5900 — Service Header | SOURCE | 1 | 0 |
| Table 5902 — Service Line | SOURCE | 1 | 0 |
| Table 81 — Gen. Journal Line | SOURCE | 2 | 0 |
| Table 900 — Assembly Header | SOURCE | 1 | 0 |
| Table 99000800 — Sales Planning Line | SOURCE | 1 | 0 |
| Table 17 — G/L Entry | VALIDATE | 2 | 1 |
| Table 18 — Customer | VALIDATE | 1 | 0 |
| Table 309 — No. Series Line | VALIDATE | 2 | 1 |
| Table 352 — Default Dimension | VALIDATE | 8 | 0 |
| Table 36 — Sales Header | VALIDATE | 97 | 1 |
| Table 37 — Sales Line | VALIDATE | 102 | 0 |
| Table 38 — Purchase Header | VALIDATE | 14 | 0 |
| Table 39 — Purchase Line | VALIDATE | 50 | 0 |
| Table 50004 — Proforma Inv. Line | VALIDATE | 28 | 1 |
| Table 5050 — Contact | VALIDATE | 1 | 0 |
| Table 5092 — Opportunity | VALIDATE | 1 | 0 |
| Table 5740 — Transfer Header | VALIDATE | 28 | 1 |
| Table 5741 — Transfer Line | VALIDATE | 2 | 1 |
| Table 5809 — Item Charge Assignment (Sales) | VALIDATE | 1 | 0 |
| Table 81 — Gen. Journal Line | VALIDATE | 1 | 0 |
| Table 900 — Assembly Header | VALIDATE | 14 | 0 |
| Table 901 — Assembly Line | VALIDATE | 13 | 0 |
| Table 99000754 — Work Center | VALIDATE | 1 | 0 |
| Table 1003 — Job Planning Line | VAR | 2 | 0 |
| Table 1022 — Job Planning Line Invoice | VAR | 1 | 0 |
| Table 1053 — Line Fee Note on Report Hist. | VAR | 1 | 0 |
| Table 110 — Sales Shipment Header | VAR | 16 | 1 |
| Table 1108 — Cost Accounting Setup | VAR | 2 | 0 |
| Table 111 — Sales Shipment Line | VAR | 22 | 0 |
| Table 112 — Sales Invoice Header | VAR | 27 | 1 |
| Table 113 — Sales Invoice Line | VAR | 12 | 0 |
| Table 114 — Sales Cr.Memo Header | VAR | 20 | 1 |
| Table 115 — Sales Cr.Memo Line | VAR | 11 | 0 |
| Table 120 — Purch. Rcpt. Header | VAR | 4 | 0 |
| Table 121 — Purch. Rcpt. Line | VAR | 6 | 0 |
| Table 122 — Purch. Inv. Header | VAR | 4 | 0 |
| Table 123 — Purch. Inv. Line | VAR | 3 | 0 |
| Table 1230 — SEPA Direct Debit Mandate | VAR | 2 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | VAR | 3 | 0 |
| Table 125 — Purch. Cr. Memo Line | VAR | 2 | 0 |
| Table 13 — Salesperson/Purchaser | VAR | 4 | 1 |
| Table 130 — Incoming Document | VAR | 2 | 0 |
| Table 14 — Location | VAR | 24 | 0 |
| Table 15 — G/L Account | VAR | 18 | 0 |
| Table 156 — Resource | VAR | 7 | 1 |
| Table 167 — Job | VAR | 3 | 0 |
| Table 17 — G/L Entry | VAR | 27 | 0 |
| Table 170 — Standard Sales Code | VAR | 5 | 0 |
| Table 171 — Standard Sales Line | VAR | 2 | 0 |
| Table 172 — Standard Customer Sales Code | VAR | 5 | 0 |
| Table 18 — Customer | VAR | 68 | 1 |
| Table 19 — Cust. Invoice Disc. | VAR | 1 | 0 |
| Table 200 — Work Type | VAR | 1 | 0 |
| Table 2000000068 — Record Link | VAR | 2 | 0 |
| Table 2000000110 — Active Session | VAR | 3 | 0 |
| Table 2000000120 — User | VAR | 2 | 0 |
| Table 202 — Resource Cost | VAR | 1 | 0 |
| Table 204 — Unit of Measure | VAR | 1 | 0 |
| Table 205 — Resource Unit of Measure | VAR | 1 | 0 |
| Table 206 — Res. Journal Template | VAR | 1 | 0 |
| Table 207 — Res. Journal Line | VAR | 3 | 0 |
| Table 209 — Job Journal Template | VAR | 1 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 28 | 0 |
| Table 210 — Job Journal Line | VAR | 2 | 0 |
| Table 222 — Ship-to Address | VAR | 3 | 0 |
| Table 225 — Post Code | VAR | 5 | 1 |
| Table 23 — Vendor | VAR | 14 | 0 |
| Table 230 — Source Code | VAR | 1 | 0 |
| Table 232 — Gen. Journal Batch | VAR | 1 | 0 |
| Table 233 — Item Journal Batch | VAR | 1 | 0 |
| Table 236 — Res. Journal Batch | VAR | 1 | 0 |
| Table 237 — Job Journal Batch | VAR | 1 | 0 |
| Table 242 — Source Code Setup | VAR | 6 | 0 |
| Table 246 — Requisition Line | VAR | 2 | 0 |
| Table 25 — Vendor Ledger Entry | VAR | 17 | 0 |
| Table 250 — Gen. Business Posting Group | VAR | 3 | 0 |
| Table 251 — Gen. Product Posting Group | VAR | 1 | 0 |
| Table 252 — General Posting Setup | VAR | 6 | 0 |
| Table 253 — G/L Entry - VAT Entry Link | VAR | 2 | 0 |
| Table 254 — VAT Entry | VAR | 23 | 0 |
| Table 255 — VAT Statement Template | VAR | 1 | 0 |
| Table 256 — VAT Statement Line | VAR | 2 | 0 |
| Table 257 — VAT Statement Name | VAR | 1 | 0 |
| Table 261 — Intrastat Jnl. Template | VAR | 1 | 0 |
| Table 263 — Intrastat Jnl. Line | VAR | 2 | 0 |
| Table 27 — Item | VAR | 46 | 1 |
| Table 270 — Bank Account | VAR | 4 | 0 |
| Table 271 — Bank Account Ledger Entry | VAR | 3 | 0 |
| Table 272 — Check Ledger Entry | VAR | 3 | 0 |
| Table 273 — Bank Acc. Reconciliation | VAR | 2 | 0 |
| Table 275 — Bank Account Statement | VAR | 1 | 0 |
| Table 277 — Bank Account Posting Group | VAR | 1 | 0 |
| Table 279 — Extended Text Header | VAR | 7 | 0 |
| Table 280 — Extended Text Line | VAR | 1 | 0 |
| Table 287 — Customer Bank Account | VAR | 2 | 0 |
| Table 289 — Payment Method | VAR | 3 | 0 |
| Table 290 — VAT Amount Line | VAR | 7 | 0 |
| Table 295 — Reminder Header | VAR | 1 | 0 |
| Table 296 — Reminder Line | VAR | 5 | 0 |
| Table 297 — Issued Reminder Header | VAR | 1 | 0 |
| Table 3 — Payment Terms | VAR | 7 | 0 |
| Table 30 — Item Translation | VAR | 1 | 0 |
| Table 302 — Finance Charge Memo Header | VAR | 1 | 0 |
| Table 303 — Finance Charge Memo Line | VAR | 5 | 0 |
| Table 304 — Issued Fin. Charge Memo Header | VAR | 1 | 0 |
| Table 308 — No. Series | VAR | 8 | 1 |
| Table 309 — No. Series Line | VAR | 9 | 1 |
| Table 310 — No. Series Relationship | VAR | 2 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 31 | 1 |
| Table 312 — Purchases & Payables Setup | VAR | 9 | 1 |
| Table 313 — Inventory Setup | VAR | 7 | 1 |
| Table 318 — Tax Area | VAR | 1 | 0 |
| Table 319 — Tax Area Line | VAR | 1 | 0 |
| Table 32 — Item Ledger Entry | VAR | 43 | 0 |
| Table 320 — Tax Jurisdiction | VAR | 8 | 0 |
| Table 322 — Tax Detail | VAR | 4 | 0 |
| Table 323 — VAT Business Posting Group | VAR | 3 | 1 |
| Table 325 — VAT Posting Setup | VAR | 18 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 16 | 1 |
| Table 336 — Tracking Specification | VAR | 15 | 0 |
| Table 337 — Reservation Entry | VAR | 18 | 0 |
| Table 339 — Item Application Entry | VAR | 3 | 0 |
| Table 349 — Dimension Value | VAR | 4 | 1 |
| Table 351 — Dimension Value Combination | VAR | 1 | 0 |
| Table 352 — Default Dimension | VAR | 5 | 0 |
| Table 36 — Sales Header | VAR | 258 | 1 |
| Table 37 — Sales Line | VAR | 349 | 1 |
| Table 377 — Object Translation | VAR | 1 | 0 |
| Table 379 — Detailed Cust. Ledg. Entry | VAR | 11 | 0 |
| Table 38 — Purchase Header | VAR | 94 | 1 |
| Table 380 — Detailed Vendor Ledg. Entry | VAR | 11 | 0 |
| Table 381 — VAT Registration No. Format | VAR | 2 | 0 |
| Table 382 — CV Ledger Entry Buffer | VAR | 50 | 0 |
| Table 383 — Detailed CV Ledg. Entry Buffer | VAR | 35 | 0 |
| Table 39 — Purchase Line | VAR | 71 | 1 |
| Table 4 — Currency | VAR | 30 | 0 |
| Table 409 — SMTP Mail Setup | VAR | 4 | 1 |
| Table 410 — IC G/L Account | VAR | 5 | 0 |
| Table 413 — IC Partner | VAR | 20 | 0 |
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
| Table 43 — Purch. Comment Line | VAR | 5 | 1 |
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
| Table 44 — Sales Comment Line | VAR | 11 | 1 |
| Table 440 — Handled IC Inbox Purch. Header | VAR | 3 | 0 |
| Table 441 — Handled IC Inbox Purch. Line | VAR | 3 | 0 |
| Table 442 — IC Document Dimension | VAR | 19 | 0 |
| Table 45 — G/L Register | VAR | 4 | 0 |
| Table 452 — Approval Setup | VAR | 19 | 0 |
| Table 453 — Approval Code | VAR | 3 | 0 |
| Table 454 — Approval Entry | VAR | 40 | 0 |
| Table 455 — Approval Comment Line | VAR | 8 | 0 |
| Table 456 — Posted Approval Entry | VAR | 2 | 0 |
| Table 457 — Posted Approval Comment Line | VAR | 2 | 0 |
| Table 458 — Overdue Notification Entry | VAR | 1 | 0 |
| Table 459 — Sales Prepayment % | VAR | 1 | 0 |
| Table 461 — Prepayment Inv. Line Buffer | VAR | 28 | 0 |
| Table 464 — Approval Templates | VAR | 15 | 0 |
| Table 465 — Additional Approvers | VAR | 1 | 0 |
| Table 472 — Job Queue Entry | VAR | 1 | 0 |
| Table 480 — Dimension Set Entry | VAR | 7 | 1 |
| Table 49 — Invoice Post. Buffer | VAR | 2 | 0 |
| Table 50 — Accounting Period | VAR | 4 | 0 |
| Table 50002 — Stamp Duty Setup | VAR | 1 | 1 |
| Table 50003 — Proforma Inv. Header | VAR | 9 | 1 |
| Table 50004 — Proforma Inv. Line | VAR | 6 | 1 |
| Table 50010 — External Document Line | VAR | 2 | 1 |
| Table 50016 — Sales Item Customer Register | VAR | 1 | 1 |
| Table 50022 — KPC Zone | VAR | 2 | 1 |
| Table 50027 — Gen. Jnl. Line Comment Line | VAR | 1 | 1 |
| Table 50028 — G/L Entry Comment Line | VAR | 1 | 1 |
| Table 50031 — Penerimaan Barang Header | VAR | 1 | 1 |
| Table 50063 — Setting Blocked Stocktake | VAR | 4 | 1 |
| Table 5050 — Contact | VAR | 26 | 0 |
| Table 5051 — Contact Alt. Address | VAR | 2 | 0 |
| Table 5052 — Contact Alt. Addr. Date Range | VAR | 3 | 0 |
| Table 5054 — Contact Business Relation | VAR | 17 | 0 |
| Table 5056 — Contact Mailing Group | VAR | 1 | 0 |
| Table 5058 — Contact Industry Group | VAR | 1 | 0 |
| Table 5060 — Contact Web Source | VAR | 1 | 0 |
| Table 5061 — Rlshp. Mgt. Comment Line | VAR | 1 | 0 |
| Table 5065 — Interaction Log Entry | VAR | 3 | 0 |
| Table 5067 — Contact Job Responsibility | VAR | 1 | 0 |
| Table 5069 — Salutation Formula | VAR | 1 | 0 |
| Table 5077 — Segment Line | VAR | 2 | 0 |
| Table 5079 — Marketing Setup | VAR | 2 | 0 |
| Table 5080 — To-do | VAR | 3 | 0 |
| Table 5089 — Contact Profile Answer | VAR | 1 | 0 |
| Table 5092 — Opportunity | VAR | 8 | 0 |
| Table 5093 — Opportunity Entry | VAR | 2 | 0 |
| Table 5100 — Communication Method | VAR | 3 | 0 |
| Table 5105 — Customer Template | VAR | 8 | 0 |
| Table 5107 — Sales Header Archive | VAR | 6 | 0 |
| Table 5108 — Sales Line Archive | VAR | 2 | 0 |
| Table 5109 — Purchase Header Archive | VAR | 5 | 0 |
| Table 5110 — Purchase Line Archive | VAR | 1 | 0 |
| Table 5125 — Purch. Comment Line Archive | VAR | 1 | 0 |
| Table 5126 — Sales Comment Line Archive | VAR | 2 | 0 |
| Table 5401 — Item Variant | VAR | 8 | 0 |
| Table 5402 — Unit of Measure Translation | VAR | 1 | 0 |
| Table 5404 — Item Unit of Measure | VAR | 1 | 0 |
| Table 5405 — Production Order | VAR | 1 | 0 |
| Table 5406 — Prod. Order Line | VAR | 1 | 0 |
| Table 5600 — Fixed Asset | VAR | 3 | 0 |
| Table 5603 — FA Setup | VAR | 1 | 0 |
| Table 5606 — FA Posting Group | VAR | 1 | 0 |
| Table 5611 — Depreciation Book | VAR | 1 | 0 |
| Table 5612 — FA Depreciation Book | VAR | 1 | 0 |
| Table 5619 — FA Journal Template | VAR | 1 | 0 |
| Table 5620 — FA Journal Batch | VAR | 1 | 0 |
| Table 5621 — FA Journal Line | VAR | 2 | 0 |
| Table 5633 — Insurance Journal Template | VAR | 1 | 0 |
| Table 5634 — Insurance Journal Batch | VAR | 1 | 0 |
| Table 5635 — Insurance Journal Line | VAR | 2 | 0 |
| Table 5637 — FA G/L Posting Buffer | VAR | 1 | 0 |
| Table 5700 — Stockkeeping Unit | VAR | 3 | 0 |
| Table 5714 — Responsibility Center | VAR | 4 | 1 |
| Table 5717 — Item Cross Reference | VAR | 11 | 0 |
| Table 5718 — Nonstock Item | VAR | 1 | 0 |
| Table 5721 — Purchasing | VAR | 1 | 0 |
| Table 5722 — Item Category | VAR | 1 | 0 |
| Table 5723 — Product Group | VAR | 1 | 1 |
| Table 5740 — Transfer Header | VAR | 10 | 1 |
| Table 5741 — Transfer Line | VAR | 5 | 1 |
| Table 5742 — Transfer Route | VAR | 1 | 0 |
| Table 5746 — Transfer Receipt Header | VAR | 2 | 1 |
| Table 5747 — Transfer Receipt Line | VAR | 1 | 1 |
| Table 5748 — Inventory Comment Line | VAR | 1 | 1 |
| Table 5765 — Warehouse Request | VAR | 14 | 0 |
| Table 5766 — Warehouse Activity Header | VAR | 6 | 0 |
| Table 5767 — Warehouse Activity Line | VAR | 11 | 0 |
| Table 5769 — Warehouse Setup | VAR | 5 | 1 |
| Table 5770 — Warehouse Comment Line | VAR | 2 | 1 |
| Table 5771 — Warehouse Source Filter | VAR | 1 | 0 |
| Table 5790 — Shipping Agent Services | VAR | 3 | 0 |
| Table 5800 — Item Charge | VAR | 2 | 0 |
| Table 5802 — Value Entry | VAR | 5 | 1 |
| Table 5805 — Item Charge Assignment (Purch) | VAR | 2 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | VAR | 16 | 0 |
| Table 5814 — Inventory Period | VAR | 2 | 0 |
| Table 5830 — Availability Calc. Overview | VAR | 6 | 0 |
| Table 5900 — Service Header | VAR | 7 | 0 |
| Table 5902 — Service Line | VAR | 8 | 0 |
| Table 5904 — Service Item Group | VAR | 1 | 0 |
| Table 5905 — Service Cost | VAR | 1 | 0 |
| Table 5911 — Service Mgt. Setup | VAR | 1 | 1 |
| Table 5940 — Service Item | VAR | 2 | 0 |
| Table 5941 — Service Item Component | VAR | 1 | 0 |
| Table 5964 — Service Contract Line | VAR | 5 | 0 |
| Table 5965 — Service Contract Header | VAR | 5 | 0 |
| Table 6502 — Item Tracking Code | VAR | 3 | 0 |
| Table 6507 — Item Entry Relation | VAR | 5 | 0 |
| Table 6508 — Value Entry Relation | VAR | 1 | 0 |
| Table 6635 — Return Reason | VAR | 1 | 0 |
| Table 6650 — Return Shipment Header | VAR | 3 | 0 |
| Table 6651 — Return Shipment Line | VAR | 5 | 0 |
| Table 6660 — Return Receipt Header | VAR | 10 | 0 |
| Table 6661 — Return Receipt Line | VAR | 10 | 0 |
| Table 7 — Standard Text | VAR | 2 | 0 |
| Table 7002 — Sales Price | VAR | 1 | 0 |
| Table 7004 — Sales Line Discount | VAR | 1 | 0 |
| Table 7030 — Campaign Target Group | VAR | 1 | 0 |
| Table 7300 — Zone | VAR | 1 | 0 |
| Table 7301 — Warehouse Employee | VAR | 3 | 1 |
| Table 7302 — Bin Content | VAR | 2 | 0 |
| Table 7309 — Warehouse Journal Template | VAR | 2 | 0 |
| Table 7310 — Warehouse Journal Batch | VAR | 1 | 0 |
| Table 7311 — Warehouse Journal Line | VAR | 4 | 0 |
| Table 7312 — Warehouse Entry | VAR | 5 | 0 |
| Table 7316 — Warehouse Receipt Header | VAR | 10 | 1 |
| Table 7317 — Warehouse Receipt Line | VAR | 4 | 1 |
| Table 7318 — Posted Whse. Receipt Header | VAR | 1 | 0 |
| Table 7319 — Posted Whse. Receipt Line | VAR | 1 | 0 |
| Table 7320 — Warehouse Shipment Header | VAR | 17 | 0 |
| Table 7321 — Warehouse Shipment Line | VAR | 13 | 0 |
| Table 7322 — Posted Whse. Shipment Header | VAR | 1 | 0 |
| Table 7323 — Posted Whse. Shipment Line | VAR | 1 | 0 |
| Table 7325 — Whse. Pick Request | VAR | 5 | 0 |
| Table 7326 — Whse. Worksheet Line | VAR | 1 | 0 |
| Table 7327 — Whse. Worksheet Name | VAR | 1 | 0 |
| Table 7354 — Bin | VAR | 3 | 0 |
| Table 7601 — Base Calendar Change | VAR | 2 | 1 |
| Table 7602 — Customized Calendar Change | VAR | 1 | 0 |
| Table 77 — Report Selections | VAR | 15 | 0 |
| Table 780 — Certificate of Supply | VAR | 1 | 0 |
| Table 79 — Company Information | VAR | 5 | 0 |
| Table 80 — Gen. Journal Template | VAR | 4 | 0 |
| Table 800 — Online Map Setup | VAR | 3 | 0 |
| Table 81 — Gen. Journal Line | VAR | 121 | 0 |
| Table 82 — Item Journal Template | VAR | 1 | 0 |
| Table 823 — Name/Value Buffer | VAR | 1 | 0 |
| Table 827 — DO Payment Credit Card | VAR | 3 | 0 |
| Table 829 — DO Payment Trans. Log Entry | VAR | 6 | 0 |
| Table 83 — Item Journal Line | VAR | 9 | 0 |
| Table 871 — Social Listening Search Topic | VAR | 1 | 0 |
| Table 90 — BOM Component | VAR | 4 | 0 |
| Table 900 — Assembly Header | VAR | 61 | 0 |
| Table 901 — Assembly Line | VAR | 39 | 0 |
| Table 904 — Assemble-to-Order Link | VAR | 16 | 0 |
| Table 905 — Assembly Setup | VAR | 2 | 0 |
| Table 906 — Assembly Comment Line | VAR | 2 | 0 |
| Table 91 — User Setup | VAR | 19 | 1 |
| Table 910 — Posted Assembly Header | VAR | 7 | 0 |
| Table 911 — Posted Assembly Line | VAR | 2 | 0 |
| Table 914 — Posted Assemble-to-Order Link | VAR | 4 | 0 |
| Table 92 — Customer Posting Group | VAR | 14 | 0 |
| Table 93 — Vendor Posting Group | VAR | 8 | 0 |
| Table 9500 — Email Item | VAR | 1 | 0 |
| Table 97 — Comment Line | VAR | 2 | 0 |
| Table 98 — General Ledger Setup | VAR | 13 | 0 |
| Table 99 — Item Vendor | VAR | 1 | 0 |
| Table 99000754 — Work Center | VAR | 1 | 0 |
| Table 99000800 — Sales Planning Line | VAR | 1 | 0 |
| Table 99008535 — TempBlob | VAR | 3 | 0 |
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
| Table 17 — G/L Entry | WRITE | 1 | 0 |
| Table 172 — Standard Customer Sales Code | WRITE | 1 | 0 |
| Table 18 — Customer | WRITE | 11 | 1 |
| Table 2000000068 — Record Link | WRITE | 1 | 0 |
| Table 21 — Cust. Ledger Entry | WRITE | 4 | 0 |
| Table 222 — Ship-to Address | WRITE | 1 | 0 |
| Table 23 — Vendor | WRITE | 2 | 0 |
| Table 246 — Requisition Line | WRITE | 2 | 0 |
| Table 25 — Vendor Ledger Entry | WRITE | 4 | 0 |
| Table 254 — VAT Entry | WRITE | 5 | 0 |
| Table 270 — Bank Account | WRITE | 1 | 0 |
| Table 271 — Bank Account Ledger Entry | WRITE | 1 | 0 |
| Table 272 — Check Ledger Entry | WRITE | 2 | 0 |
| Table 280 — Extended Text Line | WRITE | 2 | 0 |
| Table 287 — Customer Bank Account | WRITE | 1 | 0 |
| Table 290 — VAT Amount Line | WRITE | 9 | 0 |
| Table 296 — Reminder Line | WRITE | 2 | 0 |
| Table 303 — Finance Charge Memo Line | WRITE | 2 | 0 |
| Table 309 — No. Series Line | WRITE | 3 | 1 |
| Table 32 — Item Ledger Entry | WRITE | 2 | 0 |
| Table 330 — Currency Exchange Rate | WRITE | 1 | 0 |
| Table 336 — Tracking Specification | WRITE | 5 | 0 |
| Table 337 — Reservation Entry | WRITE | 10 | 0 |
| Table 352 — Default Dimension | WRITE | 7 | 1 |
| Table 36 — Sales Header | WRITE | 55 | 1 |
| Table 37 — Sales Line | WRITE | 63 | 1 |
| Table 379 — Detailed Cust. Ledg. Entry | WRITE | 1 | 0 |
| Table 38 — Purchase Header | WRITE | 9 | 0 |
| Table 380 — Detailed Vendor Ledg. Entry | WRITE | 1 | 0 |
| Table 383 — Detailed CV Ledg. Entry Buffer | WRITE | 2 | 0 |
| Table 39 — Purchase Line | WRITE | 19 | 0 |
| Table 413 — IC Partner | WRITE | 2 | 0 |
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
| Table 44 — Sales Comment Line | WRITE | 8 | 0 |
| Table 440 — Handled IC Inbox Purch. Header | WRITE | 3 | 0 |
| Table 441 — Handled IC Inbox Purch. Line | WRITE | 3 | 0 |
| Table 442 — IC Document Dimension | WRITE | 10 | 0 |
| Table 45 — G/L Register | WRITE | 2 | 0 |
| Table 453 — Approval Code | WRITE | 1 | 0 |
| Table 454 — Approval Entry | WRITE | 9 | 0 |
| Table 455 — Approval Comment Line | WRITE | 2 | 0 |
| Table 456 — Posted Approval Entry | WRITE | 2 | 0 |
| Table 457 — Posted Approval Comment Line | WRITE | 2 | 0 |
| Table 458 — Overdue Notification Entry | WRITE | 1 | 0 |
| Table 459 — Sales Prepayment % | WRITE | 1 | 0 |
| Table 461 — Prepayment Inv. Line Buffer | WRITE | 4 | 0 |
| Table 464 — Approval Templates | WRITE | 14 | 0 |
| Table 480 — Dimension Set Entry | WRITE | 3 | 0 |
| Table 50003 — Proforma Inv. Header | WRITE | 2 | 1 |
| Table 50004 — Proforma Inv. Line | WRITE | 2 | 1 |
| Table 50010 — External Document Line | WRITE | 2 | 1 |
| Table 50016 — Sales Item Customer Register | WRITE | 2 | 1 |
| Table 50027 — Gen. Jnl. Line Comment Line | WRITE | 1 | 1 |
| Table 50028 — G/L Entry Comment Line | WRITE | 1 | 1 |
| Table 5050 — Contact | WRITE | 2 | 0 |
| Table 5051 — Contact Alt. Address | WRITE | 1 | 0 |
| Table 5052 — Contact Alt. Addr. Date Range | WRITE | 1 | 0 |
| Table 5054 — Contact Business Relation | WRITE | 4 | 0 |
| Table 5056 — Contact Mailing Group | WRITE | 1 | 0 |
| Table 5058 — Contact Industry Group | WRITE | 1 | 0 |
| Table 5060 — Contact Web Source | WRITE | 1 | 0 |
| Table 5061 — Rlshp. Mgt. Comment Line | WRITE | 1 | 0 |
| Table 5065 — Interaction Log Entry | WRITE | 4 | 0 |
| Table 5067 — Contact Job Responsibility | WRITE | 1 | 0 |
| Table 5080 — To-do | WRITE | 4 | 0 |
| Table 5089 — Contact Profile Answer | WRITE | 1 | 0 |
| Table 5092 — Opportunity | WRITE | 8 | 0 |
| Table 5093 — Opportunity Entry | WRITE | 3 | 0 |
| Table 5100 — Communication Method | WRITE | 1 | 0 |
| Table 5107 — Sales Header Archive | WRITE | 1 | 0 |
| Table 5109 — Purchase Header Archive | WRITE | 1 | 0 |
| Table 5125 — Purch. Comment Line Archive | WRITE | 1 | 0 |
| Table 5126 — Sales Comment Line Archive | WRITE | 1 | 0 |
| Table 5637 — FA G/L Posting Buffer | WRITE | 1 | 0 |
| Table 5717 — Item Cross Reference | WRITE | 1 | 0 |
| Table 5740 — Transfer Header | WRITE | 3 | 1 |
| Table 5741 — Transfer Line | WRITE | 3 | 1 |
| Table 5742 — Transfer Route | WRITE | 2 | 0 |
| Table 5765 — Warehouse Request | WRITE | 11 | 0 |
| Table 5770 — Warehouse Comment Line | WRITE | 4 | 1 |
| Table 5809 — Item Charge Assignment (Sales) | WRITE | 12 | 0 |
| Table 5830 — Availability Calc. Overview | WRITE | 3 | 0 |
| Table 5902 — Service Line | WRITE | 2 | 0 |
| Table 5940 — Service Item | WRITE | 1 | 0 |
| Table 5941 — Service Item Component | WRITE | 1 | 0 |
| Table 5964 — Service Contract Line | WRITE | 1 | 0 |
| Table 5965 — Service Contract Header | WRITE | 2 | 0 |
| Table 6507 — Item Entry Relation | WRITE | 3 | 0 |
| Table 6508 — Value Entry Relation | WRITE | 1 | 0 |
| Table 6660 — Return Receipt Header | WRITE | 2 | 0 |
| Table 6661 — Return Receipt Line | WRITE | 3 | 0 |
| Table 7002 — Sales Price | WRITE | 1 | 0 |
| Table 7004 — Sales Line Discount | WRITE | 1 | 0 |
| Table 7300 — Zone | WRITE | 1 | 0 |
| Table 7301 — Warehouse Employee | WRITE | 1 | 0 |
| Table 7302 — Bin Content | WRITE | 1 | 0 |
| Table 7316 — Warehouse Receipt Header | WRITE | 4 | 1 |
| Table 7320 — Warehouse Shipment Header | WRITE | 7 | 1 |
| Table 7325 — Whse. Pick Request | WRITE | 8 | 0 |
| Table 7354 — Bin | WRITE | 1 | 0 |
| Table 823 — Name/Value Buffer | WRITE | 2 | 0 |
| Table 871 — Social Listening Search Topic | WRITE | 1 | 0 |
| Table 900 — Assembly Header | WRITE | 10 | 0 |
| Table 901 — Assembly Line | WRITE | 6 | 0 |
| Table 904 — Assemble-to-Order Link | WRITE | 3 | 0 |
| Table 906 — Assembly Comment Line | WRITE | 1 | 0 |
| Table 914 — Posted Assemble-to-Order Link | WRITE | 1 | 0 |
| Table 97 — Comment Line | WRITE | 2 | 0 |
| Table 98 — General Ledger Setup | WRITE | 5 | 0 |
| Table 99000754 — Work Center | WRITE | 1 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 1400.ForceShowNoSeriesForDocNo | STANDARD_UNCHANGED | Codeunit 396.GetNextNo3 | MODIFIED_STANDARD |
| Codeunit 228.PrintSalesHeader | MODIFIED_STANDARD | Codeunit 228.PrintReport | CHANGED |
| Codeunit 229.DoPrintSalesHeader | CHANGED | Codeunit 229.SaveSalesHeaderReportAsPdf | MODIFIED_STANDARD |
| Codeunit 229.DoPrintSalesHeader | CHANGED | Codeunit 260.EmailFileFromSalesHeader | STANDARD_UNCHANGED |
| Codeunit 229.EmailSalesHeader | MODIFIED_STANDARD | Codeunit 229.DoPrintSalesHeader | CHANGED |
| Codeunit 229.SaveSalesHeaderReportAsPdf | MODIFIED_STANDARD | Codeunit 419.ServerTempFileName | STANDARD_UNCHANGED |
| Codeunit 396.GetNextNo | CHANGED | Codeunit 396.GetNextNo3 | MODIFIED_STANDARD |
| Codeunit 400.CheckValidEmailAddresses | MODIFIED_STANDARD | Codeunit 9520.CheckValidEmailAddresses | STANDARD_UNCHANGED |
| Codeunit 400.CreateMessage | CHANGED | Codeunit 397.FormatTextForHtml | STANDARD_UNCHANGED |
| Codeunit 400.CreateMessage | CHANGED | Codeunit 400.CheckValidEmailAddresses | MODIFIED_STANDARD |
| Codeunit 400.Send | CHANGED | Codeunit 400.TrySend | MODIFIED_STANDARD |
| Codeunit 414.PerformManualRelease | CHANGED | Codeunit 414.CheckSO | ADDED |
| Codeunit 414.PerformManualRelease | CHANGED | Codeunit 414.TestApprovalLimit | MODIFIED_STANDARD |
| Codeunit 414.PerformManualRelease | CHANGED | Codeunit 439.TestSalesPayment | MODIFIED_STANDARD |
| Codeunit 414.PerformManualRelease | CHANGED | Codeunit 439.TestSalesPrepayment | MODIFIED_STANDARD |
| Codeunit 414.PerformManualReopen | MODIFIED_STANDARD | Codeunit 414.Reopen | CHANGED |
| Codeunit 414.PerformManualReopen | MODIFIED_STANDARD | Codeunit 439.CheckApprSalesDocument | CHANGED |
| Codeunit 414.Reopen | CHANGED | Codeunit 414.ReopenATOs | MODIFIED_STANDARD |
| Codeunit 414.Reopen | CHANGED | Codeunit 5771.Reopen | STANDARD_UNCHANGED |
| Codeunit 414.ReopenATOs | MODIFIED_STANDARD | Codeunit 903.Reopen | STANDARD_UNCHANGED |
| Codeunit 427.CreateOutboxSalesDocTrans | STANDARD_UNCHANGED | Codeunit 408.CopyDocDimtoICDocDim | MODIFIED_STANDARD |
| Codeunit 439.ApproveApprovalRequest | MODIFIED_STANDARD | Codeunit 440.SendPurchaseApprovalsMail | STANDARD_UNCHANGED |
| Codeunit 439.ApproveApprovalRequest | MODIFIED_STANDARD | Codeunit 440.SendSalesApprovalsMail | STANDARD_UNCHANGED |
| Codeunit 439.CancelSalesApprovalRequest | MODIFIED_STANDARD | Codeunit 440.SendMail | STANDARD_UNCHANGED |
| Codeunit 439.CancelSalesApprovalRequest | MODIFIED_STANDARD | Codeunit 440.SendSalesCancellationsMail | STANDARD_UNCHANGED |
| Codeunit 439.FinishApprovalEntrySales | MODIFIED_STANDARD | Codeunit 440.SendSalesApprovalsMail | STANDARD_UNCHANGED |
| Codeunit 439.PrePostApprovalCheckPurch | MODIFIED_STANDARD | Codeunit 439.CheckApprPurchaseDocument | CHANGED |
| Codeunit 439.PrePostApprovalCheckSales | MODIFIED_STANDARD | Codeunit 439.CheckApprSalesDocument | CHANGED |
| Codeunit 439.SendSalesApprovalRequest | CHANGED | Codeunit 439.FindApproverSales | MODIFIED_STANDARD |
| Codeunit 439.SendSalesApprovalRequest | CHANGED | Codeunit 439.FinishApprovalEntrySales | MODIFIED_STANDARD |
| Codeunit 439.SendSalesApprovalRequest | CHANGED | Codeunit 439.TestSalesPayment | MODIFIED_STANDARD |
| Codeunit 439.SendSalesApprovalRequest | CHANGED | Codeunit 439.TestSalesPrepayment | MODIFIED_STANDARD |
| Codeunit 439.SendSalesApprovalRequest | CHANGED | Codeunit 439.TestSetup | MODIFIED_STANDARD |
| Codeunit 440.SendMail | STANDARD_UNCHANGED | Codeunit 400.Send | CHANGED |
| Codeunit 440.SendPurchaseApprovalsMail | STANDARD_UNCHANGED | Codeunit 400.AppendBody | MODIFIED_STANDARD |
| Codeunit 440.SendPurchaseApprovalsMail | STANDARD_UNCHANGED | Codeunit 400.CreateMessage | CHANGED |
| Codeunit 440.SendPurchaseApprovalsMail | STANDARD_UNCHANGED | Codeunit 400.Send | CHANGED |
| Codeunit 440.SendSalesApprovalsMail | STANDARD_UNCHANGED | Codeunit 400.AppendBody | MODIFIED_STANDARD |
| Codeunit 440.SendSalesApprovalsMail | STANDARD_UNCHANGED | Codeunit 400.CreateMessage | CHANGED |
| Codeunit 440.SendSalesApprovalsMail | STANDARD_UNCHANGED | Codeunit 400.Send | CHANGED |
| Codeunit 440.SendSalesCancellationsMail | STANDARD_UNCHANGED | Codeunit 400.AddCC | MODIFIED_STANDARD |
| Codeunit 440.SendSalesCancellationsMail | STANDARD_UNCHANGED | Codeunit 400.AppendBody | MODIFIED_STANDARD |
| Codeunit 440.SendSalesCancellationsMail | STANDARD_UNCHANGED | Codeunit 400.CreateMessage | CHANGED |
| Codeunit 442.Code | STANDARD_UNCHANGED | Codeunit 12.RunWithCheck | MODIFIED_STANDARD |
| Codeunit 442.Code | STANDARD_UNCHANGED | Codeunit 396.GetNextNo | CHANGED |
| Codeunit 442.Code | STANDARD_UNCHANGED | Table 18.CheckBlockedCustOnDocs | MODIFIED_STANDARD |
| Codeunit 442.RunGenJnlPostLine | STANDARD_UNCHANGED | Codeunit 12.RunWithCheck | MODIFIED_STANDARD |
| Codeunit 442.UpdateSalesDocument | STANDARD_UNCHANGED | Table 37.CalcPrepaymentToDeduct | MODIFIED_STANDARD |
| Codeunit 5700.GetUserKpcStatus | ADDED | Codeunit 5700.GetSalesFilter | MODIFIED_STANDARD |
| Codeunit 5752.CreateFromSalesOrder | CHANGED | Codeunit 50107.BlockStocktakeSalesHeader | CUSTOM |
| Codeunit 5752.CreateFromSalesOrder | CHANGED | Codeunit 5752.CheckSalesHeader | MODIFIED_STANDARD |
| Codeunit 5752.CreateFromSalesOrder | CHANGED | Codeunit 5752.GetRequireShipRqst | MODIFIED_STANDARD |
| Codeunit 5752.OpenWarehouseShipmentPage | CHANGED | Codeunit 7310.Release | MODIFIED_STANDARD |
| Codeunit 5752.OpenWarehouseShipmentPage | CHANGED | Report 5753.GetLastShptHeader | MODIFIED_STANDARD |
| Codeunit 7310.CreateWhsePickRqst | CHANGED | Table 14.RequirePicking | MODIFIED_STANDARD |
| Codeunit 7310.Release | MODIFIED_STANDARD | Codeunit 7310.CreateWhsePickRqst | CHANGED |
| Codeunit 7310.Release | MODIFIED_STANDARD | Table 901.CalcQtyToPickBase | STANDARD_UNCHANGED |
| Codeunit 7310.Release | MODIFIED_STANDARD | Table 904.AsmExistsForWhseShptLine | STANDARD_UNCHANGED |
| Codeunit 80.CreatePrepaymentLines | CHANGED | Codeunit 378.PrepmtGetAnyExtText | STANDARD_UNCHANGED |
| Codeunit 80.GetSalesLines | MODIFIED_STANDARD | Codeunit 80.CreatePrepaymentLines | CHANGED |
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
| Table 172.ApplyStdCodesToSalesLines | STANDARD_UNCHANGED | Table 37.AutoAsmToOrder | MODIFIED_STANDARD |
| Table 172.CombineDimensions | STANDARD_UNCHANGED | Codeunit 408.GetCombinedDimensionSetID | MODIFIED_STANDARD |
| Table 36.CheckCustomerCreated | MODIFIED_STANDARD | Table 5050.CreateCustomer | STANDARD_UNCHANGED |
| Table 37.AsmToOrderExists | MODIFIED_STANDARD | Table 904.AsmExistsForSalesLine | STANDARD_UNCHANGED |
| Table 37.AutoAsmToOrder | MODIFIED_STANDARD | Table 904.UpdateAsmFromSalesLine | STANDARD_UNCHANGED |
| Table 904.UpdateAsmFromSalesLine | STANDARD_UNCHANGED | Table 37.IsAsmToOrderAllowed | MODIFIED_STANDARD |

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
