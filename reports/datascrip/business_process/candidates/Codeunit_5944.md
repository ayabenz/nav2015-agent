# NAV Business Process: Codeunit 5944

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 5944`
- Maximum call depth: `2`
- Procedures discovered: `54`
- CALL edges: `78`
- Procedures with condition analysis: `54`
- Table metadata loaded: `78`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 54 |
| Call edges | 78 |
| Tables referenced | 121 |
| Unresolved call targets | 0 |
| Table usage READ | 964 |
| Table usage REF | 53 |
| Table usage RELATION | 187 |
| Table usage SOURCE | 2 |
| Table usage VAR | 354 |
| Table usage WRITE | 136 |
| Source effect commit | 1 |
| Source effect error | 18 |
| Source effect exit | 25 |
| Source effect message | 3 |
| Source effect record_calculation | 3 |
| Source effect record_filter | 136 |
| Source effect record_lookup | 46 |
| Source effect record_validation | 47 |
| Source effect record_write | 42 |

## 3. Procedure call paths

### Codeunit 5944.AddendumToContract

- Depth: 0
- Call path: Codeunit 5944.AddendumToContract
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 52

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 15 | READ | 2 |
| Table 5900 | READ | 1 |
| Table 5911 | READ | 1 |
| Table 5964 | READ | 34 |
| Table 5965 | READ | 1 |
| Table 5973 | READ | 1 |
| Table 5964 | WRITE | 2 |
| Table 5965 | WRITE | 2 |

**Source-level effects by branch**

- **exit** — IF ((FromServContractHeader."Invoice Period" = FromServContractHeader."Invoice Period"::None) OR
         (FromServContractHeader."Next Invoice Date" = 0D)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916386` — `EXIT;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916387` — `FromServContractHeader.TESTFIELD("Serv. Contract Acc. Gr. Code");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916388` — `ServContractAccGr.GET(FromServContractHeader."Serv. Contract Acc. Gr. Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916389` — `ServContractAccGr.TESTFIELD("Non-Prepaid Contract Acc.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916390` — `GLAcc.GET(ServContractAccGr."Non-Prepaid Contract Acc.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916391` — `GLAcc.TESTFIELD("Direct Posting");`
- **record_validation** — IF (FromServContractHeader.Prepaid) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916394` — `ServContractAccGr.TESTFIELD("Prepaid Contract Acc.");`
- **record_lookup** — IF (FromServContractHeader.Prepaid) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916395` — `GLAcc.GET(ServContractAccGr."Prepaid Contract Acc.");`
- **record_validation** — IF (FromServContractHeader.Prepaid) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916396` — `GLAcc.TESTFIELD("Direct Posting");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916399` — `ServMgtSetup.GET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916402` — `ServContractLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916403` — `ServContractLine.SETCURRENTKEY("Contract Type","Contract No.",Credited,"New Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916404` — `ServContractLine.SETRANGE("Contract Type",FromServContractHeader."Contract Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916405` — `ServContractLine.SETRANGE("Contract No.",FromServContractHeader."Contract No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916406` — `ServContractLine.SETRANGE("New Line",TRUE);`
- **record_validation** — IF (ServContractLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916409-2916411` — `REPEAT
          IF ServMgtSetup."Contract Rsp. Time Mandatory" THEN
            ServContractLine.TESTFIELD("Response Time (Hours)");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916417` — `ServContractLine.MODIFY;`
- **record_filter** — IF (NOT HideDialog) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916421` — `ServContractLine.RESET;`
- **record_filter** — IF (NOT HideDialog) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916422` — `ServContractLine.SETRANGE("Contract Type",FromServContractHeader."Contract Type");`
- **record_filter** — IF (NOT HideDialog) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916423` — `ServContractLine.SETRANGE("Contract No.",FromServContractHeader."Contract No.");`
- **record_filter** — IF (NOT HideDialog) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916424` — `ServContractLine.SETRANGE("New Line",TRUE);`
- **record_filter** — IF (NOT HideDialog) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916425` — `ServContractLine.SETRANGE("Next Planned Service Date",0D);`
- **error** — IF (NOT HideDialog) THEN → IF (ServContractLine.FINDFIRST) THEN → IF (NOT
             CONFIRM(
               Text022,
               TRUE,
               ServContractLine.FIELDCAPTION("Next Planned Service Date"))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916433` — `ERROR('');`
- **error** — IF (StartingDate < TempDate) ELSE → IF (StartingDate > CALCDATE('<CM>',TempDate)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916453` — `ERROR(Text018);`
- **record_filter** — IF (InvoiceNow) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916527` — `ServContractLine.RESET;`
- **record_filter** — IF (InvoiceNow) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916528` — `ServContractLine.SETCURRENTKEY("Contract Type","Contract No.",Credited,"New Line");`
- **record_filter** — IF (InvoiceNow) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916529` — `ServContractLine.SETRANGE("Contract Type",FromServContractHeader."Contract Type");`
- **record_filter** — IF (InvoiceNow) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916530` — `ServContractLine.SETRANGE("Contract No.",FromServContractHeader."Contract No.");`
- **record_filter** — IF (InvoiceNow) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916531` — `ServContractLine.SETRANGE("New Line",TRUE);`
- **record_filter** — IF (InvoicePrepaid AND FromServContractHeader.Prepaid) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916565` — `ServContractLine.RESET;`
- **record_filter** — IF (InvoicePrepaid AND FromServContractHeader.Prepaid) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916566` — `ServContractLine.SETCURRENTKEY("Contract Type","Contract No.",Credited,"New Line");`
- **record_filter** — IF (InvoicePrepaid AND FromServContractHeader.Prepaid) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916567` — `ServContractLine.SETRANGE("Contract Type",FromServContractHeader."Contract Type");`
- **record_filter** — IF (InvoicePrepaid AND FromServContractHeader.Prepaid) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916568` — `ServContractLine.SETRANGE("Contract No.",FromServContractHeader."Contract No.");`
- **record_filter** — IF (InvoicePrepaid AND FromServContractHeader.Prepaid) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916569` — `ServContractLine.SETRANGE("New Line",TRUE);`
- **record_lookup** — IF (InvoicePrepaid AND FromServContractHeader.Prepaid) THEN → IF (RemainingAmt <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916593` — `ServHeader.GET(ServHeader."Document Type"::Invoice,ServHeaderNo);`
- **record_filter** — IF (InvoicePrepaid AND FromServContractHeader.Prepaid) THEN → IF (RemainingAmt <> 0) THEN → IF (FromServContractHeader."Contract Lines on Invoice") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916595` — `ServContractLine.RESET;`
- **record_filter** — IF (InvoicePrepaid AND FromServContractHeader.Prepaid) THEN → IF (RemainingAmt <> 0) THEN → IF (FromServContractHeader."Contract Lines on Invoice") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916596` — `ServContractLine.SETRANGE("Contract Type",FromServContractHeader."Contract Type");`
- **record_filter** — IF (InvoicePrepaid AND FromServContractHeader.Prepaid) THEN → IF (RemainingAmt <> 0) THEN → IF (FromServContractHeader."Contract Lines on Invoice") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916597` — `ServContractLine.SETRANGE("Contract No.",FromServContractHeader."Contract No.");`
- **record_filter** — IF (InvoicePrepaid AND FromServContractHeader.Prepaid) THEN → IF (RemainingAmt <> 0) THEN → IF (FromServContractHeader."Contract Lines on Invoice") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916598` — `ServContractLine.SETRANGE("New Line",TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916645` — `ServContractLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916646` — `ServContractLine.SETRANGE("Contract Type",FromServContractHeader."Contract Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916647` — `ServContractLine.SETRANGE("Contract No.",FromServContractHeader."Contract No.");`
- **record_validation** — IF (InvoiceNow AND (NOT NonExpiredContractLineExists)) THEN → IF (NOT FromServContractHeader.Prepaid) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916656` — `FromServContractHeader.VALIDATE("Last Invoice Date",InvoiceTo)`
- **record_validation** — IF (InvoiceNow AND (NOT NonExpiredContractLineExists)) THEN → IF (NOT FromServContractHeader.Prepaid) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916658` — `FromServContractHeader.VALIDATE("Last Invoice Date",FromServContractHeader."Next Invoice Date");`
- **record_write** — IF (InvoiceNow AND (NOT NonExpiredContractLineExists)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916659` — `FromServContractHeader.MODIFY;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916662` — `FromServContractHeader.GET(ServContractHeader."Contract Type",ServContractHeader."Contract No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916664` — `FromServContractHeader.MODIFY;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916666` — `ServContractLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916667` — `ServContractLine.SETRANGE("Contract Type",FromServContractHeader."Contract Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916668` — `ServContractLine.SETRANGE("Contract No.",FromServContractHeader."Contract No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916669` — `ServContractLine.MODIFYALL("New Line",FALSE);`
- **message** — IF (NOT HideDialog) THEN → IF (ServHeaderNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916674` — `MESSAGE(Text016,ServHeaderNo);`

---

### Codeunit 5944.CheckServContract

- Depth: 0
- Call path: Codeunit 5944.CheckServContract
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 27

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 15 | READ | 2 |
| Table 5911 | READ | 1 |
| Table 5964 | READ | 8 |
| Table 5965 | READ | 1 |
| Table 5973 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (ServContractHeader.Status = ServContractHeader.Status::Signed) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916796` — `EXIT;`
- **error** — IF (ServContractHeader.Status = ServContractHeader.Status::Canceled) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916798` — `ERROR(Text024);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916799` — `ServContractHeader.TESTFIELD("Serv. Contract Acc. Gr. Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916800` — `ServContractHeader.TESTFIELD("Service Period");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916801` — `ServContractHeader.CALCFIELDS("Calcd. Annual Amount");`
- **error** — IF (ServContractHeader."Annual Amount" <> ServContractHeader."Calcd. Annual Amount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916804-2916805` — `ERROR(Text023,ServContractHeader.FIELDCAPTION("Annual Amount"),
          ServContractHeader.FIELDCAPTION("Calcd. Annual Amount"));`
- **error** — IF (ServContractHeader."Annual Amount" < 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916808` — `ERROR(Text019);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916809` — `ServContractAccGr.GET(ServContractHeader."Serv. Contract Acc. Gr. Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916810` — `ServContractAccGr.TESTFIELD("Non-Prepaid Contract Acc.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916811` — `GLAcc.GET(ServContractAccGr."Non-Prepaid Contract Acc.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916812` — `GLAcc.TESTFIELD("Direct Posting");`
- **record_validation** — IF (ServContractHeader.Prepaid) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916815` — `ServContractAccGr.TESTFIELD("Prepaid Contract Acc.");`
- **record_lookup** — IF (ServContractHeader.Prepaid) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916816` — `GLAcc.GET(ServContractAccGr."Prepaid Contract Acc.");`
- **record_validation** — IF (ServContractHeader.Prepaid) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916817` — `GLAcc.TESTFIELD("Direct Posting");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916820` — `ServContractLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916821` — `ServContractLine.SETRANGE("Contract Type",ServContractHeader."Contract Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916822` — `ServContractLine.SETRANGE("Contract No.",ServContractHeader."Contract No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916823` — `ServContractLine.SETRANGE("Line Amount",0);`
- **error** — IF (ServContractLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916825-2916828` — `ERROR(
          Text004,
          ServContractHeader."Contract No.",
          ServContractLine.FIELDCAPTION("Line Amount"));`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916830` — `ServContractHeader.TESTFIELD("Starting Date");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916833` — `ServMgtSetup.GET;`
- **record_validation** — IF (ServMgtSetup."Salesperson Mandatory") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916835` — `ServContractHeader.TESTFIELD("Salesperson Code");`
- **record_filter** — IF (ServMgtSetup."Contract Rsp. Time Mandatory") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916840` — `ServContractLine.RESET;`
- **record_filter** — IF (ServMgtSetup."Contract Rsp. Time Mandatory") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916841` — `ServContractLine.SETRANGE("Contract Type",ServContractHeader."Contract Type");`
- **record_filter** — IF (ServMgtSetup."Contract Rsp. Time Mandatory") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916842` — `ServContractLine.SETRANGE("Contract No.",ServContractHeader."Contract No.");`
- **record_filter** — IF (ServMgtSetup."Contract Rsp. Time Mandatory") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916843` — `ServContractLine.SETRANGE("Response Time (Hours)",0);`
- **record_validation** — IF (ServMgtSetup."Contract Rsp. Time Mandatory") THEN → IF (ServContractLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916845` — `ServContractLine.FIELDERROR("Response Time (Hours)");`

---

### Codeunit 5944.CheckServContractNextInvoiceDate

- Depth: 0
- Call path: Codeunit 5944.CheckServContractNextInvoiceDate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **error** — IF (ServContractHeader."Invoice Period" <> ServContractHeader."Invoice Period"::None) THEN → IF (ServContractHeader.Prepaid) THEN → IF (CALCDATE('<-CM>',ServContractHeader."Next Invoice Date") <> ServContractHeader."Next Invoice Date") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916859` — `ERROR(Text003,ServContractHeader.FIELDCAPTION("Next Invoice Date"));`
- **exit** — IF (ServContractHeader."Invoice Period" <> ServContractHeader."Invoice Period"::None) THEN → IF (ServContractHeader.Prepaid) ELSE → IF (CALCDATE('<CM>',ServContractHeader."Next Invoice Date") <> ServContractHeader."Next Invoice Date") THEN → IF (NOT HideDialog) THEN → IF (NOT CONFIRM(
                   STRSUBSTNO(
                     Text005,
                     ServContractHeader.FIELDCAPTION("Next Invoice Date")))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916870` — `EXIT;`

---

### Codeunit 5944.CheckServContractNextPlannedServiceDate

- Depth: 0
- Call path: Codeunit 5944.CheckServContractNextPlannedServiceDate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5964 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916878` — `ServContractLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916879` — `ServContractLine.SETRANGE("Contract Type",ServContractHeader."Contract Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916880` — `ServContractLine.SETRANGE("Contract No.",ServContractHeader."Contract No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916881` — `ServContractLine.SETRANGE("Next Planned Service Date",0D);`
- **exit** — IF (ServContractLine.FINDFIRST) THEN → IF (NOT
           CONFIRM(
             Text022,
             TRUE,
             ServContractLine.FIELDCAPTION("Next Planned Service Date"))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916889` — `EXIT;`

---

### Codeunit 5944.CheckServContractNonZeroAmounts

- Depth: 0
- Call path: Codeunit 5944.CheckServContractNonZeroAmounts
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **error** — IF (ServContractHeader."Invoice Period" <> ServContractHeader."Invoice Period"::None) THEN → IF (ServContractHeader."Annual Amount" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916896` — `ERROR(Text020);`
- **record_validation** — IF (ServContractHeader."Invoice Period" <> ServContractHeader."Invoice Period"::None) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916897` — `ServContractHeader.TESTFIELD("Amount per Period");`

---

### Codeunit 5944.CheckServContractQuote

- Depth: 0
- Call path: Codeunit 5944.CheckServContractQuote
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 30

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 15 | READ | 2 |
| Table 5911 | READ | 1 |
| Table 5940 | READ | 1 |
| Table 5964 | READ | 13 |
| Table 5965 | READ | 1 |
| Table 5973 | READ | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916728` — `FromServContractHeader.TESTFIELD("Serv. Contract Acc. Gr. Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916729` — `FromServContractHeader.TESTFIELD("Service Period");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916730` — `FromServContractHeader.CALCFIELDS("Calcd. Annual Amount");`
- **error** — IF (FromServContractHeader."Calcd. Annual Amount" < 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916732` — `ERROR(Text019);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916733` — `FromServContractHeader.TESTFIELD("Annual Amount",FromServContractHeader."Calcd. Annual Amount");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916734` — `ServContractAccGr.GET(FromServContractHeader."Serv. Contract Acc. Gr. Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916735` — `ServContractAccGr.TESTFIELD("Non-Prepaid Contract Acc.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916736` — `GLAcc.GET(ServContractAccGr."Non-Prepaid Contract Acc.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916737` — `GLAcc.TESTFIELD("Direct Posting");`
- **record_validation** — IF (FromServContractHeader.Prepaid) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916740` — `ServContractAccGr.TESTFIELD("Prepaid Contract Acc.");`
- **record_lookup** — IF (FromServContractHeader.Prepaid) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916741` — `GLAcc.GET(ServContractAccGr."Prepaid Contract Acc.");`
- **record_validation** — IF (FromServContractHeader.Prepaid) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916742` — `GLAcc.TESTFIELD("Direct Posting");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916745` — `FromServContractLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916746` — `FromServContractLine.SETRANGE("Contract Type",FromServContractHeader."Contract Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916747` — `FromServContractLine.SETRANGE("Contract No.",FromServContractHeader."Contract No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916748` — `FromServContractLine.SETRANGE("Line Amount",0);`
- **error** — IF (FromServContractLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916750-2916753` — `ERROR(
          Text001,
          FromServContractHeader."Contract No.",
          FromServContractLine.FIELDCAPTION("Line Amount"));`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916755` — `FromServContractHeader.TESTFIELD("Starting Date");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916758` — `FromServContractLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916759` — `FromServContractLine.SETRANGE("Contract Type",FromServContractHeader."Contract Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916760` — `FromServContractLine.SETRANGE("Contract No.",FromServContractHeader."Contract No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916761` — `FromServContractLine.SETFILTER("Service Item No.",'<>%1','');`
- **record_lookup** — IF (FromServContractLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916763-2916764` — `REPEAT
          ServItem.GET(FromServContractLine."Service Item No.");`
- **error** — IF (ServItem."Customer No." <> FromServContractHeader."Customer No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916766-2916769` — `ERROR(
              Text021,
              FromServContractHeader."Contract No.",
              FromServContractHeader."Customer No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916772` — `ServMgtSetup.GET;`
- **record_validation** — IF (ServMgtSetup."Salesperson Mandatory") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916774` — `FromServContractHeader.TESTFIELD("Salesperson Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916777` — `FromServContractLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916778` — `FromServContractLine.SETRANGE("Contract Type",FromServContractHeader."Contract Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916779` — `FromServContractLine.SETRANGE("Contract No.",FromServContractHeader."Contract No.");`
- **record_validation** — IF (FromServContractLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916781-2916783` — `REPEAT
          IF ServMgtSetup."Contract Rsp. Time Mandatory" THEN
            FromServContractLine.TESTFIELD("Response Time (Hours)");`

---

### Codeunit 5944.CopyServComments

- Depth: 0
- Call path: Codeunit 5944.CopyServComments
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5906 | READ | 5 |
| Table 5906 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916965` — `FromServCommentLine.SETRANGE("Table Name",FromServCommentLine."Table Name"::"Service Contract");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916966` — `FromServCommentLine.SETRANGE("Table Subtype",FromServContractHeader."Contract Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916967` — `FromServCommentLine.SETRANGE("No.",FromServContractHeader."Contract No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916977` — `ToServCommentLine.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916979` — `FromServCommentLine.DELETEALL;`

---

### Codeunit 5944.CreateServiceLinesLedgerEntries

- Depth: 0
- Call path: Codeunit 5944.CreateServiceLinesLedgerEntries
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5900 | READ | 1 |
| Table 5964 | READ | 5 |
| Table 5965 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916910` — `ServHeader.GET(ServHeader."Document Type"::Invoice,ServHeaderNo);`
- **record_filter** — IF (ServContractHeader."Contract Lines on Invoice") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916912` — `ServContractLine.RESET;`
- **record_filter** — IF (ServContractHeader."Contract Lines on Invoice") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916913` — `ServContractLine.SETRANGE("Contract Type",ServContractHeader."Contract Type");`
- **record_filter** — IF (ServContractHeader."Contract Lines on Invoice") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916914` — `ServContractLine.SETRANGE("Contract No.",ServContractHeader."Contract No.");`
- **record_filter** — IF (ServContractHeader."Contract Lines on Invoice") THEN → IF (NewLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916916` — `ServContractLine.SETRANGE("New Line",TRUE);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916956` — `ServContractHeader.MODIFY;`

---

### Codeunit 5944.ModifyToServContractLineNewLine

- Depth: 0
- Call path: Codeunit 5944.ModifyToServContractLineNewLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5964 | READ | 4 |
| Table 5964 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916984` — `ToServContractLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916985` — `ToServContractLine.SETRANGE("Contract Type",ToServContractHeader."Contract Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916986` — `ToServContractLine.SETRANGE("Contract No.",ToServContractHeader."Contract No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916990` — `ToServContractLine.MODIFY;`

---

### Codeunit 5944.SetHideDialog

- Depth: 0
- Call path: Codeunit 5944.SetHideDialog
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5944.SetInvoicing

- Depth: 0
- Call path: Codeunit 5944.SetInvoicing
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916687` — `EXIT;`

---

### Codeunit 5944.SignContract

- Depth: 0
- Call path: Codeunit 5944.SignContract
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 19

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5911 | READ | 1 |
| Table 5964 | READ | 8 |
| Table 5965 | READ | 1 |
| Table 5906 | WRITE | 1 |
| Table 5964 | WRITE | 2 |
| Table 5965 | WRITE | 2 |

**Source-level effects by branch**

- **exit** — IF (NOT HideDialog) THEN → IF (NOT CONFIRM(Text010,TRUE,FromServContractHeader."Contract No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916213` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916215` — `ServContractHeader.GET(FromServContractHeader."Contract Type",FromServContractHeader."Contract No.");`
- **record_validation** — IF (InvoiceNow) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916236` — `ServContractHeader.VALIDATE("Last Invoice Period End",InvoiceTo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916239` — `ServContractLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916240` — `ServContractLine.SETRANGE("Contract Type",FromServContractHeader."Contract Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916241` — `ServContractLine.SETRANGE("Contract No.",FromServContractHeader."Contract No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916245` — `ServContractLine.MODIFY;`
- **record_validation** — IF (InvoicingStartingPeriod AND
         NOT ServContractHeader.Prepaid AND
         InvoiceNow) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916255` — `ServContractHeader.VALIDATE("Last Invoice Date",InvoiceTo);`
- **record_write** — IF (InvoicingStartingPeriod AND
         NOT ServContractHeader.Prepaid AND
         InvoiceNow) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916256` — `ServContractHeader.MODIFY;`
- **record_lookup** — IF (InvoiceNow) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916260` — `ServMgtSetup.GET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916271` — `ServContractHeader.MODIFY;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916273` — `ServContractLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916274` — `ServContractLine.SETRANGE("Contract Type",ServContractHeader."Contract Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916275` — `ServContractLine.SETRANGE("Contract No.",ServContractHeader."Contract No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916279` — `ServContractLine.MODIFY;`
- **message** — IF (NOT HideDialog) THEN → IF (ServHeaderNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916293` — `MESSAGE(Text016,ServHeaderNo);`
- **record_filter** — IF (ServContractHeader.Status=ServContractHeader.Status::Signed) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916304` — `ServCL.RESET;`
- **record_write** — IF (ServContractHeader.Status=ServContractHeader.Status::Signed) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916358` — `ServCL.INSERT;`
- **commit** — IF (ServContractHeader.Status=ServContractHeader.Status::Signed) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916359` — `COMMIT;`

---

### Codeunit 5944.SignContractQuote

- Depth: 0
- Call path: Codeunit 5944.SignContractQuote
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 36

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5910 | READ | 4 |
| Table 5911 | READ | 1 |
| Table 5964 | READ | 10 |
| Table 5970 | READ | 5 |
| Table 5972 | READ | 4 |
| Table 5910 | WRITE | 2 |
| Table 5964 | WRITE | 2 |
| Table 5965 | WRITE | 4 |
| Table 5970 | WRITE | 1 |
| Table 5972 | WRITE | 2 |

**Source-level effects by branch**

- **exit** — IF (NOT HideDialog) THEN → IF (NOT CONFIRM(Text011,TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916060` — `EXIT;`
- **record_filter** — IF (NOT HideDialog) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916063` — `FromServContractLine.RESET;`
- **record_filter** — IF (NOT HideDialog) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916064` — `FromServContractLine.SETRANGE("Contract Type",FromServContractHeader."Contract Type");`
- **record_filter** — IF (NOT HideDialog) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916065` — `FromServContractLine.SETRANGE("Contract No.",FromServContractHeader."Contract No.");`
- **record_filter** — IF (NOT HideDialog) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916066` — `FromServContractLine.SETRANGE("Next Planned Service Date",0D);`
- **exit** — IF (NOT HideDialog) THEN → IF (FromServContractLine.FINDFIRST) THEN → IF (NOT
             CONFIRM(Text022,TRUE,FromServContractLine.FIELDCAPTION("Next Planned Service Date"))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916071` — `EXIT;`
- **record_validation** — IF (InvoiceNow) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916097` — `ToServContractHeader.VALIDATE("Last Invoice Period End",InvoiceTo);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916099` — `ToServContractHeader.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916105` — `FiledServContractHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916106` — `FiledServContractHeader.SETCURRENTKEY("Contract Type Relation","Contract No. Relation");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916107` — `FiledServContractHeader.SETRANGE("Contract Type Relation",FromServContractHeader."Contract Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916108` — `FiledServContractHeader.SETRANGE("Contract No. Relation",FromServContractHeader."Contract No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916114` — `FiledServContractHeader2.MODIFY;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916117` — `FromServContractLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916118` — `FromServContractLine.SETRANGE("Contract Type",FromServContractHeader."Contract Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916119` — `FromServContractLine.SETRANGE("Contract No.",FromServContractHeader."Contract No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916127` — `ToServContractLine.INSERT(TRUE);`
- **record_validation** — IF (InvoicingStartingPeriod AND NOT ToServContractHeader.Prepaid AND InvoiceNow) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916137` — `ToServContractHeader.VALIDATE("Last Invoice Date",InvoiceTo);`
- **record_write** — IF (InvoicingStartingPeriod AND NOT ToServContractHeader.Prepaid AND InvoiceNow) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916138` — `ToServContractHeader.MODIFY;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916143` — `ToServContractHeader.MODIFY;`
- **record_lookup** — IF (InvoiceNow) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916147` — `ServMgtSetup.GET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916151` — `FromContractServDisc.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916152` — `FromContractServDisc.SETRANGE("Contract Type",FromServContractHeader."Contract Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916153` — `FromContractServDisc.SETRANGE("Contract No.",FromServContractHeader."Contract No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916160` — `FromContractServDisc.DELETE;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916170` — `FromServContractLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916171` — `FromServContractLine.SETRANGE("Contract Type",FromServContractHeader."Contract Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916172` — `FromServContractLine.SETRANGE("Contract No.",FromServContractHeader."Contract No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916173` — `FromServContractLine.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916174` — `FromServContractHeader.DELETE;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916176` — `FromServHour.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916177` — `FromServHour.SETRANGE("Service Contract Type",FromServHour."Service Contract Type"::Quote);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916178` — `FromServHour.SETRANGE("Service Contract No.",ToServContractHeader."Contract No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916184` — `ToServHour.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916187` — `FromServHour.DELETEALL;`
- **message** — IF (NOT HideDialog) THEN → IF (ServHeaderNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2916193` — `MESSAGE(Text016,ServHeaderNo);`

---

### Codeunit 447.CopyLinks

- Depth: 1
- Call path: Codeunit 5944.SignContractQuote → Codeunit 447.CopyLinks
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5940.CalcContractAmount

- Depth: 1
- Call path: Codeunit 5944.SignContract → Codeunit 5940.CalcContractAmount
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5964 | READ | 6 |

**Source-level effects by branch**

- **exit** — IF (ServContractHeader."Expiration Date" <> 0D) THEN → IF (ServContractHeader."Expiration Date" < PeriodStarts) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914903` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914910` — `ServContractLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914911` — `ServContractLine.SETRANGE("Contract Type",ServContractHeader."Contract Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914912` — `ServContractLine.SETRANGE("Contract No.",ServContractHeader."Contract No.");`
- **record_filter** — IF (ServContractHeader.Prepaid) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914914` — `ServContractLine.SETFILTER("Starting Date",'<=%1',ServContractHeader."Next Invoice Date")`
- **record_filter** — IF (ServContractHeader.Prepaid) ELSE → IF (ServContractHeader."Last Invoice Date" <> 0D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914918` — `ServContractLine.SETFILTER("Invoiced to Date",'%1|%2',ServContractHeader."Last Invoice Date",0D);`

---

### Codeunit 5940.CopyCheckSCDimToTempSCDim

- Depth: 1
- Call path: Codeunit 5944.CheckServContract → Codeunit 5940.CopyCheckSCDimToTempSCDim
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5940.CreateDetailedServLine

- Depth: 1
- Call path: Codeunit 5944.AddendumToContract → Codeunit 5940.CreateDetailedServLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 12

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 18 | READ | 1 |
| Table 5902 | READ | 3 |
| Table 5911 | READ | 1 |
| Table 5965 | READ | 1 |
| Table 7 | READ | 2 |
| Table 5902 | WRITE | 2 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914329` — `ServContractHeader.GET(ContractType,ContractNo);`
- **exit** — IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914331` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914334` — `ServLine.SETRANGE("Document Type",ServLine."Document Type"::Invoice);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914335` — `ServLine.SETRANGE("Document No.",ServHeader."No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914344` — `Cust.GET(ServContractHeader."Bill-to Customer No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914345` — `ServLine.RESET;`
- **record_lookup** — IF (FirstLine OR NewContract) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914348` — `ServMgtSetup.GET;`
- **record_lookup** — IF (FirstLine) THEN → IF (ServMgtSetup."Contract Line Inv. Text Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914358` — `StdText.GET(ServMgtSetup."Contract Line Inv. Text Code");`
- **record_write** — IF (FirstLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914362` — `ServLine.INSERT;`
- **record_lookup** — IF (NewContract) THEN → IF (ServMgtSetup."Contract Inv. Line Text Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914373` — `StdText.GET(ServMgtSetup."Contract Inv. Line Text Code");`
- **error** — IF (NewContract) THEN → IF (ServMgtSetup."Contract Inv. Line Text Code" <> '') THEN → IF (STRLEN(TempServLineDescription) > MAXSTRLEN(ServLine.Description)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914376-2914380` — `ERROR(
              Text013,
              ServLine.TABLECAPTION,ServLine.FIELDCAPTION(Description),
              StdText.TABLECAPTION,StdText.Code,StdText.FIELDCAPTION(Description),
              FORMAT(STRLEN(TempServLineDescription) - MAXSTRLEN(ServLine.Description)));`
- **record_write** — IF (NewContract) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914384` — `ServLine.INSERT;`

---

### Codeunit 5940.CreateHeadingServLine

- Depth: 1
- Call path: Codeunit 5944.AddendumToContract → Codeunit 5940.CreateHeadingServLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 18 | READ | 1 |
| Table 5902 | READ | 3 |
| Table 5911 | READ | 1 |
| Table 5965 | READ | 1 |
| Table 7 | READ | 1 |
| Table 5902 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915364` — `ServContractHeader.GET(ContractType,ContractNo);`
- **exit** — IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915366` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915369` — `ServLine.SETRANGE("Document Type",ServLine."Document Type"::Invoice);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915370` — `ServLine.SETRANGE("Document No.",ServHeader."No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915373` — `Cust.GET(ServContractHeader."Bill-to Customer No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915374` — `ServMgtSetup.GET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915375` — `ServLine.RESET;`
- **record_lookup** — IF (ServMgtSetup."Contract Inv. Line Text Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915383` — `StdText.GET(ServMgtSetup."Contract Inv. Line Text Code");`
- **error** — IF (ServMgtSetup."Contract Inv. Line Text Code" <> '') THEN → IF (STRLEN(TempServLineDescription) > MAXSTRLEN(ServLine.Description)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915386-2915388` — `ERROR(Text013,ServLine.TABLECAPTION,ServLine.FIELDCAPTION(Description),
            StdText.TABLECAPTION,StdText.Code,StdText.FIELDCAPTION(Description),
            FORMAT(STRLEN(TempServLineDescription) - MAXSTRLEN(ServLine.Description)));`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915392` — `ServLine.INSERT;`

---

### Codeunit 5940.CreateServHeader

- Depth: 1
- Call path: Codeunit 5944.AddendumToContract → Codeunit 5940.CreateServHeader
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 18 | READ | 2 |
| Table 5911 | READ | 1 |
| Table 98 | READ | 1 |
| Table 5900 | WRITE | 2 |

**Source-level effects by branch**

- **exit** — IF (ServContract2."Invoice Period" = ServContract2."Invoice Period"::None) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914185` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914194` — `ServMgtSetup.GET ;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914195` — `ServMgtSetup.TESTFIELD("Contract Invoice Nos.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914199` — `ServHeader2.INSERT(TRUE);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914205` — `ServHeader2.VALIDATE("Bill-to Customer No.",ServContract2."Bill-to Customer No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914207` — `ServHeader2.VALIDATE("Ship-to Code",ServContract2."Ship-to Code");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914208` — `Cust.GET(ServHeader2."Customer No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914213` — `Cust.TESTFIELD("Gen. Bus. Posting Group");`
- **record_validation** — IF (NOT ContractExists) THEN → IF (ServHeader2."Customer No." = ServContract2."Customer No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914227` — `ServHeader2.VALIDATE("Ship-to Code",ServContract2."Ship-to Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914228` — `ServHeader2.VALIDATE("Posting Date",PostDate);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914229` — `ServHeader2.VALIDATE("Document Date",PostDate);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914232` — `GLSetup.GET;`
- **record_lookup** — IF (GLSetup."Bill-to/Sell-to VAT Calc." = GLSetup."Bill-to/Sell-to VAT Calc."::"Bill-to/Pay-to No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914234` — `Cust2.GET(ServContract2."Bill-to Customer No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914242` — `ServHeader2.VALIDATE("Payment Terms Code",ServContract2."Payment Terms Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914248-2914249` — `ServHeader2.VALIDATE("Location Code",
        UserMgt.GetLocation(2,Cust."Location Code",ServContract2."Responsibility Center"));`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914250` — `ServHeader2.MODIFY;`

---

### Codeunit 5940.CreateServiceLedgerEntry

- Depth: 1
- Call path: Codeunit 5944.AddendumToContract → Codeunit 5940.CreateServiceLedgerEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 18

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5907 | READ | 2 |
| Table 5964 | READ | 11 |
| Table 5965 | READ | 2 |
| Table 5907 | WRITE | 5 |
| Table 5964 | WRITE | 2 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2913901` — `ServiceContractHeaderFound := ServContractHeader.GET(ContractType,ContractNo);`
- **exit** — IF (NOT ServiceContractHeaderFound OR (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2913903` — `EXIT;`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2913905` — `ServContractHeader.CALCFIELDS("Calcd. Annual Amount");`
- **record_filter** — IF (ServContractHeader.Prepaid AND NOT SigningContract) THEN → IF (AddingNewLines) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2913919` — `ServContractLine.SETRANGE("New Line",TRUE)`
- **record_filter** — IF (ServContractHeader.Prepaid AND NOT SigningContract) THEN → IF (AddingNewLines) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2913921` — `ServContractLine.SETFILTER("Starting Date",'<=%1',ServContractHeader."Next Invoice Date");`
- **record_write** — IF (ServContractHeader.Prepaid AND NOT SigningContract) THEN → IF (ServContractLine.FIND('-')) THEN → IF ((InvFrom <= ServContractLine."Contract Expiration Date") OR
               (ServContractLine."Contract Expiration Date" = 0D)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2913993` — `ServLedgEntry.INSERT;`
- **record_write** — IF (ServContractHeader.Prepaid AND NOT SigningContract) THEN → IF (ServContractLine.FIND('-')) THEN → IF (Days <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914041` — `ServLedgEntry.INSERT;`
- **record_write** — IF (ServContractHeader.Prepaid AND NOT SigningContract) THEN → IF (ServContractLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914048` — `ServContractLine.MODIFY;`
- **record_filter** — IF (AddingNewLines) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914063` — `ServContractLine.SETRANGE("New Line",TRUE)`
- **record_filter** — IF (AddingNewLines) ELSE → IF (NOT SigningContract) THEN → IF (ServContractHeader."Last Invoice Date" <> 0D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914067` — `ServContractLine.SETFILTER("Invoiced to Date",'%1|%2',ServContractHeader."Last Invoice Date",0D)`
- **record_filter** — IF (AddingNewLines) ELSE → IF (NOT SigningContract) THEN → IF (ServContractHeader."Last Invoice Date" <> 0D) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914069` — `ServContractLine.SETRANGE("Invoiced to Date",0D);`
- **record_filter** — IF (AddingNewLines) ELSE → IF (NOT SigningContract) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914070` — `ServContractLine.SETFILTER("Starting Date",'<=%1',InvFrom);`
- **record_filter** — IF (AddingNewLines) ELSE → IF (NOT SigningContract) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914072` — `ServContractLine.SETFILTER("Starting Date",'<=%1',InvTo);`
- **record_write** — IF (((InvFrom <= ServContractLine."Contract Expiration Date") OR
                (ServContractLine."Contract Expiration Date" = 0D)) AND ProcessSigningSLECreation) THEN → IF ((LineInvFrom <> 0D) AND (LineInvFrom <= InvTo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914130` — `ServLedgEntry.INSERT;`
- **record_write** — IF (((InvFrom <= ServContractLine."Contract Expiration Date") OR
                (ServContractLine."Contract Expiration Date" = 0D)) AND ProcessSigningSLECreation) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914137` — `ServContractLine.MODIFY;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914141` — `ServLedgEntry.GET(FirstLineEntry);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914143` — `ServLedgEntry.MODIFY;`
- **record_write** — IF (ServLedgEntry.GET(LastEntry) AND (NOT YearContractCorrection)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914161` — `ServLedgEntry.MODIFY;`

---

### Codeunit 5940.CreateServLine

- Depth: 1
- Call path: Codeunit 5944.AddendumToContract → Codeunit 5940.CreateServLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 15 | READ | 2 |
| Table 5902 | READ | 3 |
| Table 5907 | READ | 4 |
| Table 5965 | READ | 1 |
| Table 5973 | READ | 2 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914267` — `ServContractHeader.GET(ContractType,ContractNo);`
- **exit** — IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914269` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914271` — `ServLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914272` — `ServLine.SETRANGE("Document Type",ServLine."Document Type"::Invoice);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914273` — `ServLine.SETRANGE("Document No.",ServHeader."No.");`
- **record_validation** — IF (ServContractHeader.Prepaid AND NOT SignningContract) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914278` — `ServContractHeader.TESTFIELD("Serv. Contract Acc. Gr. Code");`
- **record_lookup** — IF (ServContractHeader.Prepaid AND NOT SignningContract) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914279` — `ServContractAccGr.GET(ServContractHeader."Serv. Contract Acc. Gr. Code");`
- **record_validation** — IF (ServContractHeader.Prepaid AND NOT SignningContract) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914280` — `ServContractAccGr.TESTFIELD("Prepaid Contract Acc.");`
- **record_lookup** — IF (ServContractHeader.Prepaid AND NOT SignningContract) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914281` — `GlAcc.GET(ServContractAccGr."Prepaid Contract Acc.");`
- **record_validation** — IF (ServContractHeader.Prepaid AND NOT SignningContract) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914282` — `GlAcc.TESTFIELD("Direct Posting");`
- **record_validation** — IF (ServContractHeader.Prepaid AND NOT SignningContract) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914284` — `ServContractHeader.TESTFIELD("Serv. Contract Acc. Gr. Code");`
- **record_lookup** — IF (ServContractHeader.Prepaid AND NOT SignningContract) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914285` — `ServContractAccGr.GET(ServContractHeader."Serv. Contract Acc. Gr. Code");`
- **record_validation** — IF (ServContractHeader.Prepaid AND NOT SignningContract) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914286` — `ServContractAccGr.TESTFIELD("Non-Prepaid Contract Acc.");`
- **record_lookup** — IF (ServContractHeader.Prepaid AND NOT SignningContract) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914287` — `GlAcc.GET(ServContractAccGr."Non-Prepaid Contract Acc.");`
- **record_validation** — IF (ServContractHeader.Prepaid AND NOT SignningContract) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914288` — `GlAcc.TESTFIELD("Direct Posting");`
- **record_filter** — IF (ServiceLedgerEntry.GET(ServiceApplyEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914293` — `ServiceLedgerEntry.SETRANGE("Entry No.",ServiceApplyEntry,ServiceLedgerEntry."Apply Until Entry No.");`

---

### Codeunit 5940.FindFirstPrepaidTransaction

- Depth: 1
- Call path: Codeunit 5944.AddendumToContract → Codeunit 5940.FindFirstPrepaidTransaction
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5907 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914697` — `ServLedgEntry.SETCURRENTKEY(Type,"No.","Entry Type","Moved from Prepaid Acc.","Posting Date",Open);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914698` — `ServLedgEntry.SETRANGE(Type,ServLedgEntry.Type::"Service Contract");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914699` — `ServLedgEntry.SETRANGE("No.",ContractNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914700` — `ServLedgEntry.SETRANGE("Moved from Prepaid Acc.",FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914701` — `ServLedgEntry.SETRANGE(Prepaid,TRUE);`
- **exit** — IF (ServLedgEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914703` — `EXIT(ServLedgEntry."Posting Date");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914705` — `EXIT(0D);`

---

### Codeunit 5940.FinishCodeunit

- Depth: 1
- Call path: Codeunit 5944.AddendumToContract → Codeunit 5940.FinishCodeunit
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5934 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915095` — `ServiceRegister.INSERT;`

---

### Codeunit 5940.InitCodeUnit

- Depth: 1
- Call path: Codeunit 5944.AddendumToContract → Codeunit 5940.InitCodeUnit
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 242 | READ | 1 |
| Table 5934 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915072` — `ServiceRegister.RESET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915086` — `SourceCodeSetup.GET;`

---

### Codeunit 5940.NoOfMonthsAndMPartsInPeriod

- Depth: 1
- Call path: Codeunit 5944.AddendumToContract → Codeunit 5940.NoOfMonthsAndMPartsInPeriod
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (Day1 > Day2) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914867` — `EXIT;`
- **exit** — IF ((Day1 = 0D) OR (Day2 = 0D)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2914869` — `EXIT;`

---

### Table 4.InitRoundingPrecision

- Depth: 1
- Call path: Codeunit 5944.AddendumToContract → Table 4.InitRoundingPrecision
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
  - Evidence: `AllObjects.txt:386` — `GLSetup.GET;`

---

### Table 5964.SuspendStatusCheck

- Depth: 1
- Call path: Codeunit 5944.SignContractQuote → Table 5964.SuspendStatusCheck
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 5967.LogContractChange

- Depth: 1
- Call path: Codeunit 5944.SignContract → Table 5967.LogContractChange
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5967 | READ | 2 |
| Table 5967 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:178505` — `ContractChangeLog.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:178507` — `ContractChangeLog.SETRANGE("Contract No.",ContractNo);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:178537` — `ContractChangeLog.INSERT;`

---

### Table 5969.AddEntry

- Depth: 1
- Call path: Codeunit 5944.SignContract → Table 5969.AddEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5965 | READ | 1 |
| Table 5969 | READ | 1 |
| Table 5969 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:178749` — `ContractGainLossEntry.RESET;`
- **record_lookup** — IF (ContractNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:178757` — `ServContract.GET(ContractType,ContractNo)`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:178773` — `ContractGainLossEntry.INSERT;`

---

### Table 5970.FileQuotationBeforeSigning

- Depth: 1
- Call path: Codeunit 5944.AddendumToContract → Table 5970.FileQuotationBeforeSigning
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 396.InitSeries

- Depth: 2
- Call path: Codeunit 5944.AddendumToContract → Codeunit 5940.CreateServHeader → Codeunit 396.InitSeries
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 308 | READ | 3 |

**Source-level effects by branch**

- **record_lookup** — IF (NewNo = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2796860` — `NoSeries.GET(DefaultNoSeriesCode);`
- **error** — IF (NewNo = '') THEN → IF (NOT NoSeries."Default Nos.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2796862-2796865` — `ERROR(
            Text002 +
            Text003,
            NoSeries.FIELDCAPTION("Default Nos."),NoSeries.TABLECAPTION,NoSeries.Code);`
- **record_lookup** — IF (NewNo = '') THEN → IF (OldNoSeriesCode <> '') THEN → IF (NOT NoSeries.FIND) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2796871` — `NoSeries.GET(DefaultNoSeriesCode);`

---

### Codeunit 447.ResetNotifyOnLinks

- Depth: 2
- Call path: Codeunit 5944.SignContractQuote → Codeunit 447.CopyLinks → Codeunit 447.ResetNotifyOnLinks
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 2000000068 | READ | 3 |
| Table 2000000068 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2820208` — `RecordLink.SETRANGE("Record ID",RecRef.RECORDID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2820209` — `RecordLink.SETRANGE(Notify,TRUE);`
- **record_write** — IF (NOT RecordLink.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2820211` — `RecordLink.MODIFYALL(Notify,FALSE);`

---

### Codeunit 5700.GetLocation

- Depth: 2
- Call path: Codeunit 5944.AddendumToContract → Codeunit 5940.CreateServHeader → Codeunit 5700.GetLocation
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5714 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (AccLocation <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2881451` — `EXIT(AccLocation);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2881453` — `EXIT(UserLocation);`

---

### Codeunit 5940.CalcContractLineAmount

- Depth: 2
- Call path: Codeunit 5944.AddendumToContract → Codeunit 5940.CreateServiceLedgerEntry → Codeunit 5940.CalcContractLineAmount
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5940.CalcInvoicedToDate

- Depth: 2
- Call path: Codeunit 5944.AddendumToContract → Codeunit 5940.CreateServiceLedgerEntry → Codeunit 5940.CalcInvoicedToDate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5940.CalcServLedgEntryAmounts

- Depth: 2
- Call path: Codeunit 5944.AddendumToContract → Codeunit 5940.CreateServiceLedgerEntry → Codeunit 5940.CalcServLedgEntryAmounts
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5907 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915684` — `ServLedgEntry2.SETCURRENTKEY("Service Contract No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915685` — `ServLedgEntry2.SETRANGE("Service Contract No.",ServContractLine."Contract No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915686` — `ServLedgEntry2.SETRANGE("Service Item No. (Serviced)",ServContractLine."Service Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915687` — `ServLedgEntry2.SETRANGE("Entry Type",ServLedgEntry2."Entry Type"::Sale);`

---

### Codeunit 5940.CalcServLedgEntryDiscountPct

- Depth: 2
- Call path: Codeunit 5944.AddendumToContract → Codeunit 5940.CreateServiceLedgerEntry → Codeunit 5940.CalcServLedgEntryDiscountPct
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5940.CheckDimComb

- Depth: 2
- Call path: Codeunit 5944.CheckServContract → Codeunit 5940.CopyCheckSCDimToTempSCDim → Codeunit 5940.CheckDimComb
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (NOT DimMgt.CheckDimIDComb(ServContract."Dimension Set ID")) THEN → IF (LineNo = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915108-2915110` — `ERROR(
            Text008,
            ServContract."Contract Type",ServContract."Contract No.",DimMgt.GetDimCombErr);`

---

### Codeunit 5940.CheckDimValuePosting

- Depth: 2
- Call path: Codeunit 5944.CheckServContract → Codeunit 5940.CopyCheckSCDimToTempSCDim → Codeunit 5940.CheckDimValuePosting
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 13 | REF | 1 |
| Table 18 | REF | 1 |
| Table 5714 | REF | 1 |
| Table 5968 | REF | 1 |

**Source-level effects by branch**

- **error** — IF (LineNo = 0) THEN → IF (NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,ServContract."Dimension Set ID")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915128-2915130` — `ERROR(
            Text009,
            ServContract."Contract Type",ServContract."Contract No.",DimMgt.GetDimValuePostingErr);`

---

### Codeunit 5940.CheckServiceContractHeaderAmts

- Depth: 2
- Call path: Codeunit 5944.AddendumToContract → Codeunit 5940.CreateServiceLedgerEntry → Codeunit 5940.CheckServiceContractHeaderAmts
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (ServiceContractHeader."Calcd. Annual Amount" <> ServiceContractHeader."Annual Amount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915472-2915477` — `ERROR(
          Text000,
          ServLedgEntry2.TABLECAPTION,
          ServiceContractHeader."Contract No.",
          ServiceContractHeader.FIELDCAPTION("Calcd. Annual Amount"),
          ServiceContractHeader.FIELDCAPTION("Annual Amount"));`

---

### Codeunit 5940.CountLineInvFrom

- Depth: 2
- Call path: Codeunit 5944.AddendumToContract → Codeunit 5940.CreateServiceLedgerEntry → Codeunit 5940.CountLineInvFrom
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5940.CreateServLinesDesc

- Depth: 2
- Call path: Codeunit 5944.AddendumToContract → Codeunit 5940.CreateDetailedServLine → Codeunit 5940.CreateServLinesDesc
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5940.FilterServContractLine

- Depth: 2
- Call path: Codeunit 5944.AddendumToContract → Codeunit 5940.CreateServiceLedgerEntry → Codeunit 5940.FilterServContractLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5964 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915650` — `ServContractLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915651` — `ServContractLine.SETRANGE("Contract No.",ContractNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915652` — `ServContractLine.SETRANGE("Contract Type",ContractType);`
- **record_filter** — IF (LineNo <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915654` — `ServContractLine.SETRANGE("Line No.",LineNo);`

---

### Codeunit 5940.InitServLedgEntry

- Depth: 2
- Call path: Codeunit 5944.AddendumToContract → Codeunit 5940.CreateServiceLedgerEntry → Codeunit 5940.InitServLedgEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5940.ServLedgEntryToServiceLine

- Depth: 2
- Call path: Codeunit 5944.AddendumToContract → Codeunit 5940.CreateServLine → Codeunit 5940.ServLedgEntryToServiceLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7 | READ | 1 |
| Table 167 | REF | 1 |
| Table 5714 | REF | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915505` — `"Exit Point" := ServHeader."Exit Point";`
- **record_lookup** — IF (ServMgtSetup."Contract Inv. Period Text Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915512` — `StdText.GET(ServMgtSetup."Contract Inv. Period Text Code");`
- **error** — IF (ServMgtSetup."Contract Inv. Period Text Code" <> '') THEN → IF (STRLEN(TempServLineDescription) > MAXSTRLEN(Description)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915515-2915519` — `ERROR(
              Text013,
              TABLECAPTION,FIELDCAPTION(Description),
              StdText.TABLECAPTION,StdText.Code,StdText.FIELDCAPTION(Description),
              FORMAT(STRLEN(TempServLineDescription) - MAXSTRLEN(Description)));`

---

### Codeunit 5940.SetServiceLedgerEntryUnitCost

- Depth: 2
- Call path: Codeunit 5944.AddendumToContract → Codeunit 5940.CreateServiceLedgerEntry → Codeunit 5940.SetServiceLedgerEntryUnitCost
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5940.UpdateApplyUntilEntryNoInServLedgEntry

- Depth: 2
- Call path: Codeunit 5944.AddendumToContract → Codeunit 5940.CreateServiceLedgerEntry → Codeunit 5940.UpdateApplyUntilEntryNoInServLedgEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5907 | READ | 1 |
| Table 5907 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (ReturnLedgerEntry <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915760` — `ServLedgEntry.GET(FirstLineEntry);`
- **record_write** — IF (ReturnLedgerEntry <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915762` — `ServLedgEntry.MODIFY;`

---

### Codeunit 5940.UpdateServLedgEntryAmount

- Depth: 2
- Call path: Codeunit 5944.AddendumToContract → Codeunit 5940.CreateServiceLedgerEntry → Codeunit 5940.UpdateServLedgEntryAmount
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5940.YearContract

- Depth: 2
- Call path: Codeunit 5944.AddendumToContract → Codeunit 5940.CreateServiceLedgerEntry → Codeunit 5940.YearContract
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5965 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (NOT ServContrHeader.GET(ContrType,ContrNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915442` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2915443` — `EXIT(ServContrHeader."Expiration Date" = CALCDATE('<1Y-1D>',ServContrHeader."Starting Date"));`

---

### Table 18.CheckBlockedCustOnDocs

- Depth: 2
- Call path: Codeunit 5944.AddendumToContract → Codeunit 5940.CreateServHeader → Table 18.CheckBlockedCustOnDocs
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 330.ExchangeRate

- Depth: 2
- Call path: Codeunit 5944.AddendumToContract → Codeunit 5940.CreateServHeader → Table 330.ExchangeRate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (CurrencyCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:69897` — `EXIT(1);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:69926` — `EXIT(CurrencyFactor);`

---

### Table 5900.SetHideValidationDialog

- Depth: 2
- Call path: Codeunit 5944.AddendumToContract → Codeunit 5940.CreateServHeader → Table 5900.SetHideValidationDialog
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 5936.InsertServSalesDocument

- Depth: 2
- Call path: Codeunit 5944.AddendumToContract → Codeunit 5940.CreateServHeader → Table 5936.InsertServSalesDocument
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5936 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — IF (NOT GET(ServDocType,ServDocNo,SalesDocType,SalesDocNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:173157` — `ServDocReg.RESET;`

---

### Table 5970.FileContract

- Depth: 2
- Call path: Codeunit 5944.AddendumToContract → Table 5970.FileQuotationBeforeSigning → Table 5970.FileContract
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5964 | READ | 4 |
| Table 5970 | READ | 1 |
| Table 5970 | WRITE | 1 |
| Table 5971 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:179037` — `FiledServContractHeader.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:179104` — `FiledServContractHeader.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:179106` — `ServContractLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:179107` — `ServContractLine.SETRANGE("Contract Type","Contract Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:179108` — `ServContractLine.SETRANGE("Contract No.","Contract No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:179114` — `FiledContractLine.INSERT;`

---

## 4. Condition-to-data lineage

### Codeunit 5944.AddendumToContract

IF condition: NOT HideDialog
- Source: AllObjects.txt:2916380
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HideDialog
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromServContractHeader."Invoice Period" = FromServContractHeader."Invoice Period"::None) OR          (FromServContractHeader."Next Invoice Date" = 0D)
- Source: AllObjects.txt:2916383
- Table field references:
  - FromServContractHeader -> Table 5965 (Service Contract Header).Invoice Period [Field 32, Option]
  - FromServContractHeader -> Table 5965 (Service Contract Header).Next Invoice Date [Field 34, Date]
- Option member: Invoice Period::None - resolved; allowed values: Month, Two Months, Quarter, Half Year, Year, None, Day
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HideDialog) = True
    - Unresolved incoming values: FromServContractHeader."Invoice Period", FromServContractHeader."Next Invoice Date"
  - Incoming path 2: IF (NOT HideDialog) = False
    - Unresolved incoming values: FromServContractHeader."Invoice Period", FromServContractHeader."Next Invoice Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromServContractHeader.Prepaid
- Source: AllObjects.txt:2916393
- Table field references:
  - FromServContractHeader -> Table 5965 (Service Contract Header).Prepaid [Field 45, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HideDialog) = True -> IF ((FromServContractHeader."Invoice Period" = FromServContractHeader."Invoice Period"::None) OR       …) = True
    - Unresolved incoming values: FromServContractHeader.Prepaid
  - Incoming path 2: IF (NOT HideDialog) = False -> IF ((FromServContractHeader."Invoice Period" = FromServContractHeader."Invoice Period"::None) OR       …) = True
    - Unresolved incoming values: FromServContractHeader.Prepaid
  - Incoming path 3: IF (NOT HideDialog) = True -> IF ((FromServContractHeader."Invoice Period" = FromServContractHeader."Invoice Period"::None) OR       …) = False
    - Unresolved incoming values: FromServContractHeader.Prepaid
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractLine.FINDSET
- Source: AllObjects.txt:2916408
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HideDialog) = True -> IF ((FromServContractHeader."Invoice Period" = FromServContractHeader."Invoice Period"::None) OR       …) = True -> IF (FromServContractHeader.Prepaid) = True
    - Unresolved incoming values: ServContractLine.FINDSET
  - Incoming path 2: IF (NOT HideDialog) = False -> IF ((FromServContractHeader."Invoice Period" = FromServContractHeader."Invoice Period"::None) OR       …) = True -> IF (FromServContractHeader.Prepaid) = True
    - Unresolved incoming values: ServContractLine.FINDSET
  - Incoming path 3: IF (NOT HideDialog) = True -> IF ((FromServContractHeader."Invoice Period" = FromServContractHeader."Invoice Period"::None) OR       …) = False -> IF (FromServContractHeader.Prepaid) = True
    - Unresolved incoming values: ServContractLine.FINDSET
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ServContractLine."Next Planned Service Date" <> 0D) AND              (ServContractLine."Next Planned Service Date" < StartingDate)
- Source: AllObjects.txt:2916413
- Table field references:
  - ServContractLine -> Table 5964 (Service Contract Line).Next Planned Service Date [Field 15, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HideDialog) = True -> IF ((FromServContractHeader."Invoice Period" = FromServContractHeader."Invoice Period"::None) OR       …) = True -> IF (FromServContractHeader.Prepaid) = True -> IF (ServContractLine.FINDSET) = True
    - StartingDate := WORKDATE (source line 2916407)
      - Upstream WORKDATE has no tracked assignment on this path
    - Unresolved incoming values: ServContractLine."Next Planned Service Date"
  - Incoming path 2: IF (NOT HideDialog) = False -> IF ((FromServContractHeader."Invoice Period" = FromServContractHeader."Invoice Period"::None) OR       …) = True -> IF (FromServContractHeader.Prepaid) = True -> IF (ServContractLine.FINDSET) = True
    - StartingDate := WORKDATE (source line 2916407)
      - Upstream WORKDATE has no tracked assignment on this path
    - Unresolved incoming values: ServContractLine."Next Planned Service Date"
  - Incoming path 3: IF (NOT HideDialog) = True -> IF ((FromServContractHeader."Invoice Period" = FromServContractHeader."Invoice Period"::None) OR       …) = False -> IF (FromServContractHeader.Prepaid) = True -> IF (ServContractLine.FINDSET) = True
    - StartingDate := WORKDATE (source line 2916407)
      - Upstream WORKDATE has no tracked assignment on this path
    - Unresolved incoming values: ServContractLine."Next Planned Service Date"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT HideDialog
- Source: AllObjects.txt:2916420
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HideDialog) = True -> IF ((FromServContractHeader."Invoice Period" = FromServContractHeader."Invoice Period"::None) OR       …) = True -> IF (FromServContractHeader.Prepaid) = True -> IF (ServContractLine.FINDSET) = True -> IF ((ServContractLine."Next Planned Service Date" <> 0D) AND              (ServContractLine."Next Plann…) = True
    - Unresolved incoming values: HideDialog
  - Incoming path 2: IF (NOT HideDialog) = False -> IF ((FromServContractHeader."Invoice Period" = FromServContractHeader."Invoice Period"::None) OR       …) = True -> IF (FromServContractHeader.Prepaid) = True -> IF (ServContractLine.FINDSET) = True -> IF ((ServContractLine."Next Planned Service Date" <> 0D) AND              (ServContractLine."Next Plann…) = True
    - Unresolved incoming values: HideDialog
  - Incoming path 3: IF (NOT HideDialog) = True -> IF ((FromServContractHeader."Invoice Period" = FromServContractHeader."Invoice Period"::None) OR       …) = False -> IF (FromServContractHeader.Prepaid) = True -> IF (ServContractLine.FINDSET) = True -> IF ((ServContractLine."Next Planned Service Date" <> 0D) AND              (ServContractLine."Next Plann…) = True
    - Unresolved incoming values: HideDialog
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractLine.FINDFIRST
- Source: AllObjects.txt:2916426
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HideDialog) = True -> IF ((FromServContractHeader."Invoice Period" = FromServContractHeader."Invoice Period"::None) OR       …) = True -> IF (FromServContractHeader.Prepaid) = True -> IF (ServContractLine.FINDSET) = True -> IF ((ServContractLine."Next Planned Service Date" <> 0D) AND              (ServContractLine."Next Plann…) = True -> IF (NOT HideDialog) = True
    - Unresolved incoming values: ServContractLine.FINDFIRST
  - Incoming path 2: IF (NOT HideDialog) = False -> IF ((FromServContractHeader."Invoice Period" = FromServContractHeader."Invoice Period"::None) OR       …) = True -> IF (FromServContractHeader.Prepaid) = True -> IF (ServContractLine.FINDSET) = True -> IF ((ServContractLine."Next Planned Service Date" <> 0D) AND              (ServContractLine."Next Plann…) = True -> IF (NOT HideDialog) = True
    - Unresolved incoming values: ServContractLine.FINDFIRST
  - Incoming path 3: IF (NOT HideDialog) = True -> IF ((FromServContractHeader."Invoice Period" = FromServContractHeader."Invoice Period"::None) OR       …) = False -> IF (FromServContractHeader.Prepaid) = True -> IF (ServContractLine.FINDSET) = True -> IF ((ServContractLine."Next Planned Service Date" <> 0D) AND              (ServContractLine."Next Plann…) = True -> IF (NOT HideDialog) = True
    - Unresolved incoming values: ServContractLine.FINDFIRST
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT              CONFIRM(                Text022,                TRUE,                ServContractLine.FIELDCAPTION("Next Planned Service Date"))
- Source: AllObjects.txt:2916427
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((FromServContractHeader."Invoice Period" = FromServContractHeader."Invoice Period"::None) OR       …) = True -> IF (FromServContractHeader.Prepaid) = True -> IF (ServContractLine.FINDSET) = True -> IF ((ServContractLine."Next Planned Service Date" <> 0D) AND              (ServContractLine."Next Plann…) = True -> IF (NOT HideDialog) = True -> IF (ServContractLine.FINDFIRST) = True
    - Unresolved incoming values: Text022
  - Incoming path 2: IF ((FromServContractHeader."Invoice Period" = FromServContractHeader."Invoice Period"::None) OR       …) = True -> IF (FromServContractHeader.Prepaid) = True -> IF (ServContractLine.FINDSET) = True -> IF ((ServContractLine."Next Planned Service Date" <> 0D) AND              (ServContractLine."Next Plann…) = True -> IF (NOT HideDialog) = True -> IF (ServContractLine.FINDFIRST) = True
    - Unresolved incoming values: Text022
  - Incoming path 3: IF ((FromServContractHeader."Invoice Period" = FromServContractHeader."Invoice Period"::None) OR       …) = False -> IF (FromServContractHeader.Prepaid) = True -> IF (ServContractLine.FINDSET) = True -> IF ((ServContractLine."Next Planned Service Date" <> 0D) AND              (ServContractLine."Next Plann…) = True -> IF (NOT HideDialog) = True -> IF (ServContractLine.FINDFIRST) = True
    - Unresolved incoming values: Text022
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: StartingDate < TempDate
- Source: AllObjects.txt:2916448
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromServContractHeader.Prepaid) = True -> IF (ServContractLine.FINDSET) = True -> IF ((ServContractLine."Next Planned Service Date" <> 0D) AND              (ServContractLine."Next Plann…) = True -> IF (NOT HideDialog) = True -> IF (ServContractLine.FINDFIRST) = True -> IF (NOT              CONFIRM(                Text022,                TRUE,                ServContractL…) = True
    - TempDate := FromServContractHeader."Next Invoice Period Start" (source line 2916447)
      - Upstream FromServContractHeader."Next Invoice Period Start" has no tracked assignment on this path
    - Unresolved incoming values: StartingDate
  - Incoming path 2: IF (FromServContractHeader.Prepaid) = True -> IF (ServContractLine.FINDSET) = True -> IF ((ServContractLine."Next Planned Service Date" <> 0D) AND              (ServContractLine."Next Plann…) = True -> IF (NOT HideDialog) = True -> IF (ServContractLine.FINDFIRST) = True -> IF (NOT              CONFIRM(                Text022,                TRUE,                ServContractL…) = True
    - TempDate := FromServContractHeader."Next Invoice Period Start" (source line 2916447)
      - Upstream FromServContractHeader."Next Invoice Period Start" has no tracked assignment on this path
    - Unresolved incoming values: StartingDate
  - Incoming path 3: IF (FromServContractHeader.Prepaid) = True -> IF (ServContractLine.FINDSET) = True -> IF ((ServContractLine."Next Planned Service Date" <> 0D) AND              (ServContractLine."Next Plann…) = True -> IF (NOT HideDialog) = True -> IF (ServContractLine.FINDFIRST) = True -> IF (NOT              CONFIRM(                Text022,                TRUE,                ServContractL…) = True
    - TempDate := FromServContractHeader."Next Invoice Period Start" (source line 2916447)
      - Upstream FromServContractHeader."Next Invoice Period Start" has no tracked assignment on this path
    - Unresolved incoming values: StartingDate
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: StartingDate > CALCDATE('<CM>',TempDate)
- Source: AllObjects.txt:2916451
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractLine.FINDSET) = True -> IF ((ServContractLine."Next Planned Service Date" <> 0D) AND              (ServContractLine."Next Plann…) = True -> IF (NOT HideDialog) = True -> IF (ServContractLine.FINDFIRST) = True -> IF (NOT              CONFIRM(                Text022,                TRUE,                ServContractL…) = True -> IF (StartingDate < TempDate) = False
    - TempDate := FromServContractHeader."Next Invoice Period Start" (source line 2916447)
      - Upstream FromServContractHeader."Next Invoice Period Start" has no tracked assignment on this path
    - Unresolved incoming values: StartingDate
  - Incoming path 2: IF (ServContractLine.FINDSET) = True -> IF ((ServContractLine."Next Planned Service Date" <> 0D) AND              (ServContractLine."Next Plann…) = True -> IF (NOT HideDialog) = True -> IF (ServContractLine.FINDFIRST) = True -> IF (NOT              CONFIRM(                Text022,                TRUE,                ServContractL…) = True -> IF (StartingDate < TempDate) = False
    - TempDate := FromServContractHeader."Next Invoice Period Start" (source line 2916447)
      - Upstream FromServContractHeader."Next Invoice Period Start" has no tracked assignment on this path
    - Unresolved incoming values: StartingDate
  - Incoming path 3: IF (ServContractLine.FINDSET) = True -> IF ((ServContractLine."Next Planned Service Date" <> 0D) AND              (ServContractLine."Next Plann…) = True -> IF (NOT HideDialog) = True -> IF (ServContractLine.FINDFIRST) = True -> IF (NOT              CONFIRM(                Text022,                TRUE,                ServContractL…) = True -> IF (StartingDate < TempDate) = False
    - TempDate := FromServContractHeader."Next Invoice Period Start" (source line 2916447)
      - Upstream FromServContractHeader."Next Invoice Period Start" has no tracked assignment on this path
    - Unresolved incoming values: StartingDate
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromServContractHeader.Prepaid AND          (StartingDate = FromServContractHeader."Next Invoice Date")
- Source: AllObjects.txt:2916459
- Table field references:
  - FromServContractHeader -> Table 5965 (Service Contract Header).Next Invoice Date [Field 34, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: StartingDate, FromServContractHeader."Next Invoice Date"
  - Incoming path 2: CASE 
    - Unresolved incoming values: StartingDate, FromServContractHeader."Next Invoice Date"
  - Incoming path 3: CASE 
    - Unresolved incoming values: StartingDate, FromServContractHeader."Next Invoice Date"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT GoOut
- Source: AllObjects.txt:2916466
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (FromServContractHeader.Prepaid AND          (StartingDate = FromServContractHeader."Next Invoice Da…) = True -> CASE 
    - GoOut := TRUE (source line 2916462)
  - Incoming path 2: CASE  -> IF (FromServContractHeader.Prepaid AND          (StartingDate = FromServContractHeader."Next Invoice Da…) = True -> CASE 
    - GoOut := TRUE (source line 2916462)
  - Incoming path 3: CASE  -> IF (FromServContractHeader.Prepaid AND          (StartingDate = FromServContractHeader."Next Invoice Da…) = True -> CASE 
    - GoOut := TRUE (source line 2916462)
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromServContractHeader.Prepaid AND InvoicePrepaid
- Source: AllObjects.txt:2916472
- Table field references:
  - FromServContractHeader.Prepaid AND InvoicePrepaid: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (FromServContractHeader.Prepaid AND          (StartingDate = FromServContractHeader."Next Invoice Da…) = True -> CASE  -> IF (NOT GoOut) = True -> CASE 
    - Unresolved incoming values: FromServContractHeader.Prepaid AND InvoicePrepaid
  - Incoming path 2: CASE  -> IF (FromServContractHeader.Prepaid AND          (StartingDate = FromServContractHeader."Next Invoice Da…) = True -> CASE  -> IF (NOT GoOut) = True -> CASE 
    - Unresolved incoming values: FromServContractHeader.Prepaid AND InvoicePrepaid
  - Incoming path 3: CASE  -> IF (FromServContractHeader.Prepaid AND          (StartingDate = FromServContractHeader."Next Invoice Da…) = True -> CASE  -> IF (NOT GoOut) = True -> CASE 
    - Unresolved incoming values: FromServContractHeader.Prepaid AND InvoicePrepaid
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FirstPrepaidPostingDate <> 0D
- Source: AllObjects.txt:2916474
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (FromServContractHeader.Prepaid AND          (StartingDate = FromServContractHeader."Next Invoice Da…) = True -> CASE  -> IF (NOT GoOut) = True -> CASE  -> IF (FromServContractHeader.Prepaid AND InvoicePrepaid) = True
    - FirstPrepaidPostingDate := ServContractMgt.FindFirstPrepaidTransaction(FromServContractHeader."Contract No.") (source line 2916473)
      - Upstream FromServContractHeader."Contract No." has no tracked assignment on this path
  - Incoming path 2: CASE  -> IF (FromServContractHeader.Prepaid AND          (StartingDate = FromServContractHeader."Next Invoice Da…) = True -> CASE  -> IF (NOT GoOut) = True -> CASE  -> IF (FromServContractHeader.Prepaid AND InvoicePrepaid) = True
    - FirstPrepaidPostingDate := ServContractMgt.FindFirstPrepaidTransaction(FromServContractHeader."Contract No.") (source line 2916473)
      - Upstream FromServContractHeader."Contract No." has no tracked assignment on this path
  - Incoming path 3: CASE  -> IF (FromServContractHeader.Prepaid AND          (StartingDate = FromServContractHeader."Next Invoice Da…) = True -> CASE  -> IF (NOT GoOut) = True -> CASE  -> IF (FromServContractHeader.Prepaid AND InvoicePrepaid) = True
    - FirstPrepaidPostingDate := ServContractMgt.FindFirstPrepaidTransaction(FromServContractHeader."Contract No.") (source line 2916473)
      - Upstream FromServContractHeader."Contract No." has no tracked assignment on this path
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: StartingDate < FromServContractHeader."Next Invoice Date"
- Source: AllObjects.txt:2916475
- Table field references:
  - FromServContractHeader -> Table 5965 (Service Contract Header).Next Invoice Date [Field 34, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromServContractHeader.Prepaid AND          (StartingDate = FromServContractHeader."Next Invoice Da…) = True -> CASE  -> IF (NOT GoOut) = True -> CASE  -> IF (FromServContractHeader.Prepaid AND InvoicePrepaid) = True -> IF (FirstPrepaidPostingDate <> 0D) = True
    - Unresolved incoming values: StartingDate, FromServContractHeader."Next Invoice Date"
  - Incoming path 2: IF (FromServContractHeader.Prepaid AND          (StartingDate = FromServContractHeader."Next Invoice Da…) = True -> CASE  -> IF (NOT GoOut) = True -> CASE  -> IF (FromServContractHeader.Prepaid AND InvoicePrepaid) = True -> IF (FirstPrepaidPostingDate <> 0D) = True
    - Unresolved incoming values: StartingDate, FromServContractHeader."Next Invoice Date"
  - Incoming path 3: IF (FromServContractHeader.Prepaid AND          (StartingDate = FromServContractHeader."Next Invoice Da…) = True -> CASE  -> IF (NOT GoOut) = True -> CASE  -> IF (FromServContractHeader.Prepaid AND InvoicePrepaid) = True -> IF (FirstPrepaidPostingDate <> 0D) = True
    - Unresolved incoming values: StartingDate, FromServContractHeader."Next Invoice Date"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TRUE
- Source: AllObjects.txt:2916479
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LastPrepaidPostingDate = CALCDATE('<CM>',InvoiceFrom)
- Source: AllObjects.txt:2916483
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (FromServContractHeader.Prepaid AND InvoicePrepaid) = True -> IF (FirstPrepaidPostingDate <> 0D) = True -> IF (StartingDate < FromServContractHeader."Next Invoice Date") = False -> CASE  -> CASE TRUE IN (InvoiceFrom > FirstPrepaidPostingDate)
    - LastPrepaidPostingDate := FromServContractHeader."Next Invoice Period End" (source line 2916478)
      - Upstream FromServContractHeader."Next Invoice Period End" has no tracked assignment on this path
    - Unresolved incoming values: InvoiceFrom
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InvoiceFrom > LastPrepaidPostingDate
- Source: AllObjects.txt:2916488
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromServContractHeader.Prepaid AND InvoicePrepaid) = True -> IF (FirstPrepaidPostingDate <> 0D) = True -> IF (StartingDate < FromServContractHeader."Next Invoice Date") = False -> CASE  -> CASE TRUE IN (InvoiceFrom > FirstPrepaidPostingDate) -> IF (LastPrepaidPostingDate = CALCDATE('<CM>',InvoiceFrom)) = False
    - Unresolved incoming values: InvoiceFrom, LastPrepaidPostingDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InvoiceFrom > FromServContractHeader."Next Invoice Period Start"
- Source: AllObjects.txt:2916494
- Table field references:
  - FromServContractHeader -> Table 5965 (Service Contract Header).Next Invoice Period Start [Field 98, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromServContractHeader.Prepaid AND          (StartingDate = FromServContractHeader."Next Invoice Da…) = True -> CASE  -> IF (NOT GoOut) = True -> CASE  -> IF (FromServContractHeader.Prepaid AND InvoicePrepaid) = True -> IF (FirstPrepaidPostingDate <> 0D) = False
    - Unresolved incoming values: InvoiceFrom, FromServContractHeader."Next Invoice Period Start"
  - Incoming path 2: IF (FromServContractHeader.Prepaid AND          (StartingDate = FromServContractHeader."Next Invoice Da…) = True -> CASE  -> IF (NOT GoOut) = True -> CASE  -> IF (FromServContractHeader.Prepaid AND InvoicePrepaid) = True -> IF (FirstPrepaidPostingDate <> 0D) = False
    - Unresolved incoming values: InvoiceFrom, FromServContractHeader."Next Invoice Period Start"
  - Incoming path 3: IF (FromServContractHeader.Prepaid AND          (StartingDate = FromServContractHeader."Next Invoice Da…) = True -> CASE  -> IF (NOT GoOut) = True -> CASE  -> IF (FromServContractHeader.Prepaid AND InvoicePrepaid) = True -> IF (FirstPrepaidPostingDate <> 0D) = False
    - Unresolved incoming values: InvoiceFrom, FromServContractHeader."Next Invoice Period Start"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FirstPrepaidPostingDate < FromServContractHeader."Next Invoice Period End"
- Source: AllObjects.txt:2916496
- Table field references:
  - FromServContractHeader -> Table 5965 (Service Contract Header).Next Invoice Period End [Field 99, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (NOT GoOut) = True -> CASE  -> IF (FromServContractHeader.Prepaid AND InvoicePrepaid) = True -> IF (FirstPrepaidPostingDate <> 0D) = False -> IF (InvoiceFrom > FromServContractHeader."Next Invoice Period Start") = True
    - FirstPrepaidPostingDate := CALCDATE('<CM>',InvoiceFrom) + 1 (source line 2916495)
      - Upstream InvoiceFrom has no tracked assignment on this path
    - Unresolved incoming values: FromServContractHeader."Next Invoice Period End"
  - Incoming path 2: CASE  -> IF (NOT GoOut) = True -> CASE  -> IF (FromServContractHeader.Prepaid AND InvoicePrepaid) = True -> IF (FirstPrepaidPostingDate <> 0D) = False -> IF (InvoiceFrom > FromServContractHeader."Next Invoice Period Start") = True
    - FirstPrepaidPostingDate := CALCDATE('<CM>',InvoiceFrom) + 1 (source line 2916495)
      - Upstream InvoiceFrom has no tracked assignment on this path
    - Unresolved incoming values: FromServContractHeader."Next Invoice Period End"
  - Incoming path 3: CASE  -> IF (NOT GoOut) = True -> CASE  -> IF (FromServContractHeader.Prepaid AND InvoicePrepaid) = True -> IF (FirstPrepaidPostingDate <> 0D) = False -> IF (InvoiceFrom > FromServContractHeader."Next Invoice Period Start") = True
    - FirstPrepaidPostingDate := CALCDATE('<CM>',InvoiceFrom) + 1 (source line 2916495)
      - Upstream InvoiceFrom has no tracked assignment on this path
    - Unresolved incoming values: FromServContractHeader."Next Invoice Period End"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT GoOut
- Source: AllObjects.txt:2916504
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FirstPrepaidPostingDate <> 0D) = True -> IF (StartingDate < FromServContractHeader."Next Invoice Date") = True -> CASE  -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: GoOut
  - Incoming path 2: IF (FirstPrepaidPostingDate <> 0D) = True -> IF (StartingDate < FromServContractHeader."Next Invoice Date") = True -> CASE  -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: GoOut
  - Incoming path 3: IF (FirstPrepaidPostingDate <> 0D) = True -> IF (StartingDate < FromServContractHeader."Next Invoice Date") = True -> CASE  -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: GoOut
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: HideDialog
- Source: AllObjects.txt:2916505
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (StartingDate < FromServContractHeader."Next Invoice Date") = True -> CASE  -> CASE  -> CASE  -> CASE  -> IF (NOT GoOut) = True
    - Unresolved incoming values: HideDialog
  - Incoming path 2: IF (StartingDate < FromServContractHeader."Next Invoice Date") = True -> CASE  -> CASE  -> CASE  -> CASE  -> IF (NOT GoOut) = True
    - Unresolved incoming values: HideDialog
  - Incoming path 3: IF (StartingDate < FromServContractHeader."Next Invoice Date") = True -> CASE  -> CASE  -> CASE  -> CASE  -> IF (NOT GoOut) = True
    - Unresolved incoming values: HideDialog
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InvoicePrepaid AND (LastPrepaidPostingDate <> 0D)
- Source: AllObjects.txt:2916508
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> CASE  -> CASE  -> IF (NOT GoOut) = True -> IF (HideDialog) = False
    - Unresolved incoming values: InvoicePrepaid, LastPrepaidPostingDate
  - Incoming path 2: CASE  -> CASE  -> CASE  -> CASE  -> IF (NOT GoOut) = True -> IF (HideDialog) = False
    - Unresolved incoming values: InvoicePrepaid, LastPrepaidPostingDate
  - Incoming path 3: CASE  -> CASE  -> CASE  -> CASE  -> IF (NOT GoOut) = True -> IF (HideDialog) = False
    - Unresolved incoming values: InvoicePrepaid, LastPrepaidPostingDate
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CONFIRM(                Text015,TRUE,                StartingDate,TempDate)
- Source: AllObjects.txt:2916511
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (NOT GoOut) = True -> IF (HideDialog) = False -> IF (InvoicePrepaid AND (LastPrepaidPostingDate <> 0D)) = True -> CASE 
    - TempDate := LastPrepaidPostingDate (source line 2916510)
      - Upstream LastPrepaidPostingDate has no tracked assignment on this path
    - Unresolved incoming values: Text015, StartingDate
  - Incoming path 2: CASE  -> CASE  -> IF (NOT GoOut) = True -> IF (HideDialog) = False -> IF (InvoicePrepaid AND (LastPrepaidPostingDate <> 0D)) = True -> CASE 
    - TempDate := LastPrepaidPostingDate (source line 2916510)
      - Upstream LastPrepaidPostingDate has no tracked assignment on this path
    - Unresolved incoming values: Text015, StartingDate
  - Incoming path 3: CASE  -> CASE  -> IF (NOT GoOut) = True -> IF (HideDialog) = False -> IF (InvoicePrepaid AND (LastPrepaidPostingDate <> 0D)) = True -> CASE 
    - TempDate := LastPrepaidPostingDate (source line 2916510)
      - Upstream LastPrepaidPostingDate has no tracked assignment on this path
    - Unresolved incoming values: Text015, StartingDate
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromServContractHeader.Prepaid AND InvoicePrepaid
- Source: AllObjects.txt:2916520
- Table field references:
  - FromServContractHeader.Prepaid AND InvoicePrepaid: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: FromServContractHeader.Prepaid AND InvoicePrepaid
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: FromServContractHeader.Prepaid AND InvoicePrepaid
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: FromServContractHeader.Prepaid AND InvoicePrepaid
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InvoiceFrom = ServContractMgt.FindFirstPrepaidTransaction(FromServContractHeader."Contract No.")
- Source: AllObjects.txt:2916521
- Table field references:
  - FromServContractHeader -> Table 5965 (Service Contract Header).Contract No. [Field 1, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (FromServContractHeader.Prepaid AND InvoicePrepaid) = True
    - Unresolved incoming values: InvoiceFrom, FromServContractHeader."Contract No."
  - Incoming path 2: CASE  -> CASE  -> IF (FromServContractHeader.Prepaid AND InvoicePrepaid) = True
    - Unresolved incoming values: InvoiceFrom, FromServContractHeader."Contract No."
  - Incoming path 3: CASE  -> CASE  -> IF (FromServContractHeader.Prepaid AND InvoicePrepaid) = True
    - Unresolved incoming values: InvoiceFrom, FromServContractHeader."Contract No."
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InvoiceNow
- Source: AllObjects.txt:2916525
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (FromServContractHeader.Prepaid AND InvoicePrepaid) = True -> IF (InvoiceFrom = ServContractMgt.FindFirstPrepaidTransaction(FromServContractHeader."Contract No.")) = True -> CASE  -> CASE 
    - InvoiceNow := FALSE (source line 2916523)
  - Incoming path 2: CASE  -> CASE  -> IF (FromServContractHeader.Prepaid AND InvoicePrepaid) = True -> IF (InvoiceFrom = ServContractMgt.FindFirstPrepaidTransaction(FromServContractHeader."Contract No.")) = True -> CASE  -> CASE 
    - InvoiceNow := FALSE (source line 2916523)
  - Incoming path 3: CASE  -> CASE  -> IF (FromServContractHeader.Prepaid AND InvoicePrepaid) = True -> IF (InvoiceFrom = ServContractMgt.FindFirstPrepaidTransaction(FromServContractHeader."Contract No.")) = True -> CASE  -> CASE 
    - InvoiceNow := FALSE (source line 2916523)
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractLine.FINDSET
- Source: AllObjects.txt:2916532
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (FromServContractHeader.Prepaid AND InvoicePrepaid) = True -> IF (InvoiceFrom = ServContractMgt.FindFirstPrepaidTransaction(FromServContractHeader."Contract No.")) = True -> CASE  -> CASE  -> IF (InvoiceNow) = True
    - Unresolved incoming values: ServContractLine.FINDSET
  - Incoming path 2: CASE  -> IF (FromServContractHeader.Prepaid AND InvoicePrepaid) = True -> IF (InvoiceFrom = ServContractMgt.FindFirstPrepaidTransaction(FromServContractHeader."Contract No.")) = True -> CASE  -> CASE  -> IF (InvoiceNow) = True
    - Unresolved incoming values: ServContractLine.FINDSET
  - Incoming path 3: CASE  -> IF (FromServContractHeader.Prepaid AND InvoicePrepaid) = True -> IF (InvoiceFrom = ServContractMgt.FindFirstPrepaidTransaction(FromServContractHeader."Contract No.")) = True -> CASE  -> CASE  -> IF (InvoiceNow) = True
    - Unresolved incoming values: ServContractLine.FINDSET
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromServContractHeader."Expiration Date" <> 0D) AND                  (FromServContractHeader."Expiration Date" < InvoiceTo)
- Source: AllObjects.txt:2916540
- Table field references:
  - FromServContractHeader -> Table 5965 (Service Contract Header).Expiration Date [Field 36, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromServContractHeader.Prepaid AND InvoicePrepaid) = True -> IF (InvoiceFrom = ServContractMgt.FindFirstPrepaidTransaction(FromServContractHeader."Contract No.")) = True -> CASE  -> CASE  -> IF (InvoiceNow) = True -> IF (ServContractLine.FINDSET) = False
    - Unresolved incoming values: FromServContractHeader."Expiration Date", InvoiceTo
  - Incoming path 2: IF (FromServContractHeader.Prepaid AND InvoicePrepaid) = True -> IF (InvoiceFrom = ServContractMgt.FindFirstPrepaidTransaction(FromServContractHeader."Contract No.")) = True -> CASE  -> CASE  -> IF (InvoiceNow) = True -> IF (ServContractLine.FINDSET) = False
    - Unresolved incoming values: FromServContractHeader."Expiration Date", InvoiceTo
  - Incoming path 3: IF (FromServContractHeader.Prepaid AND InvoicePrepaid) = True -> IF (InvoiceFrom = ServContractMgt.FindFirstPrepaidTransaction(FromServContractHeader."Contract No.")) = True -> CASE  -> CASE  -> IF (InvoiceNow) = True -> IF (ServContractLine.FINDSET) = False
    - Unresolved incoming values: FromServContractHeader."Expiration Date", InvoiceTo
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InvoiceNow
- Source: AllObjects.txt:2916555
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: InvoiceNow
  - Incoming path 2: CASE  -> CASE  -> IF (InvoiceNow) = True -> IF (ServContractLine.FINDSET) = True -> CASE  -> CASE 
    - Unresolved incoming values: InvoiceNow
  - Incoming path 3: CASE  -> CASE  -> CASE 
    - Unresolved incoming values: InvoiceNow
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InvoicePrepaid AND FromServContractHeader.Prepaid
- Source: AllObjects.txt:2916558
- Table field references:
  - FromServContractHeader -> Table 5965 (Service Contract Header).Prepaid [Field 45, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: InvoicePrepaid, FromServContractHeader.Prepaid
  - Incoming path 2: CASE  -> CASE  -> CASE  -> IF (InvoiceNow) = True -> CASE 
    - Unresolved incoming values: InvoicePrepaid, FromServContractHeader.Prepaid
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: InvoicePrepaid, FromServContractHeader.Prepaid
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServHeaderNo = ''
- Source: AllObjects.txt:2916560
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (InvoicePrepaid AND FromServContractHeader.Prepaid) = True
    - Unresolved incoming values: ServHeaderNo
  - Incoming path 2: CASE  -> CASE  -> CASE  -> IF (InvoiceNow) = True -> CASE  -> IF (InvoicePrepaid AND FromServContractHeader.Prepaid) = True
    - Unresolved incoming values: ServHeaderNo
  - Incoming path 3: CASE  -> CASE  -> IF (InvoicePrepaid AND FromServContractHeader.Prepaid) = True
    - Unresolved incoming values: ServHeaderNo
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractLine.FINDSET
- Source: AllObjects.txt:2916571
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> CASE 
    - Unresolved incoming values: ServContractLine.FINDSET
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: ServContractLine.FINDSET
  - Incoming path 3: CASE  -> CASE  -> CASE 
    - Unresolved incoming values: ServContractLine.FINDSET
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ServContractLine."Contract Expiration Date" <> 0D) AND                (ServContractLine."Contract Expiration Date" < InvoiceTo)
- Source: AllObjects.txt:2916575
- Table field references:
  - ServContractLine -> Table 5964 (Service Contract Line).Contract Expiration Date [Field 20, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> CASE 
    - InvoiceTo := LastPrepaidPostingDate (source line 2916574)
      - Upstream LastPrepaidPostingDate has no tracked assignment on this path
    - Unresolved incoming values: ServContractLine."Contract Expiration Date"
  - Incoming path 2: CASE  -> CASE  -> CASE 
    - InvoiceTo := LastPrepaidPostingDate (source line 2916574)
      - Upstream LastPrepaidPostingDate has no tracked assignment on this path
    - Unresolved incoming values: ServContractLine."Contract Expiration Date"
  - Incoming path 3: CASE  -> CASE  -> CASE 
    - InvoiceTo := LastPrepaidPostingDate (source line 2916574)
      - Upstream LastPrepaidPostingDate has no tracked assignment on this path
    - Unresolved incoming values: ServContractLine."Contract Expiration Date"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromServContractHeader."Expiration Date" <> 0D) AND                (FromServContractHeader."Expiration Date" < InvoiceTo)
- Source: AllObjects.txt:2916579
- Table field references:
  - FromServContractHeader -> Table 5965 (Service Contract Header).Expiration Date [Field 36, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> CASE  -> IF ((ServContractLine."Contract Expiration Date" <> 0D) AND                (ServContractLine."Contract …) = True -> CASE 
    - InvoiceTo := ServContractLine."Contract Expiration Date" (source line 2916578)
      - Upstream ServContractLine."Contract Expiration Date" has no tracked assignment on this path
    - Unresolved incoming values: FromServContractHeader."Expiration Date"
  - Incoming path 2: CASE  -> CASE  -> CASE 
    - InvoiceTo := ServContractLine."Contract Expiration Date" (source line 2916578)
      - Upstream ServContractLine."Contract Expiration Date" has no tracked assignment on this path
    - Unresolved incoming values: FromServContractHeader."Expiration Date"
  - Incoming path 3: CASE  -> CASE  -> CASE  -> CASE 
    - InvoiceTo := ServContractLine."Contract Expiration Date" (source line 2916578)
      - Upstream ServContractLine."Contract Expiration Date" has no tracked assignment on this path
    - Unresolved incoming values: FromServContractHeader."Expiration Date"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractLine."Starting Date" > InvoiceFrom
- Source: AllObjects.txt:2916583
- Table field references:
  - ServContractLine -> Table 5964 (Service Contract Line).Starting Date [Field 29, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: ServContractLine."Starting Date", InvoiceFrom
  - Incoming path 2: CASE  -> CASE  -> CASE  -> CASE  -> IF ((FromServContractHeader."Expiration Date" <> 0D) AND                (FromServContractHeader."Expira…) = True -> CASE 
    - Unresolved incoming values: ServContractLine."Starting Date", InvoiceFrom
  - Incoming path 3: CASE  -> CASE  -> CASE  -> IF ((FromServContractHeader."Expiration Date" <> 0D) AND                (FromServContractHeader."Expira…) = True -> CASE 
    - Unresolved incoming values: ServContractLine."Starting Date", InvoiceFrom
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RemainingAmt <> 0
- Source: AllObjects.txt:2916592
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> CASE  -> CASE  -> CASE 
    - RemainingAmt := RemainingAmt +               ROUND(                 ServContractLine."Line Amount" / 12 * NoOfMonthsAndMParts,Currency."Amount Rounding Precision") (source line 2916587)
      - Depends on RemainingAmt assigned RemainingAmt +               ROUND(                 ServContractLine."Line Amount" / 12 * NoOfMonthsAndMParts,Currency."Amount Rounding Precision") at line 2916587
      - Upstream ServContractLine."Line Amount" has no tracked assignment on this path
  - Incoming path 2: CASE  -> CASE  -> CASE  -> CASE 
    - RemainingAmt := RemainingAmt +               ROUND(                 ServContractLine."Line Amount" / 12 * NoOfMonthsAndMParts,Currency."Amount Rounding Precision") (source line 2916587)
      - Depends on RemainingAmt assigned RemainingAmt +               ROUND(                 ServContractLine."Line Amount" / 12 * NoOfMonthsAndMParts,Currency."Amount Rounding Precision") at line 2916587
      - Upstream ServContractLine."Line Amount" has no tracked assignment on this path
  - Incoming path 3: CASE  -> CASE  -> CASE  -> CASE  -> CASE 
    - RemainingAmt := RemainingAmt +               ROUND(                 ServContractLine."Line Amount" / 12 * NoOfMonthsAndMParts,Currency."Amount Rounding Precision") (source line 2916587)
      - Depends on RemainingAmt assigned RemainingAmt +               ROUND(                 ServContractLine."Line Amount" / 12 * NoOfMonthsAndMParts,Currency."Amount Rounding Precision") at line 2916587
      - Upstream ServContractLine."Line Amount" has no tracked assignment on this path
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromServContractHeader."Contract Lines on Invoice"
- Source: AllObjects.txt:2916594
- Table field references:
  - FromServContractHeader -> Table 5965 (Service Contract Header).Contract Lines on Invoice [Field 56, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> CASE  -> CASE  -> CASE  -> IF (RemainingAmt <> 0) = True
    - Unresolved incoming values: FromServContractHeader."Contract Lines on Invoice"
  - Incoming path 2: CASE  -> CASE  -> CASE  -> CASE  -> IF (RemainingAmt <> 0) = True
    - Unresolved incoming values: FromServContractHeader."Contract Lines on Invoice"
  - Incoming path 3: CASE  -> CASE  -> CASE  -> CASE  -> CASE  -> IF (RemainingAmt <> 0) = True
    - Unresolved incoming values: FromServContractHeader."Contract Lines on Invoice"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractLine.FINDSET
- Source: AllObjects.txt:2916599
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> CASE  -> CASE  -> IF (RemainingAmt <> 0) = True -> IF (FromServContractHeader."Contract Lines on Invoice") = True
    - Unresolved incoming values: ServContractLine.FINDSET
  - Incoming path 2: CASE  -> CASE  -> CASE  -> CASE  -> IF (RemainingAmt <> 0) = True -> IF (FromServContractHeader."Contract Lines on Invoice") = True
    - Unresolved incoming values: ServContractLine.FINDSET
  - Incoming path 3: CASE  -> CASE  -> CASE  -> CASE  -> IF (RemainingAmt <> 0) = True -> IF (FromServContractHeader."Contract Lines on Invoice") = True
    - Unresolved incoming values: ServContractLine.FINDSET
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractLine.FINDSET
- Source: AllObjects.txt:2916648
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> CASE  -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: ServContractLine.FINDSET
  - Incoming path 2: CASE  -> CASE  -> CASE  -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: ServContractLine.FINDSET
  - Incoming path 3: CASE  -> CASE  -> CASE  -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: ServContractLine.FINDSET
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

- 4 additional IF/CASE nodes omitted for report size.

### Codeunit 5944.CheckServContract

IF condition: ServContractHeader.Status = ServContractHeader.Status::Signed
- Source: AllObjects.txt:2916795
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Status [Field 5, Option]
- Option member: Status::Signed - resolved; allowed values: [, Signed, Canceled]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServContractHeader.Status
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractHeader.Status = ServContractHeader.Status::Canceled
- Source: AllObjects.txt:2916797
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Status [Field 5, Option]
- Option member: Status::Canceled - unverified; allowed values: [, Signed, Canceled]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader.Status = ServContractHeader.Status::Signed) = True
    - Unresolved incoming values: ServContractHeader.Status
  - Incoming path 2: IF (ServContractHeader.Status = ServContractHeader.Status::Signed) = False
    - Unresolved incoming values: ServContractHeader.Status
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractHeader."Annual Amount" <> ServContractHeader."Calcd. Annual Amount"
- Source: AllObjects.txt:2916803
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Annual Amount [Field 42, Decimal]
  - ServContractHeader -> Table 5965 (Service Contract Header).Calcd. Annual Amount [Field 40, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader.Status = ServContractHeader.Status::Signed) = True -> IF (ServContractHeader.Status = ServContractHeader.Status::Canceled) = True
    - Unresolved incoming values: ServContractHeader."Annual Amount", ServContractHeader."Calcd. Annual Amount"
  - Incoming path 2: IF (ServContractHeader.Status = ServContractHeader.Status::Signed) = False -> IF (ServContractHeader.Status = ServContractHeader.Status::Canceled) = True
    - Unresolved incoming values: ServContractHeader."Annual Amount", ServContractHeader."Calcd. Annual Amount"
  - Incoming path 3: IF (ServContractHeader.Status = ServContractHeader.Status::Signed) = True -> IF (ServContractHeader.Status = ServContractHeader.Status::Canceled) = False
    - Unresolved incoming values: ServContractHeader."Annual Amount", ServContractHeader."Calcd. Annual Amount"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractHeader."Annual Amount" < 0
- Source: AllObjects.txt:2916807
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Annual Amount [Field 42, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader.Status = ServContractHeader.Status::Signed) = True -> IF (ServContractHeader.Status = ServContractHeader.Status::Canceled) = True -> IF (ServContractHeader."Annual Amount" <> ServContractHeader."Calcd. Annual Amount") = True
    - Unresolved incoming values: ServContractHeader."Annual Amount"
  - Incoming path 2: IF (ServContractHeader.Status = ServContractHeader.Status::Signed) = False -> IF (ServContractHeader.Status = ServContractHeader.Status::Canceled) = True -> IF (ServContractHeader."Annual Amount" <> ServContractHeader."Calcd. Annual Amount") = True
    - Unresolved incoming values: ServContractHeader."Annual Amount"
  - Incoming path 3: IF (ServContractHeader.Status = ServContractHeader.Status::Signed) = True -> IF (ServContractHeader.Status = ServContractHeader.Status::Canceled) = False -> IF (ServContractHeader."Annual Amount" <> ServContractHeader."Calcd. Annual Amount") = True
    - Unresolved incoming values: ServContractHeader."Annual Amount"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractHeader.Prepaid
- Source: AllObjects.txt:2916814
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Prepaid [Field 45, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader.Status = ServContractHeader.Status::Signed) = True -> IF (ServContractHeader.Status = ServContractHeader.Status::Canceled) = True -> IF (ServContractHeader."Annual Amount" <> ServContractHeader."Calcd. Annual Amount") = True -> IF (ServContractHeader."Annual Amount" < 0) = True
    - Unresolved incoming values: ServContractHeader.Prepaid
  - Incoming path 2: IF (ServContractHeader.Status = ServContractHeader.Status::Signed) = False -> IF (ServContractHeader.Status = ServContractHeader.Status::Canceled) = True -> IF (ServContractHeader."Annual Amount" <> ServContractHeader."Calcd. Annual Amount") = True -> IF (ServContractHeader."Annual Amount" < 0) = True
    - Unresolved incoming values: ServContractHeader.Prepaid
  - Incoming path 3: IF (ServContractHeader.Status = ServContractHeader.Status::Signed) = True -> IF (ServContractHeader.Status = ServContractHeader.Status::Canceled) = False -> IF (ServContractHeader."Annual Amount" <> ServContractHeader."Calcd. Annual Amount") = True -> IF (ServContractHeader."Annual Amount" < 0) = True
    - Unresolved incoming values: ServContractHeader.Prepaid
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractLine.FINDFIRST
- Source: AllObjects.txt:2916824
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader.Status = ServContractHeader.Status::Signed) = True -> IF (ServContractHeader.Status = ServContractHeader.Status::Canceled) = True -> IF (ServContractHeader."Annual Amount" <> ServContractHeader."Calcd. Annual Amount") = True -> IF (ServContractHeader."Annual Amount" < 0) = True -> IF (ServContractHeader.Prepaid) = True
    - Unresolved incoming values: ServContractLine.FINDFIRST
  - Incoming path 2: IF (ServContractHeader.Status = ServContractHeader.Status::Signed) = False -> IF (ServContractHeader.Status = ServContractHeader.Status::Canceled) = True -> IF (ServContractHeader."Annual Amount" <> ServContractHeader."Calcd. Annual Amount") = True -> IF (ServContractHeader."Annual Amount" < 0) = True -> IF (ServContractHeader.Prepaid) = True
    - Unresolved incoming values: ServContractLine.FINDFIRST
  - Incoming path 3: IF (ServContractHeader.Status = ServContractHeader.Status::Signed) = True -> IF (ServContractHeader.Status = ServContractHeader.Status::Canceled) = False -> IF (ServContractHeader."Annual Amount" <> ServContractHeader."Calcd. Annual Amount") = True -> IF (ServContractHeader."Annual Amount" < 0) = True -> IF (ServContractHeader.Prepaid) = True
    - Unresolved incoming values: ServContractLine.FINDFIRST
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServMgtSetup."Salesperson Mandatory"
- Source: AllObjects.txt:2916834
- Table field references:
  - ServMgtSetup -> Table 5911 (Service Mgt. Setup).Salesperson Mandatory [Field 7, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader.Status = ServContractHeader.Status::Signed) = True -> IF (ServContractHeader.Status = ServContractHeader.Status::Canceled) = True -> IF (ServContractHeader."Annual Amount" <> ServContractHeader."Calcd. Annual Amount") = True -> IF (ServContractHeader."Annual Amount" < 0) = True -> IF (ServContractHeader.Prepaid) = True -> IF (ServContractLine.FINDFIRST) = True
    - Unresolved incoming values: ServMgtSetup."Salesperson Mandatory"
  - Incoming path 2: IF (ServContractHeader.Status = ServContractHeader.Status::Signed) = False -> IF (ServContractHeader.Status = ServContractHeader.Status::Canceled) = True -> IF (ServContractHeader."Annual Amount" <> ServContractHeader."Calcd. Annual Amount") = True -> IF (ServContractHeader."Annual Amount" < 0) = True -> IF (ServContractHeader.Prepaid) = True -> IF (ServContractLine.FINDFIRST) = True
    - Unresolved incoming values: ServMgtSetup."Salesperson Mandatory"
  - Incoming path 3: IF (ServContractHeader.Status = ServContractHeader.Status::Signed) = True -> IF (ServContractHeader.Status = ServContractHeader.Status::Canceled) = False -> IF (ServContractHeader."Annual Amount" <> ServContractHeader."Calcd. Annual Amount") = True -> IF (ServContractHeader."Annual Amount" < 0) = True -> IF (ServContractHeader.Prepaid) = True -> IF (ServContractLine.FINDFIRST) = True
    - Unresolved incoming values: ServMgtSetup."Salesperson Mandatory"
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServMgtSetup."Contract Rsp. Time Mandatory"
- Source: AllObjects.txt:2916839
- Table field references:
  - ServMgtSetup -> Table 5911 (Service Mgt. Setup).Contract Rsp. Time Mandatory [Field 11, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader.Status = ServContractHeader.Status::Canceled) = True -> IF (ServContractHeader."Annual Amount" <> ServContractHeader."Calcd. Annual Amount") = True -> IF (ServContractHeader."Annual Amount" < 0) = True -> IF (ServContractHeader.Prepaid) = True -> IF (ServContractLine.FINDFIRST) = True -> IF (ServMgtSetup."Salesperson Mandatory") = True
    - Unresolved incoming values: ServMgtSetup."Contract Rsp. Time Mandatory"
  - Incoming path 2: IF (ServContractHeader.Status = ServContractHeader.Status::Canceled) = True -> IF (ServContractHeader."Annual Amount" <> ServContractHeader."Calcd. Annual Amount") = True -> IF (ServContractHeader."Annual Amount" < 0) = True -> IF (ServContractHeader.Prepaid) = True -> IF (ServContractLine.FINDFIRST) = True -> IF (ServMgtSetup."Salesperson Mandatory") = True
    - Unresolved incoming values: ServMgtSetup."Contract Rsp. Time Mandatory"
  - Incoming path 3: IF (ServContractHeader.Status = ServContractHeader.Status::Canceled) = False -> IF (ServContractHeader."Annual Amount" <> ServContractHeader."Calcd. Annual Amount") = True -> IF (ServContractHeader."Annual Amount" < 0) = True -> IF (ServContractHeader.Prepaid) = True -> IF (ServContractLine.FINDFIRST) = True -> IF (ServMgtSetup."Salesperson Mandatory") = True
    - Unresolved incoming values: ServMgtSetup."Contract Rsp. Time Mandatory"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractLine.FINDFIRST
- Source: AllObjects.txt:2916844
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Annual Amount" <> ServContractHeader."Calcd. Annual Amount") = True -> IF (ServContractHeader."Annual Amount" < 0) = True -> IF (ServContractHeader.Prepaid) = True -> IF (ServContractLine.FINDFIRST) = True -> IF (ServMgtSetup."Salesperson Mandatory") = True -> IF (ServMgtSetup."Contract Rsp. Time Mandatory") = True
    - Unresolved incoming values: ServContractLine.FINDFIRST
  - Incoming path 2: IF (ServContractHeader."Annual Amount" <> ServContractHeader."Calcd. Annual Amount") = True -> IF (ServContractHeader."Annual Amount" < 0) = True -> IF (ServContractHeader.Prepaid) = True -> IF (ServContractLine.FINDFIRST) = True -> IF (ServMgtSetup."Salesperson Mandatory") = True -> IF (ServMgtSetup."Contract Rsp. Time Mandatory") = True
    - Unresolved incoming values: ServContractLine.FINDFIRST
  - Incoming path 3: IF (ServContractHeader."Annual Amount" <> ServContractHeader."Calcd. Annual Amount") = True -> IF (ServContractHeader."Annual Amount" < 0) = True -> IF (ServContractHeader.Prepaid) = True -> IF (ServContractLine.FINDFIRST) = True -> IF (ServMgtSetup."Salesperson Mandatory") = True -> IF (ServMgtSetup."Contract Rsp. Time Mandatory") = True
    - Unresolved incoming values: ServContractLine.FINDFIRST
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT HideDialog
- Source: AllObjects.txt:2916849
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: HideDialog
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: HideDialog
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: HideDialog
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5944.CheckServContractNextInvoiceDate

IF condition: ServContractHeader."Invoice Period" <> ServContractHeader."Invoice Period"::None
- Source: AllObjects.txt:2916855
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Invoice Period [Field 32, Option]
- Option member: Invoice Period::None - resolved; allowed values: Month, Two Months, Quarter, Half Year, Year, None, Day
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServContractHeader."Invoice Period"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractHeader.Prepaid
- Source: AllObjects.txt:2916856
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Prepaid [Field 45, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" <> ServContractHeader."Invoice Period"::None) = True
    - Unresolved incoming values: ServContractHeader.Prepaid
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CALCDATE('<-CM>',ServContractHeader."Next Invoice Date") <> ServContractHeader."Next Invoice Date"
- Source: AllObjects.txt:2916857
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Next Invoice Date [Field 34, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" <> ServContractHeader."Invoice Period"::None) = True -> IF (ServContractHeader.Prepaid) = True
    - Unresolved incoming values: ServContractHeader."Next Invoice Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CALCDATE('<CM>',ServContractHeader."Next Invoice Date") <> ServContractHeader."Next Invoice Date"
- Source: AllObjects.txt:2916862
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Next Invoice Date [Field 34, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" <> ServContractHeader."Invoice Period"::None) = True -> IF (ServContractHeader.Prepaid) = False
    - Unresolved incoming values: ServContractHeader."Next Invoice Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT HideDialog
- Source: AllObjects.txt:2916864
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" <> ServContractHeader."Invoice Period"::None) = True -> IF (ServContractHeader.Prepaid) = False -> IF (CALCDATE('<CM>',ServContractHeader."Next Invoice Date") <> ServContractHeader."Next Invoice Date") = True
    - Unresolved incoming values: HideDialog
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CONFIRM(                    STRSUBSTNO(                      Text005,                      ServContractHeader.FIELDCAPTION("Next Invoice Date")))
- Source: AllObjects.txt:2916865
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" <> ServContractHeader."Invoice Period"::None) = True -> IF (ServContractHeader.Prepaid) = False -> IF (CALCDATE('<CM>',ServContractHeader."Next Invoice Date") <> ServContractHeader."Next Invoice Date") = True -> IF (NOT HideDialog) = True
    - Unresolved incoming values: Text005
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5944.CheckServContractNextPlannedServiceDate

IF condition: ServContractLine.FINDFIRST
- Source: AllObjects.txt:2916882
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServContractLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT            CONFIRM(              Text022,              TRUE,              ServContractLine.FIELDCAPTION("Next Planned Service Date"))
- Source: AllObjects.txt:2916883
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractLine.FINDFIRST) = True
    - Unresolved incoming values: Text022
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5944.CheckServContractNonZeroAmounts

IF condition: ServContractHeader."Invoice Period" <> ServContractHeader."Invoice Period"::None
- Source: AllObjects.txt:2916894
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Invoice Period [Field 32, Option]
- Option member: Invoice Period::None - resolved; allowed values: Month, Two Months, Quarter, Half Year, Year, None, Day
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServContractHeader."Invoice Period"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractHeader."Annual Amount" = 0
- Source: AllObjects.txt:2916895
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Annual Amount [Field 42, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" <> ServContractHeader."Invoice Period"::None) = True
    - Unresolved incoming values: ServContractHeader."Annual Amount"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5944.CheckServContractQuote

IF condition: FromServContractHeader."Calcd. Annual Amount" < 0
- Source: AllObjects.txt:2916731
- Table field references:
  - FromServContractHeader -> Table 5965 (Service Contract Header).Calcd. Annual Amount [Field 40, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FromServContractHeader."Calcd. Annual Amount"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromServContractHeader.Prepaid
- Source: AllObjects.txt:2916739
- Table field references:
  - FromServContractHeader -> Table 5965 (Service Contract Header).Prepaid [Field 45, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromServContractHeader."Calcd. Annual Amount" < 0) = True
    - Unresolved incoming values: FromServContractHeader.Prepaid
  - Incoming path 2: IF (FromServContractHeader."Calcd. Annual Amount" < 0) = False
    - Unresolved incoming values: FromServContractHeader.Prepaid
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromServContractLine.FINDFIRST
- Source: AllObjects.txt:2916749
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromServContractHeader."Calcd. Annual Amount" < 0) = True -> IF (FromServContractHeader.Prepaid) = True
    - Unresolved incoming values: FromServContractLine.FINDFIRST
  - Incoming path 2: IF (FromServContractHeader."Calcd. Annual Amount" < 0) = False -> IF (FromServContractHeader.Prepaid) = True
    - Unresolved incoming values: FromServContractLine.FINDFIRST
  - Incoming path 3: IF (FromServContractHeader."Calcd. Annual Amount" < 0) = True -> IF (FromServContractHeader.Prepaid) = False
    - Unresolved incoming values: FromServContractLine.FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromServContractLine.FINDSET
- Source: AllObjects.txt:2916762
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromServContractHeader."Calcd. Annual Amount" < 0) = True -> IF (FromServContractHeader.Prepaid) = True -> IF (FromServContractLine.FINDFIRST) = True
    - Unresolved incoming values: FromServContractLine.FINDSET
  - Incoming path 2: IF (FromServContractHeader."Calcd. Annual Amount" < 0) = False -> IF (FromServContractHeader.Prepaid) = True -> IF (FromServContractLine.FINDFIRST) = True
    - Unresolved incoming values: FromServContractLine.FINDSET
  - Incoming path 3: IF (FromServContractHeader."Calcd. Annual Amount" < 0) = True -> IF (FromServContractHeader.Prepaid) = False -> IF (FromServContractLine.FINDFIRST) = True
    - Unresolved incoming values: FromServContractLine.FINDSET
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServItem."Customer No." <> FromServContractHeader."Customer No."
- Source: AllObjects.txt:2916765
- Table field references:
  - ServItem -> Table 5940 (Service Item).Customer No. [Field 8, Code20]
  - FromServContractHeader -> Table 5965 (Service Contract Header).Customer No. [Field 7, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromServContractHeader."Calcd. Annual Amount" < 0) = True -> IF (FromServContractHeader.Prepaid) = True -> IF (FromServContractLine.FINDFIRST) = True -> IF (FromServContractLine.FINDSET) = True
    - Unresolved incoming values: ServItem."Customer No.", FromServContractHeader."Customer No."
  - Incoming path 2: IF (FromServContractHeader."Calcd. Annual Amount" < 0) = False -> IF (FromServContractHeader.Prepaid) = True -> IF (FromServContractLine.FINDFIRST) = True -> IF (FromServContractLine.FINDSET) = True
    - Unresolved incoming values: ServItem."Customer No.", FromServContractHeader."Customer No."
  - Incoming path 3: IF (FromServContractHeader."Calcd. Annual Amount" < 0) = True -> IF (FromServContractHeader.Prepaid) = False -> IF (FromServContractLine.FINDFIRST) = True -> IF (FromServContractLine.FINDSET) = True
    - Unresolved incoming values: ServItem."Customer No.", FromServContractHeader."Customer No."
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServMgtSetup."Salesperson Mandatory"
- Source: AllObjects.txt:2916773
- Table field references:
  - ServMgtSetup -> Table 5911 (Service Mgt. Setup).Salesperson Mandatory [Field 7, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromServContractHeader."Calcd. Annual Amount" < 0) = True -> IF (FromServContractHeader.Prepaid) = True -> IF (FromServContractLine.FINDFIRST) = True -> IF (FromServContractLine.FINDSET) = True -> IF (ServItem."Customer No." <> FromServContractHeader."Customer No.") = True
    - Unresolved incoming values: ServMgtSetup."Salesperson Mandatory"
  - Incoming path 2: IF (FromServContractHeader."Calcd. Annual Amount" < 0) = False -> IF (FromServContractHeader.Prepaid) = True -> IF (FromServContractLine.FINDFIRST) = True -> IF (FromServContractLine.FINDSET) = True -> IF (ServItem."Customer No." <> FromServContractHeader."Customer No.") = True
    - Unresolved incoming values: ServMgtSetup."Salesperson Mandatory"
  - Incoming path 3: IF (FromServContractHeader."Calcd. Annual Amount" < 0) = True -> IF (FromServContractHeader.Prepaid) = False -> IF (FromServContractLine.FINDFIRST) = True -> IF (FromServContractLine.FINDSET) = True -> IF (ServItem."Customer No." <> FromServContractHeader."Customer No.") = True
    - Unresolved incoming values: ServMgtSetup."Salesperson Mandatory"
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromServContractLine.FINDSET
- Source: AllObjects.txt:2916780
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromServContractHeader."Calcd. Annual Amount" < 0) = True -> IF (FromServContractHeader.Prepaid) = True -> IF (FromServContractLine.FINDFIRST) = True -> IF (FromServContractLine.FINDSET) = True -> IF (ServItem."Customer No." <> FromServContractHeader."Customer No.") = True -> IF (ServMgtSetup."Salesperson Mandatory") = True
    - Unresolved incoming values: FromServContractLine.FINDSET
  - Incoming path 2: IF (FromServContractHeader."Calcd. Annual Amount" < 0) = False -> IF (FromServContractHeader.Prepaid) = True -> IF (FromServContractLine.FINDFIRST) = True -> IF (FromServContractLine.FINDSET) = True -> IF (ServItem."Customer No." <> FromServContractHeader."Customer No.") = True -> IF (ServMgtSetup."Salesperson Mandatory") = True
    - Unresolved incoming values: FromServContractLine.FINDSET
  - Incoming path 3: IF (FromServContractHeader."Calcd. Annual Amount" < 0) = True -> IF (FromServContractHeader.Prepaid) = False -> IF (FromServContractLine.FINDFIRST) = True -> IF (FromServContractLine.FINDSET) = True -> IF (ServItem."Customer No." <> FromServContractHeader."Customer No.") = True -> IF (ServMgtSetup."Salesperson Mandatory") = True
    - Unresolved incoming values: FromServContractLine.FINDSET
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT HideDialog
- Source: AllObjects.txt:2916787
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromServContractHeader.Prepaid) = True -> IF (FromServContractLine.FINDFIRST) = True -> IF (FromServContractLine.FINDSET) = True -> IF (ServItem."Customer No." <> FromServContractHeader."Customer No.") = True -> IF (ServMgtSetup."Salesperson Mandatory") = True -> IF (FromServContractLine.FINDSET) = True
    - Unresolved incoming values: HideDialog
  - Incoming path 2: IF (FromServContractHeader.Prepaid) = True -> IF (FromServContractLine.FINDFIRST) = True -> IF (FromServContractLine.FINDSET) = True -> IF (ServItem."Customer No." <> FromServContractHeader."Customer No.") = True -> IF (ServMgtSetup."Salesperson Mandatory") = True -> IF (FromServContractLine.FINDSET) = True
    - Unresolved incoming values: HideDialog
  - Incoming path 3: IF (FromServContractHeader.Prepaid) = False -> IF (FromServContractLine.FINDFIRST) = True -> IF (FromServContractLine.FINDSET) = True -> IF (ServItem."Customer No." <> FromServContractHeader."Customer No.") = True -> IF (ServMgtSetup."Salesperson Mandatory") = True -> IF (FromServContractLine.FINDSET) = True
    - Unresolved incoming values: HideDialog
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5944.CopyServComments

IF condition: FromServCommentLine.FINDSET
- Source: AllObjects.txt:2916968
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FromServCommentLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5944.CreateServiceLinesLedgerEntries

IF condition: ServContractHeader."Contract Lines on Invoice"
- Source: AllObjects.txt:2916911
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Contract Lines on Invoice [Field 56, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServContractHeader."Contract Lines on Invoice"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NewLine
- Source: AllObjects.txt:2916915
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Contract Lines on Invoice") = True
    - Unresolved incoming values: NewLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractLine.FINDSET
- Source: AllObjects.txt:2916917
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Contract Lines on Invoice") = True -> IF (NewLine) = True
    - Unresolved incoming values: ServContractLine.FINDSET
  - Incoming path 2: IF (ServContractHeader."Contract Lines on Invoice") = True -> IF (NewLine) = False
    - Unresolved incoming values: ServContractLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5944.ModifyToServContractLineNewLine

IF condition: ToServContractLine.FINDSET
- Source: AllObjects.txt:2916987
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToServContractLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5944.SetInvoicing

IF condition: ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None
- Source: AllObjects.txt:2916686
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Invoice Period [Field 32, Option]
- Option member: Invoice Period::None - resolved; allowed values: Month, Two Months, Quarter, Half Year, Year, None, Day
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServContractHeader."Invoice Period"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractHeader.Prepaid
- Source: AllObjects.txt:2916689
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Prepaid [Field 45, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True
    - Unresolved incoming values: ServContractHeader.Prepaid
  - Incoming path 2: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = False
    - Unresolved incoming values: ServContractHeader.Prepaid
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractHeader."Starting Date" < ServContractHeader."Next Invoice Date"
- Source: AllObjects.txt:2916690
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Starting Date [Field 35, Date]
  - ServContractHeader -> Table 5965 (Service Contract Header).Next Invoice Date [Field 34, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServContractHeader.Prepaid) = True
    - Unresolved incoming values: ServContractHeader."Starting Date", ServContractHeader."Next Invoice Date"
  - Incoming path 2: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = False -> IF (ServContractHeader.Prepaid) = True
    - Unresolved incoming values: ServContractHeader."Starting Date", ServContractHeader."Next Invoice Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: HideDialog
- Source: AllObjects.txt:2916691
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServContractHeader.Prepaid) = True -> IF (ServContractHeader."Starting Date" < ServContractHeader."Next Invoice Date") = True
    - Unresolved incoming values: HideDialog
  - Incoming path 2: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = False -> IF (ServContractHeader.Prepaid) = True -> IF (ServContractHeader."Starting Date" < ServContractHeader."Next Invoice Date") = True
    - Unresolved incoming values: HideDialog
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CONFIRM(Text015,TRUE,                  ServContractHeader."Starting Date",ServContractHeader."Next Invoice Date" - 1)
- Source: AllObjects.txt:2916694
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Starting Date [Field 35, Date]
  - ServContractHeader -> Table 5965 (Service Contract Header).Next Invoice Date [Field 34, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServContractHeader.Prepaid) = True -> IF (ServContractHeader."Starting Date" < ServContractHeader."Next Invoice Date") = True -> IF (HideDialog) = False
    - Unresolved incoming values: Text015, ServContractHeader."Starting Date", ServContractHeader."Next Invoice Date"
  - Incoming path 2: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = False -> IF (ServContractHeader.Prepaid) = True -> IF (ServContractHeader."Starting Date" < ServContractHeader."Next Invoice Date") = True -> IF (HideDialog) = False
    - Unresolved incoming values: Text015, ServContractHeader."Starting Date", ServContractHeader."Next Invoice Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractHeader."Starting Date" < TempDate
- Source: AllObjects.txt:2916704
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Starting Date [Field 35, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServContractHeader.Prepaid) = False
    - TempDate := ServContractHeader."Next Invoice Period Start" (source line 2916703)
      - Upstream ServContractHeader."Next Invoice Period Start" has no tracked assignment on this path
    - Unresolved incoming values: ServContractHeader."Starting Date"
  - Incoming path 2: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = False -> IF (ServContractHeader.Prepaid) = False
    - TempDate := ServContractHeader."Next Invoice Period Start" (source line 2916703)
      - Upstream ServContractHeader."Next Invoice Period Start" has no tracked assignment on this path
    - Unresolved incoming values: ServContractHeader."Starting Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT GoOut
- Source: AllObjects.txt:2916708
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServContractHeader.Prepaid) = False -> IF (ServContractHeader."Starting Date" < TempDate) = True
    - GoOut := FALSE (source line 2916706)
  - Incoming path 2: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = False -> IF (ServContractHeader.Prepaid) = False -> IF (ServContractHeader."Starting Date" < TempDate) = True
    - GoOut := FALSE (source line 2916706)
  - Incoming path 3: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServContractHeader.Prepaid) = False -> IF (ServContractHeader."Starting Date" < TempDate) = False
    - GoOut := TRUE (source line 2916702)
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: HideDialog
- Source: AllObjects.txt:2916709
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServContractHeader.Prepaid) = False -> IF (ServContractHeader."Starting Date" < TempDate) = True -> IF (NOT GoOut) = True
    - Unresolved incoming values: HideDialog
  - Incoming path 2: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = False -> IF (ServContractHeader.Prepaid) = False -> IF (ServContractHeader."Starting Date" < TempDate) = True -> IF (NOT GoOut) = True
    - Unresolved incoming values: HideDialog
  - Incoming path 3: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServContractHeader.Prepaid) = False -> IF (ServContractHeader."Starting Date" < TempDate) = False -> IF (NOT GoOut) = True
    - Unresolved incoming values: HideDialog
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CONFIRM(                  Text015,TRUE,                  ServContractHeader."Starting Date",TempDate)
- Source: AllObjects.txt:2916712
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Starting Date [Field 35, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServContractHeader.Prepaid) = False -> IF (ServContractHeader."Starting Date" < TempDate) = True -> IF (NOT GoOut) = True -> IF (HideDialog) = False
    - TempDate := TempDate - 1 (source line 2916705)
      - Depends on TempDate assigned TempDate - 1 at line 2916705
    - Unresolved incoming values: Text015, ServContractHeader."Starting Date"
  - Incoming path 2: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = False -> IF (ServContractHeader.Prepaid) = False -> IF (ServContractHeader."Starting Date" < TempDate) = True -> IF (NOT GoOut) = True -> IF (HideDialog) = False
    - TempDate := TempDate - 1 (source line 2916705)
      - Depends on TempDate assigned TempDate - 1 at line 2916705
    - Unresolved incoming values: Text015, ServContractHeader."Starting Date"
  - Incoming path 3: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServContractHeader.Prepaid) = False -> IF (ServContractHeader."Starting Date" < TempDate) = False -> IF (NOT GoOut) = True -> IF (HideDialog) = False
    - TempDate := ServContractHeader."Next Invoice Period Start" (source line 2916703)
      - Upstream ServContractHeader."Next Invoice Period Start" has no tracked assignment on this path
    - Unresolved incoming values: Text015, ServContractHeader."Starting Date"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5944.SignContract

IF condition: NOT HideDialog
- Source: AllObjects.txt:2916208
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HideDialog
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT HideDialog
- Source: AllObjects.txt:2916211
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HideDialog) = True
    - Unresolved incoming values: HideDialog
  - Incoming path 2: IF (NOT HideDialog) = False
    - Unresolved incoming values: HideDialog
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CONFIRM(Text010,TRUE,FromServContractHeader."Contract No.")
- Source: AllObjects.txt:2916212
- Table field references:
  - FromServContractHeader -> Table 5965 (Service Contract Header).Contract No. [Field 1, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HideDialog) = True -> IF (NOT HideDialog) = True
    - Unresolved incoming values: Text010, FromServContractHeader."Contract No."
  - Incoming path 2: IF (NOT HideDialog) = False -> IF (NOT HideDialog) = True
    - Unresolved incoming values: Text010, FromServContractHeader."Contract No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InvoiceNow
- Source: AllObjects.txt:2916229
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HideDialog) = True -> IF (NOT HideDialog) = True -> IF (NOT CONFIRM(Text010,TRUE,FromServContractHeader."Contract No.")) = True
    - Unresolved incoming values: InvoiceNow
  - Incoming path 2: IF (NOT HideDialog) = False -> IF (NOT HideDialog) = True -> IF (NOT CONFIRM(Text010,TRUE,FromServContractHeader."Contract No.")) = True
    - Unresolved incoming values: InvoiceNow
  - Incoming path 3: IF (NOT HideDialog) = True -> IF (NOT HideDialog) = True -> IF (NOT CONFIRM(Text010,TRUE,FromServContractHeader."Contract No.")) = False
    - Unresolved incoming values: InvoiceNow
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InvoiceNow
- Source: AllObjects.txt:2916234
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HideDialog) = True -> IF (NOT HideDialog) = True -> IF (NOT CONFIRM(Text010,TRUE,FromServContractHeader."Contract No.")) = True -> IF (InvoiceNow) = True
    - Unresolved incoming values: InvoiceNow
  - Incoming path 2: IF (NOT HideDialog) = False -> IF (NOT HideDialog) = True -> IF (NOT CONFIRM(Text010,TRUE,FromServContractHeader."Contract No.")) = True -> IF (InvoiceNow) = True
    - Unresolved incoming values: InvoiceNow
  - Incoming path 3: IF (NOT HideDialog) = True -> IF (NOT HideDialog) = True -> IF (NOT CONFIRM(Text010,TRUE,FromServContractHeader."Contract No.")) = False -> IF (InvoiceNow) = True
    - Unresolved incoming values: InvoiceNow
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractLine.FINDSET
- Source: AllObjects.txt:2916242
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HideDialog) = True -> IF (NOT HideDialog) = True -> IF (NOT CONFIRM(Text010,TRUE,FromServContractHeader."Contract No.")) = True -> IF (InvoiceNow) = True -> IF (InvoiceNow) = True
    - Unresolved incoming values: ServContractLine.FINDSET
  - Incoming path 2: IF (NOT HideDialog) = False -> IF (NOT HideDialog) = True -> IF (NOT CONFIRM(Text010,TRUE,FromServContractHeader."Contract No.")) = True -> IF (InvoiceNow) = True -> IF (InvoiceNow) = True
    - Unresolved incoming values: ServContractLine.FINDSET
  - Incoming path 3: IF (NOT HideDialog) = True -> IF (NOT HideDialog) = True -> IF (NOT CONFIRM(Text010,TRUE,FromServContractHeader."Contract No.")) = False -> IF (InvoiceNow) = True -> IF (InvoiceNow) = True
    - Unresolved incoming values: ServContractLine.FINDSET
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InvoicingStartingPeriod AND          NOT ServContractHeader.Prepaid AND          InvoiceNow
- Source: AllObjects.txt:2916251
- Table field references:
  - ServContractHeader.Prepaid AND: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HideDialog) = True -> IF (NOT HideDialog) = True -> IF (NOT CONFIRM(Text010,TRUE,FromServContractHeader."Contract No.")) = True -> IF (InvoiceNow) = True -> IF (InvoiceNow) = True -> IF (ServContractLine.FINDSET) = True
    - Unresolved incoming values: InvoicingStartingPeriod, ServContractHeader.Prepaid AND, InvoiceNow
  - Incoming path 2: IF (NOT HideDialog) = False -> IF (NOT HideDialog) = True -> IF (NOT CONFIRM(Text010,TRUE,FromServContractHeader."Contract No.")) = True -> IF (InvoiceNow) = True -> IF (InvoiceNow) = True -> IF (ServContractLine.FINDSET) = True
    - Unresolved incoming values: InvoicingStartingPeriod, ServContractHeader.Prepaid AND, InvoiceNow
  - Incoming path 3: IF (NOT HideDialog) = True -> IF (NOT HideDialog) = True -> IF (NOT CONFIRM(Text010,TRUE,FromServContractHeader."Contract No.")) = False -> IF (InvoiceNow) = True -> IF (InvoiceNow) = True -> IF (ServContractLine.FINDSET) = True
    - Unresolved incoming values: InvoicingStartingPeriod, ServContractHeader.Prepaid AND, InvoiceNow
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InvoiceNow
- Source: AllObjects.txt:2916259
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HideDialog) = True -> IF (NOT CONFIRM(Text010,TRUE,FromServContractHeader."Contract No.")) = True -> IF (InvoiceNow) = True -> IF (InvoiceNow) = True -> IF (ServContractLine.FINDSET) = True -> IF (InvoicingStartingPeriod AND          NOT ServContractHeader.Prepaid AND          InvoiceNow) = True
    - Unresolved incoming values: InvoiceNow
  - Incoming path 2: IF (NOT HideDialog) = True -> IF (NOT CONFIRM(Text010,TRUE,FromServContractHeader."Contract No.")) = True -> IF (InvoiceNow) = True -> IF (InvoiceNow) = True -> IF (ServContractLine.FINDSET) = True -> IF (InvoicingStartingPeriod AND          NOT ServContractHeader.Prepaid AND          InvoiceNow) = True
    - Unresolved incoming values: InvoiceNow
  - Incoming path 3: IF (NOT HideDialog) = True -> IF (NOT CONFIRM(Text010,TRUE,FromServContractHeader."Contract No.")) = False -> IF (InvoiceNow) = True -> IF (InvoiceNow) = True -> IF (ServContractLine.FINDSET) = True -> IF (InvoicingStartingPeriod AND          NOT ServContractHeader.Prepaid AND          InvoiceNow) = True
    - Unresolved incoming values: InvoiceNow
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractLine.FINDSET
- Source: AllObjects.txt:2916276
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: ServContractLine.FINDSET
  - Incoming path 2: CASE 
    - Unresolved incoming values: ServContractLine.FINDSET
  - Incoming path 3: CASE 
    - Unresolved incoming values: ServContractLine.FINDSET
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServMgtSetup."Register Contract Changes"
- Source: AllObjects.txt:2916282
- Table field references:
  - ServMgtSetup -> Table 5911 (Service Mgt. Setup).Register Contract Changes [Field 14, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ServContractLine.FINDSET) = True -> CASE 
    - Unresolved incoming values: ServMgtSetup."Register Contract Changes"
  - Incoming path 2: CASE  -> IF (ServContractLine.FINDSET) = True -> CASE 
    - Unresolved incoming values: ServMgtSetup."Register Contract Changes"
  - Incoming path 3: CASE  -> IF (ServContractLine.FINDSET) = True -> CASE 
    - Unresolved incoming values: ServMgtSetup."Register Contract Changes"
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT HideDialog
- Source: AllObjects.txt:2916291
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ServContractLine.FINDSET) = True -> CASE  -> IF (ServMgtSetup."Register Contract Changes") = True -> CASE 
    - Unresolved incoming values: HideDialog
  - Incoming path 2: CASE  -> IF (ServContractLine.FINDSET) = True -> CASE  -> IF (ServMgtSetup."Register Contract Changes") = True -> CASE 
    - Unresolved incoming values: HideDialog
  - Incoming path 3: CASE  -> IF (ServContractLine.FINDSET) = True -> CASE  -> IF (ServMgtSetup."Register Contract Changes") = True -> CASE 
    - Unresolved incoming values: HideDialog
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServHeaderNo <> ''
- Source: AllObjects.txt:2916292
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ServContractLine.FINDSET) = True -> CASE  -> IF (ServMgtSetup."Register Contract Changes") = True -> CASE  -> IF (NOT HideDialog) = True
    - Unresolved incoming values: ServHeaderNo
  - Incoming path 2: CASE  -> IF (ServContractLine.FINDSET) = True -> CASE  -> IF (ServMgtSetup."Register Contract Changes") = True -> CASE  -> IF (NOT HideDialog) = True
    - Unresolved incoming values: ServHeaderNo
  - Incoming path 3: CASE  -> IF (ServContractLine.FINDSET) = True -> CASE  -> IF (ServMgtSetup."Register Contract Changes") = True -> CASE  -> IF (NOT HideDialog) = True
    - Unresolved incoming values: ServHeaderNo
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractHeader.Status=ServContractHeader.Status::Signed
- Source: AllObjects.txt:2916297
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Status [Field 5, Option]
- Option member: Status::Signed - resolved; allowed values: [, Signed, Canceled]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServMgtSetup."Register Contract Changes") = True -> CASE  -> IF (NOT HideDialog) = True -> IF (ServHeaderNo <> '') = True -> CASE  -> CASE 
    - Unresolved incoming values: ServContractHeader.Status
  - Incoming path 2: IF (ServMgtSetup."Register Contract Changes") = True -> CASE  -> IF (NOT HideDialog) = True -> IF (ServHeaderNo <> '') = True -> CASE  -> CASE 
    - Unresolved incoming values: ServContractHeader.Status
  - Incoming path 3: IF (ServMgtSetup."Register Contract Changes") = True -> CASE  -> IF (NOT HideDialog) = True -> IF (ServHeaderNo <> '') = True -> CASE  -> CASE 
    - Unresolved incoming values: ServContractHeader.Status
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractHeader."Invoice Period"=ServContractHeader."Invoice Period"::Month
- Source: AllObjects.txt:2916306
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Invoice Period [Field 32, Option]
- Option member: Invoice Period::Month - resolved; allowed values: Month, Two Months, Quarter, Half Year, Year, None, Day
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (NOT HideDialog) = True -> IF (ServHeaderNo <> '') = True -> CASE  -> CASE  -> IF (ServContractHeader.Status=ServContractHeader.Status::Signed) = True
    - Unresolved incoming values: ServContractHeader."Invoice Period"
  - Incoming path 2: CASE  -> IF (NOT HideDialog) = True -> IF (ServHeaderNo <> '') = True -> CASE  -> CASE  -> IF (ServContractHeader.Status=ServContractHeader.Status::Signed) = True
    - Unresolved incoming values: ServContractHeader."Invoice Period"
  - Incoming path 3: CASE  -> IF (NOT HideDialog) = True -> IF (ServHeaderNo <> '') = True -> CASE  -> CASE  -> IF (ServContractHeader.Status=ServContractHeader.Status::Signed) = True
    - Unresolved incoming values: ServContractHeader."Invoice Period"
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractHeader."Invoice Period"=ServContractHeader."Invoice Period"::"Two Months"
- Source: AllObjects.txt:2916311
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Invoice Period [Field 32, Option]
- Option member: Invoice Period::Two Months - resolved; allowed values: Month, Two Months, Quarter, Half Year, Year, None, Day
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HideDialog) = True -> IF (ServHeaderNo <> '') = True -> CASE  -> CASE  -> IF (ServContractHeader.Status=ServContractHeader.Status::Signed) = True -> IF (ServContractHeader."Invoice Period"=ServContractHeader."Invoice Period"::Month) = False
    - Unresolved incoming values: ServContractHeader."Invoice Period"
  - Incoming path 2: IF (NOT HideDialog) = True -> IF (ServHeaderNo <> '') = True -> CASE  -> CASE  -> IF (ServContractHeader.Status=ServContractHeader.Status::Signed) = True -> IF (ServContractHeader."Invoice Period"=ServContractHeader."Invoice Period"::Month) = False
    - Unresolved incoming values: ServContractHeader."Invoice Period"
  - Incoming path 3: IF (NOT HideDialog) = True -> IF (ServHeaderNo <> '') = True -> CASE  -> CASE  -> IF (ServContractHeader.Status=ServContractHeader.Status::Signed) = True -> IF (ServContractHeader."Invoice Period"=ServContractHeader."Invoice Period"::Month) = False
    - Unresolved incoming values: ServContractHeader."Invoice Period"
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractHeader."Invoice Period"=ServContractHeader."Invoice Period"::Quarter
- Source: AllObjects.txt:2916316
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Invoice Period [Field 32, Option]
- Option member: Invoice Period::Quarter - resolved; allowed values: Month, Two Months, Quarter, Half Year, Year, None, Day
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServHeaderNo <> '') = True -> CASE  -> CASE  -> IF (ServContractHeader.Status=ServContractHeader.Status::Signed) = True -> IF (ServContractHeader."Invoice Period"=ServContractHeader."Invoice Period"::Month) = False -> IF (ServContractHeader."Invoice Period"=ServContractHeader."Invoice Period"::"Two Months") = False
    - Unresolved incoming values: ServContractHeader."Invoice Period"
  - Incoming path 2: IF (ServHeaderNo <> '') = True -> CASE  -> CASE  -> IF (ServContractHeader.Status=ServContractHeader.Status::Signed) = True -> IF (ServContractHeader."Invoice Period"=ServContractHeader."Invoice Period"::Month) = False -> IF (ServContractHeader."Invoice Period"=ServContractHeader."Invoice Period"::"Two Months") = False
    - Unresolved incoming values: ServContractHeader."Invoice Period"
  - Incoming path 3: IF (ServHeaderNo <> '') = True -> CASE  -> CASE  -> IF (ServContractHeader.Status=ServContractHeader.Status::Signed) = True -> IF (ServContractHeader."Invoice Period"=ServContractHeader."Invoice Period"::Month) = False -> IF (ServContractHeader."Invoice Period"=ServContractHeader."Invoice Period"::"Two Months") = False
    - Unresolved incoming values: ServContractHeader."Invoice Period"
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractHeader."Invoice Period"=ServContractHeader."Invoice Period"::"Half Year"
- Source: AllObjects.txt:2916321
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Invoice Period [Field 32, Option]
- Option member: Invoice Period::Half Year - resolved; allowed values: Month, Two Months, Quarter, Half Year, Year, None, Day
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (ServContractHeader.Status=ServContractHeader.Status::Signed) = True -> IF (ServContractHeader."Invoice Period"=ServContractHeader."Invoice Period"::Month) = False -> IF (ServContractHeader."Invoice Period"=ServContractHeader."Invoice Period"::"Two Months") = False -> IF (ServContractHeader."Invoice Period"=ServContractHeader."Invoice Period"::Quarter) = False
    - Unresolved incoming values: ServContractHeader."Invoice Period"
  - Incoming path 2: CASE  -> CASE  -> IF (ServContractHeader.Status=ServContractHeader.Status::Signed) = True -> IF (ServContractHeader."Invoice Period"=ServContractHeader."Invoice Period"::Month) = False -> IF (ServContractHeader."Invoice Period"=ServContractHeader."Invoice Period"::"Two Months") = False -> IF (ServContractHeader."Invoice Period"=ServContractHeader."Invoice Period"::Quarter) = False
    - Unresolved incoming values: ServContractHeader."Invoice Period"
  - Incoming path 3: CASE  -> CASE  -> IF (ServContractHeader.Status=ServContractHeader.Status::Signed) = True -> IF (ServContractHeader."Invoice Period"=ServContractHeader."Invoice Period"::Month) = False -> IF (ServContractHeader."Invoice Period"=ServContractHeader."Invoice Period"::"Two Months") = False -> IF (ServContractHeader."Invoice Period"=ServContractHeader."Invoice Period"::Quarter) = False
    - Unresolved incoming values: ServContractHeader."Invoice Period"
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractHeader."Invoice Period"=ServContractHeader."Invoice Period"::Year
- Source: AllObjects.txt:2916326
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Invoice Period [Field 32, Option]
- Option member: Invoice Period::Year - resolved; allowed values: Month, Two Months, Quarter, Half Year, Year, None, Day
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ServContractHeader.Status=ServContractHeader.Status::Signed) = True -> IF (ServContractHeader."Invoice Period"=ServContractHeader."Invoice Period"::Month) = False -> IF (ServContractHeader."Invoice Period"=ServContractHeader."Invoice Period"::"Two Months") = False -> IF (ServContractHeader."Invoice Period"=ServContractHeader."Invoice Period"::Quarter) = False -> IF (ServContractHeader."Invoice Period"=ServContractHeader."Invoice Period"::"Half Year") = False
    - Unresolved incoming values: ServContractHeader."Invoice Period"
  - Incoming path 2: CASE  -> IF (ServContractHeader.Status=ServContractHeader.Status::Signed) = True -> IF (ServContractHeader."Invoice Period"=ServContractHeader."Invoice Period"::Month) = False -> IF (ServContractHeader."Invoice Period"=ServContractHeader."Invoice Period"::"Two Months") = False -> IF (ServContractHeader."Invoice Period"=ServContractHeader."Invoice Period"::Quarter) = False -> IF (ServContractHeader."Invoice Period"=ServContractHeader."Invoice Period"::"Half Year") = False
    - Unresolved incoming values: ServContractHeader."Invoice Period"
  - Incoming path 3: CASE  -> IF (ServContractHeader.Status=ServContractHeader.Status::Signed) = True -> IF (ServContractHeader."Invoice Period"=ServContractHeader."Invoice Period"::Month) = False -> IF (ServContractHeader."Invoice Period"=ServContractHeader."Invoice Period"::"Two Months") = False -> IF (ServContractHeader."Invoice Period"=ServContractHeader."Invoice Period"::Quarter) = False -> IF (ServContractHeader."Invoice Period"=ServContractHeader."Invoice Period"::"Half Year") = False
    - Unresolved incoming values: ServContractHeader."Invoice Period"
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: i>2
- Source: AllObjects.txt:2916345
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServHeaderNo <> '') = True -> CASE  -> CASE  -> IF (ServContractHeader.Status=ServContractHeader.Status::Signed) = True -> IF (ServContractHeader."Invoice Period"=ServContractHeader."Invoice Period"::Month) = True -> CASE 
    - Unresolved incoming values: i
  - Incoming path 2: IF (ServHeaderNo <> '') = True -> CASE  -> CASE  -> IF (ServContractHeader.Status=ServContractHeader.Status::Signed) = True -> IF (ServContractHeader."Invoice Period"=ServContractHeader."Invoice Period"::Month) = True -> CASE 
    - Unresolved incoming values: i
  - Incoming path 3: IF (ServHeaderNo <> '') = True -> CASE  -> CASE  -> IF (ServContractHeader.Status=ServContractHeader.Status::Signed) = True -> IF (ServContractHeader."Invoice Period"=ServContractHeader."Invoice Period"::Month) = True -> CASE 
    - Unresolved incoming values: i
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: i<=2
- Source: AllObjects.txt:2916346
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (ServContractHeader.Status=ServContractHeader.Status::Signed) = True -> IF (ServContractHeader."Invoice Period"=ServContractHeader."Invoice Period"::Month) = True -> CASE  -> IF (i>2) = False
    - Unresolved incoming values: i
  - Incoming path 2: CASE  -> CASE  -> IF (ServContractHeader.Status=ServContractHeader.Status::Signed) = True -> IF (ServContractHeader."Invoice Period"=ServContractHeader."Invoice Period"::Month) = True -> CASE  -> IF (i>2) = False
    - Unresolved incoming values: i
  - Incoming path 3: CASE  -> CASE  -> IF (ServContractHeader.Status=ServContractHeader.Status::Signed) = True -> IF (ServContractHeader."Invoice Period"=ServContractHeader."Invoice Period"::Month) = True -> CASE  -> IF (i>2) = False
    - Unresolved incoming values: i
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: i=1
- Source: AllObjects.txt:2916348
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ServContractHeader.Status=ServContractHeader.Status::Signed) = True -> IF (ServContractHeader."Invoice Period"=ServContractHeader."Invoice Period"::Month) = True -> CASE  -> IF (i>2) = True -> CASE 
    - Unresolved incoming values: i
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: i
  - Incoming path 3: CASE  -> IF (ServContractHeader.Status=ServContractHeader.Status::Signed) = True -> IF (ServContractHeader."Invoice Period"=ServContractHeader."Invoice Period"::Month) = True -> CASE  -> IF (i>2) = True -> CASE 
    - Unresolved incoming values: i
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5944.SignContractQuote

IF condition: NOT HideDialog
- Source: AllObjects.txt:2916053
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HideDialog
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT HideDialog
- Source: AllObjects.txt:2916058
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HideDialog) = True
    - Unresolved incoming values: HideDialog
  - Incoming path 2: IF (NOT HideDialog) = False
    - Unresolved incoming values: HideDialog
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CONFIRM(Text011,TRUE)
- Source: AllObjects.txt:2916059
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HideDialog) = True -> IF (NOT HideDialog) = True
    - Unresolved incoming values: Text011
  - Incoming path 2: IF (NOT HideDialog) = False -> IF (NOT HideDialog) = True
    - Unresolved incoming values: Text011
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT HideDialog
- Source: AllObjects.txt:2916062
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HideDialog) = True -> IF (NOT HideDialog) = True -> IF (NOT CONFIRM(Text011,TRUE)) = True
    - Unresolved incoming values: HideDialog
  - Incoming path 2: IF (NOT HideDialog) = False -> IF (NOT HideDialog) = True -> IF (NOT CONFIRM(Text011,TRUE)) = True
    - Unresolved incoming values: HideDialog
  - Incoming path 3: IF (NOT HideDialog) = True -> IF (NOT HideDialog) = True -> IF (NOT CONFIRM(Text011,TRUE)) = False
    - Unresolved incoming values: HideDialog
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromServContractLine.FINDFIRST
- Source: AllObjects.txt:2916067
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HideDialog) = True -> IF (NOT HideDialog) = True -> IF (NOT CONFIRM(Text011,TRUE)) = True -> IF (NOT HideDialog) = True
    - Unresolved incoming values: FromServContractLine.FINDFIRST
  - Incoming path 2: IF (NOT HideDialog) = False -> IF (NOT HideDialog) = True -> IF (NOT CONFIRM(Text011,TRUE)) = True -> IF (NOT HideDialog) = True
    - Unresolved incoming values: FromServContractLine.FINDFIRST
  - Incoming path 3: IF (NOT HideDialog) = True -> IF (NOT HideDialog) = True -> IF (NOT CONFIRM(Text011,TRUE)) = False -> IF (NOT HideDialog) = True
    - Unresolved incoming values: FromServContractLine.FINDFIRST
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT              CONFIRM(Text022,TRUE,FromServContractLine.FIELDCAPTION("Next Planned Service Date"))
- Source: AllObjects.txt:2916068
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HideDialog) = True -> IF (NOT HideDialog) = True -> IF (NOT CONFIRM(Text011,TRUE)) = True -> IF (NOT HideDialog) = True -> IF (FromServContractLine.FINDFIRST) = True
    - Unresolved incoming values: Text022
  - Incoming path 2: IF (NOT HideDialog) = False -> IF (NOT HideDialog) = True -> IF (NOT CONFIRM(Text011,TRUE)) = True -> IF (NOT HideDialog) = True -> IF (FromServContractLine.FINDFIRST) = True
    - Unresolved incoming values: Text022
  - Incoming path 3: IF (NOT HideDialog) = True -> IF (NOT HideDialog) = True -> IF (NOT CONFIRM(Text011,TRUE)) = False -> IF (NOT HideDialog) = True -> IF (FromServContractLine.FINDFIRST) = True
    - Unresolved incoming values: Text022
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InvoiceNow
- Source: AllObjects.txt:2916088
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HideDialog) = True -> IF (NOT HideDialog) = True -> IF (NOT CONFIRM(Text011,TRUE)) = True -> IF (NOT HideDialog) = True -> IF (FromServContractLine.FINDFIRST) = True -> IF (NOT              CONFIRM(Text022,TRUE,FromServContractLine.FIELDCAPTION("Next Planned Service Date"…) = True
    - Unresolved incoming values: InvoiceNow
  - Incoming path 2: IF (NOT HideDialog) = False -> IF (NOT HideDialog) = True -> IF (NOT CONFIRM(Text011,TRUE)) = True -> IF (NOT HideDialog) = True -> IF (FromServContractLine.FINDFIRST) = True -> IF (NOT              CONFIRM(Text022,TRUE,FromServContractLine.FIELDCAPTION("Next Planned Service Date"…) = True
    - Unresolved incoming values: InvoiceNow
  - Incoming path 3: IF (NOT HideDialog) = True -> IF (NOT HideDialog) = True -> IF (NOT CONFIRM(Text011,TRUE)) = False -> IF (NOT HideDialog) = True -> IF (FromServContractLine.FINDFIRST) = True -> IF (NOT              CONFIRM(Text022,TRUE,FromServContractLine.FIELDCAPTION("Next Planned Service Date"…) = True
    - Unresolved incoming values: InvoiceNow
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InvoiceNow
- Source: AllObjects.txt:2916095
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HideDialog) = True -> IF (NOT CONFIRM(Text011,TRUE)) = True -> IF (NOT HideDialog) = True -> IF (FromServContractLine.FINDFIRST) = True -> IF (NOT              CONFIRM(Text022,TRUE,FromServContractLine.FIELDCAPTION("Next Planned Service Date"…) = True -> IF (InvoiceNow) = True
    - Unresolved incoming values: InvoiceNow
  - Incoming path 2: IF (NOT HideDialog) = True -> IF (NOT CONFIRM(Text011,TRUE)) = True -> IF (NOT HideDialog) = True -> IF (FromServContractLine.FINDFIRST) = True -> IF (NOT              CONFIRM(Text022,TRUE,FromServContractLine.FIELDCAPTION("Next Planned Service Date"…) = True -> IF (InvoiceNow) = True
    - Unresolved incoming values: InvoiceNow
  - Incoming path 3: IF (NOT HideDialog) = True -> IF (NOT CONFIRM(Text011,TRUE)) = False -> IF (NOT HideDialog) = True -> IF (FromServContractLine.FINDFIRST) = True -> IF (NOT              CONFIRM(Text022,TRUE,FromServContractLine.FIELDCAPTION("Next Planned Service Date"…) = True -> IF (InvoiceNow) = True
    - Unresolved incoming values: InvoiceNow
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServMgtSetup."Register Contract Changes"
- Source: AllObjects.txt:2916100
- Table field references:
  - ServMgtSetup -> Table 5911 (Service Mgt. Setup).Register Contract Changes [Field 14, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CONFIRM(Text011,TRUE)) = True -> IF (NOT HideDialog) = True -> IF (FromServContractLine.FINDFIRST) = True -> IF (NOT              CONFIRM(Text022,TRUE,FromServContractLine.FIELDCAPTION("Next Planned Service Date"…) = True -> IF (InvoiceNow) = True -> IF (InvoiceNow) = True
    - Unresolved incoming values: ServMgtSetup."Register Contract Changes"
  - Incoming path 2: IF (NOT CONFIRM(Text011,TRUE)) = True -> IF (NOT HideDialog) = True -> IF (FromServContractLine.FINDFIRST) = True -> IF (NOT              CONFIRM(Text022,TRUE,FromServContractLine.FIELDCAPTION("Next Planned Service Date"…) = True -> IF (InvoiceNow) = True -> IF (InvoiceNow) = True
    - Unresolved incoming values: ServMgtSetup."Register Contract Changes"
  - Incoming path 3: IF (NOT CONFIRM(Text011,TRUE)) = False -> IF (NOT HideDialog) = True -> IF (FromServContractLine.FINDFIRST) = True -> IF (NOT              CONFIRM(Text022,TRUE,FromServContractLine.FIELDCAPTION("Next Planned Service Date"…) = True -> IF (InvoiceNow) = True -> IF (InvoiceNow) = True
    - Unresolved incoming values: ServMgtSetup."Register Contract Changes"
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FiledServContractHeader.FINDSET
- Source: AllObjects.txt:2916109
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: FiledServContractHeader.FINDSET
  - Incoming path 2: CASE 
    - Unresolved incoming values: FiledServContractHeader.FINDSET
  - Incoming path 3: CASE 
    - Unresolved incoming values: FiledServContractHeader.FINDSET
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromServContractLine.FINDSET
- Source: AllObjects.txt:2916120
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (FiledServContractHeader.FINDSET) = True -> CASE 
    - Unresolved incoming values: FromServContractLine.FINDSET
  - Incoming path 2: CASE  -> IF (FiledServContractHeader.FINDSET) = True -> CASE 
    - Unresolved incoming values: FromServContractLine.FINDSET
  - Incoming path 3: CASE  -> IF (FiledServContractHeader.FINDSET) = True -> CASE 
    - Unresolved incoming values: FromServContractLine.FINDSET
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InvoicingStartingPeriod AND NOT ToServContractHeader.Prepaid AND InvoiceNow
- Source: AllObjects.txt:2916135
- Table field references:
  - ToServContractHeader.Prepaid AND InvoiceNow: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (FiledServContractHeader.FINDSET) = True -> CASE  -> IF (FromServContractLine.FINDSET) = True -> CASE 
    - Unresolved incoming values: InvoicingStartingPeriod, ToServContractHeader.Prepaid AND InvoiceNow
  - Incoming path 2: CASE  -> IF (FiledServContractHeader.FINDSET) = True -> CASE  -> IF (FromServContractLine.FINDSET) = True -> CASE 
    - Unresolved incoming values: InvoicingStartingPeriod, ToServContractHeader.Prepaid AND InvoiceNow
  - Incoming path 3: CASE  -> IF (FiledServContractHeader.FINDSET) = True -> CASE  -> IF (FromServContractLine.FINDSET) = True -> CASE 
    - Unresolved incoming values: InvoicingStartingPeriod, ToServContractHeader.Prepaid AND InvoiceNow
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InvoiceNow
- Source: AllObjects.txt:2916146
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FiledServContractHeader.FINDSET) = True -> CASE  -> IF (FromServContractLine.FINDSET) = True -> CASE  -> IF (InvoicingStartingPeriod AND NOT ToServContractHeader.Prepaid AND InvoiceNow) = True -> CASE 
    - Unresolved incoming values: InvoiceNow
  - Incoming path 2: IF (FiledServContractHeader.FINDSET) = True -> CASE  -> IF (FromServContractLine.FINDSET) = True -> CASE  -> IF (InvoicingStartingPeriod AND NOT ToServContractHeader.Prepaid AND InvoiceNow) = True -> CASE 
    - Unresolved incoming values: InvoiceNow
  - Incoming path 3: IF (FiledServContractHeader.FINDSET) = True -> CASE  -> IF (FromServContractLine.FINDSET) = True -> CASE  -> IF (InvoicingStartingPeriod AND NOT ToServContractHeader.Prepaid AND InvoiceNow) = True -> CASE 
    - Unresolved incoming values: InvoiceNow
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromContractServDisc.FINDSET
- Source: AllObjects.txt:2916154
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromServContractLine.FINDSET) = True -> CASE  -> IF (InvoicingStartingPeriod AND NOT ToServContractHeader.Prepaid AND InvoiceNow) = True -> CASE  -> IF (InvoiceNow) = True -> CASE 
    - Unresolved incoming values: FromContractServDisc.FINDSET
  - Incoming path 2: IF (FromServContractLine.FINDSET) = True -> CASE  -> IF (InvoicingStartingPeriod AND NOT ToServContractHeader.Prepaid AND InvoiceNow) = True -> CASE  -> IF (InvoiceNow) = True -> CASE 
    - Unresolved incoming values: FromContractServDisc.FINDSET
  - Incoming path 3: IF (FromServContractLine.FINDSET) = True -> CASE  -> IF (InvoicingStartingPeriod AND NOT ToServContractHeader.Prepaid AND InvoiceNow) = True -> CASE  -> IF (InvoiceNow) = True -> CASE 
    - Unresolved incoming values: FromContractServDisc.FINDSET
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToContractServDisc.INSERT
- Source: AllObjects.txt:2916159
- Table field references:
  - ToContractServDisc.INSERT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InvoicingStartingPeriod AND NOT ToServContractHeader.Prepaid AND InvoiceNow) = True -> CASE  -> IF (InvoiceNow) = True -> CASE  -> IF (FromContractServDisc.FINDSET) = True -> CASE 
    - Unresolved incoming values: ToContractServDisc.INSERT
  - Incoming path 2: IF (InvoicingStartingPeriod AND NOT ToServContractHeader.Prepaid AND InvoiceNow) = True -> CASE  -> IF (InvoiceNow) = True -> CASE  -> IF (FromContractServDisc.FINDSET) = True -> CASE 
    - Unresolved incoming values: ToContractServDisc.INSERT
  - Incoming path 3: IF (InvoicingStartingPeriod AND NOT ToServContractHeader.Prepaid AND InvoiceNow) = True -> CASE  -> IF (InvoiceNow) = True -> CASE  -> IF (FromContractServDisc.FINDSET) = True -> CASE 
    - Unresolved incoming values: ToContractServDisc.INSERT
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromServHour.FINDSET
- Source: AllObjects.txt:2916179
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InvoiceNow) = True -> CASE  -> IF (FromContractServDisc.FINDSET) = True -> CASE  -> IF (ToContractServDisc.INSERT) = True -> CASE 
    - Unresolved incoming values: FromServHour.FINDSET
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: FromServHour.FINDSET
  - Incoming path 3: IF (InvoiceNow) = True -> CASE  -> IF (FromContractServDisc.FINDSET) = True -> CASE  -> IF (ToContractServDisc.INSERT) = True -> CASE 
    - Unresolved incoming values: FromServHour.FINDSET
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT HideDialog
- Source: AllObjects.txt:2916191
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: HideDialog
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: HideDialog
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: HideDialog
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServHeaderNo <> ''
- Source: AllObjects.txt:2916192
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (NOT HideDialog) = True
    - Unresolved incoming values: ServHeaderNo
  - Incoming path 2: CASE  -> CASE  -> IF (NOT HideDialog) = True
    - Unresolved incoming values: ServHeaderNo
  - Incoming path 3: CASE  -> CASE  -> IF (NOT HideDialog) = True
    - Unresolved incoming values: ServHeaderNo
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5940.CalcContractAmount

IF condition: ServContractHeader."Expiration Date" <> 0D
- Source: AllObjects.txt:2914901
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Expiration Date [Field 36, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServContractHeader."Expiration Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractHeader."Expiration Date" < PeriodStarts
- Source: AllObjects.txt:2914902
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Expiration Date [Field 36, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Expiration Date" <> 0D) = True
    - Unresolved incoming values: ServContractHeader."Expiration Date", PeriodStarts
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expiration Date" <= PeriodEnds)
- Source: AllObjects.txt:2914904
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Expiration Date [Field 36, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Expiration Date" <> 0D) = True -> IF (ServContractHeader."Expiration Date" < PeriodStarts) = True
    - Unresolved incoming values: ServContractHeader."Expiration Date", PeriodStarts, PeriodEnds
  - Incoming path 2: IF (ServContractHeader."Expiration Date" <> 0D) = True -> IF (ServContractHeader."Expiration Date" < PeriodStarts) = False
    - Unresolved incoming values: ServContractHeader."Expiration Date", PeriodStarts, PeriodEnds
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractHeader.Prepaid
- Source: AllObjects.txt:2914913
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Prepaid [Field 45, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Expiration Date" <> 0D) = True -> IF (ServContractHeader."Expiration Date" < PeriodStarts) = True -> IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = True
    - Unresolved incoming values: ServContractHeader.Prepaid
  - Incoming path 2: IF (ServContractHeader."Expiration Date" <> 0D) = True -> IF (ServContractHeader."Expiration Date" < PeriodStarts) = False -> IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = True
    - Unresolved incoming values: ServContractHeader.Prepaid
  - Incoming path 3: IF (ServContractHeader."Expiration Date" <> 0D) = True -> IF (ServContractHeader."Expiration Date" < PeriodStarts) = True -> IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = False
    - Unresolved incoming values: ServContractHeader.Prepaid
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractHeader."Last Invoice Date" <> 0D
- Source: AllObjects.txt:2914916
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Last Invoice Date [Field 33, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Expiration Date" <> 0D) = True -> IF (ServContractHeader."Expiration Date" < PeriodStarts) = True -> IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = True -> IF (ServContractHeader.Prepaid) = False
    - Unresolved incoming values: ServContractHeader."Last Invoice Date"
  - Incoming path 2: IF (ServContractHeader."Expiration Date" <> 0D) = True -> IF (ServContractHeader."Expiration Date" < PeriodStarts) = False -> IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = True -> IF (ServContractHeader.Prepaid) = False
    - Unresolved incoming values: ServContractHeader."Last Invoice Date"
  - Incoming path 3: IF (ServContractHeader."Expiration Date" <> 0D) = True -> IF (ServContractHeader."Expiration Date" < PeriodStarts) = True -> IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = False -> IF (ServContractHeader.Prepaid) = False
    - Unresolved incoming values: ServContractHeader."Last Invoice Date"
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractLine.FIND('-')
- Source: AllObjects.txt:2914919
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Expiration Date" <> 0D) = True -> IF (ServContractHeader."Expiration Date" < PeriodStarts) = True -> IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = True -> IF (ServContractHeader.Prepaid) = True
  - Incoming path 2: IF (ServContractHeader."Expiration Date" <> 0D) = True -> IF (ServContractHeader."Expiration Date" < PeriodStarts) = False -> IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = True -> IF (ServContractHeader.Prepaid) = True
  - Incoming path 3: IF (ServContractHeader."Expiration Date" <> 0D) = True -> IF (ServContractHeader."Expiration Date" < PeriodStarts) = True -> IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = False -> IF (ServContractHeader.Prepaid) = True
  - 12 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractLine."Invoiced to Date" = 0D
- Source: AllObjects.txt:2914922
- Table field references:
  - ServContractLine -> Table 5964 (Service Contract Line).Invoiced to Date [Field 18, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Expiration Date" <> 0D) = True -> IF (ServContractHeader."Expiration Date" < PeriodStarts) = True -> IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = True -> IF (ServContractHeader.Prepaid) = True -> IF (ServContractLine.FIND('-')) = True
    - Unresolved incoming values: ServContractLine."Invoiced to Date"
  - Incoming path 2: IF (ServContractHeader."Expiration Date" <> 0D) = True -> IF (ServContractHeader."Expiration Date" < PeriodStarts) = False -> IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = True -> IF (ServContractHeader.Prepaid) = True -> IF (ServContractLine.FIND('-')) = True
    - Unresolved incoming values: ServContractLine."Invoiced to Date"
  - Incoming path 3: IF (ServContractHeader."Expiration Date" <> 0D) = True -> IF (ServContractHeader."Expiration Date" < PeriodStarts) = True -> IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = False -> IF (ServContractHeader.Prepaid) = True -> IF (ServContractLine.FIND('-')) = True
    - Unresolved incoming values: ServContractLine."Invoiced to Date"
  - 12 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractLine."Contract Expiration Date" <> 0D
- Source: AllObjects.txt:2914927
- Table field references:
  - ServContractLine -> Table 5964 (Service Contract Line).Contract Expiration Date [Field 20, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Expiration Date" <> 0D) = True -> IF (ServContractHeader."Expiration Date" < PeriodStarts) = True -> IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = True -> IF (ServContractHeader.Prepaid) = True -> IF (ServContractLine.FIND('-')) = True -> IF (ServContractLine."Invoiced to Date" = 0D) = True
    - Unresolved incoming values: ServContractLine."Contract Expiration Date"
  - Incoming path 2: IF (ServContractHeader."Expiration Date" <> 0D) = True -> IF (ServContractHeader."Expiration Date" < PeriodStarts) = False -> IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = True -> IF (ServContractHeader.Prepaid) = True -> IF (ServContractLine.FIND('-')) = True -> IF (ServContractLine."Invoiced to Date" = 0D) = True
    - Unresolved incoming values: ServContractLine."Contract Expiration Date"
  - Incoming path 3: IF (ServContractHeader."Expiration Date" <> 0D) = True -> IF (ServContractHeader."Expiration Date" < PeriodStarts) = True -> IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = False -> IF (ServContractHeader.Prepaid) = True -> IF (ServContractLine.FIND('-')) = True -> IF (ServContractLine."Invoiced to Date" = 0D) = True
    - Unresolved incoming values: ServContractLine."Contract Expiration Date"
  - 27 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractLine."Contract Expiration Date" < PeriodStarts
- Source: AllObjects.txt:2914928
- Table field references:
  - ServContractLine -> Table 5964 (Service Contract Line).Contract Expiration Date [Field 20, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Expiration Date" < PeriodStarts) = True -> IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = True -> IF (ServContractHeader.Prepaid) = True -> IF (ServContractLine.FIND('-')) = True -> IF (ServContractLine."Invoiced to Date" = 0D) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True
    - Unresolved incoming values: ServContractLine."Contract Expiration Date", PeriodStarts
  - Incoming path 2: IF (ServContractHeader."Expiration Date" < PeriodStarts) = False -> IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = True -> IF (ServContractHeader.Prepaid) = True -> IF (ServContractLine.FIND('-')) = True -> IF (ServContractLine."Invoiced to Date" = 0D) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True
    - Unresolved incoming values: ServContractLine."Contract Expiration Date", PeriodStarts
  - Incoming path 3: IF (ServContractHeader."Expiration Date" < PeriodStarts) = True -> IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = False -> IF (ServContractHeader.Prepaid) = True -> IF (ServContractLine.FIND('-')) = True -> IF (ServContractLine."Invoiced to Date" = 0D) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True
    - Unresolved incoming values: ServContractLine."Contract Expiration Date", PeriodStarts
  - 27 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ServContractLine."Contract Expiration Date" >= PeriodStarts) AND                  (ServContractLine."Contract Expiration Date" <= PeriodEnds)
- Source: AllObjects.txt:2914931
- Table field references:
  - ServContractLine -> Table 5964 (Service Contract Line).Contract Expiration Date [Field 20, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = True -> IF (ServContractHeader.Prepaid) = True -> IF (ServContractLine.FIND('-')) = True -> IF (ServContractLine."Invoiced to Date" = 0D) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True -> IF (ServContractLine."Contract Expiration Date" < PeriodStarts) = False
    - PeriodEnds := ServContractHeader."Expiration Date" (source line 2914907)
      - Upstream ServContractHeader."Expiration Date" has no tracked assignment on this path
    - Unresolved incoming values: ServContractLine."Contract Expiration Date", PeriodStarts
  - Incoming path 2: IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = True -> IF (ServContractHeader.Prepaid) = True -> IF (ServContractLine.FIND('-')) = True -> IF (ServContractLine."Invoiced to Date" = 0D) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True -> IF (ServContractLine."Contract Expiration Date" < PeriodStarts) = False
    - PeriodEnds := ServContractHeader."Expiration Date" (source line 2914907)
      - Upstream ServContractHeader."Expiration Date" has no tracked assignment on this path
    - Unresolved incoming values: ServContractLine."Contract Expiration Date", PeriodStarts
  - Incoming path 3: IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = False -> IF (ServContractHeader.Prepaid) = True -> IF (ServContractLine.FIND('-')) = True -> IF (ServContractLine."Invoiced to Date" = 0D) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True -> IF (ServContractLine."Contract Expiration Date" < PeriodStarts) = False
    - Unresolved incoming values: ServContractLine."Contract Expiration Date", PeriodStarts, PeriodEnds
  - 27 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ContractLineIncluded
- Source: AllObjects.txt:2914938
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = True -> IF (ServContractHeader.Prepaid) = True -> IF (ServContractLine.FIND('-')) = True -> IF (ServContractLine."Invoiced to Date" = 0D) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True -> IF (ServContractLine."Contract Expiration Date" < PeriodStarts) = True
    - ContractLineIncluded := FALSE (source line 2914929)
  - Incoming path 2: IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = True -> IF (ServContractHeader.Prepaid) = True -> IF (ServContractLine.FIND('-')) = True -> IF (ServContractLine."Invoiced to Date" = 0D) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True -> IF (ServContractLine."Contract Expiration Date" < PeriodStarts) = True
    - ContractLineIncluded := FALSE (source line 2914929)
  - Incoming path 3: IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = False -> IF (ServContractHeader.Prepaid) = True -> IF (ServContractLine.FIND('-')) = True -> IF (ServContractLine."Invoiced to Date" = 0D) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True -> IF (ServContractLine."Contract Expiration Date" < PeriodStarts) = True
    - ContractLineIncluded := FALSE (source line 2914929)
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5940.CreateDetailedServLine

IF condition: ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None
- Source: AllObjects.txt:2914330
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Invoice Period [Field 32, Option]
- Option member: Invoice Period::None - resolved; allowed values: Month, Two Months, Quarter, Half Year, Year, None, Day
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServContractHeader."Invoice Period"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServLine.FINDLAST
- Source: AllObjects.txt:2914336
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True
    - Unresolved incoming values: ServLine.FINDLAST
  - Incoming path 2: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = False
    - Unresolved incoming values: ServLine.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FirstLine OR NewContract
- Source: AllObjects.txt:2914347
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServLine.FINDLAST) = True
    - Unresolved incoming values: FirstLine, NewContract
  - Incoming path 2: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = False -> IF (ServLine.FINDLAST) = True
    - Unresolved incoming values: FirstLine, NewContract
  - Incoming path 3: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServLine.FINDLAST) = False
    - FirstLine := TRUE (source line 2914340)
    - NewContract := TRUE (source line 2914341)
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FirstLine
- Source: AllObjects.txt:2914350
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServLine.FINDLAST) = True -> IF (FirstLine OR NewContract) = True
    - Unresolved incoming values: FirstLine
  - Incoming path 2: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = False -> IF (ServLine.FINDLAST) = True -> IF (FirstLine OR NewContract) = True
    - Unresolved incoming values: FirstLine
  - Incoming path 3: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServLine.FINDLAST) = False -> IF (FirstLine OR NewContract) = True
    - FirstLine := TRUE (source line 2914340)
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServMgtSetup."Contract Line Inv. Text Code" <> ''
- Source: AllObjects.txt:2914357
- Table field references:
  - ServMgtSetup -> Table 5911 (Service Mgt. Setup).Contract Line Inv. Text Code [Field 16, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServLine.FINDLAST) = True -> IF (FirstLine OR NewContract) = True -> IF (FirstLine) = True
    - Unresolved incoming values: ServMgtSetup."Contract Line Inv. Text Code"
  - Incoming path 2: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = False -> IF (ServLine.FINDLAST) = True -> IF (FirstLine OR NewContract) = True -> IF (FirstLine) = True
    - Unresolved incoming values: ServMgtSetup."Contract Line Inv. Text Code"
  - Incoming path 3: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServLine.FINDLAST) = False -> IF (FirstLine OR NewContract) = True -> IF (FirstLine) = True
    - Unresolved incoming values: ServMgtSetup."Contract Line Inv. Text Code"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NewContract
- Source: AllObjects.txt:2914365
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServLine.FINDLAST) = True -> IF (FirstLine OR NewContract) = True -> IF (FirstLine) = True -> IF (ServMgtSetup."Contract Line Inv. Text Code" <> '') = True
    - Unresolved incoming values: NewContract
  - Incoming path 2: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = False -> IF (ServLine.FINDLAST) = True -> IF (FirstLine OR NewContract) = True -> IF (FirstLine) = True -> IF (ServMgtSetup."Contract Line Inv. Text Code" <> '') = True
    - Unresolved incoming values: NewContract
  - Incoming path 3: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServLine.FINDLAST) = False -> IF (FirstLine OR NewContract) = True -> IF (FirstLine) = True -> IF (ServMgtSetup."Contract Line Inv. Text Code" <> '') = True
    - NewContract := TRUE (source line 2914341)
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServMgtSetup."Contract Inv. Line Text Code" <> ''
- Source: AllObjects.txt:2914372
- Table field references:
  - ServMgtSetup -> Table 5911 (Service Mgt. Setup).Contract Inv. Line Text Code [Field 15, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServLine.FINDLAST) = True -> IF (FirstLine OR NewContract) = True -> IF (FirstLine) = True -> IF (ServMgtSetup."Contract Line Inv. Text Code" <> '') = True -> IF (NewContract) = True
    - Unresolved incoming values: ServMgtSetup."Contract Inv. Line Text Code"
  - Incoming path 2: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = False -> IF (ServLine.FINDLAST) = True -> IF (FirstLine OR NewContract) = True -> IF (FirstLine) = True -> IF (ServMgtSetup."Contract Line Inv. Text Code" <> '') = True -> IF (NewContract) = True
    - Unresolved incoming values: ServMgtSetup."Contract Inv. Line Text Code"
  - Incoming path 3: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServLine.FINDLAST) = False -> IF (FirstLine OR NewContract) = True -> IF (FirstLine) = True -> IF (ServMgtSetup."Contract Line Inv. Text Code" <> '') = True -> IF (NewContract) = True
    - Unresolved incoming values: ServMgtSetup."Contract Inv. Line Text Code"
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: STRLEN(TempServLineDescription) > MAXSTRLEN(ServLine.Description)
- Source: AllObjects.txt:2914375
- Table field references:
  - ServLine -> Table 5902 (Service Line).Description [Field 11, Text50]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServLine.FINDLAST) = True -> IF (FirstLine OR NewContract) = True -> IF (FirstLine) = True -> IF (ServMgtSetup."Contract Line Inv. Text Code" <> '') = True -> IF (NewContract) = True -> IF (ServMgtSetup."Contract Inv. Line Text Code" <> '') = True
    - TempServLineDescription := STRSUBSTNO('%1 %2',StdText.Description,ServContractHeader."Contract No.") (source line 2914374)
      - Upstream StdText.Description has no tracked assignment on this path
      - Upstream ServContractHeader."Contract No." has no tracked assignment on this path
    - Unresolved incoming values: ServLine.Description
  - Incoming path 2: IF (ServLine.FINDLAST) = True -> IF (FirstLine OR NewContract) = True -> IF (FirstLine) = True -> IF (ServMgtSetup."Contract Line Inv. Text Code" <> '') = True -> IF (NewContract) = True -> IF (ServMgtSetup."Contract Inv. Line Text Code" <> '') = True
    - TempServLineDescription := STRSUBSTNO('%1 %2',StdText.Description,ServContractHeader."Contract No.") (source line 2914374)
      - Upstream StdText.Description has no tracked assignment on this path
      - Upstream ServContractHeader."Contract No." has no tracked assignment on this path
    - Unresolved incoming values: ServLine.Description
  - Incoming path 3: IF (ServLine.FINDLAST) = False -> IF (FirstLine OR NewContract) = True -> IF (FirstLine) = True -> IF (ServMgtSetup."Contract Line Inv. Text Code" <> '') = True -> IF (NewContract) = True -> IF (ServMgtSetup."Contract Inv. Line Text Code" <> '') = True
    - TempServLineDescription := STRSUBSTNO('%1 %2',StdText.Description,ServContractHeader."Contract No.") (source line 2914374)
      - Upstream StdText.Description has no tracked assignment on this path
      - Upstream ServContractHeader."Contract No." has no tracked assignment on this path
    - Unresolved incoming values: ServLine.Description
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5940.CreateHeadingServLine

IF condition: ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None
- Source: AllObjects.txt:2915365
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Invoice Period [Field 32, Option]
- Option member: Invoice Period::None - resolved; allowed values: Month, Two Months, Quarter, Half Year, Year, None, Day
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServContractHeader."Invoice Period"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServLine.FINDLAST
- Source: AllObjects.txt:2915371
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True
    - Unresolved incoming values: ServLine.FINDLAST
  - Incoming path 2: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = False
    - Unresolved incoming values: ServLine.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServMgtSetup."Contract Inv. Line Text Code" <> ''
- Source: AllObjects.txt:2915382
- Table field references:
  - ServMgtSetup -> Table 5911 (Service Mgt. Setup).Contract Inv. Line Text Code [Field 15, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServLine.FINDLAST) = True
    - Unresolved incoming values: ServMgtSetup."Contract Inv. Line Text Code"
  - Incoming path 2: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = False -> IF (ServLine.FINDLAST) = True
    - Unresolved incoming values: ServMgtSetup."Contract Inv. Line Text Code"
  - Incoming path 3: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServLine.FINDLAST) = False
    - Unresolved incoming values: ServMgtSetup."Contract Inv. Line Text Code"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: STRLEN(TempServLineDescription) > MAXSTRLEN(ServLine.Description)
- Source: AllObjects.txt:2915385
- Table field references:
  - ServLine -> Table 5902 (Service Line).Description [Field 11, Text50]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServLine.FINDLAST) = True -> IF (ServMgtSetup."Contract Inv. Line Text Code" <> '') = True
    - TempServLineDescription := STRSUBSTNO('%1 %2',StdText.Description,ServContractHeader."Contract No.") (source line 2915384)
      - Upstream StdText.Description has no tracked assignment on this path
      - Upstream ServContractHeader."Contract No." has no tracked assignment on this path
    - Unresolved incoming values: ServLine.Description
  - Incoming path 2: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = False -> IF (ServLine.FINDLAST) = True -> IF (ServMgtSetup."Contract Inv. Line Text Code" <> '') = True
    - TempServLineDescription := STRSUBSTNO('%1 %2',StdText.Description,ServContractHeader."Contract No.") (source line 2915384)
      - Upstream StdText.Description has no tracked assignment on this path
      - Upstream ServContractHeader."Contract No." has no tracked assignment on this path
    - Unresolved incoming values: ServLine.Description
  - Incoming path 3: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServLine.FINDLAST) = False -> IF (ServMgtSetup."Contract Inv. Line Text Code" <> '') = True
    - TempServLineDescription := STRSUBSTNO('%1 %2',StdText.Description,ServContractHeader."Contract No.") (source line 2915384)
      - Upstream StdText.Description has no tracked assignment on this path
      - Upstream ServContractHeader."Contract No." has no tracked assignment on this path
    - Unresolved incoming values: ServLine.Description
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5940.CreateServHeader

IF condition: ServContract2."Invoice Period" = ServContract2."Invoice Period"::None
- Source: AllObjects.txt:2914184
- Table field references:
  - ServContract2 -> Table 5965 (Service Contract Header).Invoice Period [Field 32, Option]
- Option member: Invoice Period::None - resolved; allowed values: Month, Two Months, Quarter, Half Year, Year, None, Day
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServContract2."Invoice Period"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostDate = 0D
- Source: AllObjects.txt:2914187
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContract2."Invoice Period" = ServContract2."Invoice Period"::None) = True
    - Unresolved incoming values: PostDate
  - Incoming path 2: IF (ServContract2."Invoice Period" = ServContract2."Invoice Period"::None) = False
    - Unresolved incoming values: PostDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ContractExists
- Source: AllObjects.txt:2914225
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContract2."Invoice Period" = ServContract2."Invoice Period"::None) = True -> IF (PostDate = 0D) = True
    - Unresolved incoming values: ContractExists
  - Incoming path 2: IF (ServContract2."Invoice Period" = ServContract2."Invoice Period"::None) = False -> IF (PostDate = 0D) = True
    - Unresolved incoming values: ContractExists
  - Incoming path 3: IF (ServContract2."Invoice Period" = ServContract2."Invoice Period"::None) = True -> IF (PostDate = 0D) = False
    - Unresolved incoming values: ContractExists
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServHeader2."Customer No." = ServContract2."Customer No."
- Source: AllObjects.txt:2914226
- Table field references:
  - ServHeader2 -> Table 5900 (Service Header).Customer No. [Field 2, Code20]
  - ServContract2 -> Table 5965 (Service Contract Header).Customer No. [Field 7, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContract2."Invoice Period" = ServContract2."Invoice Period"::None) = True -> IF (PostDate = 0D) = True -> IF (NOT ContractExists) = True
    - Unresolved incoming values: ServHeader2."Customer No.", ServContract2."Customer No."
  - Incoming path 2: IF (ServContract2."Invoice Period" = ServContract2."Invoice Period"::None) = False -> IF (PostDate = 0D) = True -> IF (NOT ContractExists) = True
    - Unresolved incoming values: ServHeader2."Customer No.", ServContract2."Customer No."
  - Incoming path 3: IF (ServContract2."Invoice Period" = ServContract2."Invoice Period"::None) = True -> IF (PostDate = 0D) = False -> IF (NOT ContractExists) = True
    - Unresolved incoming values: ServHeader2."Customer No.", ServContract2."Customer No."
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLSetup."Bill-to/Sell-to VAT Calc." = GLSetup."Bill-to/Sell-to VAT Calc."::"Bill-to/Pay-to No."
- Source: AllObjects.txt:2914233
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Bill-to/Sell-to VAT Calc. [Field 103, Option]
- Option member: Bill-to/Sell-to VAT Calc.::Bill-to/Pay-to No. - resolved; allowed values: Bill-to/Pay-to No., Sell-to/Buy-from No.
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContract2."Invoice Period" = ServContract2."Invoice Period"::None) = True -> IF (PostDate = 0D) = True -> IF (NOT ContractExists) = True -> IF (ServHeader2."Customer No." = ServContract2."Customer No.") = True
    - Unresolved incoming values: GLSetup."Bill-to/Sell-to VAT Calc."
  - Incoming path 2: IF (ServContract2."Invoice Period" = ServContract2."Invoice Period"::None) = False -> IF (PostDate = 0D) = True -> IF (NOT ContractExists) = True -> IF (ServHeader2."Customer No." = ServContract2."Customer No.") = True
    - Unresolved incoming values: GLSetup."Bill-to/Sell-to VAT Calc."
  - Incoming path 3: IF (ServContract2."Invoice Period" = ServContract2."Invoice Period"::None) = True -> IF (PostDate = 0D) = False -> IF (NOT ContractExists) = True -> IF (ServHeader2."Customer No." = ServContract2."Customer No.") = True
    - Unresolved incoming values: GLSetup."Bill-to/Sell-to VAT Calc."
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5940.CreateServiceLedgerEntry

IF condition: NOT ServiceContractHeaderFound OR (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None)
- Source: AllObjects.txt:2913902
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Invoice Period [Field 32, Option]
- Option member: Invoice Period::None - resolved; allowed values: Month, Two Months, Quarter, Half Year, Year, None, Day
- Assignment provenance: path_specific; symbolic only, not evaluated
    - ServiceContractHeaderFound := ServContractHeader.GET(ContractType,ContractNo) (source line 2913901)
      - Upstream ContractType has no tracked assignment on this path
      - Upstream ContractNo has no tracked assignment on this path
    - Unresolved incoming values: ServContractHeader."Invoice Period"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractHeader.Prepaid AND NOT SigningContract
- Source: AllObjects.txt:2913912
- Table field references:
  - ServContractHeader.Prepaid AND NOT SigningContract: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ServiceContractHeaderFound OR (ServContractHeader."Invoice Period" = ServContractHeader."Invoic…) = True
    - Unresolved incoming values: ServContractHeader.Prepaid AND NOT SigningContract
  - Incoming path 2: IF (NOT ServiceContractHeaderFound OR (ServContractHeader."Invoice Period" = ServContractHeader."Invoic…) = False
    - Unresolved incoming values: ServContractHeader.Prepaid AND NOT SigningContract
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddingNewLines
- Source: AllObjects.txt:2913918
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ServiceContractHeaderFound OR (ServContractHeader."Invoice Period" = ServContractHeader."Invoic…) = True -> IF (ServContractHeader.Prepaid AND NOT SigningContract) = True
    - Unresolved incoming values: AddingNewLines
  - Incoming path 2: IF (NOT ServiceContractHeaderFound OR (ServContractHeader."Invoice Period" = ServContractHeader."Invoic…) = False -> IF (ServContractHeader.Prepaid AND NOT SigningContract) = True
    - Unresolved incoming values: AddingNewLines
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractLine.FIND('-')
- Source: AllObjects.txt:2913922
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ServiceContractHeaderFound OR (ServContractHeader."Invoice Period" = ServContractHeader."Invoic…) = True -> IF (ServContractHeader.Prepaid AND NOT SigningContract) = True -> IF (AddingNewLines) = True
  - Incoming path 2: IF (NOT ServiceContractHeaderFound OR (ServContractHeader."Invoice Period" = ServContractHeader."Invoic…) = False -> IF (ServContractHeader.Prepaid AND NOT SigningContract) = True -> IF (AddingNewLines) = True
  - Incoming path 3: IF (NOT ServiceContractHeaderFound OR (ServContractHeader."Invoice Period" = ServContractHeader."Invoic…) = True -> IF (ServContractHeader.Prepaid AND NOT SigningContract) = True -> IF (AddingNewLines) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (InvFrom <= ServContractLine."Contract Expiration Date") OR                (ServContractLine."Contract Expiration Date" = 0D)
- Source: AllObjects.txt:2913927
- Table field references:
  - ServContractLine -> Table 5964 (Service Contract Line).Contract Expiration Date [Field 20, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ServiceContractHeaderFound OR (ServContractHeader."Invoice Period" = ServContractHeader."Invoic…) = True -> IF (ServContractHeader.Prepaid AND NOT SigningContract) = True -> IF (AddingNewLines) = True -> IF (ServContractLine.FIND('-')) = True
    - Unresolved incoming values: InvFrom, ServContractLine."Contract Expiration Date"
  - Incoming path 2: IF (NOT ServiceContractHeaderFound OR (ServContractHeader."Invoice Period" = ServContractHeader."Invoic…) = False -> IF (ServContractHeader.Prepaid AND NOT SigningContract) = True -> IF (AddingNewLines) = True -> IF (ServContractLine.FIND('-')) = True
    - Unresolved incoming values: InvFrom, ServContractLine."Contract Expiration Date"
  - Incoming path 3: IF (NOT ServiceContractHeaderFound OR (ServContractHeader."Invoice Period" = ServContractHeader."Invoic…) = True -> IF (ServContractHeader.Prepaid AND NOT SigningContract) = True -> IF (AddingNewLines) = False -> IF (ServContractLine.FIND('-')) = True
    - Unresolved incoming values: InvFrom, ServContractLine."Contract Expiration Date"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractLine."Contract Expiration Date" <> 0D
- Source: AllObjects.txt:2913938
- Table field references:
  - ServContractLine -> Table 5964 (Service Contract Line).Contract Expiration Date [Field 20, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ServiceContractHeaderFound OR (ServContractHeader."Invoice Period" = ServContractHeader."Invoic…) = True -> IF (ServContractHeader.Prepaid AND NOT SigningContract) = True -> IF (AddingNewLines) = True -> IF (ServContractLine.FIND('-')) = True -> IF ((InvFrom <= ServContractLine."Contract Expiration Date") OR                (ServContractLine."Contr…) = True
    - Unresolved incoming values: ServContractLine."Contract Expiration Date"
  - Incoming path 2: IF (NOT ServiceContractHeaderFound OR (ServContractHeader."Invoice Period" = ServContractHeader."Invoic…) = False -> IF (ServContractHeader.Prepaid AND NOT SigningContract) = True -> IF (AddingNewLines) = True -> IF (ServContractLine.FIND('-')) = True -> IF ((InvFrom <= ServContractLine."Contract Expiration Date") OR                (ServContractLine."Contr…) = True
    - Unresolved incoming values: ServContractLine."Contract Expiration Date"
  - Incoming path 3: IF (NOT ServiceContractHeaderFound OR (ServContractHeader."Invoice Period" = ServContractHeader."Invoic…) = True -> IF (ServContractHeader.Prepaid AND NOT SigningContract) = True -> IF (AddingNewLines) = False -> IF (ServContractLine.FIND('-')) = True -> IF ((InvFrom <= ServContractLine."Contract Expiration Date") OR                (ServContractLine."Contr…) = True
    - Unresolved incoming values: ServContractLine."Contract Expiration Date"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CALCDATE('<1D>',ServContractLine."Contract Expiration Date") < WDate
- Source: AllObjects.txt:2913939
- Table field references:
  - ServContractLine -> Table 5964 (Service Contract Line).Contract Expiration Date [Field 20, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ServiceContractHeaderFound OR (ServContractHeader."Invoice Period" = ServContractHeader."Invoic…) = True -> IF (ServContractHeader.Prepaid AND NOT SigningContract) = True -> IF (AddingNewLines) = True -> IF (ServContractLine.FIND('-')) = True -> IF ((InvFrom <= ServContractLine."Contract Expiration Date") OR                (ServContractLine."Contr…) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True
    - Unresolved incoming values: ServContractLine."Contract Expiration Date", WDate
  - Incoming path 2: IF (NOT ServiceContractHeaderFound OR (ServContractHeader."Invoice Period" = ServContractHeader."Invoic…) = False -> IF (ServContractHeader.Prepaid AND NOT SigningContract) = True -> IF (AddingNewLines) = True -> IF (ServContractLine.FIND('-')) = True -> IF ((InvFrom <= ServContractLine."Contract Expiration Date") OR                (ServContractLine."Contr…) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True
    - Unresolved incoming values: ServContractLine."Contract Expiration Date", WDate
  - Incoming path 3: IF (NOT ServiceContractHeaderFound OR (ServContractHeader."Invoice Period" = ServContractHeader."Invoic…) = True -> IF (ServContractHeader.Prepaid AND NOT SigningContract) = True -> IF (AddingNewLines) = False -> IF (ServContractLine.FIND('-')) = True -> IF ((InvFrom <= ServContractLine."Contract Expiration Date") OR                (ServContractLine."Contr…) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True
    - Unresolved incoming values: ServContractLine."Contract Expiration Date", WDate
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (WDate > ServContractLine."Contract Expiration Date") AND                  (ServContractLine."Contract Expiration Date" <> 0D)
- Source: AllObjects.txt:2913944
- Table field references:
  - ServContractLine -> Table 5964 (Service Contract Line).Contract Expiration Date [Field 20, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader.Prepaid AND NOT SigningContract) = True -> IF (AddingNewLines) = True -> IF (ServContractLine.FIND('-')) = True -> IF ((InvFrom <= ServContractLine."Contract Expiration Date") OR                (ServContractLine."Contr…) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True -> IF (CALCDATE('<1D>',ServContractLine."Contract Expiration Date") < WDate) = True
    - WDate := InvTo (source line 2913943)
      - Upstream InvTo has no tracked assignment on this path
    - Unresolved incoming values: ServContractLine."Contract Expiration Date"
  - Incoming path 2: IF (ServContractHeader.Prepaid AND NOT SigningContract) = True -> IF (AddingNewLines) = True -> IF (ServContractLine.FIND('-')) = True -> IF ((InvFrom <= ServContractLine."Contract Expiration Date") OR                (ServContractLine."Contr…) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True -> IF (CALCDATE('<1D>',ServContractLine."Contract Expiration Date") < WDate) = True
    - WDate := InvTo (source line 2913943)
      - Upstream InvTo has no tracked assignment on this path
    - Unresolved incoming values: ServContractLine."Contract Expiration Date"
  - Incoming path 3: IF (ServContractHeader.Prepaid AND NOT SigningContract) = True -> IF (AddingNewLines) = False -> IF (ServContractLine.FIND('-')) = True -> IF ((InvFrom <= ServContractLine."Contract Expiration Date") OR                (ServContractLine."Contr…) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True -> IF (CALCDATE('<1D>',ServContractLine."Contract Expiration Date") < WDate) = True
    - WDate := InvTo (source line 2913943)
      - Upstream InvTo has no tracked assignment on this path
    - Unresolved incoming values: ServContractLine."Contract Expiration Date"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DueDate <> CALCDATE('<CM>',DueDate)
- Source: AllObjects.txt:2913954
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AddingNewLines) = True -> IF (ServContractLine.FIND('-')) = True -> IF ((InvFrom <= ServContractLine."Contract Expiration Date") OR                (ServContractLine."Contr…) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True -> IF (CALCDATE('<1D>',ServContractLine."Contract Expiration Date") < WDate) = True -> IF ((WDate > ServContractLine."Contract Expiration Date") AND                  (ServContractLine."Contr…) = True
    - Unresolved incoming values: DueDate
  - Incoming path 2: IF (AddingNewLines) = True -> IF (ServContractLine.FIND('-')) = True -> IF ((InvFrom <= ServContractLine."Contract Expiration Date") OR                (ServContractLine."Contr…) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True -> IF (CALCDATE('<1D>',ServContractLine."Contract Expiration Date") < WDate) = True -> IF ((WDate > ServContractLine."Contract Expiration Date") AND                  (ServContractLine."Contr…) = True
    - Unresolved incoming values: DueDate
  - Incoming path 3: IF (AddingNewLines) = False -> IF (ServContractLine.FIND('-')) = True -> IF ((InvFrom <= ServContractLine."Contract Expiration Date") OR                (ServContractLine."Contr…) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True -> IF (CALCDATE('<1D>',ServContractLine."Contract Expiration Date") < WDate) = True -> IF ((WDate > ServContractLine."Contract Expiration Date") AND                  (ServContractLine."Contr…) = True
    - Unresolved incoming values: DueDate
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CheckMParts AND (NoOfPayments > 1)
- Source: AllObjects.txt:2913964
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractLine.FIND('-')) = True -> IF ((InvFrom <= ServContractLine."Contract Expiration Date") OR                (ServContractLine."Contr…) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True -> IF (CALCDATE('<1D>',ServContractLine."Contract Expiration Date") < WDate) = True -> IF ((WDate > ServContractLine."Contract Expiration Date") AND                  (ServContractLine."Contr…) = True -> IF (DueDate <> CALCDATE('<CM>',DueDate)) = True
    - Unresolved incoming values: CheckMParts, NoOfPayments
  - Incoming path 2: IF (ServContractLine.FIND('-')) = True -> IF ((InvFrom <= ServContractLine."Contract Expiration Date") OR                (ServContractLine."Contr…) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True -> IF (CALCDATE('<1D>',ServContractLine."Contract Expiration Date") < WDate) = True -> IF ((WDate > ServContractLine."Contract Expiration Date") AND                  (ServContractLine."Contr…) = True -> IF (DueDate <> CALCDATE('<CM>',DueDate)) = True
    - Unresolved incoming values: CheckMParts, NoOfPayments
  - Incoming path 3: IF (ServContractLine.FIND('-')) = True -> IF ((InvFrom <= ServContractLine."Contract Expiration Date") OR                (ServContractLine."Contr…) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True -> IF (CALCDATE('<1D>',ServContractLine."Contract Expiration Date") < WDate) = True -> IF ((WDate > ServContractLine."Contract Expiration Date") AND                  (ServContractLine."Contr…) = True -> IF (DueDate <> CALCDATE('<CM>',DueDate)) = True
    - Unresolved incoming values: CheckMParts, NoOfPayments
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddingNewLines
- Source: AllObjects.txt:2913967
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((InvFrom <= ServContractLine."Contract Expiration Date") OR                (ServContractLine."Contr…) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True -> IF (CALCDATE('<1D>',ServContractLine."Contract Expiration Date") < WDate) = True -> IF ((WDate > ServContractLine."Contract Expiration Date") AND                  (ServContractLine."Contr…) = True -> IF (DueDate <> CALCDATE('<CM>',DueDate)) = True -> IF (CheckMParts AND (NoOfPayments > 1)) = True
    - Unresolved incoming values: AddingNewLines
  - Incoming path 2: IF ((InvFrom <= ServContractLine."Contract Expiration Date") OR                (ServContractLine."Contr…) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True -> IF (CALCDATE('<1D>',ServContractLine."Contract Expiration Date") < WDate) = True -> IF ((WDate > ServContractLine."Contract Expiration Date") AND                  (ServContractLine."Contr…) = True -> IF (DueDate <> CALCDATE('<CM>',DueDate)) = True -> IF (CheckMParts AND (NoOfPayments > 1)) = True
    - Unresolved incoming values: AddingNewLines
  - Incoming path 3: IF ((InvFrom <= ServContractLine."Contract Expiration Date") OR                (ServContractLine."Contr…) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True -> IF (CALCDATE('<1D>',ServContractLine."Contract Expiration Date") < WDate) = True -> IF ((WDate > ServContractLine."Contract Expiration Date") AND                  (ServContractLine."Contr…) = True -> IF (DueDate <> CALCDATE('<CM>',DueDate)) = True -> IF (CheckMParts AND (NoOfPayments > 1)) = True
    - Unresolved incoming values: AddingNewLines
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Days <> 0
- Source: AllObjects.txt:2913997
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: Days
  - Incoming path 2: CASE 
    - Unresolved incoming values: Days
  - Incoming path 3: CASE 
    - Unresolved incoming values: Days
  - 97 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: YearContract(ServContractLine."Contract Type",ServContractLine."Contract No.")
- Source: AllObjects.txt:2913998
- Table field references:
  - ServContractLine -> Table 5964 (Service Contract Line).Contract Type [Field 1, Option]
  - ServContractLine -> Table 5964 (Service Contract Line).Contract No. [Field 2, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (Days <> 0) = True
    - Unresolved incoming values: ServContractLine."Contract Type", ServContractLine."Contract No."
  - Incoming path 2: CASE  -> IF (Days <> 0) = True
    - Unresolved incoming values: ServContractLine."Contract Type", ServContractLine."Contract No."
  - Incoming path 3: CASE  -> IF (Days <> 0) = True
    - Unresolved incoming values: ServContractLine."Contract Type", ServContractLine."Contract No."
  - 97 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddingNewLines
- Source: AllObjects.txt:2914062
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (Days <> 0) = True -> IF (YearContract(ServContractLine."Contract Type",ServContractLine."Contract No.")) = True -> CASE  -> CASE 
    - Unresolved incoming values: AddingNewLines
  - Incoming path 2: CASE  -> IF (Days <> 0) = True -> IF (YearContract(ServContractLine."Contract Type",ServContractLine."Contract No.")) = True -> CASE  -> CASE 
    - Unresolved incoming values: AddingNewLines
  - Incoming path 3: CASE  -> IF (Days <> 0) = True -> IF (YearContract(ServContractLine."Contract Type",ServContractLine."Contract No.")) = True -> CASE  -> CASE 
    - Unresolved incoming values: AddingNewLines
  - 103 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SigningContract
- Source: AllObjects.txt:2914065
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (Days <> 0) = True -> IF (YearContract(ServContractLine."Contract Type",ServContractLine."Contract No.")) = True -> CASE  -> CASE  -> IF (AddingNewLines) = False
    - Unresolved incoming values: SigningContract
  - Incoming path 2: CASE  -> IF (Days <> 0) = True -> IF (YearContract(ServContractLine."Contract Type",ServContractLine."Contract No.")) = True -> CASE  -> CASE  -> IF (AddingNewLines) = False
    - Unresolved incoming values: SigningContract
  - Incoming path 3: CASE  -> IF (Days <> 0) = True -> IF (YearContract(ServContractLine."Contract Type",ServContractLine."Contract No.")) = True -> CASE  -> CASE  -> IF (AddingNewLines) = False
    - Unresolved incoming values: SigningContract
  - 103 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractHeader."Last Invoice Date" <> 0D
- Source: AllObjects.txt:2914066
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Last Invoice Date [Field 33, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Days <> 0) = True -> IF (YearContract(ServContractLine."Contract Type",ServContractLine."Contract No.")) = True -> CASE  -> CASE  -> IF (AddingNewLines) = False -> IF (NOT SigningContract) = True
    - Unresolved incoming values: ServContractHeader."Last Invoice Date"
  - Incoming path 2: IF (Days <> 0) = True -> IF (YearContract(ServContractLine."Contract Type",ServContractLine."Contract No.")) = True -> CASE  -> CASE  -> IF (AddingNewLines) = False -> IF (NOT SigningContract) = True
    - Unresolved incoming values: ServContractHeader."Last Invoice Date"
  - Incoming path 3: IF (Days <> 0) = True -> IF (YearContract(ServContractLine."Contract Type",ServContractLine."Contract No.")) = True -> CASE  -> CASE  -> IF (AddingNewLines) = False -> IF (NOT SigningContract) = True
    - Unresolved incoming values: ServContractHeader."Last Invoice Date"
  - 103 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractLine.FIND('-')
- Source: AllObjects.txt:2914076
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Days <> 0) = True -> IF (YearContract(ServContractLine."Contract Type",ServContractLine."Contract No.")) = True -> CASE  -> CASE  -> IF (AddingNewLines) = True -> CASE 
  - Incoming path 2: IF (Days <> 0) = True -> IF (YearContract(ServContractLine."Contract Type",ServContractLine."Contract No.")) = True -> CASE  -> CASE  -> IF (AddingNewLines) = True -> CASE 
  - Incoming path 3: IF (Days <> 0) = True -> IF (YearContract(ServContractLine."Contract Type",ServContractLine."Contract No.")) = True -> CASE  -> CASE  -> IF (AddingNewLines) = True -> CASE 
  - 103 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ServContractLine."Invoiced to Date" <> 0D) AND                    (ServContractLine."Invoiced to Date" <> CALCDATE('<CM>',ServContractLine."Invoiced to Date"))
- Source: AllObjects.txt:2914082
- Table field references:
  - ServContractLine -> Table 5964 (Service Contract Line).Invoiced to Date [Field 18, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (YearContract(ServContractLine."Contract Type",ServContractLine."Contract No.")) = True -> CASE  -> CASE  -> IF (AddingNewLines) = True -> CASE  -> IF (ServContractLine.FIND('-')) = True
    - Unresolved incoming values: ServContractLine."Invoiced to Date"
  - Incoming path 2: IF (YearContract(ServContractLine."Contract Type",ServContractLine."Contract No.")) = True -> CASE  -> CASE  -> IF (AddingNewLines) = True -> CASE  -> IF (ServContractLine.FIND('-')) = True
    - Unresolved incoming values: ServContractLine."Invoiced to Date"
  - Incoming path 3: IF (YearContract(ServContractLine."Contract Type",ServContractLine."Contract No.")) = True -> CASE  -> CASE  -> IF (AddingNewLines) = True -> CASE  -> IF (ServContractLine.FIND('-')) = True
    - Unresolved incoming values: ServContractLine."Invoiced to Date"
  - 103 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((InvFrom <= ServContractLine."Contract Expiration Date") OR                 (ServContractLine."Contract Expiration Date" = 0D)) AND ProcessSigningSLECreation
- Source: AllObjects.txt:2914088
- Table field references:
  - ServContractLine -> Table 5964 (Service Contract Line).Contract Expiration Date [Field 20, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AddingNewLines) = True -> CASE  -> IF (ServContractLine.FIND('-')) = True -> IF ((ServContractLine."Invoiced to Date" <> 0D) AND                    (ServContractLine."Invoiced to D…) = True -> CASE  -> CASE 
    - ProcessSigningSLECreation := TRUE (source line 2914085)
    - Unresolved incoming values: InvFrom, ServContractLine."Contract Expiration Date"
  - Incoming path 2: IF (AddingNewLines) = True -> CASE  -> IF (ServContractLine.FIND('-')) = True -> IF ((ServContractLine."Invoiced to Date" <> 0D) AND                    (ServContractLine."Invoiced to D…) = True -> CASE  -> CASE 
    - ProcessSigningSLECreation := TRUE (source line 2914085)
    - Unresolved incoming values: InvFrom, ServContractLine."Contract Expiration Date"
  - Incoming path 3: IF (AddingNewLines) = True -> CASE  -> IF (ServContractLine.FIND('-')) = True -> IF ((ServContractLine."Invoiced to Date" <> 0D) AND                    (ServContractLine."Invoiced to D…) = True -> CASE  -> CASE 
    - ProcessSigningSLECreation := TRUE (source line 2914085)
    - Unresolved incoming values: InvFrom, ServContractLine."Contract Expiration Date"
  - 103 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ServContractLine."Contract Expiration Date" >= InvFrom) AND                  (ServContractLine."Contract Expiration Date" < InvTo)
- Source: AllObjects.txt:2914091
- Table field references:
  - ServContractLine -> Table 5964 (Service Contract Line).Contract Expiration Date [Field 20, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ServContractLine.FIND('-')) = True -> IF ((ServContractLine."Invoiced to Date" <> 0D) AND                    (ServContractLine."Invoiced to D…) = True -> CASE  -> CASE  -> IF (((InvFrom <= ServContractLine."Contract Expiration Date") OR                 (ServContractLine."Con…) = True
    - Unresolved incoming values: ServContractLine."Contract Expiration Date", InvFrom, InvTo
  - Incoming path 2: CASE  -> IF (ServContractLine.FIND('-')) = True -> IF ((ServContractLine."Invoiced to Date" <> 0D) AND                    (ServContractLine."Invoiced to D…) = True -> CASE  -> CASE  -> IF (((InvFrom <= ServContractLine."Contract Expiration Date") OR                 (ServContractLine."Con…) = True
    - Unresolved incoming values: ServContractLine."Contract Expiration Date", InvFrom, InvTo
  - Incoming path 3: CASE  -> IF (ServContractLine.FIND('-')) = True -> IF ((ServContractLine."Invoiced to Date" <> 0D) AND                    (ServContractLine."Invoiced to D…) = True -> CASE  -> CASE  -> IF (((InvFrom <= ServContractLine."Contract Expiration Date") OR                 (ServContractLine."Con…) = True
    - Unresolved incoming values: ServContractLine."Contract Expiration Date", InvFrom, InvTo
  - 103 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (LineInvFrom <> 0D) AND (LineInvFrom <= InvTo)
- Source: AllObjects.txt:2914099
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ServContractLine."Invoiced to Date" <> 0D) AND                    (ServContractLine."Invoiced to D…) = True -> CASE  -> CASE  -> IF (((InvFrom <= ServContractLine."Contract Expiration Date") OR                 (ServContractLine."Con…) = True -> IF ((ServContractLine."Contract Expiration Date" >= InvFrom) AND                  (ServContractLine."Co…) = True -> CASE 
    - LineInvFrom := CountLineInvFrom(SigningContract,ServContractLine,InvFrom) (source line 2914098)
      - Upstream SigningContract has no tracked assignment on this path
      - Upstream ServContractLine has no tracked assignment on this path
    - Unresolved incoming values: InvTo
  - Incoming path 2: CASE  -> CASE 
    - LineInvFrom := CountLineInvFrom(SigningContract,ServContractLine,InvFrom) (source line 2914098)
      - Upstream SigningContract has no tracked assignment on this path
      - Upstream ServContractLine has no tracked assignment on this path
    - Unresolved incoming values: InvTo
  - Incoming path 3: IF ((ServContractLine."Invoiced to Date" <> 0D) AND                    (ServContractLine."Invoiced to D…) = True -> CASE  -> CASE  -> IF (((InvFrom <= ServContractLine."Contract Expiration Date") OR                 (ServContractLine."Con…) = True -> IF ((ServContractLine."Contract Expiration Date" >= InvFrom) AND                  (ServContractLine."Co…) = True -> CASE 
    - LineInvFrom := CountLineInvFrom(SigningContract,ServContractLine,InvFrom) (source line 2914098)
      - Upstream SigningContract has no tracked assignment on this path
      - Upstream ServContractLine has no tracked assignment on this path
    - Unresolved incoming values: InvTo
  - 103 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServLedgEntry.GET(LastEntry) AND (NOT YearContractCorrection)
- Source: AllObjects.txt:2914146
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: LastEntry, YearContractCorrection
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: LastEntry, YearContractCorrection
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: LastEntry, YearContractCorrection
  - 103 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5940.CreateServLine

IF condition: ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None
- Source: AllObjects.txt:2914268
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Invoice Period [Field 32, Option]
- Option member: Invoice Period::None - resolved; allowed values: Month, Two Months, Quarter, Half Year, Year, None, Day
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServContractHeader."Invoice Period"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServLine.FINDLAST
- Source: AllObjects.txt:2914274
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True
    - Unresolved incoming values: ServLine.FINDLAST
  - Incoming path 2: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = False
    - Unresolved incoming values: ServLine.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractHeader.Prepaid AND NOT SignningContract
- Source: AllObjects.txt:2914277
- Table field references:
  - ServContractHeader.Prepaid AND NOT SignningContract: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServLine.FINDLAST) = True
    - Unresolved incoming values: ServContractHeader.Prepaid AND NOT SignningContract
  - Incoming path 2: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = False -> IF (ServLine.FINDLAST) = True
    - Unresolved incoming values: ServContractHeader.Prepaid AND NOT SignningContract
  - Incoming path 3: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServLine.FINDLAST) = False
    - Unresolved incoming values: ServContractHeader.Prepaid AND NOT SignningContract
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServiceLedgerEntry.GET(ServiceApplyEntry)
- Source: AllObjects.txt:2914292
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServLine.FINDLAST) = True -> IF (ServContractHeader.Prepaid AND NOT SignningContract) = True
    - Unresolved incoming values: ServiceApplyEntry
  - Incoming path 2: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = False -> IF (ServLine.FINDLAST) = True -> IF (ServContractHeader.Prepaid AND NOT SignningContract) = True
    - Unresolved incoming values: ServiceApplyEntry
  - Incoming path 3: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServLine.FINDLAST) = False -> IF (ServContractHeader.Prepaid AND NOT SignningContract) = True
    - Unresolved incoming values: ServiceApplyEntry
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServiceLedgerEntry.FINDSET
- Source: AllObjects.txt:2914294
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServLine.FINDLAST) = True -> IF (ServContractHeader.Prepaid AND NOT SignningContract) = True -> IF (ServiceLedgerEntry.GET(ServiceApplyEntry)) = True
    - Unresolved incoming values: ServiceLedgerEntry.FINDSET
  - Incoming path 2: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = False -> IF (ServLine.FINDLAST) = True -> IF (ServContractHeader.Prepaid AND NOT SignningContract) = True -> IF (ServiceLedgerEntry.GET(ServiceApplyEntry)) = True
    - Unresolved incoming values: ServiceLedgerEntry.FINDSET
  - Incoming path 3: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServLine.FINDLAST) = False -> IF (ServContractHeader.Prepaid AND NOT SignningContract) = True -> IF (ServiceLedgerEntry.GET(ServiceApplyEntry)) = True
    - Unresolved incoming values: ServiceLedgerEntry.FINDSET
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5940.FindFirstPrepaidTransaction

IF condition: ServLedgEntry.FINDFIRST
- Source: AllObjects.txt:2914702
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServLedgEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5940.InitCodeUnit

IF condition: FINDLAST
- Source: AllObjects.txt:2915067
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServiceRegister.FINDLAST
- Source: AllObjects.txt:2915074
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDLAST) = True
    - Unresolved incoming values: ServiceRegister.FINDLAST
  - Incoming path 2: IF (FINDLAST) = False
    - Unresolved incoming values: ServiceRegister.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5940.NoOfMonthsAndMPartsInPeriod

IF condition: Day1 > Day2
- Source: AllObjects.txt:2914866
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Day1, Day2
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Day1 = 0D) OR (Day2 = 0D)
- Source: AllObjects.txt:2914868
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Day1 > Day2) = True
    - Unresolved incoming values: Day1, Day2
  - Incoming path 2: IF (Day1 > Day2) = False
    - Unresolved incoming values: Day1, Day2
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WDate < Day1
- Source: AllObjects.txt:2914875
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Day1 > Day2) = True -> IF ((Day1 = 0D) OR (Day2 = 0D)) = True
    - Unresolved incoming values: WDate, Day1
  - Incoming path 2: IF (Day1 > Day2) = False -> IF ((Day1 = 0D) OR (Day2 = 0D)) = True
    - Unresolved incoming values: WDate, Day1
  - Incoming path 3: IF (Day1 > Day2) = True -> IF ((Day1 = 0D) OR (Day2 = 0D)) = False
    - Unresolved incoming values: WDate, Day1
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldWDate > Day2
- Source: AllObjects.txt:2914877
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Day1 > Day2) = True -> IF ((Day1 = 0D) OR (Day2 = 0D)) = True -> IF (WDate < Day1) = True
    - Unresolved incoming values: OldWDate, Day2
  - Incoming path 2: IF (Day1 > Day2) = False -> IF ((Day1 = 0D) OR (Day2 = 0D)) = True -> IF (WDate < Day1) = True
    - Unresolved incoming values: OldWDate, Day2
  - Incoming path 3: IF (Day1 > Day2) = True -> IF ((Day1 = 0D) OR (Day2 = 0D)) = False -> IF (WDate < Day1) = True
    - Unresolved incoming values: OldWDate, Day2
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (WDate <> CALCDATE('<-CM>',WDate)) OR (OldWDate <> CALCDATE('<CM>',OldWDate))
- Source: AllObjects.txt:2914879
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Day1 > Day2) = True -> IF ((Day1 = 0D) OR (Day2 = 0D)) = True -> IF (WDate < Day1) = True -> IF (OldWDate > Day2) = True
    - WDate := Day1 (source line 2914876)
      - Upstream Day1 has no tracked assignment on this path
    - OldWDate := Day2 (source line 2914878)
      - Upstream Day2 has no tracked assignment on this path
  - Incoming path 2: IF (Day1 > Day2) = False -> IF ((Day1 = 0D) OR (Day2 = 0D)) = True -> IF (WDate < Day1) = True -> IF (OldWDate > Day2) = True
    - WDate := Day1 (source line 2914876)
      - Upstream Day1 has no tracked assignment on this path
    - OldWDate := Day2 (source line 2914878)
      - Upstream Day2 has no tracked assignment on this path
  - Incoming path 3: IF (Day1 > Day2) = True -> IF ((Day1 = 0D) OR (Day2 = 0D)) = False -> IF (WDate < Day1) = True -> IF (OldWDate > Day2) = True
    - WDate := Day1 (source line 2914876)
      - Upstream Day1 has no tracked assignment on this path
    - OldWDate := Day2 (source line 2914878)
      - Upstream Day2 has no tracked assignment on this path
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MonthsAndMParts <> ROUND(MonthsAndMParts,1)
- Source: AllObjects.txt:2914885
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Day1 > Day2) = True -> IF ((Day1 = 0D) OR (Day2 = 0D)) = True -> IF (WDate < Day1) = True -> IF (OldWDate > Day2) = True -> IF ((WDate <> CALCDATE('<-CM>',WDate)) OR (OldWDate <> CALCDATE('<CM>',OldWDate))) = True
    - Unresolved incoming values: MonthsAndMParts
  - Incoming path 2: IF (Day1 > Day2) = False -> IF ((Day1 = 0D) OR (Day2 = 0D)) = True -> IF (WDate < Day1) = True -> IF (OldWDate > Day2) = True -> IF ((WDate <> CALCDATE('<-CM>',WDate)) OR (OldWDate <> CALCDATE('<CM>',OldWDate))) = True
    - Unresolved incoming values: MonthsAndMParts
  - Incoming path 3: IF (Day1 > Day2) = True -> IF ((Day1 = 0D) OR (Day2 = 0D)) = False -> IF (WDate < Day1) = True -> IF (OldWDate > Day2) = True -> IF ((WDate <> CALCDATE('<-CM>',WDate)) OR (OldWDate <> CALCDATE('<CM>',OldWDate))) = True
    - Unresolved incoming values: MonthsAndMParts
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 4.InitRoundingPrecision

IF condition: GLSetup."Amount Rounding Precision" <> 0
- Source: AllObjects.txt:387
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Amount Rounding Precision [Field 73, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLSetup."Amount Rounding Precision"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLSetup."Unit-Amount Rounding Precision" <> 0
- Source: AllObjects.txt:391
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Unit-Amount Rounding Precision [Field 74, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GLSetup."Amount Rounding Precision" <> 0) = True
    - Unresolved incoming values: GLSetup."Unit-Amount Rounding Precision"
  - Incoming path 2: IF (GLSetup."Amount Rounding Precision" <> 0) = False
    - Unresolved incoming values: GLSetup."Unit-Amount Rounding Precision"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 5967.LogContractChange

IF condition: ContractChangeLog.FINDLAST
- Source: AllObjects.txt:178508
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ContractChangeLog.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ChangeType
- Source: AllObjects.txt:178524
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 5969.AddEntry

IF condition: ContractGainLossEntry.FINDLAST
- Source: AllObjects.txt:178751
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ContractGainLossEntry.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ContractNo <> ''
- Source: AllObjects.txt:178756
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ContractGainLossEntry.FINDLAST) = True
    - Unresolved incoming values: ContractNo
  - Incoming path 2: IF (ContractGainLossEntry.FINDLAST) = False
    - Unresolved incoming values: ContractNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 396.InitSeries

IF condition: NewNo = ''
- Source: AllObjects.txt:2796859
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NewNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT NoSeries."Default Nos."
- Source: AllObjects.txt:2796861
- Table field references:
  - NoSeries -> Table 308 (No. Series).Default Nos. [Field 3, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NewNo = '') = True
    - Unresolved incoming values: NoSeries."Default Nos."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldNoSeriesCode <> ''
- Source: AllObjects.txt:2796866
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewNo = '') = True -> IF (NOT NoSeries."Default Nos.") = True
    - Unresolved incoming values: OldNoSeriesCode
  - Incoming path 2: IF (NewNo = '') = True -> IF (NOT NoSeries."Default Nos.") = False
    - Unresolved incoming values: OldNoSeriesCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT NoSeries.FIND
- Source: AllObjects.txt:2796870
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewNo = '') = True -> IF (NOT NoSeries."Default Nos.") = True -> IF (OldNoSeriesCode <> '') = True
    - Unresolved incoming values: NoSeries.FIND
  - Incoming path 2: IF (NewNo = '') = True -> IF (NOT NoSeries."Default Nos.") = False -> IF (OldNoSeriesCode <> '') = True
    - Unresolved incoming values: NoSeries.FIND
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 447.ResetNotifyOnLinks

IF condition: NOT RecordLink.ISEMPTY
- Source: AllObjects.txt:2820210
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: RecordLink.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5700.GetLocation

CASE condition: DocType
- Source: AllObjects.txt:2881437
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserRespCenter <> ''
- Source: AllObjects.txt:2881445
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::Sales)
    - UserRespCenter := GetSalesFilter (source line 2881439)
      - Upstream GetSalesFilter has no tracked assignment on this path
  - Incoming path 2: CASE DocType IN (DocType::Purchase)
    - UserRespCenter := GetPurchasesFilter (source line 2881441)
      - Upstream GetPurchasesFilter has no tracked assignment on this path
  - Incoming path 3: CASE DocType IN (DocType::Service)
    - UserRespCenter := GetServiceFilter (source line 2881443)
      - Upstream GetServiceFilter has no tracked assignment on this path
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RespCenter.GET(RespCenterCode)
- Source: AllObjects.txt:2881447
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::Sales) -> IF (UserRespCenter <> '') = True
    - RespCenterCode := UserRespCenter (source line 2881446)
      - Depends on UserRespCenter assigned GetSalesFilter at line 2881439
  - Incoming path 2: CASE DocType IN (DocType::Purchase) -> IF (UserRespCenter <> '') = True
    - RespCenterCode := UserRespCenter (source line 2881446)
      - Depends on UserRespCenter assigned GetPurchasesFilter at line 2881441
  - Incoming path 3: CASE DocType IN (DocType::Service) -> IF (UserRespCenter <> '') = True
    - RespCenterCode := UserRespCenter (source line 2881446)
      - Depends on UserRespCenter assigned GetServiceFilter at line 2881443
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RespCenter."Location Code" <> ''
- Source: AllObjects.txt:2881448
- Table field references:
  - RespCenter -> Table 5714 (Responsibility Center).Location Code [Field 14, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::Sales) -> IF (UserRespCenter <> '') = True -> IF (RespCenter.GET(RespCenterCode)) = True
    - Unresolved incoming values: RespCenter."Location Code"
  - Incoming path 2: CASE DocType IN (DocType::Purchase) -> IF (UserRespCenter <> '') = True -> IF (RespCenter.GET(RespCenterCode)) = True
    - Unresolved incoming values: RespCenter."Location Code"
  - Incoming path 3: CASE DocType IN (DocType::Service) -> IF (UserRespCenter <> '') = True -> IF (RespCenter.GET(RespCenterCode)) = True
    - Unresolved incoming values: RespCenter."Location Code"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccLocation <> ''
- Source: AllObjects.txt:2881450
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::Sales) -> IF (UserRespCenter <> '') = True -> IF (RespCenter.GET(RespCenterCode)) = True -> IF (RespCenter."Location Code" <> '') = True
    - Unresolved incoming values: AccLocation
  - Incoming path 2: CASE DocType IN (DocType::Purchase) -> IF (UserRespCenter <> '') = True -> IF (RespCenter.GET(RespCenterCode)) = True -> IF (RespCenter."Location Code" <> '') = True
    - Unresolved incoming values: AccLocation
  - Incoming path 3: CASE DocType IN (DocType::Service) -> IF (UserRespCenter <> '') = True -> IF (RespCenter.GET(RespCenterCode)) = True -> IF (RespCenter."Location Code" <> '') = True
    - Unresolved incoming values: AccLocation
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5940.CalcInvoicedToDate

IF condition: ServContractLine."Contract Expiration Date" <> 0D
- Source: AllObjects.txt:2915720
- Table field references:
  - ServContractLine -> Table 5964 (Service Contract Line).Contract Expiration Date [Field 20, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServContractLine."Contract Expiration Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ServContractLine."Contract Expiration Date" >= InvFrom) AND            (ServContractLine."Contract Expiration Date" <= InvTo)
- Source: AllObjects.txt:2915721
- Table field references:
  - ServContractLine -> Table 5964 (Service Contract Line).Contract Expiration Date [Field 20, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractLine."Contract Expiration Date" <> 0D) = True
    - Unresolved incoming values: ServContractLine."Contract Expiration Date", InvFrom, InvTo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractLine."Contract Expiration Date" > InvTo
- Source: AllObjects.txt:2915726
- Table field references:
  - ServContractLine -> Table 5964 (Service Contract Line).Contract Expiration Date [Field 20, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractLine."Contract Expiration Date" <> 0D) = True -> IF ((ServContractLine."Contract Expiration Date" >= InvFrom) AND            (ServContractLine."Contract…) = False
    - Unresolved incoming values: ServContractLine."Contract Expiration Date", InvTo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5940.CalcServLedgEntryAmounts

IF condition: ServLedgEntry2.FINDSET
- Source: AllObjects.txt:2915690
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServLedgEntry2.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5940.CalcServLedgEntryDiscountPct

IF condition: ServiceLedgerEntry."Unit Price" <> 0
- Source: AllObjects.txt:2914168
- Table field references:
  - ServiceLedgerEntry -> Table 5907 (Service Ledger Entry).Unit Price [Field 30, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServiceLedgerEntry."Unit Price"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5940.CheckDimComb

IF condition: NOT DimMgt.CheckDimIDComb(ServContract."Dimension Set ID")
- Source: AllObjects.txt:2915106
- Table field references:
  - ServContract -> Table 5965 (Service Contract Header).Dimension Set ID [Field 480, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServContract."Dimension Set ID"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LineNo = 0
- Source: AllObjects.txt:2915107
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT DimMgt.CheckDimIDComb(ServContract."Dimension Set ID")) = True
    - Unresolved incoming values: LineNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5940.CheckDimValuePosting

IF condition: LineNo = 0
- Source: AllObjects.txt:2915118
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LineNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,ServContract."Dimension Set ID")
- Source: AllObjects.txt:2915127
- Table field references:
  - ServContract -> Table 5965 (Service Contract Header).Dimension Set ID [Field 480, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LineNo = 0) = True
    - Unresolved incoming values: TableIDArr, NumberArr, ServContract."Dimension Set ID"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5940.CheckServiceContractHeaderAmts

IF condition: ServiceContractHeader."Calcd. Annual Amount" <> ServiceContractHeader."Annual Amount"
- Source: AllObjects.txt:2915471
- Table field references:
  - ServiceContractHeader -> Table 5965 (Service Contract Header).Calcd. Annual Amount [Field 40, Decimal]
  - ServiceContractHeader -> Table 5965 (Service Contract Header).Annual Amount [Field 42, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServiceContractHeader."Calcd. Annual Amount", ServiceContractHeader."Annual Amount"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5940.CountLineInvFrom

IF condition: SigningContract
- Source: AllObjects.txt:2915659
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SigningContract
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractLine."Invoiced to Date" = 0D
- Source: AllObjects.txt:2915660
- Table field references:
  - ServContractLine -> Table 5964 (Service Contract Line).Invoiced to Date [Field 18, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SigningContract) = True
    - Unresolved incoming values: ServContractLine."Invoiced to Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractLine."Invoiced to Date" <> CALCDATE('<CM>',ServContractLine."Invoiced to Date")
- Source: AllObjects.txt:2915663
- Table field references:
  - ServContractLine -> Table 5964 (Service Contract Line).Invoiced to Date [Field 18, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SigningContract) = True -> IF (ServContractLine."Invoiced to Date" = 0D) = False
    - Unresolved incoming values: ServContractLine."Invoiced to Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractLine."Invoiced to Date" = 0D
- Source: AllObjects.txt:2915666
- Table field references:
  - ServContractLine -> Table 5964 (Service Contract Line).Invoiced to Date [Field 18, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SigningContract) = False
    - Unresolved incoming values: ServContractLine."Invoiced to Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractLine."Starting Date" = CALCDATE('<-CM>',ServContractLine."Starting Date")
- Source: AllObjects.txt:2915667
- Table field references:
  - ServContractLine -> Table 5964 (Service Contract Line).Starting Date [Field 29, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SigningContract) = False -> IF (ServContractLine."Invoiced to Date" = 0D) = True
    - Unresolved incoming values: ServContractLine."Starting Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractLine."Starting Date" <= InvFrom
- Source: AllObjects.txt:2915670
- Table field references:
  - ServContractLine -> Table 5964 (Service Contract Line).Starting Date [Field 29, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SigningContract) = False -> IF (ServContractLine."Invoiced to Date" = 0D) = True -> IF (ServContractLine."Starting Date" = CALCDATE('<-CM>',ServContractLine."Starting Date")) = False
    - Unresolved incoming values: ServContractLine."Starting Date", InvFrom
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5940.CreateServLinesDesc

IF condition: ServContractLineItemNo <> ''
- Source: AllObjects.txt:2915737
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServContractLineItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: STRLEN(ServLineDescription) > RequiredLength
- Source: AllObjects.txt:2915741
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractLineItemNo <> '') = True
    - Unresolved incoming values: ServLineDescription, RequiredLength
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5940.FilterServContractLine

IF condition: LineNo <> 0
- Source: AllObjects.txt:2915653
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LineNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5940.ServLedgEntryToServiceLine

IF condition: ServMgtSetup."Contract Inv. Period Text Code" <> ''
- Source: AllObjects.txt:2915511
- Table field references:
  - ServMgtSetup -> Table 5911 (Service Mgt. Setup).Contract Inv. Period Text Code [Field 19, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServMgtSetup."Contract Inv. Period Text Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: STRLEN(TempServLineDescription) > MAXSTRLEN(Description)
- Source: AllObjects.txt:2915514
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ServMgtSetup."Contract Inv. Period Text Code" <> '') = True
    - TempServLineDescription := STRSUBSTNO('%1 %2 - %3',StdText.Description,FORMAT(InvFrom),FORMAT(InvTo)) (source line 2915513)
      - Upstream StdText.Description has no tracked assignment on this path
      - Upstream InvFrom has no tracked assignment on this path
    - Unresolved incoming values: Description
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServHeader."Currency Code" <> ''
- Source: AllObjects.txt:2915530
- Table field references:
  - ServHeader -> Table 5900 (Service Header).Currency Code [Field 32, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServMgtSetup."Contract Inv. Period Text Code" <> '') = True -> IF (STRLEN(TempServLineDescription) > MAXSTRLEN(Description)) = True
    - Unresolved incoming values: ServHeader."Currency Code"
  - Incoming path 2: IF (ServMgtSetup."Contract Inv. Period Text Code" <> '') = True -> IF (STRLEN(TempServLineDescription) > MAXSTRLEN(Description)) = False
    - Unresolved incoming values: ServHeader."Currency Code"
  - Incoming path 3: IF (ServMgtSetup."Contract Inv. Period Text Code" <> '') = False
    - Unresolved incoming values: ServHeader."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5940.UpdateApplyUntilEntryNoInServLedgEntry

IF condition: ReturnLedgerEntry <> 0
- Source: AllObjects.txt:2915759
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReturnLedgerEntry
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5940.UpdateServLedgEntryAmount

IF condition: ServHeader."Currency Code" <> ''
- Source: AllObjects.txt:2915712
- Table field references:
  - ServHeader -> Table 5900 (Service Header).Currency Code [Field 32, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServHeader."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5940.YearContract

IF condition: NOT ServContrHeader.GET(ContrType,ContrNo)
- Source: AllObjects.txt:2915441
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ContrType, ContrNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 330.ExchangeRate

IF condition: CurrencyCode = ''
- Source: AllObjects.txt:69896
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UseAdjmtAmounts
- Source: AllObjects.txt:69899
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True
    - Unresolved incoming values: UseAdjmtAmounts
  - Incoming path 2: IF (CurrencyCode = '') = False
    - Unresolved incoming values: UseAdjmtAmounts
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Relational Currency Code" = ''
- Source: AllObjects.txt:69911
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = True
  - Incoming path 2: IF (CurrencyCode = '') = False -> IF (NOT UseAdjmtAmounts) = True
  - Incoming path 3: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UseAdjmtAmounts
- Source: AllObjects.txt:69915
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = True -> IF ("Relational Currency Code" = '') = False
    - Unresolved incoming values: UseAdjmtAmounts
  - Incoming path 2: IF (CurrencyCode = '') = False -> IF (NOT UseAdjmtAmounts) = True -> IF ("Relational Currency Code" = '') = False
    - Unresolved incoming values: UseAdjmtAmounts
  - Incoming path 3: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = False -> IF ("Relational Currency Code" = '') = False
    - Unresolved incoming values: UseAdjmtAmounts
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 5936.InsertServSalesDocument

IF condition: NOT GET(ServDocType,ServDocNo,SalesDocType,SalesDocNo)
- Source: AllObjects.txt:173156
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServDocType, ServDocNo, SalesDocType, SalesDocNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServDocReg.INSERT
- Source: AllObjects.txt:173162
- Table field references:
  - ServDocReg.INSERT: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GET(ServDocType,ServDocNo,SalesDocType,SalesDocNo)) = True
    - Unresolved incoming values: ServDocReg.INSERT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 5970.FileContract

IF condition: FiledServContractHeader.FINDLAST
- Source: AllObjects.txt:179038
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FiledServContractHeader.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Ship-to Code" = ''
- Source: AllObjects.txt:179049
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FiledServContractHeader.FINDLAST) = True
  - Incoming path 2: IF (FiledServContractHeader.FINDLAST) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SigningQuotation
- Source: AllObjects.txt:179065
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FiledServContractHeader.FINDLAST) = True -> IF ("Ship-to Code" = '') = True
    - Unresolved incoming values: SigningQuotation
  - Incoming path 2: IF (FiledServContractHeader.FINDLAST) = False -> IF ("Ship-to Code" = '') = True
    - Unresolved incoming values: SigningQuotation
  - Incoming path 3: IF (FiledServContractHeader.FINDLAST) = True -> IF ("Ship-to Code" = '') = False
    - Unresolved incoming values: SigningQuotation
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CancelContract
- Source: AllObjects.txt:179069
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FiledServContractHeader.FINDLAST) = True -> IF ("Ship-to Code" = '') = True -> IF (SigningQuotation) = True
    - Unresolved incoming values: CancelContract
  - Incoming path 2: IF (FiledServContractHeader.FINDLAST) = False -> IF ("Ship-to Code" = '') = True -> IF (SigningQuotation) = True
    - Unresolved incoming values: CancelContract
  - Incoming path 3: IF (FiledServContractHeader.FINDLAST) = True -> IF ("Ship-to Code" = '') = False -> IF (SigningQuotation) = True
    - Unresolved incoming values: CancelContract
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractLine.FIND('-')
- Source: AllObjects.txt:179109
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FiledServContractHeader.FINDLAST) = True -> IF ("Ship-to Code" = '') = True -> IF (SigningQuotation) = True -> IF (CancelContract) = True
  - Incoming path 2: IF (FiledServContractHeader.FINDLAST) = False -> IF ("Ship-to Code" = '') = True -> IF (SigningQuotation) = True -> IF (CancelContract) = True
  - Incoming path 3: IF (FiledServContractHeader.FINDLAST) = True -> IF ("Ship-to Code" = '') = False -> IF (SigningQuotation) = True -> IF (CancelContract) = True
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 14 — Location | READ | 1 | 0 |
| Table 15 — G/L Account | READ | 12 | 0 |
| Table 167 — Job | READ | 2 | 0 |
| Table 172 — Standard Customer Sales Code | READ | 1 | 0 |
| Table 18 — Customer | READ | 52 | 1 |
| Table 2000000068 — Record Link | READ | 3 | 0 |
| Table 21 — Cust. Ledger Entry | READ | 34 | 0 |
| Table 222 — Ship-to Address | READ | 3 | 0 |
| Table 225 — Post Code | READ | 3 | 1 |
| Table 242 — Source Code Setup | READ | 2 | 0 |
| Table 25 — Vendor Ledger Entry | READ | 3 | 0 |
| Table 27 — Item | READ | 1 | 0 |
| Table 270 — Bank Account | READ | 1 | 0 |
| Table 287 — Customer Bank Account | READ | 4 | 0 |
| Table 289 — Payment Method | READ | 2 | 0 |
| Table 3 — Payment Terms | READ | 2 | 0 |
| Table 308 — No. Series | READ | 14 | 1 |
| Table 309 — No. Series Line | READ | 12 | 1 |
| Table 310 — No. Series Relationship | READ | 8 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 4 | 1 |
| Table 312 — Purchases & Payables Setup | READ | 1 | 1 |
| Table 313 — Inventory Setup | READ | 1 | 1 |
| Table 32 — Item Ledger Entry | READ | 2 | 0 |
| Table 330 — Currency Exchange Rate | READ | 1 | 0 |
| Table 337 — Reservation Entry | READ | 17 | 0 |
| Table 349 — Dimension Value | READ | 4 | 1 |
| Table 36 — Sales Header | READ | 3 | 0 |
| Table 37 — Sales Line | READ | 15 | 1 |
| Table 4 — Currency | READ | 3 | 0 |
| Table 413 — IC Partner | READ | 2 | 0 |
| Table 459 — Sales Prepayment % | READ | 3 | 0 |
| Table 50 — Accounting Period | READ | 2 | 0 |
| Table 50022 — KPC Zone | READ | 4 | 1 |
| Table 5050 — Contact | READ | 23 | 0 |
| Table 5054 — Contact Business Relation | READ | 52 | 0 |
| Table 5079 — Marketing Setup | READ | 1 | 0 |
| Table 5714 — Responsibility Center | READ | 1 | 0 |
| Table 5717 — Item Cross Reference | READ | 3 | 0 |
| Table 5765 — Warehouse Request | READ | 3 | 0 |
| Table 5767 — Warehouse Activity Line | READ | 5 | 0 |
| Table 5769 — Warehouse Setup | READ | 1 | 1 |
| Table 5790 — Shipping Agent Services | READ | 2 | 0 |
| Table 5802 — Value Entry | READ | 4 | 0 |
| Table 5900 — Service Header | READ | 12 | 0 |
| Table 5901 — Service Item Line | READ | 84 | 0 |
| Table 5902 — Service Line | READ | 103 | 0 |
| Table 5906 — Service Comment Line | READ | 18 | 0 |
| Table 5907 — Service Ledger Entry | READ | 30 | 0 |
| Table 5910 — Service Hour | READ | 4 | 0 |
| Table 5911 — Service Mgt. Setup | READ | 29 | 1 |
| Table 5912 — Service Document Log | READ | 4 | 0 |
| Table 5913 — Loaner | READ | 1 | 0 |
| Table 5914 — Loaner Entry | READ | 7 | 0 |
| Table 5927 — Repair Status | READ | 1 | 0 |
| Table 5934 — Service Register | READ | 1 | 0 |
| Table 5936 — Service Document Register | READ | 28 | 0 |
| Table 5940 — Service Item | READ | 10 | 0 |
| Table 5950 — Service Order Allocation | READ | 4 | 0 |
| Table 5964 — Service Contract Line | READ | 173 | 0 |
| Table 5965 — Service Contract Header | READ | 44 | 0 |
| Table 5967 — Contract Change Log | READ | 2 | 0 |
| Table 5969 — Contract Gain/Loss Entry | READ | 1 | 0 |
| Table 5970 — Filed Service Contract Header | READ | 6 | 0 |
| Table 5971 — Filed Contract Line | READ | 1 | 0 |
| Table 5972 — Contract/Service Discount | READ | 4 | 0 |
| Table 5973 — Service Contract Account Group | READ | 7 | 0 |
| Table 5990 — Service Shipment Header | READ | 4 | 0 |
| Table 5991 — Service Shipment Line | READ | 9 | 0 |
| Table 5992 — Service Invoice Header | READ | 1 | 0 |
| Table 5994 — Service Cr.Memo Header | READ | 1 | 0 |
| Table 7 — Standard Text | READ | 6 | 0 |
| Table 7002 — Sales Price | READ | 2 | 0 |
| Table 7004 — Sales Line Discount | READ | 2 | 0 |
| Table 7030 — Campaign Target Group | READ | 4 | 0 |
| Table 7301 — Warehouse Employee | READ | 6 | 1 |
| Table 7321 — Warehouse Shipment Line | READ | 5 | 0 |
| Table 79 — Company Information | READ | 5 | 1 |
| Table 800 — Online Map Setup | READ | 1 | 0 |
| Table 827 — DO Payment Credit Card | READ | 1 | 0 |
| Table 871 — Social Listening Search Topic | READ | 1 | 0 |
| Table 91 — User Setup | READ | 9 | 1 |
| Table 97 — Comment Line | READ | 9 | 0 |
| Table 98 — General Ledger Setup | READ | 7 | 0 |
| Table 13 — Salesperson/Purchaser | REF | 7 | 0 |
| Table 167 — Job | REF | 2 | 0 |
| Table 18 — Customer | REF | 12 | 0 |
| Table 5714 — Responsibility Center | REF | 9 | 0 |
| Table 5900 — Service Header | REF | 2 | 0 |
| Table 5902 — Service Line | REF | 6 | 0 |
| Table 5903 — Service Order Type | REF | 6 | 0 |
| Table 5965 — Service Contract Header | REF | 7 | 0 |
| Table 5968 — Service Contract Template | REF | 2 | 0 |
| Table 10 — Shipment Method | RELATION | 2 | 0 |
| Table 14 — Location | RELATION | 3 | 0 |
| Table 15 — G/L Account | RELATION | 11 | 0 |
| Table 152 — Resource Group | RELATION | 1 | 0 |
| Table 156 — Resource | RELATION | 1 | 0 |
| Table 167 — Job | RELATION | 2 | 1 |
| Table 18 — Customer | RELATION | 25 | 0 |
| Table 2000000120 — User | RELATION | 3 | 0 |
| Table 204 — Unit of Measure | RELATION | 1 | 0 |
| Table 222 — Ship-to Address | RELATION | 5 | 0 |
| Table 225 — Post Code | RELATION | 23 | 0 |
| Table 23 — Vendor | RELATION | 1 | 0 |
| Table 231 — Reason Code | RELATION | 3 | 0 |
| Table 250 — Gen. Business Posting Group | RELATION | 2 | 0 |
| Table 258 — Transaction Type | RELATION | 1 | 0 |
| Table 259 — Transport Method | RELATION | 1 | 0 |
| Table 27 — Item | RELATION | 6 | 0 |
| Table 270 — Bank Account | RELATION | 1 | 0 |
| Table 282 — Entry/Exit Point | RELATION | 1 | 0 |
| Table 284 — Area | RELATION | 1 | 0 |
| Table 285 — Transaction Specification | RELATION | 1 | 0 |
| Table 286 — Territory | RELATION | 1 | 0 |
| Table 287 — Customer Bank Account | RELATION | 1 | 0 |
| Table 289 — Payment Method | RELATION | 2 | 0 |
| Table 291 — Shipping Agent | RELATION | 2 | 0 |
| Table 292 — Reminder Terms | RELATION | 1 | 0 |
| Table 3 — Payment Terms | RELATION | 4 | 0 |
| Table 308 — No. Series | RELATION | 5 | 0 |
| Table 318 — Tax Area | RELATION | 2 | 0 |
| Table 323 — VAT Business Posting Group | RELATION | 2 | 0 |
| Table 340 — Customer Discount Group | RELATION | 2 | 0 |
| Table 348 — Dimension | RELATION | 10 | 0 |
| Table 349 — Dimension Value | RELATION | 10 | 0 |
| Table 4 — Currency | RELATION | 6 | 0 |
| Table 413 — IC Partner | RELATION | 1 | 0 |
| Table 480 — Dimension Set Entry | RELATION | 2 | 0 |
| Table 5 — Finance Charge Terms | RELATION | 1 | 0 |
| Table 5050 — Contact | RELATION | 3 | 0 |
| Table 5401 — Item Variant | RELATION | 1 | 0 |
| Table 5404 — Item Unit of Measure | RELATION | 1 | 0 |
| Table 5714 — Responsibility Center | RELATION | 4 | 0 |
| Table 5790 — Shipping Agent Services | RELATION | 2 | 0 |
| Table 5903 — Service Order Type | RELATION | 2 | 0 |
| Table 5904 — Service Item Group | RELATION | 1 | 0 |
| Table 5940 — Service Item | RELATION | 1 | 0 |
| Table 5957 — Service Zone | RELATION | 4 | 0 |
| Table 5965 — Service Contract Header | RELATION | 6 | 0 |
| Table 5966 — Contract Group | RELATION | 2 | 0 |
| Table 5973 — Service Contract Account Group | RELATION | 1 | 0 |
| Table 5990 — Service Shipment Header | RELATION | 1 | 0 |
| Table 5992 — Service Invoice Header | RELATION | 1 | 0 |
| Table 6 — Customer Price Group | RELATION | 2 | 0 |
| Table 7 — Standard Text | RELATION | 1 | 0 |
| Table 7600 — Base Calendar | RELATION | 1 | 0 |
| Table 8 — Language | RELATION | 3 | 0 |
| Table 91 — User Setup | RELATION | 1 | 0 |
| Table 92 — Customer Posting Group | RELATION | 2 | 0 |
| Table 5965 — Service Contract Header | SOURCE | 2 | 0 |
| Table 1230 — SEPA Direct Debit Mandate | VAR | 1 | 0 |
| Table 14 — Location | VAR | 1 | 0 |
| Table 15 — G/L Account | VAR | 4 | 0 |
| Table 167 — Job | VAR | 1 | 0 |
| Table 172 — Standard Customer Sales Code | VAR | 1 | 0 |
| Table 18 — Customer | VAR | 24 | 0 |
| Table 2000000068 — Record Link | VAR | 2 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 5 | 0 |
| Table 222 — Ship-to Address | VAR | 2 | 0 |
| Table 225 — Post Code | VAR | 2 | 0 |
| Table 242 — Source Code Setup | VAR | 2 | 0 |
| Table 25 — Vendor Ledger Entry | VAR | 1 | 0 |
| Table 250 — Gen. Business Posting Group | VAR | 2 | 0 |
| Table 27 — Item | VAR | 1 | 0 |
| Table 270 — Bank Account | VAR | 1 | 0 |
| Table 287 — Customer Bank Account | VAR | 2 | 0 |
| Table 289 — Payment Method | VAR | 2 | 0 |
| Table 3 — Payment Terms | VAR | 1 | 0 |
| Table 308 — No. Series | VAR | 2 | 0 |
| Table 309 — No. Series Line | VAR | 6 | 0 |
| Table 310 — No. Series Relationship | VAR | 1 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 2 | 1 |
| Table 312 — Purchases & Payables Setup | VAR | 1 | 1 |
| Table 313 — Inventory Setup | VAR | 1 | 1 |
| Table 32 — Item Ledger Entry | VAR | 1 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 5 | 0 |
| Table 337 — Reservation Entry | VAR | 2 | 0 |
| Table 349 — Dimension Value | VAR | 1 | 1 |
| Table 36 — Sales Header | VAR | 3 | 0 |
| Table 37 — Sales Line | VAR | 4 | 0 |
| Table 381 — VAT Registration No. Format | VAR | 1 | 0 |
| Table 383 — Detailed CV Ledg. Entry Buffer | VAR | 1 | 0 |
| Table 4 — Currency | VAR | 9 | 0 |
| Table 413 — IC Partner | VAR | 1 | 0 |
| Table 459 — Sales Prepayment % | VAR | 1 | 0 |
| Table 50 — Accounting Period | VAR | 2 | 0 |
| Table 50022 — KPC Zone | VAR | 1 | 1 |
| Table 5050 — Contact | VAR | 12 | 0 |
| Table 5054 — Contact Business Relation | VAR | 13 | 0 |
| Table 5079 — Marketing Setup | VAR | 1 | 0 |
| Table 5714 — Responsibility Center | VAR | 3 | 0 |
| Table 5717 — Item Cross Reference | VAR | 1 | 0 |
| Table 5765 — Warehouse Request | VAR | 1 | 0 |
| Table 5767 — Warehouse Activity Line | VAR | 1 | 0 |
| Table 5769 — Warehouse Setup | VAR | 1 | 1 |
| Table 5790 — Shipping Agent Services | VAR | 2 | 0 |
| Table 5802 — Value Entry | VAR | 1 | 0 |
| Table 5900 — Service Header | VAR | 20 | 0 |
| Table 5901 — Service Item Line | VAR | 3 | 0 |
| Table 5902 — Service Line | VAR | 9 | 0 |
| Table 5906 — Service Comment Line | VAR | 5 | 0 |
| Table 5907 — Service Ledger Entry | VAR | 14 | 0 |
| Table 5910 — Service Hour | VAR | 2 | 0 |
| Table 5911 — Service Mgt. Setup | VAR | 6 | 1 |
| Table 5912 — Service Document Log | VAR | 1 | 0 |
| Table 5913 — Loaner | VAR | 1 | 0 |
| Table 5914 — Loaner Entry | VAR | 1 | 0 |
| Table 5927 — Repair Status | VAR | 1 | 0 |
| Table 5934 — Service Register | VAR | 1 | 0 |
| Table 5936 — Service Document Register | VAR | 9 | 0 |
| Table 5940 — Service Item | VAR | 9 | 0 |
| Table 5950 — Service Order Allocation | VAR | 1 | 0 |
| Table 5964 — Service Contract Line | VAR | 29 | 0 |
| Table 5965 — Service Contract Header | VAR | 58 | 0 |
| Table 5967 — Contract Change Log | VAR | 4 | 0 |
| Table 5969 — Contract Gain/Loss Entry | VAR | 3 | 0 |
| Table 5970 — Filed Service Contract Header | VAR | 3 | 0 |
| Table 5971 — Filed Contract Line | VAR | 1 | 0 |
| Table 5972 — Contract/Service Discount | VAR | 2 | 0 |
| Table 5973 — Service Contract Account Group | VAR | 3 | 0 |
| Table 5990 — Service Shipment Header | VAR | 2 | 0 |
| Table 5991 — Service Shipment Line | VAR | 1 | 0 |
| Table 5992 — Service Invoice Header | VAR | 1 | 0 |
| Table 5994 — Service Cr.Memo Header | VAR | 1 | 0 |
| Table 7 — Standard Text | VAR | 5 | 0 |
| Table 7002 — Sales Price | VAR | 1 | 0 |
| Table 7004 — Sales Line Discount | VAR | 1 | 0 |
| Table 7030 — Campaign Target Group | VAR | 1 | 0 |
| Table 7301 — Warehouse Employee | VAR | 2 | 1 |
| Table 7321 — Warehouse Shipment Line | VAR | 1 | 0 |
| Table 79 — Company Information | VAR | 2 | 0 |
| Table 800 — Online Map Setup | VAR | 1 | 0 |
| Table 81 — Gen. Journal Line | VAR | 1 | 0 |
| Table 827 — DO Payment Credit Card | VAR | 1 | 0 |
| Table 871 — Social Listening Search Topic | VAR | 1 | 0 |
| Table 91 — User Setup | VAR | 4 | 1 |
| Table 97 — Comment Line | VAR | 2 | 0 |
| Table 98 — General Ledger Setup | VAR | 4 | 0 |
| Table 172 — Standard Customer Sales Code | WRITE | 1 | 0 |
| Table 18 — Customer | WRITE | 5 | 1 |
| Table 2000000068 — Record Link | WRITE | 1 | 0 |
| Table 222 — Ship-to Address | WRITE | 1 | 0 |
| Table 287 — Customer Bank Account | WRITE | 1 | 0 |
| Table 309 — No. Series Line | WRITE | 3 | 1 |
| Table 330 — Currency Exchange Rate | WRITE | 1 | 0 |
| Table 337 — Reservation Entry | WRITE | 3 | 0 |
| Table 36 — Sales Header | WRITE | 3 | 0 |
| Table 413 — IC Partner | WRITE | 2 | 0 |
| Table 459 — Sales Prepayment % | WRITE | 1 | 0 |
| Table 5717 — Item Cross Reference | WRITE | 1 | 0 |
| Table 5765 — Warehouse Request | WRITE | 1 | 0 |
| Table 5900 — Service Header | WRITE | 4 | 0 |
| Table 5901 — Service Item Line | WRITE | 9 | 0 |
| Table 5902 — Service Line | WRITE | 32 | 0 |
| Table 5906 — Service Comment Line | WRITE | 5 | 1 |
| Table 5907 — Service Ledger Entry | WRITE | 6 | 0 |
| Table 5910 — Service Hour | WRITE | 2 | 0 |
| Table 5912 — Service Document Log | WRITE | 2 | 0 |
| Table 5914 — Loaner Entry | WRITE | 1 | 0 |
| Table 5934 — Service Register | WRITE | 1 | 0 |
| Table 5936 — Service Document Register | WRITE | 6 | 0 |
| Table 5940 — Service Item | WRITE | 4 | 0 |
| Table 5950 — Service Order Allocation | WRITE | 1 | 0 |
| Table 5964 — Service Contract Line | WRITE | 10 | 0 |
| Table 5965 — Service Contract Header | WRITE | 16 | 0 |
| Table 5967 — Contract Change Log | WRITE | 1 | 0 |
| Table 5969 — Contract Gain/Loss Entry | WRITE | 1 | 0 |
| Table 5970 — Filed Service Contract Header | WRITE | 2 | 0 |
| Table 5971 — Filed Contract Line | WRITE | 2 | 0 |
| Table 5972 — Contract/Service Discount | WRITE | 2 | 0 |
| Table 7002 — Sales Price | WRITE | 1 | 0 |
| Table 7004 — Sales Line Discount | WRITE | 1 | 0 |
| Table 871 — Social Listening Search Topic | WRITE | 1 | 0 |
| Table 97 — Comment Line | WRITE | 2 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 5940.CreateServHeader | STANDARD_UNCHANGED | Codeunit 396.InitSeries | MODIFIED_STANDARD |
| Codeunit 5940.CreateServHeader | STANDARD_UNCHANGED | Codeunit 5700.GetLocation | MODIFIED_STANDARD |
| Codeunit 5940.CreateServHeader | STANDARD_UNCHANGED | Table 18.CheckBlockedCustOnDocs | MODIFIED_STANDARD |
| Codeunit 5940.CreateServHeader | STANDARD_UNCHANGED | Table 330.ExchangeRate | MODIFIED_STANDARD |
| Codeunit 5944.AddendumToContract | MODIFIED_STANDARD | Codeunit 5940.CreateDetailedServLine | STANDARD_UNCHANGED |
| Codeunit 5944.AddendumToContract | MODIFIED_STANDARD | Codeunit 5940.CreateHeadingServLine | STANDARD_UNCHANGED |
| Codeunit 5944.AddendumToContract | MODIFIED_STANDARD | Codeunit 5940.CreateServHeader | STANDARD_UNCHANGED |
| Codeunit 5944.AddendumToContract | MODIFIED_STANDARD | Codeunit 5940.CreateServLine | STANDARD_UNCHANGED |
| Codeunit 5944.AddendumToContract | MODIFIED_STANDARD | Codeunit 5940.CreateServiceLedgerEntry | STANDARD_UNCHANGED |
| Codeunit 5944.AddendumToContract | MODIFIED_STANDARD | Codeunit 5940.FindFirstPrepaidTransaction | STANDARD_UNCHANGED |
| Codeunit 5944.AddendumToContract | MODIFIED_STANDARD | Codeunit 5940.FinishCodeunit | STANDARD_UNCHANGED |
| Codeunit 5944.AddendumToContract | MODIFIED_STANDARD | Codeunit 5940.InitCodeUnit | STANDARD_UNCHANGED |
| Codeunit 5944.AddendumToContract | MODIFIED_STANDARD | Codeunit 5940.NoOfMonthsAndMPartsInPeriod | STANDARD_UNCHANGED |
| Codeunit 5944.AddendumToContract | MODIFIED_STANDARD | Table 4.InitRoundingPrecision | STANDARD_UNCHANGED |
| Codeunit 5944.AddendumToContract | MODIFIED_STANDARD | Table 5970.FileQuotationBeforeSigning | STANDARD_UNCHANGED |
| Codeunit 5944.CheckServContract | MODIFIED_STANDARD | Codeunit 5940.CopyCheckSCDimToTempSCDim | STANDARD_UNCHANGED |
| Codeunit 5944.CheckServContractQuote | MODIFIED_STANDARD | Codeunit 5940.CopyCheckSCDimToTempSCDim | STANDARD_UNCHANGED |
| Codeunit 5944.CreateServiceLinesLedgerEntries | MODIFIED_STANDARD | Codeunit 5940.CreateDetailedServLine | STANDARD_UNCHANGED |
| Codeunit 5944.CreateServiceLinesLedgerEntries | MODIFIED_STANDARD | Codeunit 5940.CreateHeadingServLine | STANDARD_UNCHANGED |
| Codeunit 5944.CreateServiceLinesLedgerEntries | MODIFIED_STANDARD | Codeunit 5940.CreateServHeader | STANDARD_UNCHANGED |
| Codeunit 5944.CreateServiceLinesLedgerEntries | MODIFIED_STANDARD | Codeunit 5940.CreateServLine | STANDARD_UNCHANGED |
| Codeunit 5944.CreateServiceLinesLedgerEntries | MODIFIED_STANDARD | Codeunit 5940.CreateServiceLedgerEntry | STANDARD_UNCHANGED |
| Codeunit 5944.CreateServiceLinesLedgerEntries | MODIFIED_STANDARD | Codeunit 5940.FinishCodeunit | STANDARD_UNCHANGED |
| Codeunit 5944.CreateServiceLinesLedgerEntries | MODIFIED_STANDARD | Codeunit 5940.InitCodeUnit | STANDARD_UNCHANGED |
| Codeunit 5944.SignContract | CHANGED | Codeunit 5940.CalcContractAmount | STANDARD_UNCHANGED |
| Codeunit 5944.SignContract | CHANGED | Codeunit 5944.CheckServContract | MODIFIED_STANDARD |
| Codeunit 5944.SignContract | CHANGED | Codeunit 5944.CreateServiceLinesLedgerEntries | MODIFIED_STANDARD |
| Codeunit 5944.SignContract | CHANGED | Codeunit 5944.SetInvoicing | MODIFIED_STANDARD |
| Codeunit 5944.SignContract | CHANGED | Table 5967.LogContractChange | STANDARD_UNCHANGED |
| Codeunit 5944.SignContract | CHANGED | Table 5969.AddEntry | STANDARD_UNCHANGED |
| Codeunit 5944.SignContract | CHANGED | Table 5970.FileQuotationBeforeSigning | STANDARD_UNCHANGED |
| Codeunit 5944.SignContractQuote | MODIFIED_STANDARD | Codeunit 447.CopyLinks | STANDARD_UNCHANGED |
| Codeunit 5944.SignContractQuote | MODIFIED_STANDARD | Codeunit 5940.CalcContractAmount | STANDARD_UNCHANGED |
| Codeunit 5944.SignContractQuote | MODIFIED_STANDARD | Codeunit 5940.CopyCheckSCDimToTempSCDim | STANDARD_UNCHANGED |
| Codeunit 5944.SignContractQuote | MODIFIED_STANDARD | Table 5964.SuspendStatusCheck | STANDARD_UNCHANGED |
| Codeunit 5944.SignContractQuote | MODIFIED_STANDARD | Table 5967.LogContractChange | STANDARD_UNCHANGED |
| Codeunit 5944.SignContractQuote | MODIFIED_STANDARD | Table 5969.AddEntry | STANDARD_UNCHANGED |
| Codeunit 5944.SignContractQuote | MODIFIED_STANDARD | Table 5970.FileQuotationBeforeSigning | STANDARD_UNCHANGED |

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
