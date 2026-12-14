# NAV Business Process: Codeunit 7010

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 7010`
- Maximum call depth: `5`
- Procedures discovered: `31`
- CALL edges: `71`
- Procedures with condition analysis: `31`
- Table metadata loaded: `18`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 31 |
| Call edges | 71 |
| Tables referenced | 18 |
| Unresolved call targets | 0 |
| Table usage DELETEALL | 2 |
| Table usage INSERT | 2 |
| Table usage READ | 25 |
| Table usage RELATION | 2 |
| Table usage VAR | 44 |
| Table usage WRITE | 4 |
| Source effect error | 8 |
| Source effect exit | 15 |
| Source effect object_run | 2 |
| Source effect record_filter | 2 |
| Source effect record_lookup | 24 |
| Source effect record_validation | 2 |
| Source effect record_write | 4 |

## 3. Procedure call paths

### Codeunit 7010.CalcBestDirectUnitCost

- Depth: 0
- Call path: Codeunit 7010.CalcBestDirectUnitCost
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7010.CalcBestLineDisc

- Depth: 0
- Call path: Codeunit 7010.CalcBestLineDisc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7010.CalcLineAmount

- Depth: 0
- Call path: Codeunit 7010.CalcLineAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:402-403` — `WITH PurchPrice DO
        EXIT("Direct Unit Cost" * (1 - LineDiscPerCent / 100));`

---

### Codeunit 7010.ConvertPriceLCYToFCY

- Depth: 0
- Call path: Codeunit 7010.ConvertPriceLCYToFCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7010.ConvertPriceToUoM

- Depth: 0
- Call path: Codeunit 7010.ConvertPriceToUoM
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7010.ConvertPriceToVAT

- Depth: 0
- Call path: Codeunit 7010.ConvertPriceToVAT
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 325 | READ | 1 |

---

### Codeunit 7010.FindItemJnlLinePrice

- Depth: 0
- Call path: Codeunit 7010.FindItemJnlLinePrice
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |
| Table 5700 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:86` — `Item.GET("Item No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:87` — `PriceInSKU := SKU.GET("Location Code","Item No.","Variant Code");`

---

### Codeunit 7010.FindJobJnlLinePrice

- Depth: 0
- Call path: Codeunit 7010.FindJobJnlLinePrice
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 167 | READ | 1 |
| Table 27 | READ | 1 |
| Table 5700 | READ | 1 |
| Table 98 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — CASE (Type) = Type::Item (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:514` — `Item.GET("No.");`
- **record_lookup** — CASE (Type) = Type::Item (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:515` — `PriceInSKU := SKU.GET('',"No.","Variant Code");`
- **record_lookup** — CASE (Type) = Type::Item (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:516` — `JTHeader.GET("Job No.");`
- **record_lookup** — CASE (Type) = Type::Item (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:521` — `GLSetup.GET;`

---

### Codeunit 7010.FindJobPlanningLinePrice

- Depth: 0
- Call path: Codeunit 7010.FindJobPlanningLinePrice
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 167 | READ | 1 |
| Table 27 | READ | 1 |
| Table 5700 | READ | 1 |
| Table 98 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — CASE (Type) = Type::Item (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:465` — `Item.GET("No.");`
- **record_lookup** — CASE (Type) = Type::Item (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:466` — `PriceInSKU := SKU.GET('',"No.","Variant Code");`
- **record_lookup** — CASE (Type) = Type::Item (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:467` — `JTHeader.GET("Job No.");`
- **record_lookup** — CASE (Type) = Type::Item (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:472` — `GLSetup.GET;`

---

### Codeunit 7010.FindPurchLineDisc

- Depth: 0
- Call path: Codeunit 7010.FindPurchLineDisc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7014 | DELETEALL | 1 |
| Table 7014 | INSERT | 1 |
| Table 7014 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:313` — `ToPurchLineDisc.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:314` — `ToPurchLineDisc.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:320` — `ToPurchLineDisc.INSERT;`

---

### Codeunit 7010.FindPurchLineLineDisc

- Depth: 0
- Call path: Codeunit 7010.FindPurchLineLineDisc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7010.FindPurchLinePrice

- Depth: 0
- Call path: Codeunit 7010.FindPurchLinePrice
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 23 | READ | 1 |
| Table 27 | READ | 1 |
| Table 5700 | READ | 1 |

**Source-level effects by branch**

- **record_validation** — IF (PricesInCurrency) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:54` — `PurchHeader.TESTFIELD("Currency Factor");`
- **record_lookup** — CASE (Type) = Type::Item (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:59` — `Item.GET("No.");`
- **record_lookup** — CASE (Type) = Type::Item (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:60` — `Vend.GET("Pay-to Vendor No.");`
- **record_lookup** — CASE (Type) = Type::Item (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:61` — `PriceInSKU := SKU.GET("Location Code","No.","Variant Code");`

---

### Codeunit 7010.FindPurchPrice

- Depth: 0
- Call path: Codeunit 7010.FindPurchPrice
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7012 | DELETEALL | 1 |
| Table 7012 | INSERT | 1 |
| Table 7012 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:286` — `ToPurchPrice.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:287` — `ToPurchPrice.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:292` — `ToPurchPrice.INSERT;`

---

### Codeunit 7010.FindReqLineDisc

- Depth: 0
- Call path: Codeunit 7010.FindReqLineDisc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7010.FindReqLinePrice

- Depth: 0
- Call path: Codeunit 7010.FindReqLinePrice
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 23 | READ | 2 |
| Table 27 | READ | 1 |
| Table 5700 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:106-109` — `WITH ReqLine DO
        IF Type = Type::Item THEN BEGIN
          IF NOT Vend.GET("Vendor No.") THEN
            Vend.INIT`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:127` — `Item.GET("No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:128` — `PriceInSKU := SKU.GET("Location Code","No.","Variant Code");`

---

### Codeunit 7010.FindStdItemJnlLinePrice

- Depth: 0
- Call path: Codeunit 7010.FindStdItemJnlLinePrice
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |
| Table 5700 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:168` — `Item.GET("Item No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:169` — `PriceInSKU := SKU.GET("Location Code","Item No.","Variant Code");`

---

### Codeunit 7010.GetPurchLineLineDisc

- Depth: 0
- Call path: Codeunit 7010.GetPurchLineLineDisc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Source-level effects by branch**

- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:611-614` — `WITH PurchLine DO
        IF PAGE.RUNMODAL(PAGE::"Get Purchase Line Disc.",TempPurchLineDisc) = ACTION::LookupOK THEN
          BEGIN
          SetCurrency(PurchHeader."Currency Code",0,0D);`
- **error** — IF (NOT IsInMinQty(TempPurchLineDisc."Unit of Measure Code",TempPurchLineDisc."Minimum Quantity")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:619-622` — `ERROR(
              Text000,FIELDCAPTION(Quantity),
              TempPurchLineDisc.FIELDCAPTION("Minimum Quantity"),
              TempPurchLineDisc.TABLECAPTION);`
- **error** — IF (NOT (TempPurchLineDisc."Currency Code" IN ["Currency Code",''])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:624-628` — `ERROR(
              Text001,
              FIELDCAPTION("Currency Code"),
              TABLECAPTION,
              TempPurchLineDisc.TABLECAPTION);`
- **error** — IF (NOT (TempPurchLineDisc."Unit of Measure Code" IN ["Unit of Measure Code",''])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:630-634` — `ERROR(
              Text001,
              FIELDCAPTION("Unit of Measure Code"),
              TABLECAPTION,
              TempPurchLineDisc.TABLECAPTION);`
- **error** — IF (TempPurchLineDisc."Starting Date" > PurchHeaderStartDate(PurchHeader,DateCaption)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:636-640` — `ERROR(
              Text000,
              DateCaption,
              TempPurchLineDisc.FIELDCAPTION("Starting Date"),
              TempPurchLineDisc.TABLECAPTION);`

---

### Codeunit 7010.GetPurchLinePrice

- Depth: 0
- Call path: Codeunit 7010.GetPurchLinePrice
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Source-level effects by branch**

- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:565-567` — `WITH PurchLine DO
        IF PAGE.RUNMODAL(PAGE::"Get Purchase Price",TempPurchPrice) = ACTION::LookupOK THEN BEGIN
          SetVAT(PurchHeader."Prices Including VAT","VAT %","VAT Bus. Posting Group");`
- **error** — IF (NOT IsInMinQty(TempPurchPrice."Unit of Measure Code",TempPurchPrice."Minimum Quantity")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:573-577` — `ERROR(
              Text000,
              FIELDCAPTION(Quantity),
              TempPurchPrice.FIELDCAPTION("Minimum Quantity"),
              TempPurchPrice.TABLECAPTION);`
- **error** — IF (NOT (TempPurchPrice."Currency Code" IN ["Currency Code",''])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:579-583` — `ERROR(
              Text001,
              FIELDCAPTION("Currency Code"),
              TABLECAPTION,
              TempPurchPrice.TABLECAPTION);`
- **error** — IF (NOT (TempPurchPrice."Unit of Measure Code" IN ["Unit of Measure Code",''])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:585-589` — `ERROR(
              Text001,
              FIELDCAPTION("Unit of Measure Code"),
              TABLECAPTION,
              TempPurchPrice.TABLECAPTION);`
- **error** — IF (TempPurchPrice."Starting Date" > PurchHeaderStartDate(PurchHeader,DateCaption)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:591-595` — `ERROR(
              Text000,
              DateCaption,
              TempPurchPrice.FIELDCAPTION("Starting Date"),
              TempPurchPrice.TABLECAPTION);`

---

### Codeunit 7010.IsInMinQty

- Depth: 0
- Call path: Codeunit 7010.IsInMinQty
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (UnitofMeasureCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:359` — `EXIT(MinQty <= QtyPerUOM * Qty);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:360` — `EXIT(MinQty <= Qty);`

---

### Codeunit 7010.NoOfPurchLineLineDisc

- Depth: 0
- Call path: Codeunit 7010.NoOfPurchLineLineDisc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (PurchLineLineDiscExists(PurchHeader,PurchLine,ShowAll)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:558` — `EXIT(TempPurchLineDisc.COUNT);`

---

### Codeunit 7010.NoOfPurchLinePrice

- Depth: 0
- Call path: Codeunit 7010.NoOfPurchLinePrice
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (PurchLinePriceExists(PurchHeader,PurchLine,ShowAll)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:552` — `EXIT(TempPurchPrice.COUNT);`

---

### Codeunit 7010.PurchHeaderExchDate

- Depth: 0
- Call path: Codeunit 7010.PurchHeaderExchDate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:432-434` — `WITH PurchHeader DO BEGIN
        IF "Posting Date" <> 0D THEN
          EXIT("Posting Date");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:435` — `EXIT(WORKDATE);`

---

### Codeunit 7010.PurchHeaderStartDate

- Depth: 0
- Call path: Codeunit 7010.PurchHeaderStartDate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:444` — `EXIT("Posting Date")`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:447` — `EXIT("Order Date");`

---

### Codeunit 7010.PurchLineLineDiscExists

- Depth: 0
- Call path: Codeunit 7010.PurchLineLineDiscExists
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:420-424` — `WITH PurchLine DO
        IF (Type = Type::Item) AND Item.GET("No.") THEN BEGIN
          FindPurchLineDisc(
            TempPurchLineDisc,"Pay-to Vendor No.","No.","Variant Code","Unit of Measure Code",
            PurchHeader."Currency Code",PurchHeaderStartDate(PurchHeader,DateCaption),ShowAll);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:425` — `EXIT(TempPurchLineDisc.FIND('-'));`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:425` — `EXIT(TempPurchLineDisc.FIND('-'));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:427` — `EXIT(FALSE);`

---

### Codeunit 7010.PurchLinePriceExists

- Depth: 0
- Call path: Codeunit 7010.PurchLinePriceExists
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:408-412` — `WITH PurchLine DO
        IF (Type = Type::Item) AND Item.GET("No.") THEN BEGIN
          FindPurchPrice(
            TempPurchPrice,"Pay-to Vendor No.","No.","Variant Code","Unit of Measure Code",
            PurchHeader."Currency Code",PurchHeaderStartDate(PurchHeader,DateCaption),ShowAll);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:413` — `EXIT(TempPurchPrice.FIND('-'));`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:413` — `EXIT(TempPurchPrice.FIND('-'));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:415` — `EXIT(FALSE);`

---

### Codeunit 7010.SetCurrency

- Depth: 0
- Call path: Codeunit 7010.SetCurrency
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 4 | READ | 1 |
| Table 98 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (PricesInCurrency) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:330` — `Currency.GET(CurrencyCode2);`
- **record_validation** — IF (PricesInCurrency) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:331` — `Currency.TESTFIELD("Unit-Amount Rounding Precision");`
- **record_lookup** — IF (PricesInCurrency) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7010.txt:335` — `GLSetup.GET;`

---

### Codeunit 7010.SetLineDisc

- Depth: 0
- Call path: Codeunit 7010.SetLineDisc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7010.SetUoM

- Depth: 0
- Call path: Codeunit 7010.SetUoM
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7010.SetVAT

- Depth: 0
- Call path: Codeunit 7010.SetVAT
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 330.ExchangeAmtLCYToFCY

- Depth: 1
- Call path: Codeunit 7010.ConvertPriceLCYToFCY → Table 330.ExchangeAmtLCYToFCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (CurrencyCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table330.txt:137` — `EXIT(Amount);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table330.txt:178` — `EXIT(Amount);`

---

### Table 330.FindCurrency

- Depth: 2
- Call path: Codeunit 7010.ConvertPriceLCYToFCY → Table 330.ExchangeAmtLCYToFCY → Table 330.FindCurrency
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

## 4. Condition-to-data lineage

### Codeunit 7010.CalcBestDirectUnitCost

IF condition: FoundPurchPrice
- Source: Codeunit7010.txt:209
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FoundPurchPrice
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TRUE
- Source: Codeunit7010.txt:218
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (BestPurchPrice."Direct Unit Cost" = 0) OR                      (CalcLineAmount(BestPurchPrice) > CalcLineAmount(PurchPrice))
- Source: Codeunit7010.txt:224
- Table field references:
  - BestPurchPrice -> Table 7012 (Purchase Price).Direct Unit Cost [Field 5, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FoundPurchPrice) = False -> CASE TRUE IN (((BestPurchPrice."Currency Code" = '') OR ("Currency Code" <> '')) AND                 ((B…
    - Unresolved incoming values: BestPurchPrice."Direct Unit Cost", BestPurchPrice, PurchPrice
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BestPurchPrice."Direct Unit Cost" = 0
- Source: Codeunit7010.txt:234
- Table field references:
  - BestPurchPrice -> Table 7012 (Purchase Price).Direct Unit Cost [Field 5, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FoundPurchPrice) = True -> CASE TRUE IN (((BestPurchPrice."Currency Code" = '') AND ("Currency Code" <> '')) OR                 ((B…
    - Unresolved incoming values: BestPurchPrice."Direct Unit Cost"
  - Incoming path 2: IF (FoundPurchPrice) = True -> CASE TRUE IN (((BestPurchPrice."Currency Code" = '') OR ("Currency Code" <> '')) AND                 ((B… -> IF ((BestPurchPrice."Direct Unit Cost" = 0) OR                      (CalcLineAmount(BestPurchPrice) > C…) = True
    - Unresolved incoming values: BestPurchPrice."Direct Unit Cost"
  - Incoming path 3: IF (FoundPurchPrice) = True -> CASE TRUE IN (((BestPurchPrice."Currency Code" = '') OR ("Currency Code" <> '')) AND                 ((B… -> IF ((BestPurchPrice."Direct Unit Cost" = 0) OR                      (CalcLineAmount(BestPurchPrice) > C…) = False
    - Unresolved incoming values: BestPurchPrice."Direct Unit Cost"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PriceInSKU
- Source: Codeunit7010.txt:236
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FoundPurchPrice) = True -> CASE TRUE IN (((BestPurchPrice."Currency Code" = '') AND ("Currency Code" <> '')) OR                 ((B… -> IF (BestPurchPrice."Direct Unit Cost" = 0) = True
    - PriceInSKU := PriceInSKU AND (SKU."Last Direct Cost" <> 0) (source line 235)
      - Depends on PriceInSKU assigned PriceInSKU AND (SKU."Last Direct Cost" <> 0) at line 235
      - Upstream SKU."Last Direct Cost" has no tracked assignment on this path
  - Incoming path 2: IF (FoundPurchPrice) = True -> CASE TRUE IN (((BestPurchPrice."Currency Code" = '') OR ("Currency Code" <> '')) AND                 ((B… -> IF ((BestPurchPrice."Direct Unit Cost" = 0) OR                      (CalcLineAmount(BestPurchPrice) > C…) = True -> IF (BestPurchPrice."Direct Unit Cost" = 0) = True
    - PriceInSKU := PriceInSKU AND (SKU."Last Direct Cost" <> 0) (source line 235)
      - Depends on PriceInSKU assigned PriceInSKU AND (SKU."Last Direct Cost" <> 0) at line 235
      - Upstream SKU."Last Direct Cost" has no tracked assignment on this path
  - Incoming path 3: IF (FoundPurchPrice) = True -> CASE TRUE IN (((BestPurchPrice."Currency Code" = '') OR ("Currency Code" <> '')) AND                 ((B… -> IF ((BestPurchPrice."Direct Unit Cost" = 0) OR                      (CalcLineAmount(BestPurchPrice) > C…) = False -> IF (BestPurchPrice."Direct Unit Cost" = 0) = True
    - PriceInSKU := PriceInSKU AND (SKU."Last Direct Cost" <> 0) (source line 235)
      - Depends on PriceInSKU assigned PriceInSKU AND (SKU."Last Direct Cost" <> 0) at line 235
      - Upstream SKU."Last Direct Cost" has no tracked assignment on this path
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7010.ConvertPriceLCYToFCY

IF condition: PricesInCurrency
- Source: Codeunit7010.txt:391
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PricesInCurrency
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrencyCode = ''
- Source: Codeunit7010.txt:392
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PricesInCurrency) = True
    - Unresolved incoming values: CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7010.ConvertPriceToUoM

IF condition: UnitOfMeasureCode = ''
- Source: Codeunit7010.txt:383
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: UnitOfMeasureCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7010.ConvertPriceToVAT

IF condition: FromPriceInclVAT
- Source: Codeunit7010.txt:367
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FromPriceInclVAT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT VATPostingSetup.GET(FromVATBusPostingGr,FromVATProdPostingGr)
- Source: Codeunit7010.txt:368
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromPriceInclVAT) = True
    - Unresolved incoming values: FromVATBusPostingGr, FromVATProdPostingGr
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PricesInclVAT
- Source: Codeunit7010.txt:371
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromPriceInclVAT) = True -> IF (NOT VATPostingSetup.GET(FromVATBusPostingGr,FromVATProdPostingGr)) = True
    - Unresolved incoming values: PricesInclVAT
  - Incoming path 2: IF (FromPriceInclVAT) = True -> IF (NOT VATPostingSetup.GET(FromVATBusPostingGr,FromVATProdPostingGr)) = False
    - Unresolved incoming values: PricesInclVAT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATBusPostingGr <> FromVATBusPostingGr
- Source: Codeunit7010.txt:372
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromPriceInclVAT) = True -> IF (NOT VATPostingSetup.GET(FromVATBusPostingGr,FromVATProdPostingGr)) = True -> IF (PricesInclVAT) = True
    - Unresolved incoming values: VATBusPostingGr, FromVATBusPostingGr
  - Incoming path 2: IF (FromPriceInclVAT) = True -> IF (NOT VATPostingSetup.GET(FromVATBusPostingGr,FromVATProdPostingGr)) = False -> IF (PricesInclVAT) = True
    - Unresolved incoming values: VATBusPostingGr, FromVATBusPostingGr
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PricesInclVAT
- Source: Codeunit7010.txt:377
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromPriceInclVAT) = False
    - Unresolved incoming values: PricesInclVAT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7010.FindItemJnlLinePrice

IF condition: FoundPurchPrice OR            NOT ((CalledByFieldNo = FIELDNO(Quantity)) OR                 ((CalledByFieldNo = FIELDNO("Variant Code")) AND NOT PriceInSKU))
- Source: Codeunit7010.txt:94
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FoundPurchPrice, CalledByFieldNo, Quantity, PriceInSKU
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7010.FindJobJnlLinePrice

CASE condition: Type
- Source: Codeunit7010.txt:511
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FoundPurchPrice OR                  NOT ((CalledByFieldNo = FIELDNO(Quantity)) OR                       ((CalledByFieldNo = FIELDNO("Variant Code")) AND NOT PriceInSKU))
- Source: Codeunit7010.txt:525
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE Type IN (Type::Item)
    - Unresolved incoming values: FoundPurchPrice, CalledByFieldNo, Quantity, PriceInSKU
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7010.FindJobPlanningLinePrice

CASE condition: Type
- Source: Codeunit7010.txt:462
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FoundPurchPrice OR                  NOT ((CalledByFieldNo = FIELDNO(Quantity)) OR                       ((CalledByFieldNo = FIELDNO("Variant Code")) AND NOT PriceInSKU))
- Source: Codeunit7010.txt:476
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE Type IN (Type::Item)
    - Unresolved incoming values: FoundPurchPrice, CalledByFieldNo, Quantity, PriceInSKU
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7010.FindPurchLineDisc

IF condition: NOT ShowAll
- Source: Codeunit7010.txt:307
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ShowAll
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: Codeunit7010.txt:316
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ShowAll) = True
  - Incoming path 2: IF (NOT ShowAll) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7010.FindPurchLineLineDisc

IF condition: Type = Type::Item
- Source: Codeunit7010.txt:151
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7010.FindPurchLinePrice

IF condition: PricesInCurrency
- Source: Codeunit7010.txt:53
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PricesInCurrency
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: Type
- Source: Codeunit7010.txt:56
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FoundPurchPrice OR                   NOT ((CalledByFieldNo = FIELDNO(Quantity)) OR                        ((CalledByFieldNo = FIELDNO("Variant Code")) AND NOT PriceInSKU))) AND                  ("Prepmt. Amt. Inv." = 0)
- Source: Codeunit7010.txt:66
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PricesInCurrency) = False -> CASE Type IN (Type::Item)
    - Unresolved incoming values: FoundPurchPrice, CalledByFieldNo, Quantity, PriceInSKU
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT "Is Qty. Split"
- Source: Codeunit7010.txt:71
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PricesInCurrency) = False -> CASE Type IN (Type::Item) -> IF ((FoundPurchPrice OR                   NOT ((CalledByFieldNo = FIELDNO(Quantity)) OR                …) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7010.FindPurchPrice

IF condition: NOT ShowAll
- Source: Codeunit7010.txt:280
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ShowAll
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: Codeunit7010.txt:288
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ShowAll) = True
  - Incoming path 2: IF (NOT ShowAll) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7010.FindReqLineDisc

IF condition: Type = Type::Item
- Source: Codeunit7010.txt:192
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7010.FindReqLinePrice

IF condition: Vend."Pay-to Vendor No." <> ''
- Source: Codeunit7010.txt:111
- Table field references:
  - Vend -> Table 23 (Vendor).Pay-to Vendor No. [Field 45, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Vend."Pay-to Vendor No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Vend.GET(Vend."Pay-to Vendor No.")
- Source: Codeunit7010.txt:112
- Table field references:
  - Vend -> Table 23 (Vendor).Pay-to Vendor No. [Field 45, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Vend."Pay-to Vendor No." <> '') = True
    - Unresolved incoming values: Vend."Pay-to Vendor No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Vend."No." <> ''
- Source: Codeunit7010.txt:114
- Table field references:
  - Vend -> Table 23 (Vendor).No. [Field 1, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Vend."Pay-to Vendor No." <> '') = True -> IF (NOT Vend.GET(Vend."Pay-to Vendor No.")) = True
    - Unresolved incoming values: Vend."No."
  - Incoming path 2: IF (Vend."Pay-to Vendor No." <> '') = True -> IF (NOT Vend.GET(Vend."Pay-to Vendor No.")) = False
    - Unresolved incoming values: Vend."No."
  - Incoming path 3: IF (Vend."Pay-to Vendor No." <> '') = False
    - Unresolved incoming values: Vend."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PricesInCurrency
- Source: Codeunit7010.txt:124
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Vend."Pay-to Vendor No." <> '') = True -> IF (NOT Vend.GET(Vend."Pay-to Vendor No.")) = True -> IF (Vend."No." <> '') = True
    - Unresolved incoming values: PricesInCurrency
  - Incoming path 2: IF (Vend."Pay-to Vendor No." <> '') = True -> IF (NOT Vend.GET(Vend."Pay-to Vendor No.")) = False -> IF (Vend."No." <> '') = True
    - Unresolved incoming values: PricesInCurrency
  - Incoming path 3: IF (Vend."Pay-to Vendor No." <> '') = False -> IF (Vend."No." <> '') = True
    - Unresolved incoming values: PricesInCurrency
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FoundPurchPrice OR              NOT ((CalledByFieldNo = FIELDNO(Quantity)) OR                   ((CalledByFieldNo = FIELDNO("Variant Code")) AND NOT PriceInSKU))
- Source: Codeunit7010.txt:135
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Vend."Pay-to Vendor No." <> '') = True -> IF (NOT Vend.GET(Vend."Pay-to Vendor No.")) = True -> IF (Vend."No." <> '') = True -> IF (PricesInCurrency) = True
    - Unresolved incoming values: FoundPurchPrice, CalledByFieldNo, Quantity, PriceInSKU
  - Incoming path 2: IF (Vend."Pay-to Vendor No." <> '') = True -> IF (NOT Vend.GET(Vend."Pay-to Vendor No.")) = False -> IF (Vend."No." <> '') = True -> IF (PricesInCurrency) = True
    - Unresolved incoming values: FoundPurchPrice, CalledByFieldNo, Quantity, PriceInSKU
  - Incoming path 3: IF (Vend."Pay-to Vendor No." <> '') = False -> IF (Vend."No." <> '') = True -> IF (PricesInCurrency) = True
    - Unresolved incoming values: FoundPurchPrice, CalledByFieldNo, Quantity, PriceInSKU
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7010.FindStdItemJnlLinePrice

IF condition: FoundPurchPrice OR            NOT ((CalledByFieldNo = FIELDNO(Quantity)) OR                 ((CalledByFieldNo = FIELDNO("Variant Code")) AND NOT PriceInSKU))
- Source: Codeunit7010.txt:176
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FoundPurchPrice, CalledByFieldNo, Quantity, PriceInSKU
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7010.GetPurchLineLineDisc

IF condition: NOT IsInMinQty(TempPurchLineDisc."Unit of Measure Code",TempPurchLineDisc."Minimum Quantity")
- Source: Codeunit7010.txt:617
- Table field references:
  - TempPurchLineDisc -> Table 7014 (Purchase Line Discount).Unit of Measure Code [Field 5400, Code10]
  - TempPurchLineDisc -> Table 7014 (Purchase Line Discount).Minimum Quantity [Field 11, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempPurchLineDisc."Unit of Measure Code", TempPurchLineDisc."Minimum Quantity"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (TempPurchLineDisc."Currency Code" IN ["Currency Code",''])
- Source: Codeunit7010.txt:623
- Table field references:
  - TempPurchLineDisc -> Table 7014 (Purchase Line Discount).Currency Code [Field 3, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsInMinQty(TempPurchLineDisc."Unit of Measure Code",TempPurchLineDisc."Minimum Quantity")) = True
    - Unresolved incoming values: TempPurchLineDisc."Currency Code"
  - Incoming path 2: IF (NOT IsInMinQty(TempPurchLineDisc."Unit of Measure Code",TempPurchLineDisc."Minimum Quantity")) = False
    - Unresolved incoming values: TempPurchLineDisc."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (TempPurchLineDisc."Unit of Measure Code" IN ["Unit of Measure Code",''])
- Source: Codeunit7010.txt:629
- Table field references:
  - TempPurchLineDisc -> Table 7014 (Purchase Line Discount).Unit of Measure Code [Field 5400, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsInMinQty(TempPurchLineDisc."Unit of Measure Code",TempPurchLineDisc."Minimum Quantity")) = True -> IF (NOT (TempPurchLineDisc."Currency Code" IN ["Currency Code",''])) = True
    - Unresolved incoming values: TempPurchLineDisc."Unit of Measure Code"
  - Incoming path 2: IF (NOT IsInMinQty(TempPurchLineDisc."Unit of Measure Code",TempPurchLineDisc."Minimum Quantity")) = False -> IF (NOT (TempPurchLineDisc."Currency Code" IN ["Currency Code",''])) = True
    - Unresolved incoming values: TempPurchLineDisc."Unit of Measure Code"
  - Incoming path 3: IF (NOT IsInMinQty(TempPurchLineDisc."Unit of Measure Code",TempPurchLineDisc."Minimum Quantity")) = True -> IF (NOT (TempPurchLineDisc."Currency Code" IN ["Currency Code",''])) = False
    - Unresolved incoming values: TempPurchLineDisc."Unit of Measure Code"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempPurchLineDisc."Starting Date" > PurchHeaderStartDate(PurchHeader,DateCaption)
- Source: Codeunit7010.txt:635
- Table field references:
  - TempPurchLineDisc -> Table 7014 (Purchase Line Discount).Starting Date [Field 4, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsInMinQty(TempPurchLineDisc."Unit of Measure Code",TempPurchLineDisc."Minimum Quantity")) = True -> IF (NOT (TempPurchLineDisc."Currency Code" IN ["Currency Code",''])) = True -> IF (NOT (TempPurchLineDisc."Unit of Measure Code" IN ["Unit of Measure Code",''])) = True
    - Unresolved incoming values: TempPurchLineDisc."Starting Date", PurchHeader, DateCaption
  - Incoming path 2: IF (NOT IsInMinQty(TempPurchLineDisc."Unit of Measure Code",TempPurchLineDisc."Minimum Quantity")) = False -> IF (NOT (TempPurchLineDisc."Currency Code" IN ["Currency Code",''])) = True -> IF (NOT (TempPurchLineDisc."Unit of Measure Code" IN ["Unit of Measure Code",''])) = True
    - Unresolved incoming values: TempPurchLineDisc."Starting Date", PurchHeader, DateCaption
  - Incoming path 3: IF (NOT IsInMinQty(TempPurchLineDisc."Unit of Measure Code",TempPurchLineDisc."Minimum Quantity")) = True -> IF (NOT (TempPurchLineDisc."Currency Code" IN ["Currency Code",''])) = False -> IF (NOT (TempPurchLineDisc."Unit of Measure Code" IN ["Unit of Measure Code",''])) = True
    - Unresolved incoming values: TempPurchLineDisc."Starting Date", PurchHeader, DateCaption
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7010.GetPurchLinePrice

IF condition: NOT IsInMinQty(TempPurchPrice."Unit of Measure Code",TempPurchPrice."Minimum Quantity")
- Source: Codeunit7010.txt:572
- Table field references:
  - TempPurchPrice -> Table 7012 (Purchase Price).Unit of Measure Code [Field 5400, Code10]
  - TempPurchPrice -> Table 7012 (Purchase Price).Minimum Quantity [Field 14, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempPurchPrice."Unit of Measure Code", TempPurchPrice."Minimum Quantity"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (TempPurchPrice."Currency Code" IN ["Currency Code",''])
- Source: Codeunit7010.txt:578
- Table field references:
  - TempPurchPrice -> Table 7012 (Purchase Price).Currency Code [Field 3, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsInMinQty(TempPurchPrice."Unit of Measure Code",TempPurchPrice."Minimum Quantity")) = True
    - Unresolved incoming values: TempPurchPrice."Currency Code"
  - Incoming path 2: IF (NOT IsInMinQty(TempPurchPrice."Unit of Measure Code",TempPurchPrice."Minimum Quantity")) = False
    - Unresolved incoming values: TempPurchPrice."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (TempPurchPrice."Unit of Measure Code" IN ["Unit of Measure Code",''])
- Source: Codeunit7010.txt:584
- Table field references:
  - TempPurchPrice -> Table 7012 (Purchase Price).Unit of Measure Code [Field 5400, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsInMinQty(TempPurchPrice."Unit of Measure Code",TempPurchPrice."Minimum Quantity")) = True -> IF (NOT (TempPurchPrice."Currency Code" IN ["Currency Code",''])) = True
    - Unresolved incoming values: TempPurchPrice."Unit of Measure Code"
  - Incoming path 2: IF (NOT IsInMinQty(TempPurchPrice."Unit of Measure Code",TempPurchPrice."Minimum Quantity")) = False -> IF (NOT (TempPurchPrice."Currency Code" IN ["Currency Code",''])) = True
    - Unresolved incoming values: TempPurchPrice."Unit of Measure Code"
  - Incoming path 3: IF (NOT IsInMinQty(TempPurchPrice."Unit of Measure Code",TempPurchPrice."Minimum Quantity")) = True -> IF (NOT (TempPurchPrice."Currency Code" IN ["Currency Code",''])) = False
    - Unresolved incoming values: TempPurchPrice."Unit of Measure Code"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempPurchPrice."Starting Date" > PurchHeaderStartDate(PurchHeader,DateCaption)
- Source: Codeunit7010.txt:590
- Table field references:
  - TempPurchPrice -> Table 7012 (Purchase Price).Starting Date [Field 4, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsInMinQty(TempPurchPrice."Unit of Measure Code",TempPurchPrice."Minimum Quantity")) = True -> IF (NOT (TempPurchPrice."Currency Code" IN ["Currency Code",''])) = True -> IF (NOT (TempPurchPrice."Unit of Measure Code" IN ["Unit of Measure Code",''])) = True
    - Unresolved incoming values: TempPurchPrice."Starting Date", PurchHeader, DateCaption
  - Incoming path 2: IF (NOT IsInMinQty(TempPurchPrice."Unit of Measure Code",TempPurchPrice."Minimum Quantity")) = False -> IF (NOT (TempPurchPrice."Currency Code" IN ["Currency Code",''])) = True -> IF (NOT (TempPurchPrice."Unit of Measure Code" IN ["Unit of Measure Code",''])) = True
    - Unresolved incoming values: TempPurchPrice."Starting Date", PurchHeader, DateCaption
  - Incoming path 3: IF (NOT IsInMinQty(TempPurchPrice."Unit of Measure Code",TempPurchPrice."Minimum Quantity")) = True -> IF (NOT (TempPurchPrice."Currency Code" IN ["Currency Code",''])) = False -> IF (NOT (TempPurchPrice."Unit of Measure Code" IN ["Unit of Measure Code",''])) = True
    - Unresolved incoming values: TempPurchPrice."Starting Date", PurchHeader, DateCaption
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7010.IsInMinQty

IF condition: UnitofMeasureCode = ''
- Source: Codeunit7010.txt:358
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: UnitofMeasureCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7010.NoOfPurchLineLineDisc

IF condition: PurchLineLineDiscExists(PurchHeader,PurchLine,ShowAll)
- Source: Codeunit7010.txt:557
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchHeader, PurchLine, ShowAll
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7010.NoOfPurchLinePrice

IF condition: PurchLinePriceExists(PurchHeader,PurchLine,ShowAll)
- Source: Codeunit7010.txt:551
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchHeader, PurchLine, ShowAll
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7010.SetCurrency

IF condition: PricesInCurrency
- Source: Codeunit7010.txt:329
- Assignment provenance: path_specific; symbolic only, not evaluated
    - PricesInCurrency := CurrencyCode2 <> '' (source line 328)
      - Upstream CurrencyCode2 has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 330.ExchangeAmtLCYToFCY

IF condition: CurrencyCode = ''
- Source: Table330.txt:136
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Relational Currency Code" = ''
- Source: Table330.txt:141
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True
  - Incoming path 2: IF (CurrencyCode = '') = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Fix Exchange Rate Amount" = "Fix Exchange Rate Amount"::Both
- Source: Table330.txt:142
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True -> IF ("Relational Currency Code" = '') = True
  - Incoming path 2: IF (CurrencyCode = '') = False -> IF ("Relational Currency Code" = '') = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: FixExchangeRateAmt
- Source: Table330.txt:154
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Fix Exchange Rate Amount"
- Source: Table330.txt:164
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 330.FindCurrency

IF condition: (CurrencyCode2[CacheNo] = CurrencyCode) AND (Date2[CacheNo] = Date)
- Source: Table330.txt:323
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrencyCode2, CacheNo, CurrencyCode, Date2, Date
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Date = 0D
- Source: Table330.txt:326
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((CurrencyCode2[CacheNo] = CurrencyCode) AND (Date2[CacheNo] = Date)) = False
    - Unresolved incoming values: Date
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 7012 — Purchase Price | DELETEALL | 1 | 0 |
| Table 7014 — Purchase Line Discount | DELETEALL | 1 | 0 |
| Table 7012 — Purchase Price | INSERT | 1 | 0 |
| Table 7014 — Purchase Line Discount | INSERT | 1 | 0 |
| Table 167 — Job | READ | 2 | 0 |
| Table 23 — Vendor | READ | 3 | 0 |
| Table 27 — Item | READ | 8 | 0 |
| Table 325 — VAT Posting Setup | READ | 1 | 0 |
| Table 4 — Currency | READ | 2 | 0 |
| Table 5700 — Stockkeeping Unit | READ | 6 | 0 |
| Table 98 — General Ledger Setup | READ | 3 | 0 |
| Table 4 — Currency | RELATION | 2 | 0 |
| Table 1003 — Job Planning Line | VAR | 1 | 0 |
| Table 167 — Job | VAR | 2 | 0 |
| Table 202 — Resource Cost | VAR | 1 | 0 |
| Table 210 — Job Journal Line | VAR | 1 | 0 |
| Table 23 — Vendor | VAR | 1 | 0 |
| Table 246 — Requisition Line | VAR | 2 | 0 |
| Table 27 — Item | VAR | 1 | 0 |
| Table 325 — VAT Posting Setup | VAR | 1 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 1 | 0 |
| Table 38 — Purchase Header | VAR | 10 | 0 |
| Table 39 — Purchase Line | VAR | 8 | 0 |
| Table 4 — Currency | VAR | 2 | 0 |
| Table 5700 — Stockkeeping Unit | VAR | 1 | 0 |
| Table 7012 — Purchase Price | VAR | 5 | 0 |
| Table 7014 — Purchase Line Discount | VAR | 4 | 0 |
| Table 753 — Standard Item Journal Line | VAR | 1 | 0 |
| Table 83 — Item Journal Line | VAR | 1 | 0 |
| Table 98 — General Ledger Setup | VAR | 1 | 0 |
| Table 7012 — Purchase Price | WRITE | 2 | 0 |
| Table 7014 — Purchase Line Discount | WRITE | 2 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 7010.FindPurchLinePrice | CHANGED | Codeunit 7010.CalcBestDirectUnitCost | MODIFIED_STANDARD |
| Codeunit 7010.FindPurchLinePrice | CHANGED | Codeunit 7010.PurchHeaderExchDate | MODIFIED_STANDARD |
| Codeunit 7010.FindPurchLinePrice | CHANGED | Codeunit 7010.PurchLinePriceExists | MODIFIED_STANDARD |
| Codeunit 7010.FindPurchLinePrice | CHANGED | Codeunit 7010.SetCurrency | MODIFIED_STANDARD |
| Codeunit 7010.FindPurchLinePrice | CHANGED | Codeunit 7010.SetLineDisc | MODIFIED_STANDARD |
| Codeunit 7010.FindPurchLinePrice | CHANGED | Codeunit 7010.SetUoM | MODIFIED_STANDARD |
| Codeunit 7010.FindPurchLinePrice | CHANGED | Codeunit 7010.SetVAT | MODIFIED_STANDARD |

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
