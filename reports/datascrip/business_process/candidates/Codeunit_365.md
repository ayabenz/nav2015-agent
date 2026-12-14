# NAV Business Process: Codeunit 365

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 365`
- Maximum call depth: `5`
- Procedures discovered: `76`
- CALL edges: `90`
- Procedures with condition analysis: `76`
- Table metadata loaded: `87`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 76 |
| Call edges | 90 |
| Tables referenced | 87 |
| Unresolved call targets | 0 |
| Table usage DELETE | 1 |
| Table usage DELETEALL | 16 |
| Table usage INSERT | 7 |
| Table usage MODIFY | 11 |
| Table usage MODIFYALL | 15 |
| Table usage READ | 215 |
| Table usage REF | 8 |
| Table usage RELATION | 44 |
| Table usage VALIDATE | 5 |
| Table usage VAR | 152 |
| Table usage WRITE | 50 |
| Source effect exit | 7 |
| Source effect record_filter | 4 |
| Source effect record_lookup | 7 |

## 3. Procedure call paths

### Codeunit 365.AltAddr

- Depth: 0
- Call path: Codeunit 365.AltAddr
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.BankAcc

- Depth: 0
- Call path: Codeunit 365.BankAcc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.BayanganSalesInvBillTo

- Depth: 0
- Call path: Codeunit 365.BayanganSalesInvBillTo
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.BayanganSalesInvShipTo

- Depth: 0
- Call path: Codeunit 365.BayanganSalesInvShipTo
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.Company

- Depth: 0
- Call path: Codeunit 365.Company
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.ContactAddr

- Depth: 0
- Call path: Codeunit 365.ContactAddr
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.ContactAddrAlt

- Depth: 0
- Call path: Codeunit 365.ContactAddrAlt
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5050 | READ | 1 |
| Table 5079 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit365.txt:569` — `RMSetup.GET;`
- **record_lookup** — IF ((Cont.Type = Cont.Type::Person) AND (Cont."Company No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit365.txt:572` — `ContCompany.GET(Cont."Company No.");`

---

### Codeunit 365.CustBankAcc

- Depth: 0
- Call path: Codeunit 365.CustBankAcc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.Customer

- Depth: 0
- Call path: Codeunit 365.Customer
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.Employee

- Depth: 0
- Call path: Codeunit 365.Employee
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.EmployeeAltAddr

- Depth: 0
- Call path: Codeunit 365.EmployeeAltAddr
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5201 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit365.txt:477` — `AlternativeAddr.GET(Employee."No.",Employee."Alt. Address Code");`

---

### Codeunit 365.FormatAddr

- Depth: 0
- Call path: Codeunit 365.FormatAddr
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

### Codeunit 365.FormatPostCodeCity

- Depth: 0
- Call path: Codeunit 365.FormatPostCodeCity
- Object origin: MODIFIED_STANDARD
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
  - Evidence: `Codeunit365.txt:131` — `GLSetup.GET;`
- **record_lookup** — IF (CountryCode = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit365.txt:136` — `Country.GET(CountryCode);`

---

### Codeunit 365.GeneratePostCodeCity

- Depth: 0
- Call path: Codeunit 365.GeneratePostCodeCity
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.PostalBarCode

- Depth: 0
- Call path: Codeunit 365.PostalBarCode
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (AddressType = AddressType) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit365.txt:731` — `EXIT('');`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit365.txt:732` — `EXIT('');`

---

### Codeunit 365.PurchCrMemoBuyFrom

- Depth: 0
- Call path: Codeunit 365.PurchCrMemoBuyFrom
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.PurchCrMemoPayTo

- Depth: 0
- Call path: Codeunit 365.PurchCrMemoPayTo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.PurchCrMemoShipTo

- Depth: 0
- Call path: Codeunit 365.PurchCrMemoShipTo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.PurchHeaderBuyFrom

- Depth: 0
- Call path: Codeunit 365.PurchHeaderBuyFrom
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.PurchHeaderBuyFromArch

- Depth: 0
- Call path: Codeunit 365.PurchHeaderBuyFromArch
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.PurchHeaderPayTo

- Depth: 0
- Call path: Codeunit 365.PurchHeaderPayTo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.PurchHeaderPayToArch

- Depth: 0
- Call path: Codeunit 365.PurchHeaderPayToArch
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.PurchHeaderShipTo

- Depth: 0
- Call path: Codeunit 365.PurchHeaderShipTo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.PurchHeaderShipToArch

- Depth: 0
- Call path: Codeunit 365.PurchHeaderShipToArch
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.PurchInvBuyFrom

- Depth: 0
- Call path: Codeunit 365.PurchInvBuyFrom
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.PurchInvPayTo

- Depth: 0
- Call path: Codeunit 365.PurchInvPayTo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.PurchInvShipTo

- Depth: 0
- Call path: Codeunit 365.PurchInvShipTo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.PurchRcptBuyFrom

- Depth: 0
- Call path: Codeunit 365.PurchRcptBuyFrom
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.PurchRcptPayTo

- Depth: 0
- Call path: Codeunit 365.PurchRcptPayTo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.PurchRcptShipTo

- Depth: 0
- Call path: Codeunit 365.PurchRcptShipTo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.PurchShptBuyFrom

- Depth: 0
- Call path: Codeunit 365.PurchShptBuyFrom
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.PurchShptPayTo

- Depth: 0
- Call path: Codeunit 365.PurchShptPayTo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.PurchShptShipTo

- Depth: 0
- Call path: Codeunit 365.PurchShptShipTo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.RespCenter

- Depth: 0
- Call path: Codeunit 365.RespCenter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.SalesCrMemoBillTo

- Depth: 0
- Call path: Codeunit 365.SalesCrMemoBillTo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.SalesCrMemoSellTo

- Depth: 0
- Call path: Codeunit 365.SalesCrMemoSellTo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.SalesCrMemoShipTo

- Depth: 0
- Call path: Codeunit 365.SalesCrMemoShipTo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.SalesHeaderArchBillTo

- Depth: 0
- Call path: Codeunit 365.SalesHeaderArchBillTo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.SalesHeaderArchShipTo

- Depth: 0
- Call path: Codeunit 365.SalesHeaderArchShipTo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.SalesHeaderBillTo

- Depth: 0
- Call path: Codeunit 365.SalesHeaderBillTo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.SalesHeaderSellTo

- Depth: 0
- Call path: Codeunit 365.SalesHeaderSellTo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.SalesHeaderShipTo

- Depth: 0
- Call path: Codeunit 365.SalesHeaderShipTo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.SalesInvBillTo

- Depth: 0
- Call path: Codeunit 365.SalesInvBillTo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.SalesInvSellTo

- Depth: 0
- Call path: Codeunit 365.SalesInvSellTo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.SalesInvShipTo

- Depth: 0
- Call path: Codeunit 365.SalesInvShipTo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.SalesRcptBillTo

- Depth: 0
- Call path: Codeunit 365.SalesRcptBillTo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.SalesRcptSellTo

- Depth: 0
- Call path: Codeunit 365.SalesRcptSellTo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.SalesRcptShipTo

- Depth: 0
- Call path: Codeunit 365.SalesRcptShipTo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.SalesShptBillTo

- Depth: 0
- Call path: Codeunit 365.SalesShptBillTo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.SalesShptSellTo

- Depth: 0
- Call path: Codeunit 365.SalesShptSellTo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.SalesShptShipTo

- Depth: 0
- Call path: Codeunit 365.SalesShptShipTo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.ServContractSellto

- Depth: 0
- Call path: Codeunit 365.ServContractSellto
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.ServContractShipto

- Depth: 0
- Call path: Codeunit 365.ServContractShipto
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.ServiceCrMemoBillTo

- Depth: 0
- Call path: Codeunit 365.ServiceCrMemoBillTo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.ServiceCrMemoShipTo

- Depth: 0
- Call path: Codeunit 365.ServiceCrMemoShipTo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.ServiceHeaderBillTo

- Depth: 0
- Call path: Codeunit 365.ServiceHeaderBillTo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.ServiceHeaderSellTo

- Depth: 0
- Call path: Codeunit 365.ServiceHeaderSellTo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.ServiceHeaderShipTo

- Depth: 0
- Call path: Codeunit 365.ServiceHeaderShipTo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.ServiceInvBillTo

- Depth: 0
- Call path: Codeunit 365.ServiceInvBillTo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.ServiceInvShipTo

- Depth: 0
- Call path: Codeunit 365.ServiceInvShipTo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.ServiceOrderSellto

- Depth: 0
- Call path: Codeunit 365.ServiceOrderSellto
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.ServiceOrderShipto

- Depth: 0
- Call path: Codeunit 365.ServiceOrderShipto
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.ServiceShptBillTo

- Depth: 0
- Call path: Codeunit 365.ServiceShptBillTo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.ServiceShptSellTo

- Depth: 0
- Call path: Codeunit 365.ServiceShptSellTo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.ServiceShptShipTo

- Depth: 0
- Call path: Codeunit 365.ServiceShptShipTo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.TransferHeaderTransferFrom

- Depth: 0
- Call path: Codeunit 365.TransferHeaderTransferFrom
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.TransferHeaderTransferTo

- Depth: 0
- Call path: Codeunit 365.TransferHeaderTransferTo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.TransferRcptTransferFrom

- Depth: 0
- Call path: Codeunit 365.TransferRcptTransferFrom
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.TransferRcptTransferTo

- Depth: 0
- Call path: Codeunit 365.TransferRcptTransferTo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.TransferShptTransferFrom

- Depth: 0
- Call path: Codeunit 365.TransferShptTransferFrom
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.TransferShptTransferTo

- Depth: 0
- Call path: Codeunit 365.TransferShptTransferTo
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.VendBankAcc

- Depth: 0
- Call path: Codeunit 365.VendBankAcc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.Vendor

- Depth: 0
- Call path: Codeunit 365.Vendor
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 5050.ActiveAltAddress

- Depth: 1
- Call path: Codeunit 365.ContactAddr → Table 5050.ActiveAltAddress
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5052 | READ | 5 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5050.txt:1200` — `ContAltAddrDateRange.SETCURRENTKEY("Contact No.","Starting Date");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5050.txt:1201` — `ContAltAddrDateRange.SETRANGE("Contact No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5050.txt:1202` — `ContAltAddrDateRange.SETRANGE("Starting Date",0D,ActiveDate);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5050.txt:1203` — `ContAltAddrDateRange.SETFILTER("Ending Date",'>=%1|%2',ActiveDate,0D);`
- **exit** — IF (ContAltAddrDateRange.FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5050.txt:1205` — `EXIT(ContAltAddrDateRange."Contact Alt. Address Code");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5050.txt:1207` — `EXIT('');`

---

### Table 5050.IdenticalAddress

- Depth: 1
- Call path: Codeunit 365.ContactAddrAlt → Table 5050.IdenticalAddress
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5050.txt:1189-1193` — `EXIT(
        (Address = Cont.Address) AND
        ("Address 2" = Cont."Address 2") AND
        ("Post Code" = Cont."Post Code") AND
        (City = Cont.City))`

---

### Table 5200.FullName

- Depth: 1
- Call path: Codeunit 365.AltAddr → Table 5200.FullName
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF ("Middle Name" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5200.txt:271` — `EXIT("First Name" + ' ' + "Last Name");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5200.txt:273` — `EXIT("First Name" + ' ' + "Middle Name" + ' ' + "Last Name");`

---

## 4. Condition-to-data lineage

### Codeunit 365.ContactAddrAlt

IF condition: (Cont.Type = Cont.Type::Person) AND (Cont."Company No." <> '')
- Source: Codeunit365.txt:571
- Table field references:
  - Cont -> Table 5050 (Contact).Type [Field 5050, Option]
  - Cont -> Table 5050 (Contact).Company No. [Field 5051, Code20]
- Option member: Type::Person - resolved; allowed values: Company, Person
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Cont.Type, Cont."Company No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TRUE
- Source: Codeunit365.txt:577
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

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

### Codeunit 365.FormatPostCodeCity

IF condition: CountryCode = ''
- Source: Codeunit365.txt:130
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CountryCode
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

### Codeunit 365.PostalBarCode

IF condition: AddressType = AddressType
- Source: Codeunit365.txt:730
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AddressType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 5050.ActiveAltAddress

IF condition: ContAltAddrDateRange.FINDLAST
- Source: Table5050.txt:1204
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ContAltAddrDateRange.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 5200.FullName

IF condition: "Middle Name" = ''
- Source: Table5200.txt:270
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 5050 — Contact | DELETE | 1 | 0 |
| Table 5051 — Contact Alt. Address | DELETEALL | 1 | 0 |
| Table 5052 — Contact Alt. Addr. Date Range | DELETEALL | 1 | 0 |
| Table 5054 — Contact Business Relation | DELETEALL | 1 | 0 |
| Table 5056 — Contact Mailing Group | DELETEALL | 1 | 0 |
| Table 5058 — Contact Industry Group | DELETEALL | 1 | 0 |
| Table 5060 — Contact Web Source | DELETEALL | 1 | 0 |
| Table 5061 — Rlshp. Mgt. Comment Line | DELETEALL | 1 | 0 |
| Table 5067 — Contact Job Responsibility | DELETEALL | 1 | 0 |
| Table 5089 — Contact Profile Answer | DELETEALL | 1 | 0 |
| Table 5201 — Alternative Address | DELETEALL | 1 | 0 |
| Table 5203 — Employee Qualification | DELETEALL | 1 | 0 |
| Table 5205 — Employee Relative | DELETEALL | 1 | 0 |
| Table 5207 — Employee Absence | DELETEALL | 1 | 0 |
| Table 5208 — Human Resource Comment Line | DELETEALL | 1 | 0 |
| Table 5214 — Misc. Article Information | DELETEALL | 1 | 0 |
| Table 5216 — Confidential Information | DELETEALL | 1 | 0 |
| Table 18 — Customer | INSERT | 1 | 0 |
| Table 23 — Vendor | INSERT | 1 | 0 |
| Table 270 — Bank Account | INSERT | 1 | 0 |
| Table 352 — Default Dimension | INSERT | 1 | 0 |
| Table 5054 — Contact Business Relation | INSERT | 3 | 0 |
| Table 18 — Customer | MODIFY | 3 | 0 |
| Table 23 — Vendor | MODIFY | 1 | 0 |
| Table 36 — Sales Header | MODIFY | 3 | 0 |
| Table 5050 — Contact | MODIFY | 1 | 0 |
| Table 5065 — Interaction Log Entry | MODIFY | 1 | 0 |
| Table 5080 — To-do | MODIFY | 1 | 0 |
| Table 5092 — Opportunity | MODIFY | 1 | 0 |
| Table 36 — Sales Header | MODIFYALL | 1 | 0 |
| Table 37 — Sales Line | MODIFYALL | 2 | 0 |
| Table 5065 — Interaction Log Entry | MODIFYALL | 3 | 0 |
| Table 5080 — To-do | MODIFYALL | 3 | 0 |
| Table 5092 — Opportunity | MODIFYALL | 3 | 0 |
| Table 5093 — Opportunity Entry | MODIFYALL | 2 | 0 |
| Table 5203 — Employee Qualification | MODIFYALL | 1 | 0 |
| Table 18 — Customer | READ | 4 | 0 |
| Table 23 — Vendor | READ | 2 | 0 |
| Table 270 — Bank Account | READ | 1 | 0 |
| Table 352 — Default Dimension | READ | 4 | 0 |
| Table 36 — Sales Header | READ | 18 | 0 |
| Table 37 — Sales Line | READ | 6 | 0 |
| Table 5050 — Contact | READ | 26 | 0 |
| Table 5051 — Contact Alt. Address | READ | 1 | 0 |
| Table 5052 — Contact Alt. Addr. Date Range | READ | 6 | 0 |
| Table 5054 — Contact Business Relation | READ | 25 | 0 |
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
| Table 5092 — Opportunity | READ | 23 | 0 |
| Table 5093 — Opportunity Entry | READ | 6 | 0 |
| Table 5105 — Customer Template | READ | 6 | 0 |
| Table 5201 — Alternative Address | READ | 2 | 0 |
| Table 5203 — Employee Qualification | READ | 2 | 0 |
| Table 5205 — Employee Relative | READ | 1 | 0 |
| Table 5207 — Employee Absence | READ | 1 | 0 |
| Table 5208 — Human Resource Comment Line | READ | 1 | 0 |
| Table 5214 — Misc. Article Information | READ | 1 | 0 |
| Table 5216 — Confidential Information | READ | 1 | 0 |
| Table 5218 — Human Resources Setup | READ | 4 | 0 |
| Table 800 — Online Map Setup | READ | 2 | 0 |
| Table 9 — Country/Region | READ | 2 | 0 |
| Table 98 — General Ledger Setup | READ | 2 | 0 |
| Table 18 — Customer | REF | 1 | 0 |
| Table 5050 — Contact | REF | 2 | 0 |
| Table 5105 — Customer Template | REF | 1 | 0 |
| Table 5200 — Employee | REF | 4 | 0 |
| Table 1112 — Cost Center | RELATION | 1 | 0 |
| Table 1113 — Cost Object | RELATION | 1 | 0 |
| Table 156 — Resource | RELATION | 1 | 0 |
| Table 2000000006 — Company | RELATION | 1 | 0 |
| Table 225 — Post Code | RELATION | 8 | 0 |
| Table 286 — Territory | RELATION | 1 | 0 |
| Table 308 — No. Series | RELATION | 2 | 0 |
| Table 348 — Dimension | RELATION | 4 | 0 |
| Table 349 — Dimension Value | RELATION | 4 | 0 |
| Table 4 — Currency | RELATION | 1 | 0 |
| Table 5050 — Contact | RELATION | 2 | 0 |
| Table 5068 — Salutation | RELATION | 1 | 0 |
| Table 5070 — Organizational Level | RELATION | 1 | 0 |
| Table 5071 — Campaign | RELATION | 1 | 0 |
| Table 5083 — Team | RELATION | 1 | 0 |
| Table 5090 — Sales Cycle | RELATION | 1 | 0 |
| Table 5091 — Sales Cycle Stage | RELATION | 1 | 0 |
| Table 5094 — Close Opportunity Code | RELATION | 1 | 0 |
| Table 5200 — Employee | RELATION | 3 | 0 |
| Table 5201 — Alternative Address | RELATION | 1 | 0 |
| Table 5206 — Cause of Absence | RELATION | 1 | 0 |
| Table 5209 — Union | RELATION | 1 | 0 |
| Table 5210 — Cause of Inactivity | RELATION | 1 | 0 |
| Table 5211 — Employment Contract | RELATION | 1 | 0 |
| Table 5212 — Employee Statistics Group | RELATION | 1 | 0 |
| Table 5217 — Grounds for Termination | RELATION | 1 | 0 |
| Table 8 — Language | RELATION | 1 | 0 |
| Table 18 — Customer | VALIDATE | 1 | 0 |
| Table 352 — Default Dimension | VALIDATE | 3 | 0 |
| Table 5050 — Contact | VALIDATE | 1 | 0 |
| Table 110 — Sales Shipment Header | VAR | 3 | 0 |
| Table 112 — Sales Invoice Header | VAR | 3 | 0 |
| Table 114 — Sales Cr.Memo Header | VAR | 3 | 0 |
| Table 120 — Purch. Rcpt. Header | VAR | 3 | 0 |
| Table 122 — Purch. Inv. Header | VAR | 3 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | VAR | 3 | 0 |
| Table 13 — Salesperson/Purchaser | VAR | 1 | 0 |
| Table 156 — Resource | VAR | 1 | 0 |
| Table 18 — Customer | VAR | 6 | 0 |
| Table 225 — Post Code | VAR | 2 | 0 |
| Table 23 — Vendor | VAR | 4 | 0 |
| Table 270 — Bank Account | VAR | 3 | 0 |
| Table 287 — Customer Bank Account | VAR | 1 | 0 |
| Table 288 — Vendor Bank Account | VAR | 1 | 0 |
| Table 352 — Default Dimension | VAR | 2 | 0 |
| Table 36 — Sales Header | VAR | 5 | 0 |
| Table 37 — Sales Line | VAR | 1 | 0 |
| Table 38 — Purchase Header | VAR | 3 | 0 |
| Table 381 — VAT Registration No. Format | VAR | 1 | 0 |
| Table 50043 — Bayangan Sales Invoice Header | VAR | 2 | 1 |
| Table 5050 — Contact | VAR | 14 | 0 |
| Table 5051 — Contact Alt. Address | VAR | 2 | 0 |
| Table 5052 — Contact Alt. Addr. Date Range | VAR | 2 | 0 |
| Table 5054 — Contact Business Relation | VAR | 4 | 0 |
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
| Table 5092 — Opportunity | VAR | 3 | 0 |
| Table 5093 — Opportunity Entry | VAR | 1 | 0 |
| Table 5105 — Customer Template | VAR | 3 | 0 |
| Table 5107 — Sales Header Archive | VAR | 2 | 0 |
| Table 5109 — Purchase Header Archive | VAR | 3 | 0 |
| Table 5200 — Employee | VAR | 5 | 0 |
| Table 5201 — Alternative Address | VAR | 3 | 0 |
| Table 5203 — Employee Qualification | VAR | 1 | 0 |
| Table 5205 — Employee Relative | VAR | 1 | 0 |
| Table 5207 — Employee Absence | VAR | 1 | 0 |
| Table 5208 — Human Resource Comment Line | VAR | 1 | 0 |
| Table 5214 — Misc. Article Information | VAR | 1 | 0 |
| Table 5216 — Confidential Information | VAR | 1 | 0 |
| Table 5218 — Human Resources Setup | VAR | 1 | 0 |
| Table 5714 — Responsibility Center | VAR | 1 | 0 |
| Table 5740 — Transfer Header | VAR | 2 | 0 |
| Table 5744 — Transfer Shipment Header | VAR | 2 | 0 |
| Table 5746 — Transfer Receipt Header | VAR | 2 | 0 |
| Table 5900 — Service Header | VAR | 5 | 0 |
| Table 5965 — Service Contract Header | VAR | 2 | 0 |
| Table 5990 — Service Shipment Header | VAR | 3 | 0 |
| Table 5992 — Service Invoice Header | VAR | 2 | 0 |
| Table 5994 — Service Cr.Memo Header | VAR | 2 | 0 |
| Table 6650 — Return Shipment Header | VAR | 3 | 0 |
| Table 6660 — Return Receipt Header | VAR | 3 | 0 |
| Table 79 — Company Information | VAR | 1 | 0 |
| Table 800 — Online Map Setup | VAR | 2 | 0 |
| Table 827 — DO Payment Credit Card | VAR | 1 | 0 |
| Table 9 — Country/Region | VAR | 3 | 0 |
| Table 98 — General Ledger Setup | VAR | 1 | 0 |
| Table 18 — Customer | WRITE | 4 | 0 |
| Table 23 — Vendor | WRITE | 2 | 0 |
| Table 270 — Bank Account | WRITE | 1 | 0 |
| Table 352 — Default Dimension | WRITE | 1 | 0 |
| Table 36 — Sales Header | WRITE | 4 | 0 |
| Table 37 — Sales Line | WRITE | 2 | 0 |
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
| Table 5092 — Opportunity | WRITE | 4 | 0 |
| Table 5093 — Opportunity Entry | WRITE | 2 | 0 |
| Table 5201 — Alternative Address | WRITE | 1 | 0 |
| Table 5203 — Employee Qualification | WRITE | 2 | 0 |
| Table 5205 — Employee Relative | WRITE | 1 | 0 |
| Table 5207 — Employee Absence | WRITE | 1 | 0 |
| Table 5208 — Human Resource Comment Line | WRITE | 1 | 0 |
| Table 5214 — Misc. Article Information | WRITE | 1 | 0 |
| Table 5216 — Confidential Information | WRITE | 1 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 365.AltAddr | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.AltAddr | MODIFIED_STANDARD | Table 5200.FullName | STANDARD_UNCHANGED |
| Codeunit 365.BankAcc | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.BayanganSalesInvBillTo | ADDED | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.BayanganSalesInvShipTo | ADDED | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.Company | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.ContactAddr | MODIFIED_STANDARD | Table 5050.ActiveAltAddress | STANDARD_UNCHANGED |
| Codeunit 365.ContactAddrAlt | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.ContactAddrAlt | MODIFIED_STANDARD | Table 5050.ActiveAltAddress | STANDARD_UNCHANGED |
| Codeunit 365.ContactAddrAlt | MODIFIED_STANDARD | Table 5050.IdenticalAddress | STANDARD_UNCHANGED |
| Codeunit 365.CustBankAcc | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.Customer | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.Employee | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.EmployeeAltAddr | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.EmployeeAltAddr | MODIFIED_STANDARD | Table 5200.FullName | STANDARD_UNCHANGED |
| Codeunit 365.FormatAddr | CHANGED | Codeunit 365.Company | MODIFIED_STANDARD |
| Codeunit 365.FormatAddr | CHANGED | Codeunit 365.GeneratePostCodeCity | MODIFIED_STANDARD |
| Codeunit 365.PurchCrMemoBuyFrom | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.PurchCrMemoPayTo | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.PurchCrMemoShipTo | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.PurchHeaderBuyFrom | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.PurchHeaderBuyFromArch | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.PurchHeaderPayTo | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.PurchHeaderPayToArch | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.PurchHeaderShipTo | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.PurchHeaderShipToArch | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.PurchInvBuyFrom | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.PurchInvPayTo | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.PurchInvShipTo | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.PurchRcptBuyFrom | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.PurchRcptPayTo | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.PurchRcptShipTo | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.PurchShptBuyFrom | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.PurchShptPayTo | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.PurchShptShipTo | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.RespCenter | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.SalesCrMemoBillTo | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.SalesCrMemoSellTo | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.SalesCrMemoShipTo | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.SalesHeaderArchBillTo | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.SalesHeaderArchShipTo | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.SalesHeaderBillTo | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.SalesHeaderSellTo | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.SalesHeaderShipTo | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.SalesInvBillTo | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.SalesInvSellTo | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.SalesInvShipTo | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.SalesRcptBillTo | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.SalesRcptSellTo | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.SalesRcptShipTo | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.SalesShptBillTo | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.SalesShptSellTo | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.SalesShptShipTo | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.ServContractSellto | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.ServContractShipto | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.ServiceCrMemoBillTo | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.ServiceCrMemoShipTo | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.ServiceHeaderBillTo | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.ServiceHeaderSellTo | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.ServiceHeaderShipTo | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.ServiceInvBillTo | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.ServiceInvShipTo | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.ServiceOrderSellto | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.ServiceOrderShipto | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.ServiceShptBillTo | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.ServiceShptSellTo | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.ServiceShptShipTo | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.TransferHeaderTransferFrom | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.TransferHeaderTransferTo | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.TransferRcptTransferFrom | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.TransferRcptTransferTo | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.TransferShptTransferFrom | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.VendBankAcc | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.Vendor | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |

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
