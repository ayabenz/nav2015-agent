# NAV Business Process: Codeunit 5944

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 5944`
- Maximum call depth: `5`
- Procedures discovered: `83`
- CALL edges: `109`
- Procedures with condition analysis: `83`
- Table metadata loaded: `181`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 83 |
| Call edges | 109 |
| Tables referenced | 170 |
| Unresolved call targets | 0 |
| Table usage DELETE | 6 |
| Table usage DELETEALL | 38 |
| Table usage INSERT | 38 |
| Table usage MODIFY | 68 |
| Table usage MODIFYALL | 6 |
| Table usage READ | 1226 |
| Table usage REF | 120 |
| Table usage RELATION | 281 |
| Table usage SOURCE | 2 |
| Table usage VALIDATE | 73 |
| Table usage VAR | 454 |
| Table usage WRITE | 156 |
| Source effect commit | 1 |
| Source effect error | 24 |
| Source effect exit | 82 |
| Source effect message | 4 |
| Source effect record_calculation | 3 |
| Source effect record_filter | 175 |
| Source effect record_lookup | 61 |
| Source effect record_validation | 50 |
| Source effect record_write | 48 |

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
| Table 5964 | MODIFY | 1 |
| Table 5965 | MODIFY | 2 |
| Table 5964 | MODIFYALL | 1 |
| Table 15 | READ | 2 |
| Table 5900 | READ | 1 |
| Table 5911 | READ | 1 |
| Table 5964 | READ | 34 |
| Table 5965 | READ | 1 |
| Table 5973 | READ | 1 |
| Table 5965 | VALIDATE | 2 |
| Table 5964 | WRITE | 2 |
| Table 5965 | WRITE | 2 |

**Source-level effects by branch**

- **exit** — IF ((FromServContractHeader."Invoice Period" = FromServContractHeader."Invoice Period"::None) OR
         (FromServContractHeader."Next Invoice Date" = 0D)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:410` — `EXIT;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:411` — `FromServContractHeader.TESTFIELD("Serv. Contract Acc. Gr. Code");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:412` — `ServContractAccGr.GET(FromServContractHeader."Serv. Contract Acc. Gr. Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:413` — `ServContractAccGr.TESTFIELD("Non-Prepaid Contract Acc.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:414` — `GLAcc.GET(ServContractAccGr."Non-Prepaid Contract Acc.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:415` — `GLAcc.TESTFIELD("Direct Posting");`
- **record_validation** — IF (FromServContractHeader.Prepaid) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:418` — `ServContractAccGr.TESTFIELD("Prepaid Contract Acc.");`
- **record_lookup** — IF (FromServContractHeader.Prepaid) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:419` — `GLAcc.GET(ServContractAccGr."Prepaid Contract Acc.");`
- **record_validation** — IF (FromServContractHeader.Prepaid) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:420` — `GLAcc.TESTFIELD("Direct Posting");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:423` — `ServMgtSetup.GET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:426` — `ServContractLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:427` — `ServContractLine.SETCURRENTKEY("Contract Type","Contract No.",Credited,"New Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:428` — `ServContractLine.SETRANGE("Contract Type",FromServContractHeader."Contract Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:429` — `ServContractLine.SETRANGE("Contract No.",FromServContractHeader."Contract No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:430` — `ServContractLine.SETRANGE("New Line",TRUE);`
- **record_validation** — IF (ServContractLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:433-435` — `REPEAT
          IF ServMgtSetup."Contract Rsp. Time Mandatory" THEN
            ServContractLine.TESTFIELD("Response Time (Hours)");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:441` — `ServContractLine.MODIFY;`
- **record_filter** — IF (NOT HideDialog) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:445` — `ServContractLine.RESET;`
- **record_filter** — IF (NOT HideDialog) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:446` — `ServContractLine.SETRANGE("Contract Type",FromServContractHeader."Contract Type");`
- **record_filter** — IF (NOT HideDialog) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:447` — `ServContractLine.SETRANGE("Contract No.",FromServContractHeader."Contract No.");`
- **record_filter** — IF (NOT HideDialog) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:448` — `ServContractLine.SETRANGE("New Line",TRUE);`
- **record_filter** — IF (NOT HideDialog) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:449` — `ServContractLine.SETRANGE("Next Planned Service Date",0D);`
- **error** — IF (NOT HideDialog) THEN → IF (ServContractLine.FINDFIRST) THEN → IF (NOT
             CONFIRM(
               Text022,
               TRUE,
               ServContractLine.FIELDCAPTION("Next Planned Service Date"))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:457` — `ERROR('');`
- **error** — IF (StartingDate < TempDate) ELSE → IF (StartingDate > CALCDATE('<CM>',TempDate)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:477` — `ERROR(Text018);`
- **record_filter** — IF (InvoiceNow) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:551` — `ServContractLine.RESET;`
- **record_filter** — IF (InvoiceNow) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:552` — `ServContractLine.SETCURRENTKEY("Contract Type","Contract No.",Credited,"New Line");`
- **record_filter** — IF (InvoiceNow) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:553` — `ServContractLine.SETRANGE("Contract Type",FromServContractHeader."Contract Type");`
- **record_filter** — IF (InvoiceNow) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:554` — `ServContractLine.SETRANGE("Contract No.",FromServContractHeader."Contract No.");`
- **record_filter** — IF (InvoiceNow) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:555` — `ServContractLine.SETRANGE("New Line",TRUE);`
- **record_filter** — IF (InvoicePrepaid AND FromServContractHeader.Prepaid) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:589` — `ServContractLine.RESET;`
- **record_filter** — IF (InvoicePrepaid AND FromServContractHeader.Prepaid) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:590` — `ServContractLine.SETCURRENTKEY("Contract Type","Contract No.",Credited,"New Line");`
- **record_filter** — IF (InvoicePrepaid AND FromServContractHeader.Prepaid) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:591` — `ServContractLine.SETRANGE("Contract Type",FromServContractHeader."Contract Type");`
- **record_filter** — IF (InvoicePrepaid AND FromServContractHeader.Prepaid) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:592` — `ServContractLine.SETRANGE("Contract No.",FromServContractHeader."Contract No.");`
- **record_filter** — IF (InvoicePrepaid AND FromServContractHeader.Prepaid) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:593` — `ServContractLine.SETRANGE("New Line",TRUE);`
- **record_lookup** — IF (InvoicePrepaid AND FromServContractHeader.Prepaid) THEN → IF (RemainingAmt <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:617` — `ServHeader.GET(ServHeader."Document Type"::Invoice,ServHeaderNo);`
- **record_filter** — IF (InvoicePrepaid AND FromServContractHeader.Prepaid) THEN → IF (RemainingAmt <> 0) THEN → IF (FromServContractHeader."Contract Lines on Invoice") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:619` — `ServContractLine.RESET;`
- **record_filter** — IF (InvoicePrepaid AND FromServContractHeader.Prepaid) THEN → IF (RemainingAmt <> 0) THEN → IF (FromServContractHeader."Contract Lines on Invoice") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:620` — `ServContractLine.SETRANGE("Contract Type",FromServContractHeader."Contract Type");`
- **record_filter** — IF (InvoicePrepaid AND FromServContractHeader.Prepaid) THEN → IF (RemainingAmt <> 0) THEN → IF (FromServContractHeader."Contract Lines on Invoice") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:621` — `ServContractLine.SETRANGE("Contract No.",FromServContractHeader."Contract No.");`
- **record_filter** — IF (InvoicePrepaid AND FromServContractHeader.Prepaid) THEN → IF (RemainingAmt <> 0) THEN → IF (FromServContractHeader."Contract Lines on Invoice") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:622` — `ServContractLine.SETRANGE("New Line",TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:669` — `ServContractLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:670` — `ServContractLine.SETRANGE("Contract Type",FromServContractHeader."Contract Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:671` — `ServContractLine.SETRANGE("Contract No.",FromServContractHeader."Contract No.");`
- **record_validation** — IF (InvoiceNow AND (NOT NonExpiredContractLineExists)) THEN → IF (NOT FromServContractHeader.Prepaid) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:680` — `FromServContractHeader.VALIDATE("Last Invoice Date",InvoiceTo)`
- **record_validation** — IF (InvoiceNow AND (NOT NonExpiredContractLineExists)) THEN → IF (NOT FromServContractHeader.Prepaid) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:682` — `FromServContractHeader.VALIDATE("Last Invoice Date",FromServContractHeader."Next Invoice Date");`
- **record_write** — IF (InvoiceNow AND (NOT NonExpiredContractLineExists)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:683` — `FromServContractHeader.MODIFY;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:686` — `FromServContractHeader.GET(ServContractHeader."Contract Type",ServContractHeader."Contract No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:688` — `FromServContractHeader.MODIFY;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:690` — `ServContractLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:691` — `ServContractLine.SETRANGE("Contract Type",FromServContractHeader."Contract Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:692` — `ServContractLine.SETRANGE("Contract No.",FromServContractHeader."Contract No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:693` — `ServContractLine.MODIFYALL("New Line",FALSE);`
- **message** — IF (NOT HideDialog) THEN → IF (ServHeaderNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:698` — `MESSAGE(Text016,ServHeaderNo);`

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
  - Evidence: `Codeunit5944.txt:820` — `EXIT;`
- **error** — IF (ServContractHeader.Status = ServContractHeader.Status::Canceled) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:822` — `ERROR(Text024);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:823` — `ServContractHeader.TESTFIELD("Serv. Contract Acc. Gr. Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:824` — `ServContractHeader.TESTFIELD("Service Period");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:825` — `ServContractHeader.CALCFIELDS("Calcd. Annual Amount");`
- **error** — IF (ServContractHeader."Annual Amount" <> ServContractHeader."Calcd. Annual Amount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:828-829` — `ERROR(Text023,ServContractHeader.FIELDCAPTION("Annual Amount"),
          ServContractHeader.FIELDCAPTION("Calcd. Annual Amount"));`
- **error** — IF (ServContractHeader."Annual Amount" < 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:832` — `ERROR(Text019);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:833` — `ServContractAccGr.GET(ServContractHeader."Serv. Contract Acc. Gr. Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:834` — `ServContractAccGr.TESTFIELD("Non-Prepaid Contract Acc.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:835` — `GLAcc.GET(ServContractAccGr."Non-Prepaid Contract Acc.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:836` — `GLAcc.TESTFIELD("Direct Posting");`
- **record_validation** — IF (ServContractHeader.Prepaid) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:839` — `ServContractAccGr.TESTFIELD("Prepaid Contract Acc.");`
- **record_lookup** — IF (ServContractHeader.Prepaid) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:840` — `GLAcc.GET(ServContractAccGr."Prepaid Contract Acc.");`
- **record_validation** — IF (ServContractHeader.Prepaid) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:841` — `GLAcc.TESTFIELD("Direct Posting");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:844` — `ServContractLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:845` — `ServContractLine.SETRANGE("Contract Type",ServContractHeader."Contract Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:846` — `ServContractLine.SETRANGE("Contract No.",ServContractHeader."Contract No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:847` — `ServContractLine.SETRANGE("Line Amount",0);`
- **error** — IF (ServContractLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:849-852` — `ERROR(
          Text004,
          ServContractHeader."Contract No.",
          ServContractLine.FIELDCAPTION("Line Amount"));`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:854` — `ServContractHeader.TESTFIELD("Starting Date");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:857` — `ServMgtSetup.GET;`
- **record_validation** — IF (ServMgtSetup."Salesperson Mandatory") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:859` — `ServContractHeader.TESTFIELD("Salesperson Code");`
- **record_filter** — IF (ServMgtSetup."Contract Rsp. Time Mandatory") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:864` — `ServContractLine.RESET;`
- **record_filter** — IF (ServMgtSetup."Contract Rsp. Time Mandatory") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:865` — `ServContractLine.SETRANGE("Contract Type",ServContractHeader."Contract Type");`
- **record_filter** — IF (ServMgtSetup."Contract Rsp. Time Mandatory") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:866` — `ServContractLine.SETRANGE("Contract No.",ServContractHeader."Contract No.");`
- **record_filter** — IF (ServMgtSetup."Contract Rsp. Time Mandatory") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:867` — `ServContractLine.SETRANGE("Response Time (Hours)",0);`
- **record_validation** — IF (ServMgtSetup."Contract Rsp. Time Mandatory") THEN → IF (ServContractLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:869` — `ServContractLine.FIELDERROR("Response Time (Hours)");`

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
  - Evidence: `Codeunit5944.txt:883` — `ERROR(Text003,ServContractHeader.FIELDCAPTION("Next Invoice Date"));`
- **exit** — IF (ServContractHeader."Invoice Period" <> ServContractHeader."Invoice Period"::None) THEN → IF (ServContractHeader.Prepaid) ELSE → IF (CALCDATE('<CM>',ServContractHeader."Next Invoice Date") <> ServContractHeader."Next Invoice Date") THEN → IF (NOT HideDialog) THEN → IF (NOT CONFIRM(
                   STRSUBSTNO(
                     Text005,
                     ServContractHeader.FIELDCAPTION("Next Invoice Date")))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:894` — `EXIT;`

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
  - Evidence: `Codeunit5944.txt:902` — `ServContractLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:903` — `ServContractLine.SETRANGE("Contract Type",ServContractHeader."Contract Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:904` — `ServContractLine.SETRANGE("Contract No.",ServContractHeader."Contract No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:905` — `ServContractLine.SETRANGE("Next Planned Service Date",0D);`
- **exit** — IF (ServContractLine.FINDFIRST) THEN → IF (NOT
           CONFIRM(
             Text022,
             TRUE,
             ServContractLine.FIELDCAPTION("Next Planned Service Date"))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:913` — `EXIT;`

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
  - Evidence: `Codeunit5944.txt:920` — `ERROR(Text020);`
- **record_validation** — IF (ServContractHeader."Invoice Period" <> ServContractHeader."Invoice Period"::None) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:921` — `ServContractHeader.TESTFIELD("Amount per Period");`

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
  - Evidence: `Codeunit5944.txt:752` — `FromServContractHeader.TESTFIELD("Serv. Contract Acc. Gr. Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:753` — `FromServContractHeader.TESTFIELD("Service Period");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:754` — `FromServContractHeader.CALCFIELDS("Calcd. Annual Amount");`
- **error** — IF (FromServContractHeader."Calcd. Annual Amount" < 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:756` — `ERROR(Text019);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:757` — `FromServContractHeader.TESTFIELD("Annual Amount",FromServContractHeader."Calcd. Annual Amount");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:758` — `ServContractAccGr.GET(FromServContractHeader."Serv. Contract Acc. Gr. Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:759` — `ServContractAccGr.TESTFIELD("Non-Prepaid Contract Acc.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:760` — `GLAcc.GET(ServContractAccGr."Non-Prepaid Contract Acc.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:761` — `GLAcc.TESTFIELD("Direct Posting");`
- **record_validation** — IF (FromServContractHeader.Prepaid) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:764` — `ServContractAccGr.TESTFIELD("Prepaid Contract Acc.");`
- **record_lookup** — IF (FromServContractHeader.Prepaid) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:765` — `GLAcc.GET(ServContractAccGr."Prepaid Contract Acc.");`
- **record_validation** — IF (FromServContractHeader.Prepaid) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:766` — `GLAcc.TESTFIELD("Direct Posting");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:769` — `FromServContractLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:770` — `FromServContractLine.SETRANGE("Contract Type",FromServContractHeader."Contract Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:771` — `FromServContractLine.SETRANGE("Contract No.",FromServContractHeader."Contract No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:772` — `FromServContractLine.SETRANGE("Line Amount",0);`
- **error** — IF (FromServContractLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:774-777` — `ERROR(
          Text001,
          FromServContractHeader."Contract No.",
          FromServContractLine.FIELDCAPTION("Line Amount"));`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:779` — `FromServContractHeader.TESTFIELD("Starting Date");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:782` — `FromServContractLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:783` — `FromServContractLine.SETRANGE("Contract Type",FromServContractHeader."Contract Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:784` — `FromServContractLine.SETRANGE("Contract No.",FromServContractHeader."Contract No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:785` — `FromServContractLine.SETFILTER("Service Item No.",'<>%1','');`
- **record_lookup** — IF (FromServContractLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:787-788` — `REPEAT
          ServItem.GET(FromServContractLine."Service Item No.");`
- **error** — IF (ServItem."Customer No." <> FromServContractHeader."Customer No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:790-793` — `ERROR(
              Text021,
              FromServContractHeader."Contract No.",
              FromServContractHeader."Customer No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:796` — `ServMgtSetup.GET;`
- **record_validation** — IF (ServMgtSetup."Salesperson Mandatory") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:798` — `FromServContractHeader.TESTFIELD("Salesperson Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:801` — `FromServContractLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:802` — `FromServContractLine.SETRANGE("Contract Type",FromServContractHeader."Contract Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:803` — `FromServContractLine.SETRANGE("Contract No.",FromServContractHeader."Contract No.");`
- **record_validation** — IF (FromServContractLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:805-807` — `REPEAT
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
| Table 5906 | DELETEALL | 1 |
| Table 5906 | INSERT | 1 |
| Table 5906 | READ | 5 |
| Table 5906 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:989` — `FromServCommentLine.SETRANGE("Table Name",FromServCommentLine."Table Name"::"Service Contract");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:990` — `FromServCommentLine.SETRANGE("Table Subtype",FromServContractHeader."Contract Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:991` — `FromServCommentLine.SETRANGE("No.",FromServContractHeader."Contract No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:1001` — `ToServCommentLine.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:1003` — `FromServCommentLine.DELETEALL;`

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
| Table 5965 | MODIFY | 1 |
| Table 5900 | READ | 1 |
| Table 5964 | READ | 5 |
| Table 5965 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:934` — `ServHeader.GET(ServHeader."Document Type"::Invoice,ServHeaderNo);`
- **record_filter** — IF (ServContractHeader."Contract Lines on Invoice") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:936` — `ServContractLine.RESET;`
- **record_filter** — IF (ServContractHeader."Contract Lines on Invoice") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:937` — `ServContractLine.SETRANGE("Contract Type",ServContractHeader."Contract Type");`
- **record_filter** — IF (ServContractHeader."Contract Lines on Invoice") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:938` — `ServContractLine.SETRANGE("Contract No.",ServContractHeader."Contract No.");`
- **record_filter** — IF (ServContractHeader."Contract Lines on Invoice") THEN → IF (NewLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:940` — `ServContractLine.SETRANGE("New Line",TRUE);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:980` — `ServContractHeader.MODIFY;`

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
| Table 5964 | MODIFY | 1 |
| Table 5964 | READ | 4 |
| Table 5964 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:1008` — `ToServContractLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:1009` — `ToServContractLine.SETRANGE("Contract Type",ToServContractHeader."Contract Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:1010` — `ToServContractLine.SETRANGE("Contract No.",ToServContractHeader."Contract No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:1014` — `ToServContractLine.MODIFY;`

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
  - Evidence: `Codeunit5944.txt:711` — `EXIT;`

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
| Table 5906 | INSERT | 1 |
| Table 5964 | MODIFY | 2 |
| Table 5965 | MODIFY | 2 |
| Table 5911 | READ | 1 |
| Table 5964 | READ | 8 |
| Table 5965 | READ | 1 |
| Table 5965 | VALIDATE | 2 |
| Table 5906 | WRITE | 1 |
| Table 5964 | WRITE | 2 |
| Table 5965 | WRITE | 2 |

**Source-level effects by branch**

- **exit** — IF (NOT HideDialog) THEN → IF (NOT CONFIRM(Text010,TRUE,FromServContractHeader."Contract No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:237` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:239` — `ServContractHeader.GET(FromServContractHeader."Contract Type",FromServContractHeader."Contract No.");`
- **record_validation** — IF (InvoiceNow) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:260` — `ServContractHeader.VALIDATE("Last Invoice Period End",InvoiceTo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:263` — `ServContractLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:264` — `ServContractLine.SETRANGE("Contract Type",FromServContractHeader."Contract Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:265` — `ServContractLine.SETRANGE("Contract No.",FromServContractHeader."Contract No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:269` — `ServContractLine.MODIFY;`
- **record_validation** — IF (InvoicingStartingPeriod AND
         NOT ServContractHeader.Prepaid AND
         InvoiceNow) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:279` — `ServContractHeader.VALIDATE("Last Invoice Date",InvoiceTo);`
- **record_write** — IF (InvoicingStartingPeriod AND
         NOT ServContractHeader.Prepaid AND
         InvoiceNow) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:280` — `ServContractHeader.MODIFY;`
- **record_lookup** — IF (InvoiceNow) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:284` — `ServMgtSetup.GET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:295` — `ServContractHeader.MODIFY;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:297` — `ServContractLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:298` — `ServContractLine.SETRANGE("Contract Type",ServContractHeader."Contract Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:299` — `ServContractLine.SETRANGE("Contract No.",ServContractHeader."Contract No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:303` — `ServContractLine.MODIFY;`
- **message** — IF (NOT HideDialog) THEN → IF (ServHeaderNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:317` — `MESSAGE(Text016,ServHeaderNo);`
- **record_filter** — IF (ServContractHeader.Status=ServContractHeader.Status::Signed) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:328` — `ServCL.RESET;`
- **record_write** — IF (ServContractHeader.Status=ServContractHeader.Status::Signed) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:382` — `ServCL.INSERT;`
- **commit** — IF (ServContractHeader.Status=ServContractHeader.Status::Signed) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:383` — `COMMIT;`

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
| Table 5965 | DELETE | 1 |
| Table 5972 | DELETE | 1 |
| Table 5910 | DELETEALL | 1 |
| Table 5964 | DELETEALL | 1 |
| Table 5910 | INSERT | 1 |
| Table 5964 | INSERT | 1 |
| Table 5965 | INSERT | 1 |
| Table 5972 | INSERT | 1 |
| Table 5965 | MODIFY | 2 |
| Table 5970 | MODIFY | 1 |
| Table 5910 | READ | 4 |
| Table 5911 | READ | 1 |
| Table 5964 | READ | 10 |
| Table 5970 | READ | 5 |
| Table 5972 | READ | 4 |
| Table 5965 | VALIDATE | 2 |
| Table 5910 | WRITE | 2 |
| Table 5964 | WRITE | 2 |
| Table 5965 | WRITE | 4 |
| Table 5970 | WRITE | 1 |
| Table 5972 | WRITE | 2 |

**Source-level effects by branch**

- **exit** — IF (NOT HideDialog) THEN → IF (NOT CONFIRM(Text011,TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:84` — `EXIT;`
- **record_filter** — IF (NOT HideDialog) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:87` — `FromServContractLine.RESET;`
- **record_filter** — IF (NOT HideDialog) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:88` — `FromServContractLine.SETRANGE("Contract Type",FromServContractHeader."Contract Type");`
- **record_filter** — IF (NOT HideDialog) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:89` — `FromServContractLine.SETRANGE("Contract No.",FromServContractHeader."Contract No.");`
- **record_filter** — IF (NOT HideDialog) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:90` — `FromServContractLine.SETRANGE("Next Planned Service Date",0D);`
- **exit** — IF (NOT HideDialog) THEN → IF (FromServContractLine.FINDFIRST) THEN → IF (NOT
             CONFIRM(Text022,TRUE,FromServContractLine.FIELDCAPTION("Next Planned Service Date"))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:95` — `EXIT;`
- **record_validation** — IF (InvoiceNow) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:121` — `ToServContractHeader.VALIDATE("Last Invoice Period End",InvoiceTo);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:123` — `ToServContractHeader.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:129` — `FiledServContractHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:130` — `FiledServContractHeader.SETCURRENTKEY("Contract Type Relation","Contract No. Relation");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:131` — `FiledServContractHeader.SETRANGE("Contract Type Relation",FromServContractHeader."Contract Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:132` — `FiledServContractHeader.SETRANGE("Contract No. Relation",FromServContractHeader."Contract No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:138` — `FiledServContractHeader2.MODIFY;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:141` — `FromServContractLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:142` — `FromServContractLine.SETRANGE("Contract Type",FromServContractHeader."Contract Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:143` — `FromServContractLine.SETRANGE("Contract No.",FromServContractHeader."Contract No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:151` — `ToServContractLine.INSERT(TRUE);`
- **record_validation** — IF (InvoicingStartingPeriod AND NOT ToServContractHeader.Prepaid AND InvoiceNow) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:161` — `ToServContractHeader.VALIDATE("Last Invoice Date",InvoiceTo);`
- **record_write** — IF (InvoicingStartingPeriod AND NOT ToServContractHeader.Prepaid AND InvoiceNow) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:162` — `ToServContractHeader.MODIFY;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:167` — `ToServContractHeader.MODIFY;`
- **record_lookup** — IF (InvoiceNow) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:171` — `ServMgtSetup.GET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:175` — `FromContractServDisc.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:176` — `FromContractServDisc.SETRANGE("Contract Type",FromServContractHeader."Contract Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:177` — `FromContractServDisc.SETRANGE("Contract No.",FromServContractHeader."Contract No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:184` — `FromContractServDisc.DELETE;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:194` — `FromServContractLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:195` — `FromServContractLine.SETRANGE("Contract Type",FromServContractHeader."Contract Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:196` — `FromServContractLine.SETRANGE("Contract No.",FromServContractHeader."Contract No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:197` — `FromServContractLine.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:198` — `FromServContractHeader.DELETE;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:200` — `FromServHour.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:201` — `FromServHour.SETRANGE("Service Contract Type",FromServHour."Service Contract Type"::Quote);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:202` — `FromServHour.SETRANGE("Service Contract No.",ToServContractHeader."Contract No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:208` — `ToServHour.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:211` — `FromServHour.DELETEALL;`
- **message** — IF (NOT HideDialog) THEN → IF (ServHeaderNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5944.txt:217` — `MESSAGE(Text016,ServHeaderNo);`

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
  - Evidence: `Codeunit5940.txt:1131` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1138` — `ServContractLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1139` — `ServContractLine.SETRANGE("Contract Type",ServContractHeader."Contract Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1140` — `ServContractLine.SETRANGE("Contract No.",ServContractHeader."Contract No.");`
- **record_filter** — IF (ServContractHeader.Prepaid) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1142` — `ServContractLine.SETFILTER("Starting Date",'<=%1',ServContractHeader."Next Invoice Date")`
- **record_filter** — IF (ServContractHeader.Prepaid) ELSE → IF (ServContractHeader."Last Invoice Date" <> 0D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1146` — `ServContractLine.SETFILTER("Invoiced to Date",'%1|%2',ServContractHeader."Last Invoice Date",0D);`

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
| Table 5902 | INSERT | 2 |
| Table 18 | READ | 1 |
| Table 5902 | READ | 3 |
| Table 5911 | READ | 1 |
| Table 5965 | READ | 1 |
| Table 7 | READ | 2 |
| Table 5902 | WRITE | 2 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:557` — `ServContractHeader.GET(ContractType,ContractNo);`
- **exit** — IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:559` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:562` — `ServLine.SETRANGE("Document Type",ServLine."Document Type"::Invoice);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:563` — `ServLine.SETRANGE("Document No.",ServHeader."No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:572` — `Cust.GET(ServContractHeader."Bill-to Customer No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:573` — `ServLine.RESET;`
- **record_lookup** — IF (FirstLine OR NewContract) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:576` — `ServMgtSetup.GET;`
- **record_lookup** — IF (FirstLine) THEN → IF (ServMgtSetup."Contract Line Inv. Text Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:586` — `StdText.GET(ServMgtSetup."Contract Line Inv. Text Code");`
- **record_write** — IF (FirstLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:590` — `ServLine.INSERT;`
- **record_lookup** — IF (NewContract) THEN → IF (ServMgtSetup."Contract Inv. Line Text Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:601` — `StdText.GET(ServMgtSetup."Contract Inv. Line Text Code");`
- **error** — IF (NewContract) THEN → IF (ServMgtSetup."Contract Inv. Line Text Code" <> '') THEN → IF (STRLEN(TempServLineDescription) > MAXSTRLEN(ServLine.Description)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:604-608` — `ERROR(
              Text013,
              ServLine.TABLECAPTION,ServLine.FIELDCAPTION(Description),
              StdText.TABLECAPTION,StdText.Code,StdText.FIELDCAPTION(Description),
              FORMAT(STRLEN(TempServLineDescription) - MAXSTRLEN(ServLine.Description)));`
- **record_write** — IF (NewContract) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:612` — `ServLine.INSERT;`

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
| Table 5902 | INSERT | 1 |
| Table 18 | READ | 1 |
| Table 5902 | READ | 3 |
| Table 5911 | READ | 1 |
| Table 5965 | READ | 1 |
| Table 7 | READ | 1 |
| Table 5902 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1592` — `ServContractHeader.GET(ContractType,ContractNo);`
- **exit** — IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1594` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1597` — `ServLine.SETRANGE("Document Type",ServLine."Document Type"::Invoice);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1598` — `ServLine.SETRANGE("Document No.",ServHeader."No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1601` — `Cust.GET(ServContractHeader."Bill-to Customer No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1602` — `ServMgtSetup.GET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1603` — `ServLine.RESET;`
- **record_lookup** — IF (ServMgtSetup."Contract Inv. Line Text Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1611` — `StdText.GET(ServMgtSetup."Contract Inv. Line Text Code");`
- **error** — IF (ServMgtSetup."Contract Inv. Line Text Code" <> '') THEN → IF (STRLEN(TempServLineDescription) > MAXSTRLEN(ServLine.Description)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1614-1616` — `ERROR(Text013,ServLine.TABLECAPTION,ServLine.FIELDCAPTION(Description),
            StdText.TABLECAPTION,StdText.Code,StdText.FIELDCAPTION(Description),
            FORMAT(STRLEN(TempServLineDescription) - MAXSTRLEN(ServLine.Description)));`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1620` — `ServLine.INSERT;`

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
| Table 5900 | INSERT | 1 |
| Table 5900 | MODIFY | 1 |
| Table 18 | READ | 2 |
| Table 5911 | READ | 1 |
| Table 98 | READ | 1 |
| Table 5900 | VALIDATE | 7 |
| Table 5900 | WRITE | 2 |

**Source-level effects by branch**

- **exit** — IF (ServContract2."Invoice Period" = ServContract2."Invoice Period"::None) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:413` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:422` — `ServMgtSetup.GET ;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:423` — `ServMgtSetup.TESTFIELD("Contract Invoice Nos.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:427` — `ServHeader2.INSERT(TRUE);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:433` — `ServHeader2.VALIDATE("Bill-to Customer No.",ServContract2."Bill-to Customer No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:435` — `ServHeader2.VALIDATE("Ship-to Code",ServContract2."Ship-to Code");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:436` — `Cust.GET(ServHeader2."Customer No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:441` — `Cust.TESTFIELD("Gen. Bus. Posting Group");`
- **record_validation** — IF (NOT ContractExists) THEN → IF (ServHeader2."Customer No." = ServContract2."Customer No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:455` — `ServHeader2.VALIDATE("Ship-to Code",ServContract2."Ship-to Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:456` — `ServHeader2.VALIDATE("Posting Date",PostDate);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:457` — `ServHeader2.VALIDATE("Document Date",PostDate);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:460` — `GLSetup.GET;`
- **record_lookup** — IF (GLSetup."Bill-to/Sell-to VAT Calc." = GLSetup."Bill-to/Sell-to VAT Calc."::"Bill-to/Pay-to No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:462` — `Cust2.GET(ServContract2."Bill-to Customer No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:470` — `ServHeader2.VALIDATE("Payment Terms Code",ServContract2."Payment Terms Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:476-477` — `ServHeader2.VALIDATE("Location Code",
        UserMgt.GetLocation(2,Cust."Location Code",ServContract2."Responsibility Center"));`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:478` — `ServHeader2.MODIFY;`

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
| Table 5907 | INSERT | 3 |
| Table 5907 | MODIFY | 2 |
| Table 5964 | MODIFY | 2 |
| Table 5907 | READ | 2 |
| Table 5964 | READ | 11 |
| Table 5965 | READ | 2 |
| Table 5907 | WRITE | 5 |
| Table 5964 | WRITE | 2 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:129` — `ServiceContractHeaderFound := ServContractHeader.GET(ContractType,ContractNo);`
- **exit** — IF (NOT ServiceContractHeaderFound OR (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:131` — `EXIT;`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:133` — `ServContractHeader.CALCFIELDS("Calcd. Annual Amount");`
- **record_filter** — IF (ServContractHeader.Prepaid AND NOT SigningContract) THEN → IF (AddingNewLines) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:147` — `ServContractLine.SETRANGE("New Line",TRUE)`
- **record_filter** — IF (ServContractHeader.Prepaid AND NOT SigningContract) THEN → IF (AddingNewLines) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:149` — `ServContractLine.SETFILTER("Starting Date",'<=%1',ServContractHeader."Next Invoice Date");`
- **record_write** — IF (ServContractHeader.Prepaid AND NOT SigningContract) THEN → IF (ServContractLine.FIND('-')) THEN → IF ((InvFrom <= ServContractLine."Contract Expiration Date") OR
               (ServContractLine."Contract Expiration Date" = 0D)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:221` — `ServLedgEntry.INSERT;`
- **record_write** — IF (ServContractHeader.Prepaid AND NOT SigningContract) THEN → IF (ServContractLine.FIND('-')) THEN → IF (Days <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:269` — `ServLedgEntry.INSERT;`
- **record_write** — IF (ServContractHeader.Prepaid AND NOT SigningContract) THEN → IF (ServContractLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:276` — `ServContractLine.MODIFY;`
- **record_filter** — IF (AddingNewLines) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:291` — `ServContractLine.SETRANGE("New Line",TRUE)`
- **record_filter** — IF (AddingNewLines) ELSE → IF (NOT SigningContract) THEN → IF (ServContractHeader."Last Invoice Date" <> 0D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:295` — `ServContractLine.SETFILTER("Invoiced to Date",'%1|%2',ServContractHeader."Last Invoice Date",0D)`
- **record_filter** — IF (AddingNewLines) ELSE → IF (NOT SigningContract) THEN → IF (ServContractHeader."Last Invoice Date" <> 0D) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:297` — `ServContractLine.SETRANGE("Invoiced to Date",0D);`
- **record_filter** — IF (AddingNewLines) ELSE → IF (NOT SigningContract) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:298` — `ServContractLine.SETFILTER("Starting Date",'<=%1',InvFrom);`
- **record_filter** — IF (AddingNewLines) ELSE → IF (NOT SigningContract) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:300` — `ServContractLine.SETFILTER("Starting Date",'<=%1',InvTo);`
- **record_write** — IF (((InvFrom <= ServContractLine."Contract Expiration Date") OR
                (ServContractLine."Contract Expiration Date" = 0D)) AND ProcessSigningSLECreation) THEN → IF ((LineInvFrom <> 0D) AND (LineInvFrom <= InvTo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:358` — `ServLedgEntry.INSERT;`
- **record_write** — IF (((InvFrom <= ServContractLine."Contract Expiration Date") OR
                (ServContractLine."Contract Expiration Date" = 0D)) AND ProcessSigningSLECreation) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:365` — `ServContractLine.MODIFY;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:369` — `ServLedgEntry.GET(FirstLineEntry);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:371` — `ServLedgEntry.MODIFY;`
- **record_write** — IF (ServLedgEntry.GET(LastEntry) AND (NOT YearContractCorrection)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:389` — `ServLedgEntry.MODIFY;`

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
  - Evidence: `Codeunit5940.txt:495` — `ServContractHeader.GET(ContractType,ContractNo);`
- **exit** — IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:497` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:499` — `ServLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:500` — `ServLine.SETRANGE("Document Type",ServLine."Document Type"::Invoice);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:501` — `ServLine.SETRANGE("Document No.",ServHeader."No.");`
- **record_validation** — IF (ServContractHeader.Prepaid AND NOT SignningContract) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:506` — `ServContractHeader.TESTFIELD("Serv. Contract Acc. Gr. Code");`
- **record_lookup** — IF (ServContractHeader.Prepaid AND NOT SignningContract) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:507` — `ServContractAccGr.GET(ServContractHeader."Serv. Contract Acc. Gr. Code");`
- **record_validation** — IF (ServContractHeader.Prepaid AND NOT SignningContract) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:508` — `ServContractAccGr.TESTFIELD("Prepaid Contract Acc.");`
- **record_lookup** — IF (ServContractHeader.Prepaid AND NOT SignningContract) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:509` — `GlAcc.GET(ServContractAccGr."Prepaid Contract Acc.");`
- **record_validation** — IF (ServContractHeader.Prepaid AND NOT SignningContract) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:510` — `GlAcc.TESTFIELD("Direct Posting");`
- **record_validation** — IF (ServContractHeader.Prepaid AND NOT SignningContract) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:512` — `ServContractHeader.TESTFIELD("Serv. Contract Acc. Gr. Code");`
- **record_lookup** — IF (ServContractHeader.Prepaid AND NOT SignningContract) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:513` — `ServContractAccGr.GET(ServContractHeader."Serv. Contract Acc. Gr. Code");`
- **record_validation** — IF (ServContractHeader.Prepaid AND NOT SignningContract) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:514` — `ServContractAccGr.TESTFIELD("Non-Prepaid Contract Acc.");`
- **record_lookup** — IF (ServContractHeader.Prepaid AND NOT SignningContract) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:515` — `GlAcc.GET(ServContractAccGr."Non-Prepaid Contract Acc.");`
- **record_validation** — IF (ServContractHeader.Prepaid AND NOT SignningContract) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:516` — `GlAcc.TESTFIELD("Direct Posting");`
- **record_filter** — IF (ServiceLedgerEntry.GET(ServiceApplyEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:521` — `ServiceLedgerEntry.SETRANGE("Entry No.",ServiceApplyEntry,ServiceLedgerEntry."Apply Until Entry No.");`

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
  - Evidence: `Codeunit5940.txt:925` — `ServLedgEntry.SETCURRENTKEY(Type,"No.","Entry Type","Moved from Prepaid Acc.","Posting Date",Open);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:926` — `ServLedgEntry.SETRANGE(Type,ServLedgEntry.Type::"Service Contract");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:927` — `ServLedgEntry.SETRANGE("No.",ContractNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:928` — `ServLedgEntry.SETRANGE("Moved from Prepaid Acc.",FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:929` — `ServLedgEntry.SETRANGE(Prepaid,TRUE);`
- **exit** — IF (ServLedgEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:931` — `EXIT(ServLedgEntry."Posting Date");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:933` — `EXIT(0D);`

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
| Table 5934 | INSERT | 1 |
| Table 5934 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1323` — `ServiceRegister.INSERT;`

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
  - Evidence: `Codeunit5940.txt:1300` — `ServiceRegister.RESET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1314` — `SourceCodeSetup.GET;`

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
  - Evidence: `Codeunit5940.txt:1095` — `EXIT;`
- **exit** — IF ((Day1 = 0D) OR (Day2 = 0D)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1097` — `EXIT;`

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
  - Evidence: `Table4.txt:324` — `GLSetup.GET;`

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
| Table 5967 | INSERT | 1 |
| Table 5967 | READ | 2 |
| Table 5967 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5967.txt:62` — `ContractChangeLog.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5967.txt:64` — `ContractChangeLog.SETRANGE("Contract No.",ContractNo);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5967.txt:94` — `ContractChangeLog.INSERT;`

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
| Table 5969 | INSERT | 1 |
| Table 5965 | READ | 1 |
| Table 5969 | READ | 1 |
| Table 5969 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5969.txt:70` — `ContractGainLossEntry.RESET;`
- **record_lookup** — IF (ContractNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5969.txt:78` — `ServContract.GET(ContractType,ContractNo)`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5969.txt:94` — `ContractGainLossEntry.INSERT;`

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
  - Evidence: `Codeunit396.txt:56` — `NoSeries.GET(DefaultNoSeriesCode);`
- **error** — IF (NewNo = '') THEN → IF (NOT NoSeries."Default Nos.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:58-61` — `ERROR(
            Text002 +
            Text003,
            NoSeries.FIELDCAPTION("Default Nos."),NoSeries.TABLECAPTION,NoSeries.Code);`
- **record_lookup** — IF (NewNo = '') THEN → IF (OldNoSeriesCode <> '') THEN → IF (NOT NoSeries.FIND) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:67` — `NoSeries.GET(DefaultNoSeriesCode);`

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
  - Evidence: `Codeunit5700.txt:168` — `EXIT(AccLocation);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:170` — `EXIT(UserLocation);`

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
  - Evidence: `Codeunit5940.txt:1912` — `ServLedgEntry2.SETCURRENTKEY("Service Contract No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1913` — `ServLedgEntry2.SETRANGE("Service Contract No.",ServContractLine."Contract No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1914` — `ServLedgEntry2.SETRANGE("Service Item No. (Serviced)",ServContractLine."Service Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1915` — `ServLedgEntry2.SETRANGE("Entry Type",ServLedgEntry2."Entry Type"::Sale);`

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
  - Evidence: `Codeunit5940.txt:1336-1338` — `ERROR(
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
  - Evidence: `Codeunit5940.txt:1356-1358` — `ERROR(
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
  - Evidence: `Codeunit5940.txt:1700-1705` — `ERROR(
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
  - Evidence: `Codeunit5940.txt:1878` — `ServContractLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1879` — `ServContractLine.SETRANGE("Contract No.",ContractNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1880` — `ServContractLine.SETRANGE("Contract Type",ContractType);`
- **record_filter** — IF (LineNo <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1882` — `ServContractLine.SETRANGE("Line No.",LineNo);`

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
  - Evidence: `Codeunit5940.txt:1733` — `"Exit Point" := ServHeader."Exit Point";`
- **record_lookup** — IF (ServMgtSetup."Contract Inv. Period Text Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1740` — `StdText.GET(ServMgtSetup."Contract Inv. Period Text Code");`
- **error** — IF (ServMgtSetup."Contract Inv. Period Text Code" <> '') THEN → IF (STRLEN(TempServLineDescription) > MAXSTRLEN(Description)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1743-1747` — `ERROR(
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
| Table 5907 | MODIFY | 1 |
| Table 5907 | READ | 1 |
| Table 5907 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (ReturnLedgerEntry <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1988` — `ServLedgEntry.GET(FirstLineEntry);`
- **record_write** — IF (ReturnLedgerEntry <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1990` — `ServLedgEntry.MODIFY;`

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
  - Evidence: `Codeunit5940.txt:1670` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1671` — `EXIT(ServContrHeader."Expiration Date" = CALCDATE('<1Y-1D>',ServContrHeader."Starting Date"));`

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
  - Evidence: `Table330.txt:251` — `EXIT(1);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table330.txt:280` — `EXIT(CurrencyFactor);`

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
| Table 5936 | INSERT | 1 |
| Table 5936 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — IF (NOT GET(ServDocType,ServDocNo,SalesDocType,SalesDocNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5936.txt:43` — `ServDocReg.RESET;`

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
| Table 5970 | INSERT | 1 |
| Table 5971 | INSERT | 1 |
| Table 5964 | READ | 4 |
| Table 5970 | READ | 1 |
| Table 5970 | WRITE | 1 |
| Table 5971 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5970.txt:257` — `FiledServContractHeader.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5970.txt:324` — `FiledServContractHeader.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5970.txt:326` — `ServContractLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5970.txt:327` — `ServContractLine.SETRANGE("Contract Type","Contract Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5970.txt:328` — `ServContractLine.SETRANGE("Contract No.","Contract No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5970.txt:334` — `FiledContractLine.INSERT;`

---

### Codeunit 396.FilterSeries

- Depth: 3
- Call path: Codeunit 5944.AddendumToContract → Codeunit 5940.CreateServHeader → Codeunit 396.InitSeries → Codeunit 396.FilterSeries
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 308 | READ | 2 |
| Table 310 | READ | 8 |
| Table 311 | READ | 1 |
| Table 312 | READ | 1 |
| Table 313 | READ | 1 |
| Table 5769 | READ | 1 |
| Table 5911 | READ | 1 |
| Table 7301 | READ | 3 |
| Table 91 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:137` — `NoSeries.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:154` — `NoSeriesTemp.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:160` — `UserSetup.SETRANGE(UserSetup."User ID",USERID);`
- **record_lookup** — IF (UserSetup.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:163` — `SalesSetup.GET;`
- **record_lookup** — IF (UserSetup.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:164` — `PurchaseSetup.GET;`
- **record_lookup** — IF (UserSetup.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:165` — `ServiceSetup.GET;`
- **record_lookup** — IF (UserSetup.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:166` — `InvtSetup.GET;`
- **record_lookup** — IF (UserSetup.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:168` — `WhseSetup.GET;`
- **record_filter** — IF (UserSetup.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:170` — `NoSeriesRelationship.SETRANGE(Code,NoSeriesCode);`
- **record_filter** — IF (UserSetup.FIND('-')) THEN → CASE (NoSeriesCode) = SalesSetup."Proforma Invoice Nos.",
         SalesSetup."Order Nos.",
         SalesSetup."Quote Nos.",
         SalesSetup."Invoice Nos.",
         SalesSetup."Return Order Nos.",
         SalesSetup."Nota Kredit Nos.",
         SalesSetup."Credit Memo Nos.",
         SalesSetup."Blanket Order Nos." (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:181` — `NoSeriesRelationship.SETRANGE(NoSeriesRelationship."Resp. Center",UserSetup."Sales Resp. Ctr. Filter");`
- **record_filter** — IF (UserSetup.FIND('-')) THEN → CASE (NoSeriesCode) = PurchaseSetup."Order Nos.",
         PurchaseSetup."Quote Nos.",
         PurchaseSetup."Invoice Nos.",
         PurchaseSetup."Blanket Order Nos.",
         PurchaseSetup."Return Order Nos." (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:188` — `NoSeriesRelationship.SETRANGE(NoSeriesRelationship."Resp. Center",UserSetup."Purchase Resp. Ctr. Filter");`
- **record_filter** — IF (UserSetup.FIND('-')) THEN → CASE (NoSeriesCode) = ServiceSetup."Service Order Nos.",
         ServiceSetup."Service Item Nos.",
         ServiceSetup."Loaner Nos.",
         ServiceSetup."Picking Register Nos.",
         ServiceSetup."Service Invoice Nos." (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:195` — `NoSeriesRelationship.SETRANGE(NoSeriesRelationship."Resp. Center",UserSetup."Service Resp. Ctr. Filter");`
- **record_filter** — IF (UserSetup.FIND('-')) THEN → CASE (NoSeriesCode) = InvtSetup."P2B Nos." (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:197` — `NoSeriesRelationship.SETRANGE(NoSeriesRelationship."Resp. Center",UserSetup."P2B Resp. Ctr. Filter");`
- **record_filter** — IF (UserSetup.FIND('-')) THEN → CASE (NoSeriesCode) = WhseSetup."Penerimaan Barang Nos."
          , WhseSetup."Packing List Nos."
          , WhseSetup."STBU Nos." (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:206` — `tWE.RESET;`
- **record_filter** — IF (UserSetup.FIND('-')) THEN → CASE (NoSeriesCode) = WhseSetup."Penerimaan Barang Nos."
          , WhseSetup."Packing List Nos."
          , WhseSetup."STBU Nos." (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:207` — `tWE.SETRANGE("User ID", USERID);`
- **record_filter** — IF (UserSetup.FIND('-')) THEN → CASE (NoSeriesCode) = WhseSetup."Penerimaan Barang Nos."
          , WhseSetup."Packing List Nos."
          , WhseSetup."STBU Nos." (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:214` — `NoSeriesRelationship.SETFILTER(NoSeriesRelationship."Location Code", txtLocationFilter);`

---

### Codeunit 396.GetNextNo

- Depth: 3
- Call path: Codeunit 5944.AddendumToContract → Codeunit 5940.CreateServHeader → Codeunit 396.InitSeries → Codeunit 396.GetNextNo
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:234` — `EXIT(GetNextNo3(NoSeriesCode,SeriesDate,ModifySeries,FALSE));`

---

### Codeunit 396.TestManual

- Depth: 3
- Call path: Codeunit 5944.AddendumToContract → Codeunit 5940.CreateServHeader → Codeunit 396.InitSeries → Codeunit 396.TestManual
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 308 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (DefaultNoSeriesCode <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:44` — `NoSeries.GET(DefaultNoSeriesCode);`
- **error** — IF (DefaultNoSeriesCode <> '') THEN → IF (NOT NoSeries."Manual Nos.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:46-49` — `ERROR(
            Text000 +
            Text001,
            NoSeries.FIELDCAPTION("Manual Nos."),NoSeries.TABLECAPTION,NoSeries.Code);`

---

### Codeunit 408.CheckDimIDComb

- Depth: 3
- Call path: Codeunit 5944.CheckServContract → Codeunit 5940.CopyCheckSCDimToTempSCDim → Codeunit 5940.CheckDimComb → Codeunit 408.CheckDimIDComb
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 480 | READ | 3 |
| Table 360 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:260` — `TempDimBuf1.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:261` — `TempDimBuf1.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:262` — `DimSetEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:263` — `DimSetEntry.SETRANGE("Dimension Set ID",DimSetID);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:271` — `TempDimBuf1.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:274` — `DimSetEntry.RESET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:275` — `EXIT(CheckDimComb);`

---

### Codeunit 408.CheckDimValuePosting

- Depth: 3
- Call path: Codeunit 5944.CheckServContract → Codeunit 5940.CopyCheckSCDimToTempSCDim → Codeunit 5940.CheckDimValuePosting → Codeunit 408.CheckDimValuePosting
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 17

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 352 | READ | 5 |
| Table 480 | READ | 7 |

**Source-level effects by branch**

- **exit** — IF (NOT CheckBlockedDimAndValues(DimSetID)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:286` — `EXIT(FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:287` — `DefaultDim.SETFILTER("Value Posting",'<>%1',DefaultDim."Value Posting"::" ");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:288` — `DimSetEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:289` — `DimSetEntry.SETRANGE("Dimension Set ID",DimSetID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:291-293` — `FOR i := 1 TO ARRAYLEN(TableID) DO BEGIN
        IF (TableID[i] <> 0) AND (No[i] <> '') THEN BEGIN
          DefaultDim.SETRANGE("Table ID",TableID[i]);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:295-296` — `FOR j := 1 TO 2 DO BEGIN
            DefaultDim.SETRANGE("No.",NoFilter[j]);`
- **record_filter** — IF (DefaultDim.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:298-299` — `REPEAT
                DimSetEntry.SETRANGE("Dimension Code",DefaultDim."Dimension Code");`
- **exit** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Code Mandatory" → IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:319` — `EXIT(FALSE);`
- **record_filter** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Code Mandatory" → IF (DefaultDim."Prohibit Dimension Value Code"<>'') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:323` — `DimVal.SETRANGE(DimVal."Dimension Code",DefaultDim."Dimension Code");`
- **record_filter** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Code Mandatory" → IF (DefaultDim."Prohibit Dimension Value Code"<>'') THEN → IF (DimSetEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:325` — `DimVal.SETFILTER(DimVal.Code,DefaultDim."Prohibit Dimension Value Code");`
- **record_filter** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Code Mandatory" → IF (DefaultDim."Prohibit Dimension Value Code"<>'') THEN → IF (DimSetEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:327` — `DimVal.SETRANGE(DimVal.Code,DimSetEntry."Dimension Value Code");`
- **exit** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Code Mandatory" → IF (DefaultDim."Prohibit Dimension Value Code"<>'') THEN → IF (DimSetEntry.FINDFIRST) THEN → IF (DimVal.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:332` — `EXIT(FALSE);`
- **exit** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Same Code" → IF (DefaultDim."Dimension Value Code" <> '') THEN → IF (NOT DimSetEntry.FINDFIRST OR
                           (DefaultDim."Dimension Value Code" <> DimSetEntry."Dimension Value Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:362` — `EXIT(FALSE);`
- **exit** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Same Code" → IF (DefaultDim."Dimension Value Code" <> '') ELSE → IF (DimSetEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:379` — `EXIT(FALSE);`
- **exit** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"No Code" → IF (DimSetEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:399` — `EXIT(FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:407` — `DimSetEntry.RESET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:408` — `EXIT(TRUE);`

---

### Codeunit 408.GetDimCombErr

- Depth: 3
- Call path: Codeunit 5944.CheckServContract → Codeunit 5940.CopyCheckSCDimToTempSCDim → Codeunit 5940.CheckDimComb → Codeunit 408.GetDimCombErr
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:551` — `EXIT(DimCombErr);`

---

### Codeunit 408.GetDimValuePostingErr

- Depth: 3
- Call path: Codeunit 5944.CheckServContract → Codeunit 5940.CopyCheckSCDimToTempSCDim → Codeunit 5940.CheckDimValuePosting → Codeunit 408.GetDimValuePostingErr
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1011` — `EXIT(DimValuePostingErr);`

---

### Codeunit 408.TypeToTableID5

- Depth: 3
- Call path: Codeunit 5944.AddendumToContract → Codeunit 5940.CreateServLine → Codeunit 5940.ServLedgEntryToServiceLine → Codeunit 408.TypeToTableID5
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 15 | REF | 1 |
| Table 156 | REF | 1 |
| Table 27 | REF | 1 |
| Table 5905 | REF | 1 |

**Source-level effects by branch**

- **exit** — CASE (Type) = Type::" " (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:721` — `EXIT(0);`
- **exit** — CASE (Type) = Type::Item (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:723` — `EXIT(DATABASE::Item);`
- **exit** — CASE (Type) = Type::Resource (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:725` — `EXIT(DATABASE::Resource);`
- **exit** — CASE (Type) = Type::Cost (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:727` — `EXIT(DATABASE::"Service Cost");`
- **exit** — CASE (Type) = Type::"G/L Account" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:729` — `EXIT(DATABASE::"G/L Account");`

---

### Codeunit 5700.GetPurchasesFilter

- Depth: 3
- Call path: Codeunit 5944.AddendumToContract → Codeunit 5940.CreateServHeader → Codeunit 5700.GetLocation → Codeunit 5700.GetPurchasesFilter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:44` — `EXIT(GetPurchasesFilter2(USERID));`

---

### Codeunit 5700.GetSalesFilter

- Depth: 3
- Call path: Codeunit 5944.AddendumToContract → Codeunit 5940.CreateServHeader → Codeunit 5700.GetLocation → Codeunit 5700.GetSalesFilter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:39` — `EXIT(GetSalesFilter2(USERID));`

---

### Codeunit 5700.GetServiceFilter

- Depth: 3
- Call path: Codeunit 5944.AddendumToContract → Codeunit 5940.CreateServHeader → Codeunit 5700.GetLocation → Codeunit 5700.GetServiceFilter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:49` — `EXIT(GetServiceFilter2(USERID));`

---

### Codeunit 5940.AmountToFCY

- Depth: 3
- Call path: Codeunit 5944.AddendumToContract → Codeunit 5940.CreateServLine → Codeunit 5940.ServLedgEntryToServiceLine → Codeunit 5940.AmountToFCY
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 4 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1655` — `Currency.GET(ServHeader3."Currency Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1656` — `Currency.TESTFIELD("Unit-Amount Rounding Precision");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1657-1662` — `EXIT(
        ROUND(
          CurrExchRate.ExchangeAmtLCYToFCY(
            ServHeader3."Posting Date",ServHeader3."Currency Code",
            AmountLCY,ServHeader3."Currency Factor"),
          Currency."Unit-Amount Rounding Precision"));`

---

### Codeunit 5940.CreateServLineWithDesc

- Depth: 3
- Call path: Codeunit 5944.AddendumToContract → Codeunit 5940.CreateDetailedServLine → Codeunit 5940.CreateServLinesDesc → Codeunit 5940.CreateServLineWithDesc
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5902 | INSERT | 1 |
| Table 5902 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5940.txt:1980` — `ServLine.INSERT;`

---

### Table 18.CustBlockedErrorMessage

- Depth: 3
- Call path: Codeunit 5944.AddendumToContract → Codeunit 5940.CreateServHeader → Table 18.CheckBlockedCustOnDocs → Table 18.CustBlockedErrorMessage
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table18.txt:1489` — `ERROR(Text006,Action,Cust2."No.",Cust2.Blocked);`

---

### Table 330.FindCurrency

- Depth: 3
- Call path: Codeunit 5944.AddendumToContract → Codeunit 5940.CreateServHeader → Table 330.ExchangeRate → Table 330.FindCurrency
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 396.GetNextNo3

- Depth: 4
- Call path: Codeunit 5944.AddendumToContract → Codeunit 5940.CreateServHeader → Codeunit 396.InitSeries → Codeunit 396.GetNextNo → Codeunit 396.GetNextNo3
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

### Codeunit 408.CheckBlockedDimAndValues

- Depth: 4
- Call path: Codeunit 5944.CheckServContract → Codeunit 5940.CopyCheckSCDimToTempSCDim → Codeunit 5940.CheckDimValuePosting → Codeunit 408.CheckDimValuePosting → Codeunit 408.CheckBlockedDimAndValues
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 480 | READ | 3 |

**Source-level effects by branch**

- **exit** — IF (DimSetID = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1120` — `EXIT(TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1121` — `DimSetEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1122` — `DimSetEntry.SETRANGE("Dimension Set ID",DimSetID);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1129` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1132` — `EXIT(TRUE);`

---

### Codeunit 408.CheckDimComb

- Depth: 4
- Call path: Codeunit 5944.CheckServContract → Codeunit 5940.CopyCheckSCDimToTempSCDim → Codeunit 5940.CheckDimComb → Codeunit 408.CheckDimIDComb → Codeunit 408.CheckDimComb
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 19

**Source-level effects by branch**

- **exit** — IF (TempDimCombEmpty) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:447` — `EXIT(TRUE);`
- **exit** — IF (NOT TempDimBuf1.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:450` — `EXIT(TRUE);`
- **record_filter** — IF (NOT FilterTooLong) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:463` — `DimComb.SETFILTER("Dimension 1 Code",DimFilter);`
- **record_filter** — IF (NOT FilterTooLong) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:464` — `DimComb.SETFILTER("Dimension 2 Code",DimFilter);`
- **exit** — IF (NOT FilterTooLong) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:469` — `EXIT(FALSE);`
- **record_filter** — IF (NOT FilterTooLong) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:471` — `TempDimBuf1.SETRANGE("Dimension Code",DimComb."Dimension 1 Code");`
- **record_lookup** — IF (NOT FilterTooLong) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:472` — `TempDimBuf1.FINDFIRST;`
- **record_filter** — IF (NOT FilterTooLong) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:475` — `TempDimBuf1.SETRANGE("Dimension Code",DimComb."Dimension 2 Code");`
- **record_lookup** — IF (NOT FilterTooLong) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:476` — `TempDimBuf1.FINDFIRST;`
- **exit** — IF (NOT FilterTooLong) ELSE → IF (NOT
                 CheckDimValueComb(
                   TempDimBuf1."Dimension Code",TempDimBuf1."Dimension Value Code",
                   CurrentDimCode,CurrentDimValCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:482` — `EXIT(FALSE);`
- **exit** — IF (NOT FilterTooLong) ELSE → IF (NOT
                 CheckDimValueComb(
                   CurrentDimCode,CurrentDimValCode,
                   TempDimBuf1."Dimension Code",TempDimBuf1."Dimension Value Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:488` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:491` — `EXIT(TRUE);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:497` — `TempDimBuf1.DELETE;`
- **record_lookup** — IF (TempDimBuf1.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:499-506` — `REPEAT
            IF CurrentDimCode > TempDimBuf1."Dimension Code" THEN BEGIN
              IF DimComb.GET(TempDimBuf1."Dimension Code",CurrentDimCode) THEN BEGIN
                IF DimComb."Combination Restriction" = DimComb."Combination Restriction"::Blocked THEN BEGIN
                  DimCombErr :=
                    STRSUBSTNO(
                      Text000,
                      TempDimBuf1."Dimension Code",CurrentDimCode);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:507` — `EXIT(FALSE);`
- **exit** — IF (NOT
                   CheckDimValueComb(
                     TempDimBuf1."Dimension Code",TempDimBuf1."Dimension Value Code",
                     CurrentDimCode,CurrentDimValCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:514` — `EXIT(FALSE);`
- **exit** — IF (DimComb.GET(CurrentDimCode,TempDimBuf1."Dimension Code")) THEN → IF (DimComb."Combination Restriction" = DimComb."Combination Restriction"::Blocked) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:523` — `EXIT(FALSE);`
- **exit** — IF (DimComb.GET(CurrentDimCode,TempDimBuf1."Dimension Code")) THEN → IF (NOT
                   CheckDimValueComb(
                     CurrentDimCode,CurrentDimValCode,TempDimBuf1."Dimension Code",
                     TempDimBuf1."Dimension Value Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:530` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:535` — `EXIT(TRUE);`

---

### Codeunit 5700.GetPurchasesFilter2

- Depth: 4
- Call path: Codeunit 5944.AddendumToContract → Codeunit 5940.CreateServHeader → Codeunit 5700.GetLocation → Codeunit 5700.GetPurchasesFilter → Codeunit 5700.GetPurchasesFilter2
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

- **record_lookup** — IF (NOT HasGotPurchUserSetup) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:69` — `CompanyInfo.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:77` — `EXIT(PurchUserRespCenter);`

---

### Codeunit 5700.GetSalesFilter2

- Depth: 4
- Call path: Codeunit 5944.AddendumToContract → Codeunit 5940.CreateServHeader → Codeunit 5700.GetLocation → Codeunit 5700.GetSalesFilter → Codeunit 5700.GetSalesFilter2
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

### Codeunit 5700.GetServiceFilter2

- Depth: 4
- Call path: Codeunit 5944.AddendumToContract → Codeunit 5940.CreateServHeader → Codeunit 5700.GetLocation → Codeunit 5700.GetServiceFilter → Codeunit 5700.GetServiceFilter2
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

- **record_lookup** — IF (NOT HasGotServUserSetup) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:83` — `CompanyInfo.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:91` — `EXIT(ServUserRespCenter);`

---

### Table 330.ExchangeAmtLCYToFCY

- Depth: 4
- Call path: Codeunit 5944.AddendumToContract → Codeunit 5940.CreateServLine → Codeunit 5940.ServLedgEntryToServiceLine → Codeunit 5940.AmountToFCY → Table 330.ExchangeAmtLCYToFCY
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

### Table 377.TranslateObject

- Depth: 4
- Call path: Codeunit 5944.CheckServContract → Codeunit 5940.CopyCheckSCDimToTempSCDim → Codeunit 5940.CheckDimValuePosting → Codeunit 408.CheckDimValuePosting → Table 377.TranslateObject
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (Object.GET(ObjectType,ObjectID)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table377.txt:56` — `EXIT(Object."Object Caption");`

---

### Table 5902.GetNextLineNo

- Depth: 4
- Call path: Codeunit 5944.AddendumToContract → Codeunit 5940.CreateDetailedServLine → Codeunit 5940.CreateServLinesDesc → Codeunit 5940.CreateServLineWithDesc → Table 5902.GetNextLineNo
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5902 | READ | 8 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5902.txt:4244` — `ServiceLine.SETRANGE("Document Type","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5902.txt:4245` — `ServiceLine.SETRANGE("Document No.","Document No.");`
- **record_lookup** — IF (ServiceLine.FIND('+')) THEN → IF (NOT ServiceLine.GET(ServiceLineSource."Document Type",ServiceLineSource."Document No.",ServiceLineSource."Line No.")) ELSE → IF (BelowxRec) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5902.txt:4252` — `ServiceLine.FINDLAST;`
- **exit** — IF (ServiceLine.GET("Document Type","Document No.",NextLineNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5902.txt:4271` — `EXIT(0);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5902.txt:4272` — `EXIT(NextLineNo);`

---

### Codeunit 396.IncrementNoText

- Depth: 5
- Call path: Codeunit 5944.AddendumToContract → Codeunit 5940.CreateServHeader → Codeunit 396.InitSeries → Codeunit 396.GetNextNo → Codeunit 396.GetNextNo3 → Codeunit 396.IncrementNoText
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 396.SetNoSeriesLineFilter

- Depth: 5
- Call path: Codeunit 5944.AddendumToContract → Codeunit 5940.CreateServHeader → Codeunit 396.InitSeries → Codeunit 396.GetNextNo → Codeunit 396.GetNextNo3 → Codeunit 396.SetNoSeriesLineFilter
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

### Codeunit 408.CheckDim

- Depth: 5
- Call path: Codeunit 5944.CheckServContract → Codeunit 5940.CopyCheckSCDimToTempSCDim → Codeunit 5940.CheckDimValuePosting → Codeunit 408.CheckDimValuePosting → Codeunit 408.CheckBlockedDimAndValues → Codeunit 408.CheckDim
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (Dim.GET(DimCode)) THEN → IF (Dim.Blocked) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1074` — `EXIT(FALSE);`
- **exit** — IF (Dim.GET(DimCode)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1079` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1081` — `EXIT(TRUE);`

---

### Codeunit 408.CheckDimValue

- Depth: 5
- Call path: Codeunit 5944.CheckServContract → Codeunit 5940.CopyCheckSCDimToTempSCDim → Codeunit 5940.CheckDimValuePosting → Codeunit 408.CheckDimValuePosting → Codeunit 408.CheckBlockedDimAndValues → Codeunit 408.CheckDimValue
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **exit** — IF ((DimCode <> '') AND (DimValCode <> '')) THEN → IF (DimVal.GET(DimCode,DimValCode)) THEN → IF (DimVal.Blocked) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1094` — `EXIT(FALSE);`
- **exit** — IF ((DimCode <> '') AND (DimValCode <> '')) THEN → IF (DimVal.GET(DimCode,DimValCode)) THEN → IF (NOT (DimVal."Dimension Value Type" IN
                  [DimVal."Dimension Value Type"::Standard,
                   DimVal."Dimension Value Type"::"Begin-Total"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1103` — `EXIT(FALSE);`
- **exit** — IF ((DimCode <> '') AND (DimValCode <> '')) THEN → IF (DimVal.GET(DimCode,DimValCode)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1109` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1112` — `EXIT(TRUE);`

---

### Codeunit 408.CheckDimValueComb

- Depth: 5
- Call path: Codeunit 5944.CheckServContract → Codeunit 5940.CopyCheckSCDimToTempSCDim → Codeunit 5940.CheckDimComb → Codeunit 408.CheckDimIDComb → Codeunit 408.CheckDimComb → Codeunit 408.CheckDimValueComb
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 351 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (DimValComb.GET(Dim1,Dim1Value,Dim2,Dim2Value)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:544` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:546` — `EXIT(TRUE);`

---

## 4. Condition-to-data lineage

### Codeunit 5944.AddendumToContract

IF condition: NOT HideDialog
- Source: Codeunit5944.txt:404
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HideDialog
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromServContractHeader."Invoice Period" = FromServContractHeader."Invoice Period"::None) OR          (FromServContractHeader."Next Invoice Date" = 0D)
- Source: Codeunit5944.txt:407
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
- Source: Codeunit5944.txt:417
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
- Source: Codeunit5944.txt:432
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
- Source: Codeunit5944.txt:437
- Table field references:
  - ServContractLine -> Table 5964 (Service Contract Line).Next Planned Service Date [Field 15, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HideDialog) = True -> IF ((FromServContractHeader."Invoice Period" = FromServContractHeader."Invoice Period"::None) OR       …) = True -> IF (FromServContractHeader.Prepaid) = True -> IF (ServContractLine.FINDSET) = True
    - StartingDate := WORKDATE (source line 431)
      - Upstream WORKDATE has no tracked assignment on this path
    - Unresolved incoming values: ServContractLine."Next Planned Service Date"
  - Incoming path 2: IF (NOT HideDialog) = False -> IF ((FromServContractHeader."Invoice Period" = FromServContractHeader."Invoice Period"::None) OR       …) = True -> IF (FromServContractHeader.Prepaid) = True -> IF (ServContractLine.FINDSET) = True
    - StartingDate := WORKDATE (source line 431)
      - Upstream WORKDATE has no tracked assignment on this path
    - Unresolved incoming values: ServContractLine."Next Planned Service Date"
  - Incoming path 3: IF (NOT HideDialog) = True -> IF ((FromServContractHeader."Invoice Period" = FromServContractHeader."Invoice Period"::None) OR       …) = False -> IF (FromServContractHeader.Prepaid) = True -> IF (ServContractLine.FINDSET) = True
    - StartingDate := WORKDATE (source line 431)
      - Upstream WORKDATE has no tracked assignment on this path
    - Unresolved incoming values: ServContractLine."Next Planned Service Date"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT HideDialog
- Source: Codeunit5944.txt:444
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
- Source: Codeunit5944.txt:450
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
- Source: Codeunit5944.txt:451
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
- Source: Codeunit5944.txt:472
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromServContractHeader.Prepaid) = True -> IF (ServContractLine.FINDSET) = True -> IF ((ServContractLine."Next Planned Service Date" <> 0D) AND              (ServContractLine."Next Plann…) = True -> IF (NOT HideDialog) = True -> IF (ServContractLine.FINDFIRST) = True -> IF (NOT              CONFIRM(                Text022,                TRUE,                ServContractL…) = True
    - TempDate := FromServContractHeader."Next Invoice Period Start" (source line 471)
      - Upstream FromServContractHeader."Next Invoice Period Start" has no tracked assignment on this path
    - Unresolved incoming values: StartingDate
  - Incoming path 2: IF (FromServContractHeader.Prepaid) = True -> IF (ServContractLine.FINDSET) = True -> IF ((ServContractLine."Next Planned Service Date" <> 0D) AND              (ServContractLine."Next Plann…) = True -> IF (NOT HideDialog) = True -> IF (ServContractLine.FINDFIRST) = True -> IF (NOT              CONFIRM(                Text022,                TRUE,                ServContractL…) = True
    - TempDate := FromServContractHeader."Next Invoice Period Start" (source line 471)
      - Upstream FromServContractHeader."Next Invoice Period Start" has no tracked assignment on this path
    - Unresolved incoming values: StartingDate
  - Incoming path 3: IF (FromServContractHeader.Prepaid) = True -> IF (ServContractLine.FINDSET) = True -> IF ((ServContractLine."Next Planned Service Date" <> 0D) AND              (ServContractLine."Next Plann…) = True -> IF (NOT HideDialog) = True -> IF (ServContractLine.FINDFIRST) = True -> IF (NOT              CONFIRM(                Text022,                TRUE,                ServContractL…) = True
    - TempDate := FromServContractHeader."Next Invoice Period Start" (source line 471)
      - Upstream FromServContractHeader."Next Invoice Period Start" has no tracked assignment on this path
    - Unresolved incoming values: StartingDate
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: StartingDate > CALCDATE('<CM>',TempDate)
- Source: Codeunit5944.txt:475
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractLine.FINDSET) = True -> IF ((ServContractLine."Next Planned Service Date" <> 0D) AND              (ServContractLine."Next Plann…) = True -> IF (NOT HideDialog) = True -> IF (ServContractLine.FINDFIRST) = True -> IF (NOT              CONFIRM(                Text022,                TRUE,                ServContractL…) = True -> IF (StartingDate < TempDate) = False
    - TempDate := FromServContractHeader."Next Invoice Period Start" (source line 471)
      - Upstream FromServContractHeader."Next Invoice Period Start" has no tracked assignment on this path
    - Unresolved incoming values: StartingDate
  - Incoming path 2: IF (ServContractLine.FINDSET) = True -> IF ((ServContractLine."Next Planned Service Date" <> 0D) AND              (ServContractLine."Next Plann…) = True -> IF (NOT HideDialog) = True -> IF (ServContractLine.FINDFIRST) = True -> IF (NOT              CONFIRM(                Text022,                TRUE,                ServContractL…) = True -> IF (StartingDate < TempDate) = False
    - TempDate := FromServContractHeader."Next Invoice Period Start" (source line 471)
      - Upstream FromServContractHeader."Next Invoice Period Start" has no tracked assignment on this path
    - Unresolved incoming values: StartingDate
  - Incoming path 3: IF (ServContractLine.FINDSET) = True -> IF ((ServContractLine."Next Planned Service Date" <> 0D) AND              (ServContractLine."Next Plann…) = True -> IF (NOT HideDialog) = True -> IF (ServContractLine.FINDFIRST) = True -> IF (NOT              CONFIRM(                Text022,                TRUE,                ServContractL…) = True -> IF (StartingDate < TempDate) = False
    - TempDate := FromServContractHeader."Next Invoice Period Start" (source line 471)
      - Upstream FromServContractHeader."Next Invoice Period Start" has no tracked assignment on this path
    - Unresolved incoming values: StartingDate
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromServContractHeader.Prepaid AND          (StartingDate = FromServContractHeader."Next Invoice Date")
- Source: Codeunit5944.txt:483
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
- Source: Codeunit5944.txt:490
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (FromServContractHeader.Prepaid AND          (StartingDate = FromServContractHeader."Next Invoice Da…) = True -> CASE 
    - GoOut := TRUE (source line 486)
  - Incoming path 2: CASE  -> IF (FromServContractHeader.Prepaid AND          (StartingDate = FromServContractHeader."Next Invoice Da…) = True -> CASE 
    - GoOut := TRUE (source line 486)
  - Incoming path 3: CASE  -> IF (FromServContractHeader.Prepaid AND          (StartingDate = FromServContractHeader."Next Invoice Da…) = True -> CASE 
    - GoOut := TRUE (source line 486)
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromServContractHeader.Prepaid AND InvoicePrepaid
- Source: Codeunit5944.txt:496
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
- Source: Codeunit5944.txt:498
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (FromServContractHeader.Prepaid AND          (StartingDate = FromServContractHeader."Next Invoice Da…) = True -> CASE  -> IF (NOT GoOut) = True -> CASE  -> IF (FromServContractHeader.Prepaid AND InvoicePrepaid) = True
    - FirstPrepaidPostingDate := ServContractMgt.FindFirstPrepaidTransaction(FromServContractHeader."Contract No.") (source line 497)
      - Upstream FromServContractHeader."Contract No." has no tracked assignment on this path
  - Incoming path 2: CASE  -> IF (FromServContractHeader.Prepaid AND          (StartingDate = FromServContractHeader."Next Invoice Da…) = True -> CASE  -> IF (NOT GoOut) = True -> CASE  -> IF (FromServContractHeader.Prepaid AND InvoicePrepaid) = True
    - FirstPrepaidPostingDate := ServContractMgt.FindFirstPrepaidTransaction(FromServContractHeader."Contract No.") (source line 497)
      - Upstream FromServContractHeader."Contract No." has no tracked assignment on this path
  - Incoming path 3: CASE  -> IF (FromServContractHeader.Prepaid AND          (StartingDate = FromServContractHeader."Next Invoice Da…) = True -> CASE  -> IF (NOT GoOut) = True -> CASE  -> IF (FromServContractHeader.Prepaid AND InvoicePrepaid) = True
    - FirstPrepaidPostingDate := ServContractMgt.FindFirstPrepaidTransaction(FromServContractHeader."Contract No.") (source line 497)
      - Upstream FromServContractHeader."Contract No." has no tracked assignment on this path
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: StartingDate < FromServContractHeader."Next Invoice Date"
- Source: Codeunit5944.txt:499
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
- Source: Codeunit5944.txt:503
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LastPrepaidPostingDate = CALCDATE('<CM>',InvoiceFrom)
- Source: Codeunit5944.txt:507
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (FromServContractHeader.Prepaid AND InvoicePrepaid) = True -> IF (FirstPrepaidPostingDate <> 0D) = True -> IF (StartingDate < FromServContractHeader."Next Invoice Date") = False -> CASE  -> CASE TRUE IN (InvoiceFrom > FirstPrepaidPostingDate)
    - LastPrepaidPostingDate := FromServContractHeader."Next Invoice Period End" (source line 502)
      - Upstream FromServContractHeader."Next Invoice Period End" has no tracked assignment on this path
    - Unresolved incoming values: InvoiceFrom
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InvoiceFrom > LastPrepaidPostingDate
- Source: Codeunit5944.txt:512
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromServContractHeader.Prepaid AND InvoicePrepaid) = True -> IF (FirstPrepaidPostingDate <> 0D) = True -> IF (StartingDate < FromServContractHeader."Next Invoice Date") = False -> CASE  -> CASE TRUE IN (InvoiceFrom > FirstPrepaidPostingDate) -> IF (LastPrepaidPostingDate = CALCDATE('<CM>',InvoiceFrom)) = False
    - Unresolved incoming values: InvoiceFrom, LastPrepaidPostingDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InvoiceFrom > FromServContractHeader."Next Invoice Period Start"
- Source: Codeunit5944.txt:518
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
- Source: Codeunit5944.txt:520
- Table field references:
  - FromServContractHeader -> Table 5965 (Service Contract Header).Next Invoice Period End [Field 99, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (NOT GoOut) = True -> CASE  -> IF (FromServContractHeader.Prepaid AND InvoicePrepaid) = True -> IF (FirstPrepaidPostingDate <> 0D) = False -> IF (InvoiceFrom > FromServContractHeader."Next Invoice Period Start") = True
    - FirstPrepaidPostingDate := CALCDATE('<CM>',InvoiceFrom) + 1 (source line 519)
      - Upstream InvoiceFrom has no tracked assignment on this path
    - Unresolved incoming values: FromServContractHeader."Next Invoice Period End"
  - Incoming path 2: CASE  -> IF (NOT GoOut) = True -> CASE  -> IF (FromServContractHeader.Prepaid AND InvoicePrepaid) = True -> IF (FirstPrepaidPostingDate <> 0D) = False -> IF (InvoiceFrom > FromServContractHeader."Next Invoice Period Start") = True
    - FirstPrepaidPostingDate := CALCDATE('<CM>',InvoiceFrom) + 1 (source line 519)
      - Upstream InvoiceFrom has no tracked assignment on this path
    - Unresolved incoming values: FromServContractHeader."Next Invoice Period End"
  - Incoming path 3: CASE  -> IF (NOT GoOut) = True -> CASE  -> IF (FromServContractHeader.Prepaid AND InvoicePrepaid) = True -> IF (FirstPrepaidPostingDate <> 0D) = False -> IF (InvoiceFrom > FromServContractHeader."Next Invoice Period Start") = True
    - FirstPrepaidPostingDate := CALCDATE('<CM>',InvoiceFrom) + 1 (source line 519)
      - Upstream InvoiceFrom has no tracked assignment on this path
    - Unresolved incoming values: FromServContractHeader."Next Invoice Period End"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT GoOut
- Source: Codeunit5944.txt:528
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
- Source: Codeunit5944.txt:529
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
- Source: Codeunit5944.txt:532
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
- Source: Codeunit5944.txt:535
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (NOT GoOut) = True -> IF (HideDialog) = False -> IF (InvoicePrepaid AND (LastPrepaidPostingDate <> 0D)) = True -> CASE 
    - TempDate := LastPrepaidPostingDate (source line 534)
      - Upstream LastPrepaidPostingDate has no tracked assignment on this path
    - Unresolved incoming values: Text015, StartingDate
  - Incoming path 2: CASE  -> CASE  -> IF (NOT GoOut) = True -> IF (HideDialog) = False -> IF (InvoicePrepaid AND (LastPrepaidPostingDate <> 0D)) = True -> CASE 
    - TempDate := LastPrepaidPostingDate (source line 534)
      - Upstream LastPrepaidPostingDate has no tracked assignment on this path
    - Unresolved incoming values: Text015, StartingDate
  - Incoming path 3: CASE  -> CASE  -> IF (NOT GoOut) = True -> IF (HideDialog) = False -> IF (InvoicePrepaid AND (LastPrepaidPostingDate <> 0D)) = True -> CASE 
    - TempDate := LastPrepaidPostingDate (source line 534)
      - Upstream LastPrepaidPostingDate has no tracked assignment on this path
    - Unresolved incoming values: Text015, StartingDate
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromServContractHeader.Prepaid AND InvoicePrepaid
- Source: Codeunit5944.txt:544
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
- Source: Codeunit5944.txt:545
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
- Source: Codeunit5944.txt:549
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (FromServContractHeader.Prepaid AND InvoicePrepaid) = True -> IF (InvoiceFrom = ServContractMgt.FindFirstPrepaidTransaction(FromServContractHeader."Contract No.")) = True -> CASE  -> CASE 
    - InvoiceNow := FALSE (source line 547)
  - Incoming path 2: CASE  -> CASE  -> IF (FromServContractHeader.Prepaid AND InvoicePrepaid) = True -> IF (InvoiceFrom = ServContractMgt.FindFirstPrepaidTransaction(FromServContractHeader."Contract No.")) = True -> CASE  -> CASE 
    - InvoiceNow := FALSE (source line 547)
  - Incoming path 3: CASE  -> CASE  -> IF (FromServContractHeader.Prepaid AND InvoicePrepaid) = True -> IF (InvoiceFrom = ServContractMgt.FindFirstPrepaidTransaction(FromServContractHeader."Contract No.")) = True -> CASE  -> CASE 
    - InvoiceNow := FALSE (source line 547)
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractLine.FINDSET
- Source: Codeunit5944.txt:556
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
- Source: Codeunit5944.txt:564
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
- Source: Codeunit5944.txt:579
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
- Source: Codeunit5944.txt:582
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
- Source: Codeunit5944.txt:584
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
- Source: Codeunit5944.txt:595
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
- Source: Codeunit5944.txt:599
- Table field references:
  - ServContractLine -> Table 5964 (Service Contract Line).Contract Expiration Date [Field 20, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> CASE 
    - InvoiceTo := LastPrepaidPostingDate (source line 598)
      - Upstream LastPrepaidPostingDate has no tracked assignment on this path
    - Unresolved incoming values: ServContractLine."Contract Expiration Date"
  - Incoming path 2: CASE  -> CASE  -> CASE 
    - InvoiceTo := LastPrepaidPostingDate (source line 598)
      - Upstream LastPrepaidPostingDate has no tracked assignment on this path
    - Unresolved incoming values: ServContractLine."Contract Expiration Date"
  - Incoming path 3: CASE  -> CASE  -> CASE 
    - InvoiceTo := LastPrepaidPostingDate (source line 598)
      - Upstream LastPrepaidPostingDate has no tracked assignment on this path
    - Unresolved incoming values: ServContractLine."Contract Expiration Date"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromServContractHeader."Expiration Date" <> 0D) AND                (FromServContractHeader."Expiration Date" < InvoiceTo)
- Source: Codeunit5944.txt:603
- Table field references:
  - FromServContractHeader -> Table 5965 (Service Contract Header).Expiration Date [Field 36, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> CASE  -> IF ((ServContractLine."Contract Expiration Date" <> 0D) AND                (ServContractLine."Contract …) = True -> CASE 
    - InvoiceTo := ServContractLine."Contract Expiration Date" (source line 602)
      - Upstream ServContractLine."Contract Expiration Date" has no tracked assignment on this path
    - Unresolved incoming values: FromServContractHeader."Expiration Date"
  - Incoming path 2: CASE  -> CASE  -> CASE 
    - InvoiceTo := ServContractLine."Contract Expiration Date" (source line 602)
      - Upstream ServContractLine."Contract Expiration Date" has no tracked assignment on this path
    - Unresolved incoming values: FromServContractHeader."Expiration Date"
  - Incoming path 3: CASE  -> CASE  -> CASE  -> CASE 
    - InvoiceTo := ServContractLine."Contract Expiration Date" (source line 602)
      - Upstream ServContractLine."Contract Expiration Date" has no tracked assignment on this path
    - Unresolved incoming values: FromServContractHeader."Expiration Date"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractLine."Starting Date" > InvoiceFrom
- Source: Codeunit5944.txt:607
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
- Source: Codeunit5944.txt:616
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> CASE  -> CASE  -> CASE 
    - RemainingAmt := RemainingAmt +               ROUND(                 ServContractLine."Line Amount" / 12 * NoOfMonthsAndMParts,Currency."Amount Rounding Precision") (source line 611)
      - Depends on RemainingAmt assigned RemainingAmt +               ROUND(                 ServContractLine."Line Amount" / 12 * NoOfMonthsAndMParts,Currency."Amount Rounding Precision") at line 611
      - Upstream ServContractLine."Line Amount" has no tracked assignment on this path
  - Incoming path 2: CASE  -> CASE  -> CASE  -> CASE 
    - RemainingAmt := RemainingAmt +               ROUND(                 ServContractLine."Line Amount" / 12 * NoOfMonthsAndMParts,Currency."Amount Rounding Precision") (source line 611)
      - Depends on RemainingAmt assigned RemainingAmt +               ROUND(                 ServContractLine."Line Amount" / 12 * NoOfMonthsAndMParts,Currency."Amount Rounding Precision") at line 611
      - Upstream ServContractLine."Line Amount" has no tracked assignment on this path
  - Incoming path 3: CASE  -> CASE  -> CASE  -> CASE  -> CASE 
    - RemainingAmt := RemainingAmt +               ROUND(                 ServContractLine."Line Amount" / 12 * NoOfMonthsAndMParts,Currency."Amount Rounding Precision") (source line 611)
      - Depends on RemainingAmt assigned RemainingAmt +               ROUND(                 ServContractLine."Line Amount" / 12 * NoOfMonthsAndMParts,Currency."Amount Rounding Precision") at line 611
      - Upstream ServContractLine."Line Amount" has no tracked assignment on this path
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromServContractHeader."Contract Lines on Invoice"
- Source: Codeunit5944.txt:618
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
- Source: Codeunit5944.txt:623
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
- Source: Codeunit5944.txt:672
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
- Source: Codeunit5944.txt:819
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Status [Field 5, Option]
- Option member: Status::Signed - resolved; allowed values: [, Signed, Canceled]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServContractHeader.Status
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractHeader.Status = ServContractHeader.Status::Canceled
- Source: Codeunit5944.txt:821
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
- Source: Codeunit5944.txt:827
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
- Source: Codeunit5944.txt:831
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
- Source: Codeunit5944.txt:838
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
- Source: Codeunit5944.txt:848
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
- Source: Codeunit5944.txt:858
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
- Source: Codeunit5944.txt:863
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
- Source: Codeunit5944.txt:868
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
- Source: Codeunit5944.txt:873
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
- Source: Codeunit5944.txt:879
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Invoice Period [Field 32, Option]
- Option member: Invoice Period::None - resolved; allowed values: Month, Two Months, Quarter, Half Year, Year, None, Day
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServContractHeader."Invoice Period"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractHeader.Prepaid
- Source: Codeunit5944.txt:880
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Prepaid [Field 45, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" <> ServContractHeader."Invoice Period"::None) = True
    - Unresolved incoming values: ServContractHeader.Prepaid
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CALCDATE('<-CM>',ServContractHeader."Next Invoice Date") <> ServContractHeader."Next Invoice Date"
- Source: Codeunit5944.txt:881
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Next Invoice Date [Field 34, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" <> ServContractHeader."Invoice Period"::None) = True -> IF (ServContractHeader.Prepaid) = True
    - Unresolved incoming values: ServContractHeader."Next Invoice Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CALCDATE('<CM>',ServContractHeader."Next Invoice Date") <> ServContractHeader."Next Invoice Date"
- Source: Codeunit5944.txt:886
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Next Invoice Date [Field 34, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" <> ServContractHeader."Invoice Period"::None) = True -> IF (ServContractHeader.Prepaid) = False
    - Unresolved incoming values: ServContractHeader."Next Invoice Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT HideDialog
- Source: Codeunit5944.txt:888
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" <> ServContractHeader."Invoice Period"::None) = True -> IF (ServContractHeader.Prepaid) = False -> IF (CALCDATE('<CM>',ServContractHeader."Next Invoice Date") <> ServContractHeader."Next Invoice Date") = True
    - Unresolved incoming values: HideDialog
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CONFIRM(                    STRSUBSTNO(                      Text005,                      ServContractHeader.FIELDCAPTION("Next Invoice Date")))
- Source: Codeunit5944.txt:889
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" <> ServContractHeader."Invoice Period"::None) = True -> IF (ServContractHeader.Prepaid) = False -> IF (CALCDATE('<CM>',ServContractHeader."Next Invoice Date") <> ServContractHeader."Next Invoice Date") = True -> IF (NOT HideDialog) = True
    - Unresolved incoming values: Text005
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5944.CheckServContractNextPlannedServiceDate

IF condition: ServContractLine.FINDFIRST
- Source: Codeunit5944.txt:906
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServContractLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT            CONFIRM(              Text022,              TRUE,              ServContractLine.FIELDCAPTION("Next Planned Service Date"))
- Source: Codeunit5944.txt:907
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractLine.FINDFIRST) = True
    - Unresolved incoming values: Text022
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5944.CheckServContractNonZeroAmounts

IF condition: ServContractHeader."Invoice Period" <> ServContractHeader."Invoice Period"::None
- Source: Codeunit5944.txt:918
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Invoice Period [Field 32, Option]
- Option member: Invoice Period::None - resolved; allowed values: Month, Two Months, Quarter, Half Year, Year, None, Day
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServContractHeader."Invoice Period"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractHeader."Annual Amount" = 0
- Source: Codeunit5944.txt:919
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Annual Amount [Field 42, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" <> ServContractHeader."Invoice Period"::None) = True
    - Unresolved incoming values: ServContractHeader."Annual Amount"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5944.CheckServContractQuote

IF condition: FromServContractHeader."Calcd. Annual Amount" < 0
- Source: Codeunit5944.txt:755
- Table field references:
  - FromServContractHeader -> Table 5965 (Service Contract Header).Calcd. Annual Amount [Field 40, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FromServContractHeader."Calcd. Annual Amount"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromServContractHeader.Prepaid
- Source: Codeunit5944.txt:763
- Table field references:
  - FromServContractHeader -> Table 5965 (Service Contract Header).Prepaid [Field 45, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromServContractHeader."Calcd. Annual Amount" < 0) = True
    - Unresolved incoming values: FromServContractHeader.Prepaid
  - Incoming path 2: IF (FromServContractHeader."Calcd. Annual Amount" < 0) = False
    - Unresolved incoming values: FromServContractHeader.Prepaid
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromServContractLine.FINDFIRST
- Source: Codeunit5944.txt:773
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
- Source: Codeunit5944.txt:786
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
- Source: Codeunit5944.txt:789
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
- Source: Codeunit5944.txt:797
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
- Source: Codeunit5944.txt:804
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
- Source: Codeunit5944.txt:811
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
- Source: Codeunit5944.txt:992
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FromServCommentLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5944.CreateServiceLinesLedgerEntries

IF condition: ServContractHeader."Contract Lines on Invoice"
- Source: Codeunit5944.txt:935
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Contract Lines on Invoice [Field 56, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServContractHeader."Contract Lines on Invoice"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NewLine
- Source: Codeunit5944.txt:939
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Contract Lines on Invoice") = True
    - Unresolved incoming values: NewLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractLine.FINDSET
- Source: Codeunit5944.txt:941
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Contract Lines on Invoice") = True -> IF (NewLine) = True
    - Unresolved incoming values: ServContractLine.FINDSET
  - Incoming path 2: IF (ServContractHeader."Contract Lines on Invoice") = True -> IF (NewLine) = False
    - Unresolved incoming values: ServContractLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5944.ModifyToServContractLineNewLine

IF condition: ToServContractLine.FINDSET
- Source: Codeunit5944.txt:1011
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToServContractLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5944.SetInvoicing

IF condition: ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None
- Source: Codeunit5944.txt:710
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Invoice Period [Field 32, Option]
- Option member: Invoice Period::None - resolved; allowed values: Month, Two Months, Quarter, Half Year, Year, None, Day
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServContractHeader."Invoice Period"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractHeader.Prepaid
- Source: Codeunit5944.txt:713
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Prepaid [Field 45, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True
    - Unresolved incoming values: ServContractHeader.Prepaid
  - Incoming path 2: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = False
    - Unresolved incoming values: ServContractHeader.Prepaid
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractHeader."Starting Date" < ServContractHeader."Next Invoice Date"
- Source: Codeunit5944.txt:714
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
- Source: Codeunit5944.txt:715
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServContractHeader.Prepaid) = True -> IF (ServContractHeader."Starting Date" < ServContractHeader."Next Invoice Date") = True
    - Unresolved incoming values: HideDialog
  - Incoming path 2: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = False -> IF (ServContractHeader.Prepaid) = True -> IF (ServContractHeader."Starting Date" < ServContractHeader."Next Invoice Date") = True
    - Unresolved incoming values: HideDialog
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CONFIRM(Text015,TRUE,                  ServContractHeader."Starting Date",ServContractHeader."Next Invoice Date" - 1)
- Source: Codeunit5944.txt:718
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
- Source: Codeunit5944.txt:728
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Starting Date [Field 35, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServContractHeader.Prepaid) = False
    - TempDate := ServContractHeader."Next Invoice Period Start" (source line 727)
      - Upstream ServContractHeader."Next Invoice Period Start" has no tracked assignment on this path
    - Unresolved incoming values: ServContractHeader."Starting Date"
  - Incoming path 2: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = False -> IF (ServContractHeader.Prepaid) = False
    - TempDate := ServContractHeader."Next Invoice Period Start" (source line 727)
      - Upstream ServContractHeader."Next Invoice Period Start" has no tracked assignment on this path
    - Unresolved incoming values: ServContractHeader."Starting Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT GoOut
- Source: Codeunit5944.txt:732
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServContractHeader.Prepaid) = False -> IF (ServContractHeader."Starting Date" < TempDate) = True
    - GoOut := FALSE (source line 730)
  - Incoming path 2: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = False -> IF (ServContractHeader.Prepaid) = False -> IF (ServContractHeader."Starting Date" < TempDate) = True
    - GoOut := FALSE (source line 730)
  - Incoming path 3: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServContractHeader.Prepaid) = False -> IF (ServContractHeader."Starting Date" < TempDate) = False
    - GoOut := TRUE (source line 726)
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: HideDialog
- Source: Codeunit5944.txt:733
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
- Source: Codeunit5944.txt:736
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Starting Date [Field 35, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServContractHeader.Prepaid) = False -> IF (ServContractHeader."Starting Date" < TempDate) = True -> IF (NOT GoOut) = True -> IF (HideDialog) = False
    - TempDate := TempDate - 1 (source line 729)
      - Depends on TempDate assigned TempDate - 1 at line 729
    - Unresolved incoming values: Text015, ServContractHeader."Starting Date"
  - Incoming path 2: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = False -> IF (ServContractHeader.Prepaid) = False -> IF (ServContractHeader."Starting Date" < TempDate) = True -> IF (NOT GoOut) = True -> IF (HideDialog) = False
    - TempDate := TempDate - 1 (source line 729)
      - Depends on TempDate assigned TempDate - 1 at line 729
    - Unresolved incoming values: Text015, ServContractHeader."Starting Date"
  - Incoming path 3: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServContractHeader.Prepaid) = False -> IF (ServContractHeader."Starting Date" < TempDate) = False -> IF (NOT GoOut) = True -> IF (HideDialog) = False
    - TempDate := ServContractHeader."Next Invoice Period Start" (source line 727)
      - Upstream ServContractHeader."Next Invoice Period Start" has no tracked assignment on this path
    - Unresolved incoming values: Text015, ServContractHeader."Starting Date"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5944.SignContract

IF condition: NOT HideDialog
- Source: Codeunit5944.txt:232
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HideDialog
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT HideDialog
- Source: Codeunit5944.txt:235
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HideDialog) = True
    - Unresolved incoming values: HideDialog
  - Incoming path 2: IF (NOT HideDialog) = False
    - Unresolved incoming values: HideDialog
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CONFIRM(Text010,TRUE,FromServContractHeader."Contract No.")
- Source: Codeunit5944.txt:236
- Table field references:
  - FromServContractHeader -> Table 5965 (Service Contract Header).Contract No. [Field 1, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HideDialog) = True -> IF (NOT HideDialog) = True
    - Unresolved incoming values: Text010, FromServContractHeader."Contract No."
  - Incoming path 2: IF (NOT HideDialog) = False -> IF (NOT HideDialog) = True
    - Unresolved incoming values: Text010, FromServContractHeader."Contract No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InvoiceNow
- Source: Codeunit5944.txt:253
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
- Source: Codeunit5944.txt:258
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
- Source: Codeunit5944.txt:266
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
- Source: Codeunit5944.txt:275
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
- Source: Codeunit5944.txt:283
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
- Source: Codeunit5944.txt:300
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
- Source: Codeunit5944.txt:306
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
- Source: Codeunit5944.txt:315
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
- Source: Codeunit5944.txt:316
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
- Source: Codeunit5944.txt:321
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
- Source: Codeunit5944.txt:330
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
- Source: Codeunit5944.txt:335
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
- Source: Codeunit5944.txt:340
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
- Source: Codeunit5944.txt:345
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
- Source: Codeunit5944.txt:350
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
- Source: Codeunit5944.txt:369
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
- Source: Codeunit5944.txt:370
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
- Source: Codeunit5944.txt:372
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
- Source: Codeunit5944.txt:77
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HideDialog
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT HideDialog
- Source: Codeunit5944.txt:82
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HideDialog) = True
    - Unresolved incoming values: HideDialog
  - Incoming path 2: IF (NOT HideDialog) = False
    - Unresolved incoming values: HideDialog
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CONFIRM(Text011,TRUE)
- Source: Codeunit5944.txt:83
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HideDialog) = True -> IF (NOT HideDialog) = True
    - Unresolved incoming values: Text011
  - Incoming path 2: IF (NOT HideDialog) = False -> IF (NOT HideDialog) = True
    - Unresolved incoming values: Text011
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT HideDialog
- Source: Codeunit5944.txt:86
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
- Source: Codeunit5944.txt:91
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
- Source: Codeunit5944.txt:92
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
- Source: Codeunit5944.txt:112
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
- Source: Codeunit5944.txt:119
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
- Source: Codeunit5944.txt:124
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
- Source: Codeunit5944.txt:133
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
- Source: Codeunit5944.txt:144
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
- Source: Codeunit5944.txt:159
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
- Source: Codeunit5944.txt:170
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
- Source: Codeunit5944.txt:178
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
- Source: Codeunit5944.txt:183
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
- Source: Codeunit5944.txt:203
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
- Source: Codeunit5944.txt:215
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
- Source: Codeunit5944.txt:216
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
- Source: Codeunit5940.txt:1129
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Expiration Date [Field 36, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServContractHeader."Expiration Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractHeader."Expiration Date" < PeriodStarts
- Source: Codeunit5940.txt:1130
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Expiration Date [Field 36, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Expiration Date" <> 0D) = True
    - Unresolved incoming values: ServContractHeader."Expiration Date", PeriodStarts
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expiration Date" <= PeriodEnds)
- Source: Codeunit5940.txt:1132
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Expiration Date [Field 36, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Expiration Date" <> 0D) = True -> IF (ServContractHeader."Expiration Date" < PeriodStarts) = True
    - Unresolved incoming values: ServContractHeader."Expiration Date", PeriodStarts, PeriodEnds
  - Incoming path 2: IF (ServContractHeader."Expiration Date" <> 0D) = True -> IF (ServContractHeader."Expiration Date" < PeriodStarts) = False
    - Unresolved incoming values: ServContractHeader."Expiration Date", PeriodStarts, PeriodEnds
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractHeader.Prepaid
- Source: Codeunit5940.txt:1141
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
- Source: Codeunit5940.txt:1144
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
- Source: Codeunit5940.txt:1147
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Expiration Date" <> 0D) = True -> IF (ServContractHeader."Expiration Date" < PeriodStarts) = True -> IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = True -> IF (ServContractHeader.Prepaid) = True
  - Incoming path 2: IF (ServContractHeader."Expiration Date" <> 0D) = True -> IF (ServContractHeader."Expiration Date" < PeriodStarts) = False -> IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = True -> IF (ServContractHeader.Prepaid) = True
  - Incoming path 3: IF (ServContractHeader."Expiration Date" <> 0D) = True -> IF (ServContractHeader."Expiration Date" < PeriodStarts) = True -> IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = False -> IF (ServContractHeader.Prepaid) = True
  - 12 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractLine."Invoiced to Date" = 0D
- Source: Codeunit5940.txt:1150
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
- Source: Codeunit5940.txt:1155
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
- Source: Codeunit5940.txt:1156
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
- Source: Codeunit5940.txt:1159
- Table field references:
  - ServContractLine -> Table 5964 (Service Contract Line).Contract Expiration Date [Field 20, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = True -> IF (ServContractHeader.Prepaid) = True -> IF (ServContractLine.FIND('-')) = True -> IF (ServContractLine."Invoiced to Date" = 0D) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True -> IF (ServContractLine."Contract Expiration Date" < PeriodStarts) = False
    - PeriodEnds := ServContractHeader."Expiration Date" (source line 1135)
      - Upstream ServContractHeader."Expiration Date" has no tracked assignment on this path
    - Unresolved incoming values: ServContractLine."Contract Expiration Date", PeriodStarts
  - Incoming path 2: IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = True -> IF (ServContractHeader.Prepaid) = True -> IF (ServContractLine.FIND('-')) = True -> IF (ServContractLine."Invoiced to Date" = 0D) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True -> IF (ServContractLine."Contract Expiration Date" < PeriodStarts) = False
    - PeriodEnds := ServContractHeader."Expiration Date" (source line 1135)
      - Upstream ServContractHeader."Expiration Date" has no tracked assignment on this path
    - Unresolved incoming values: ServContractLine."Contract Expiration Date", PeriodStarts
  - Incoming path 3: IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = False -> IF (ServContractHeader.Prepaid) = True -> IF (ServContractLine.FIND('-')) = True -> IF (ServContractLine."Invoiced to Date" = 0D) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True -> IF (ServContractLine."Contract Expiration Date" < PeriodStarts) = False
    - Unresolved incoming values: ServContractLine."Contract Expiration Date", PeriodStarts, PeriodEnds
  - 27 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ContractLineIncluded
- Source: Codeunit5940.txt:1166
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = True -> IF (ServContractHeader.Prepaid) = True -> IF (ServContractLine.FIND('-')) = True -> IF (ServContractLine."Invoiced to Date" = 0D) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True -> IF (ServContractLine."Contract Expiration Date" < PeriodStarts) = True
    - ContractLineIncluded := FALSE (source line 1157)
  - Incoming path 2: IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = True -> IF (ServContractHeader.Prepaid) = True -> IF (ServContractLine.FIND('-')) = True -> IF (ServContractLine."Invoiced to Date" = 0D) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True -> IF (ServContractLine."Contract Expiration Date" < PeriodStarts) = True
    - ContractLineIncluded := FALSE (source line 1157)
  - Incoming path 3: IF ((ServContractHeader."Expiration Date" >= PeriodStarts) AND            (ServContractHeader."Expirati…) = False -> IF (ServContractHeader.Prepaid) = True -> IF (ServContractLine.FIND('-')) = True -> IF (ServContractLine."Invoiced to Date" = 0D) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True -> IF (ServContractLine."Contract Expiration Date" < PeriodStarts) = True
    - ContractLineIncluded := FALSE (source line 1157)
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5940.CreateDetailedServLine

IF condition: ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None
- Source: Codeunit5940.txt:558
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Invoice Period [Field 32, Option]
- Option member: Invoice Period::None - resolved; allowed values: Month, Two Months, Quarter, Half Year, Year, None, Day
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServContractHeader."Invoice Period"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServLine.FINDLAST
- Source: Codeunit5940.txt:564
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True
    - Unresolved incoming values: ServLine.FINDLAST
  - Incoming path 2: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = False
    - Unresolved incoming values: ServLine.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FirstLine OR NewContract
- Source: Codeunit5940.txt:575
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServLine.FINDLAST) = True
    - Unresolved incoming values: FirstLine, NewContract
  - Incoming path 2: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = False -> IF (ServLine.FINDLAST) = True
    - Unresolved incoming values: FirstLine, NewContract
  - Incoming path 3: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServLine.FINDLAST) = False
    - FirstLine := TRUE (source line 568)
    - NewContract := TRUE (source line 569)
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FirstLine
- Source: Codeunit5940.txt:578
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServLine.FINDLAST) = True -> IF (FirstLine OR NewContract) = True
    - Unresolved incoming values: FirstLine
  - Incoming path 2: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = False -> IF (ServLine.FINDLAST) = True -> IF (FirstLine OR NewContract) = True
    - Unresolved incoming values: FirstLine
  - Incoming path 3: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServLine.FINDLAST) = False -> IF (FirstLine OR NewContract) = True
    - FirstLine := TRUE (source line 568)
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServMgtSetup."Contract Line Inv. Text Code" <> ''
- Source: Codeunit5940.txt:585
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
- Source: Codeunit5940.txt:593
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServLine.FINDLAST) = True -> IF (FirstLine OR NewContract) = True -> IF (FirstLine) = True -> IF (ServMgtSetup."Contract Line Inv. Text Code" <> '') = True
    - Unresolved incoming values: NewContract
  - Incoming path 2: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = False -> IF (ServLine.FINDLAST) = True -> IF (FirstLine OR NewContract) = True -> IF (FirstLine) = True -> IF (ServMgtSetup."Contract Line Inv. Text Code" <> '') = True
    - Unresolved incoming values: NewContract
  - Incoming path 3: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServLine.FINDLAST) = False -> IF (FirstLine OR NewContract) = True -> IF (FirstLine) = True -> IF (ServMgtSetup."Contract Line Inv. Text Code" <> '') = True
    - NewContract := TRUE (source line 569)
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServMgtSetup."Contract Inv. Line Text Code" <> ''
- Source: Codeunit5940.txt:600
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
- Source: Codeunit5940.txt:603
- Table field references:
  - ServLine -> Table 5902 (Service Line).Description [Field 11, Text50]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServLine.FINDLAST) = True -> IF (FirstLine OR NewContract) = True -> IF (FirstLine) = True -> IF (ServMgtSetup."Contract Line Inv. Text Code" <> '') = True -> IF (NewContract) = True -> IF (ServMgtSetup."Contract Inv. Line Text Code" <> '') = True
    - TempServLineDescription := STRSUBSTNO('%1 %2',StdText.Description,ServContractHeader."Contract No.") (source line 602)
      - Upstream StdText.Description has no tracked assignment on this path
      - Upstream ServContractHeader."Contract No." has no tracked assignment on this path
    - Unresolved incoming values: ServLine.Description
  - Incoming path 2: IF (ServLine.FINDLAST) = True -> IF (FirstLine OR NewContract) = True -> IF (FirstLine) = True -> IF (ServMgtSetup."Contract Line Inv. Text Code" <> '') = True -> IF (NewContract) = True -> IF (ServMgtSetup."Contract Inv. Line Text Code" <> '') = True
    - TempServLineDescription := STRSUBSTNO('%1 %2',StdText.Description,ServContractHeader."Contract No.") (source line 602)
      - Upstream StdText.Description has no tracked assignment on this path
      - Upstream ServContractHeader."Contract No." has no tracked assignment on this path
    - Unresolved incoming values: ServLine.Description
  - Incoming path 3: IF (ServLine.FINDLAST) = False -> IF (FirstLine OR NewContract) = True -> IF (FirstLine) = True -> IF (ServMgtSetup."Contract Line Inv. Text Code" <> '') = True -> IF (NewContract) = True -> IF (ServMgtSetup."Contract Inv. Line Text Code" <> '') = True
    - TempServLineDescription := STRSUBSTNO('%1 %2',StdText.Description,ServContractHeader."Contract No.") (source line 602)
      - Upstream StdText.Description has no tracked assignment on this path
      - Upstream ServContractHeader."Contract No." has no tracked assignment on this path
    - Unresolved incoming values: ServLine.Description
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5940.CreateHeadingServLine

IF condition: ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None
- Source: Codeunit5940.txt:1593
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Invoice Period [Field 32, Option]
- Option member: Invoice Period::None - resolved; allowed values: Month, Two Months, Quarter, Half Year, Year, None, Day
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServContractHeader."Invoice Period"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServLine.FINDLAST
- Source: Codeunit5940.txt:1599
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True
    - Unresolved incoming values: ServLine.FINDLAST
  - Incoming path 2: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = False
    - Unresolved incoming values: ServLine.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServMgtSetup."Contract Inv. Line Text Code" <> ''
- Source: Codeunit5940.txt:1610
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
- Source: Codeunit5940.txt:1613
- Table field references:
  - ServLine -> Table 5902 (Service Line).Description [Field 11, Text50]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServLine.FINDLAST) = True -> IF (ServMgtSetup."Contract Inv. Line Text Code" <> '') = True
    - TempServLineDescription := STRSUBSTNO('%1 %2',StdText.Description,ServContractHeader."Contract No.") (source line 1612)
      - Upstream StdText.Description has no tracked assignment on this path
      - Upstream ServContractHeader."Contract No." has no tracked assignment on this path
    - Unresolved incoming values: ServLine.Description
  - Incoming path 2: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = False -> IF (ServLine.FINDLAST) = True -> IF (ServMgtSetup."Contract Inv. Line Text Code" <> '') = True
    - TempServLineDescription := STRSUBSTNO('%1 %2',StdText.Description,ServContractHeader."Contract No.") (source line 1612)
      - Upstream StdText.Description has no tracked assignment on this path
      - Upstream ServContractHeader."Contract No." has no tracked assignment on this path
    - Unresolved incoming values: ServLine.Description
  - Incoming path 3: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True -> IF (ServLine.FINDLAST) = False -> IF (ServMgtSetup."Contract Inv. Line Text Code" <> '') = True
    - TempServLineDescription := STRSUBSTNO('%1 %2',StdText.Description,ServContractHeader."Contract No.") (source line 1612)
      - Upstream StdText.Description has no tracked assignment on this path
      - Upstream ServContractHeader."Contract No." has no tracked assignment on this path
    - Unresolved incoming values: ServLine.Description
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5940.CreateServHeader

IF condition: ServContract2."Invoice Period" = ServContract2."Invoice Period"::None
- Source: Codeunit5940.txt:412
- Table field references:
  - ServContract2 -> Table 5965 (Service Contract Header).Invoice Period [Field 32, Option]
- Option member: Invoice Period::None - resolved; allowed values: Month, Two Months, Quarter, Half Year, Year, None, Day
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServContract2."Invoice Period"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostDate = 0D
- Source: Codeunit5940.txt:415
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContract2."Invoice Period" = ServContract2."Invoice Period"::None) = True
    - Unresolved incoming values: PostDate
  - Incoming path 2: IF (ServContract2."Invoice Period" = ServContract2."Invoice Period"::None) = False
    - Unresolved incoming values: PostDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ContractExists
- Source: Codeunit5940.txt:453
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
- Source: Codeunit5940.txt:454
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
- Source: Codeunit5940.txt:461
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
- Source: Codeunit5940.txt:130
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Invoice Period [Field 32, Option]
- Option member: Invoice Period::None - resolved; allowed values: Month, Two Months, Quarter, Half Year, Year, None, Day
- Assignment provenance: path_specific; symbolic only, not evaluated
    - ServiceContractHeaderFound := ServContractHeader.GET(ContractType,ContractNo) (source line 129)
      - Upstream ContractType has no tracked assignment on this path
      - Upstream ContractNo has no tracked assignment on this path
    - Unresolved incoming values: ServContractHeader."Invoice Period"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractHeader.Prepaid AND NOT SigningContract
- Source: Codeunit5940.txt:140
- Table field references:
  - ServContractHeader.Prepaid AND NOT SigningContract: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ServiceContractHeaderFound OR (ServContractHeader."Invoice Period" = ServContractHeader."Invoic…) = True
    - Unresolved incoming values: ServContractHeader.Prepaid AND NOT SigningContract
  - Incoming path 2: IF (NOT ServiceContractHeaderFound OR (ServContractHeader."Invoice Period" = ServContractHeader."Invoic…) = False
    - Unresolved incoming values: ServContractHeader.Prepaid AND NOT SigningContract
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddingNewLines
- Source: Codeunit5940.txt:146
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ServiceContractHeaderFound OR (ServContractHeader."Invoice Period" = ServContractHeader."Invoic…) = True -> IF (ServContractHeader.Prepaid AND NOT SigningContract) = True
    - Unresolved incoming values: AddingNewLines
  - Incoming path 2: IF (NOT ServiceContractHeaderFound OR (ServContractHeader."Invoice Period" = ServContractHeader."Invoic…) = False -> IF (ServContractHeader.Prepaid AND NOT SigningContract) = True
    - Unresolved incoming values: AddingNewLines
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractLine.FIND('-')
- Source: Codeunit5940.txt:150
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ServiceContractHeaderFound OR (ServContractHeader."Invoice Period" = ServContractHeader."Invoic…) = True -> IF (ServContractHeader.Prepaid AND NOT SigningContract) = True -> IF (AddingNewLines) = True
  - Incoming path 2: IF (NOT ServiceContractHeaderFound OR (ServContractHeader."Invoice Period" = ServContractHeader."Invoic…) = False -> IF (ServContractHeader.Prepaid AND NOT SigningContract) = True -> IF (AddingNewLines) = True
  - Incoming path 3: IF (NOT ServiceContractHeaderFound OR (ServContractHeader."Invoice Period" = ServContractHeader."Invoic…) = True -> IF (ServContractHeader.Prepaid AND NOT SigningContract) = True -> IF (AddingNewLines) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (InvFrom <= ServContractLine."Contract Expiration Date") OR                (ServContractLine."Contract Expiration Date" = 0D)
- Source: Codeunit5940.txt:155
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
- Source: Codeunit5940.txt:166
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
- Source: Codeunit5940.txt:167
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
- Source: Codeunit5940.txt:172
- Table field references:
  - ServContractLine -> Table 5964 (Service Contract Line).Contract Expiration Date [Field 20, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader.Prepaid AND NOT SigningContract) = True -> IF (AddingNewLines) = True -> IF (ServContractLine.FIND('-')) = True -> IF ((InvFrom <= ServContractLine."Contract Expiration Date") OR                (ServContractLine."Contr…) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True -> IF (CALCDATE('<1D>',ServContractLine."Contract Expiration Date") < WDate) = True
    - WDate := InvTo (source line 171)
      - Upstream InvTo has no tracked assignment on this path
    - Unresolved incoming values: ServContractLine."Contract Expiration Date"
  - Incoming path 2: IF (ServContractHeader.Prepaid AND NOT SigningContract) = True -> IF (AddingNewLines) = True -> IF (ServContractLine.FIND('-')) = True -> IF ((InvFrom <= ServContractLine."Contract Expiration Date") OR                (ServContractLine."Contr…) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True -> IF (CALCDATE('<1D>',ServContractLine."Contract Expiration Date") < WDate) = True
    - WDate := InvTo (source line 171)
      - Upstream InvTo has no tracked assignment on this path
    - Unresolved incoming values: ServContractLine."Contract Expiration Date"
  - Incoming path 3: IF (ServContractHeader.Prepaid AND NOT SigningContract) = True -> IF (AddingNewLines) = False -> IF (ServContractLine.FIND('-')) = True -> IF ((InvFrom <= ServContractLine."Contract Expiration Date") OR                (ServContractLine."Contr…) = True -> IF (ServContractLine."Contract Expiration Date" <> 0D) = True -> IF (CALCDATE('<1D>',ServContractLine."Contract Expiration Date") < WDate) = True
    - WDate := InvTo (source line 171)
      - Upstream InvTo has no tracked assignment on this path
    - Unresolved incoming values: ServContractLine."Contract Expiration Date"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DueDate <> CALCDATE('<CM>',DueDate)
- Source: Codeunit5940.txt:182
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
- Source: Codeunit5940.txt:192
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
- Source: Codeunit5940.txt:195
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
- Source: Codeunit5940.txt:225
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
- Source: Codeunit5940.txt:226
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
- Source: Codeunit5940.txt:290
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
- Source: Codeunit5940.txt:293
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
- Source: Codeunit5940.txt:294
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
- Source: Codeunit5940.txt:304
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Days <> 0) = True -> IF (YearContract(ServContractLine."Contract Type",ServContractLine."Contract No.")) = True -> CASE  -> CASE  -> IF (AddingNewLines) = True -> CASE 
  - Incoming path 2: IF (Days <> 0) = True -> IF (YearContract(ServContractLine."Contract Type",ServContractLine."Contract No.")) = True -> CASE  -> CASE  -> IF (AddingNewLines) = True -> CASE 
  - Incoming path 3: IF (Days <> 0) = True -> IF (YearContract(ServContractLine."Contract Type",ServContractLine."Contract No.")) = True -> CASE  -> CASE  -> IF (AddingNewLines) = True -> CASE 
  - 103 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ServContractLine."Invoiced to Date" <> 0D) AND                    (ServContractLine."Invoiced to Date" <> CALCDATE('<CM>',ServContractLine."Invoiced to Date"))
- Source: Codeunit5940.txt:310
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
- Source: Codeunit5940.txt:316
- Table field references:
  - ServContractLine -> Table 5964 (Service Contract Line).Contract Expiration Date [Field 20, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AddingNewLines) = True -> CASE  -> IF (ServContractLine.FIND('-')) = True -> IF ((ServContractLine."Invoiced to Date" <> 0D) AND                    (ServContractLine."Invoiced to D…) = True -> CASE  -> CASE 
    - ProcessSigningSLECreation := TRUE (source line 313)
    - Unresolved incoming values: InvFrom, ServContractLine."Contract Expiration Date"
  - Incoming path 2: IF (AddingNewLines) = True -> CASE  -> IF (ServContractLine.FIND('-')) = True -> IF ((ServContractLine."Invoiced to Date" <> 0D) AND                    (ServContractLine."Invoiced to D…) = True -> CASE  -> CASE 
    - ProcessSigningSLECreation := TRUE (source line 313)
    - Unresolved incoming values: InvFrom, ServContractLine."Contract Expiration Date"
  - Incoming path 3: IF (AddingNewLines) = True -> CASE  -> IF (ServContractLine.FIND('-')) = True -> IF ((ServContractLine."Invoiced to Date" <> 0D) AND                    (ServContractLine."Invoiced to D…) = True -> CASE  -> CASE 
    - ProcessSigningSLECreation := TRUE (source line 313)
    - Unresolved incoming values: InvFrom, ServContractLine."Contract Expiration Date"
  - 103 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ServContractLine."Contract Expiration Date" >= InvFrom) AND                  (ServContractLine."Contract Expiration Date" < InvTo)
- Source: Codeunit5940.txt:319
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
- Source: Codeunit5940.txt:327
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ServContractLine."Invoiced to Date" <> 0D) AND                    (ServContractLine."Invoiced to D…) = True -> CASE  -> CASE  -> IF (((InvFrom <= ServContractLine."Contract Expiration Date") OR                 (ServContractLine."Con…) = True -> IF ((ServContractLine."Contract Expiration Date" >= InvFrom) AND                  (ServContractLine."Co…) = True -> CASE 
    - LineInvFrom := CountLineInvFrom(SigningContract,ServContractLine,InvFrom) (source line 326)
      - Upstream SigningContract has no tracked assignment on this path
      - Upstream ServContractLine has no tracked assignment on this path
    - Unresolved incoming values: InvTo
  - Incoming path 2: CASE  -> CASE 
    - LineInvFrom := CountLineInvFrom(SigningContract,ServContractLine,InvFrom) (source line 326)
      - Upstream SigningContract has no tracked assignment on this path
      - Upstream ServContractLine has no tracked assignment on this path
    - Unresolved incoming values: InvTo
  - Incoming path 3: IF ((ServContractLine."Invoiced to Date" <> 0D) AND                    (ServContractLine."Invoiced to D…) = True -> CASE  -> CASE  -> IF (((InvFrom <= ServContractLine."Contract Expiration Date") OR                 (ServContractLine."Con…) = True -> IF ((ServContractLine."Contract Expiration Date" >= InvFrom) AND                  (ServContractLine."Co…) = True -> CASE 
    - LineInvFrom := CountLineInvFrom(SigningContract,ServContractLine,InvFrom) (source line 326)
      - Upstream SigningContract has no tracked assignment on this path
      - Upstream ServContractLine has no tracked assignment on this path
    - Unresolved incoming values: InvTo
  - 103 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServLedgEntry.GET(LastEntry) AND (NOT YearContractCorrection)
- Source: Codeunit5940.txt:374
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
- Source: Codeunit5940.txt:496
- Table field references:
  - ServContractHeader -> Table 5965 (Service Contract Header).Invoice Period [Field 32, Option]
- Option member: Invoice Period::None - resolved; allowed values: Month, Two Months, Quarter, Half Year, Year, None, Day
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServContractHeader."Invoice Period"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServLine.FINDLAST
- Source: Codeunit5940.txt:502
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = True
    - Unresolved incoming values: ServLine.FINDLAST
  - Incoming path 2: IF (ServContractHeader."Invoice Period" = ServContractHeader."Invoice Period"::None) = False
    - Unresolved incoming values: ServLine.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractHeader.Prepaid AND NOT SignningContract
- Source: Codeunit5940.txt:505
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
- Source: Codeunit5940.txt:520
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
- Source: Codeunit5940.txt:522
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
- Source: Codeunit5940.txt:930
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServLedgEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5940.InitCodeUnit

IF condition: FINDLAST
- Source: Codeunit5940.txt:1295
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServiceRegister.FINDLAST
- Source: Codeunit5940.txt:1302
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDLAST) = True
    - Unresolved incoming values: ServiceRegister.FINDLAST
  - Incoming path 2: IF (FINDLAST) = False
    - Unresolved incoming values: ServiceRegister.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5940.NoOfMonthsAndMPartsInPeriod

IF condition: Day1 > Day2
- Source: Codeunit5940.txt:1094
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Day1, Day2
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Day1 = 0D) OR (Day2 = 0D)
- Source: Codeunit5940.txt:1096
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Day1 > Day2) = True
    - Unresolved incoming values: Day1, Day2
  - Incoming path 2: IF (Day1 > Day2) = False
    - Unresolved incoming values: Day1, Day2
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WDate < Day1
- Source: Codeunit5940.txt:1103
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
- Source: Codeunit5940.txt:1105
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
- Source: Codeunit5940.txt:1107
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Day1 > Day2) = True -> IF ((Day1 = 0D) OR (Day2 = 0D)) = True -> IF (WDate < Day1) = True -> IF (OldWDate > Day2) = True
    - WDate := Day1 (source line 1104)
      - Upstream Day1 has no tracked assignment on this path
    - OldWDate := Day2 (source line 1106)
      - Upstream Day2 has no tracked assignment on this path
  - Incoming path 2: IF (Day1 > Day2) = False -> IF ((Day1 = 0D) OR (Day2 = 0D)) = True -> IF (WDate < Day1) = True -> IF (OldWDate > Day2) = True
    - WDate := Day1 (source line 1104)
      - Upstream Day1 has no tracked assignment on this path
    - OldWDate := Day2 (source line 1106)
      - Upstream Day2 has no tracked assignment on this path
  - Incoming path 3: IF (Day1 > Day2) = True -> IF ((Day1 = 0D) OR (Day2 = 0D)) = False -> IF (WDate < Day1) = True -> IF (OldWDate > Day2) = True
    - WDate := Day1 (source line 1104)
      - Upstream Day1 has no tracked assignment on this path
    - OldWDate := Day2 (source line 1106)
      - Upstream Day2 has no tracked assignment on this path
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MonthsAndMParts <> ROUND(MonthsAndMParts,1)
- Source: Codeunit5940.txt:1113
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

### Table 5967.LogContractChange

IF condition: ContractChangeLog.FINDLAST
- Source: Table5967.txt:65
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ContractChangeLog.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ChangeType
- Source: Table5967.txt:81
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 5969.AddEntry

IF condition: ContractGainLossEntry.FINDLAST
- Source: Table5969.txt:72
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ContractGainLossEntry.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ContractNo <> ''
- Source: Table5969.txt:77
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ContractGainLossEntry.FINDLAST) = True
    - Unresolved incoming values: ContractNo
  - Incoming path 2: IF (ContractGainLossEntry.FINDLAST) = False
    - Unresolved incoming values: ContractNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 396.InitSeries

IF condition: NewNo = ''
- Source: Codeunit396.txt:55
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NewNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT NoSeries."Default Nos."
- Source: Codeunit396.txt:57
- Table field references:
  - NoSeries -> Table 308 (No. Series).Default Nos. [Field 3, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NewNo = '') = True
    - Unresolved incoming values: NoSeries."Default Nos."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldNoSeriesCode <> ''
- Source: Codeunit396.txt:62
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewNo = '') = True -> IF (NOT NoSeries."Default Nos.") = True
    - Unresolved incoming values: OldNoSeriesCode
  - Incoming path 2: IF (NewNo = '') = True -> IF (NOT NoSeries."Default Nos.") = False
    - Unresolved incoming values: OldNoSeriesCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT NoSeries.FIND
- Source: Codeunit396.txt:66
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewNo = '') = True -> IF (NOT NoSeries."Default Nos.") = True -> IF (OldNoSeriesCode <> '') = True
    - Unresolved incoming values: NoSeries.FIND
  - Incoming path 2: IF (NewNo = '') = True -> IF (NOT NoSeries."Default Nos.") = False -> IF (OldNoSeriesCode <> '') = True
    - Unresolved incoming values: NoSeries.FIND
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 447.ResetNotifyOnLinks

IF condition: NOT RecordLink.ISEMPTY
- Source: Codeunit447.txt:82
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: RecordLink.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5700.GetLocation

CASE condition: DocType
- Source: Codeunit5700.txt:154
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserRespCenter <> ''
- Source: Codeunit5700.txt:162
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::Sales)
    - UserRespCenter := GetSalesFilter (source line 156)
      - Upstream GetSalesFilter has no tracked assignment on this path
  - Incoming path 2: CASE DocType IN (DocType::Purchase)
    - UserRespCenter := GetPurchasesFilter (source line 158)
      - Upstream GetPurchasesFilter has no tracked assignment on this path
  - Incoming path 3: CASE DocType IN (DocType::Service)
    - UserRespCenter := GetServiceFilter (source line 160)
      - Upstream GetServiceFilter has no tracked assignment on this path
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RespCenter.GET(RespCenterCode)
- Source: Codeunit5700.txt:164
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::Sales) -> IF (UserRespCenter <> '') = True
    - RespCenterCode := UserRespCenter (source line 163)
      - Depends on UserRespCenter assigned GetSalesFilter at line 156
  - Incoming path 2: CASE DocType IN (DocType::Purchase) -> IF (UserRespCenter <> '') = True
    - RespCenterCode := UserRespCenter (source line 163)
      - Depends on UserRespCenter assigned GetPurchasesFilter at line 158
  - Incoming path 3: CASE DocType IN (DocType::Service) -> IF (UserRespCenter <> '') = True
    - RespCenterCode := UserRespCenter (source line 163)
      - Depends on UserRespCenter assigned GetServiceFilter at line 160
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RespCenter."Location Code" <> ''
- Source: Codeunit5700.txt:165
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
- Source: Codeunit5700.txt:167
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
- Source: Codeunit5940.txt:1948
- Table field references:
  - ServContractLine -> Table 5964 (Service Contract Line).Contract Expiration Date [Field 20, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServContractLine."Contract Expiration Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ServContractLine."Contract Expiration Date" >= InvFrom) AND            (ServContractLine."Contract Expiration Date" <= InvTo)
- Source: Codeunit5940.txt:1949
- Table field references:
  - ServContractLine -> Table 5964 (Service Contract Line).Contract Expiration Date [Field 20, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractLine."Contract Expiration Date" <> 0D) = True
    - Unresolved incoming values: ServContractLine."Contract Expiration Date", InvFrom, InvTo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractLine."Contract Expiration Date" > InvTo
- Source: Codeunit5940.txt:1954
- Table field references:
  - ServContractLine -> Table 5964 (Service Contract Line).Contract Expiration Date [Field 20, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractLine."Contract Expiration Date" <> 0D) = True -> IF ((ServContractLine."Contract Expiration Date" >= InvFrom) AND            (ServContractLine."Contract…) = False
    - Unresolved incoming values: ServContractLine."Contract Expiration Date", InvTo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5940.CalcServLedgEntryAmounts

IF condition: ServLedgEntry2.FINDSET
- Source: Codeunit5940.txt:1918
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServLedgEntry2.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5940.CalcServLedgEntryDiscountPct

IF condition: ServiceLedgerEntry."Unit Price" <> 0
- Source: Codeunit5940.txt:396
- Table field references:
  - ServiceLedgerEntry -> Table 5907 (Service Ledger Entry).Unit Price [Field 30, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServiceLedgerEntry."Unit Price"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5940.CheckDimComb

IF condition: NOT DimMgt.CheckDimIDComb(ServContract."Dimension Set ID")
- Source: Codeunit5940.txt:1334
- Table field references:
  - ServContract -> Table 5965 (Service Contract Header).Dimension Set ID [Field 480, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServContract."Dimension Set ID"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LineNo = 0
- Source: Codeunit5940.txt:1335
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT DimMgt.CheckDimIDComb(ServContract."Dimension Set ID")) = True
    - Unresolved incoming values: LineNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5940.CheckDimValuePosting

IF condition: LineNo = 0
- Source: Codeunit5940.txt:1346
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LineNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,ServContract."Dimension Set ID")
- Source: Codeunit5940.txt:1355
- Table field references:
  - ServContract -> Table 5965 (Service Contract Header).Dimension Set ID [Field 480, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LineNo = 0) = True
    - Unresolved incoming values: TableIDArr, NumberArr, ServContract."Dimension Set ID"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5940.CheckServiceContractHeaderAmts

IF condition: ServiceContractHeader."Calcd. Annual Amount" <> ServiceContractHeader."Annual Amount"
- Source: Codeunit5940.txt:1699
- Table field references:
  - ServiceContractHeader -> Table 5965 (Service Contract Header).Calcd. Annual Amount [Field 40, Decimal]
  - ServiceContractHeader -> Table 5965 (Service Contract Header).Annual Amount [Field 42, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServiceContractHeader."Calcd. Annual Amount", ServiceContractHeader."Annual Amount"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5940.CountLineInvFrom

IF condition: SigningContract
- Source: Codeunit5940.txt:1887
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SigningContract
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractLine."Invoiced to Date" = 0D
- Source: Codeunit5940.txt:1888
- Table field references:
  - ServContractLine -> Table 5964 (Service Contract Line).Invoiced to Date [Field 18, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SigningContract) = True
    - Unresolved incoming values: ServContractLine."Invoiced to Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractLine."Invoiced to Date" <> CALCDATE('<CM>',ServContractLine."Invoiced to Date")
- Source: Codeunit5940.txt:1891
- Table field references:
  - ServContractLine -> Table 5964 (Service Contract Line).Invoiced to Date [Field 18, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SigningContract) = True -> IF (ServContractLine."Invoiced to Date" = 0D) = False
    - Unresolved incoming values: ServContractLine."Invoiced to Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractLine."Invoiced to Date" = 0D
- Source: Codeunit5940.txt:1894
- Table field references:
  - ServContractLine -> Table 5964 (Service Contract Line).Invoiced to Date [Field 18, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SigningContract) = False
    - Unresolved incoming values: ServContractLine."Invoiced to Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractLine."Starting Date" = CALCDATE('<-CM>',ServContractLine."Starting Date")
- Source: Codeunit5940.txt:1895
- Table field references:
  - ServContractLine -> Table 5964 (Service Contract Line).Starting Date [Field 29, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SigningContract) = False -> IF (ServContractLine."Invoiced to Date" = 0D) = True
    - Unresolved incoming values: ServContractLine."Starting Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServContractLine."Starting Date" <= InvFrom
- Source: Codeunit5940.txt:1898
- Table field references:
  - ServContractLine -> Table 5964 (Service Contract Line).Starting Date [Field 29, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SigningContract) = False -> IF (ServContractLine."Invoiced to Date" = 0D) = True -> IF (ServContractLine."Starting Date" = CALCDATE('<-CM>',ServContractLine."Starting Date")) = False
    - Unresolved incoming values: ServContractLine."Starting Date", InvFrom
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5940.CreateServLinesDesc

IF condition: ServContractLineItemNo <> ''
- Source: Codeunit5940.txt:1965
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServContractLineItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: STRLEN(ServLineDescription) > RequiredLength
- Source: Codeunit5940.txt:1969
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ServContractLineItemNo <> '') = True
    - Unresolved incoming values: ServLineDescription, RequiredLength
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5940.FilterServContractLine

IF condition: LineNo <> 0
- Source: Codeunit5940.txt:1881
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LineNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5940.ServLedgEntryToServiceLine

IF condition: ServMgtSetup."Contract Inv. Period Text Code" <> ''
- Source: Codeunit5940.txt:1739
- Table field references:
  - ServMgtSetup -> Table 5911 (Service Mgt. Setup).Contract Inv. Period Text Code [Field 19, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServMgtSetup."Contract Inv. Period Text Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: STRLEN(TempServLineDescription) > MAXSTRLEN(Description)
- Source: Codeunit5940.txt:1742
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ServMgtSetup."Contract Inv. Period Text Code" <> '') = True
    - TempServLineDescription := STRSUBSTNO('%1 %2 - %3',StdText.Description,FORMAT(InvFrom),FORMAT(InvTo)) (source line 1741)
      - Upstream StdText.Description has no tracked assignment on this path
      - Upstream InvFrom has no tracked assignment on this path
    - Unresolved incoming values: Description
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServHeader."Currency Code" <> ''
- Source: Codeunit5940.txt:1758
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
- Source: Codeunit5940.txt:1987
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReturnLedgerEntry
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5940.UpdateServLedgEntryAmount

IF condition: ServHeader."Currency Code" <> ''
- Source: Codeunit5940.txt:1940
- Table field references:
  - ServHeader -> Table 5900 (Service Header).Currency Code [Field 32, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServHeader."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5940.YearContract

IF condition: NOT ServContrHeader.GET(ContrType,ContrNo)
- Source: Codeunit5940.txt:1669
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ContrType, ContrNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 330.ExchangeRate

IF condition: CurrencyCode = ''
- Source: Table330.txt:250
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UseAdjmtAmounts
- Source: Table330.txt:253
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True
    - Unresolved incoming values: UseAdjmtAmounts
  - Incoming path 2: IF (CurrencyCode = '') = False
    - Unresolved incoming values: UseAdjmtAmounts
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Relational Currency Code" = ''
- Source: Table330.txt:265
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = True
  - Incoming path 2: IF (CurrencyCode = '') = False -> IF (NOT UseAdjmtAmounts) = True
  - Incoming path 3: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UseAdjmtAmounts
- Source: Table330.txt:269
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
- Source: Table5936.txt:42
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServDocType, ServDocNo, SalesDocType, SalesDocNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServDocReg.INSERT
- Source: Table5936.txt:48
- Table field references:
  - ServDocReg.INSERT: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GET(ServDocType,ServDocNo,SalesDocType,SalesDocNo)) = True
    - Unresolved incoming values: ServDocReg.INSERT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 5970.FileContract

IF condition: FiledServContractHeader.FINDLAST
- Source: Table5970.txt:258
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FiledServContractHeader.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Ship-to Code" = ''
- Source: Table5970.txt:269
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FiledServContractHeader.FINDLAST) = True
  - Incoming path 2: IF (FiledServContractHeader.FINDLAST) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SigningQuotation
- Source: Table5970.txt:285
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
- Source: Table5970.txt:289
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
- Source: Table5970.txt:329
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FiledServContractHeader.FINDLAST) = True -> IF ("Ship-to Code" = '') = True -> IF (SigningQuotation) = True -> IF (CancelContract) = True
  - Incoming path 2: IF (FiledServContractHeader.FINDLAST) = False -> IF ("Ship-to Code" = '') = True -> IF (SigningQuotation) = True -> IF (CancelContract) = True
  - Incoming path 3: IF (FiledServContractHeader.FINDLAST) = True -> IF ("Ship-to Code" = '') = False -> IF (SigningQuotation) = True -> IF (CancelContract) = True
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 396.FilterSeries

IF condition: NoSeries.FIND('-')
- Source: Codeunit396.txt:151
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoSeries.Code = NoSeriesCode
- Source: Codeunit396.txt:155
- Table field references:
  - NoSeries -> Table 308 (No. Series).Code [Field 1, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NoSeries.FIND('-')) = True
    - Unresolved incoming values: NoSeries.Code, NoSeriesCode
  - Incoming path 2: IF (NoSeries.FIND('-')) = False
    - Unresolved incoming values: NoSeries.Code, NoSeriesCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup.FIND('-')
- Source: Codeunit396.txt:162
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NoSeries.FIND('-')) = True -> IF (NoSeries.Code = NoSeriesCode) = True
  - Incoming path 2: IF (NoSeries.FIND('-')) = False -> IF (NoSeries.Code = NoSeriesCode) = True
  - Incoming path 3: IF (NoSeries.FIND('-')) = True -> IF (NoSeries.Code = NoSeriesCode) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: NoSeriesCode
- Source: Codeunit396.txt:172
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tWE.FIND('-')
- Source: Codeunit396.txt:208
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NoSeries.FIND('-')) = False -> IF (NoSeries.Code = NoSeriesCode) = False -> IF (UserSetup.FIND('-')) = True -> CASE NoSeriesCode IN (WhseSetup."Penerimaan Barang Nos."           , WhseSetup."Packing List Nos."      …
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoSeriesRelationship.FIND('-')
- Source: Codeunit396.txt:218
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NoSeries.FIND('-')) = True -> IF (NoSeries.Code = NoSeriesCode) = True -> IF (UserSetup.FIND('-')) = True -> CASE NoSeriesCode IN (SalesSetup."Proforma Invoice Nos.",          SalesSetup."Order Nos.",          Sal…
  - Incoming path 2: IF (NoSeries.FIND('-')) = True -> IF (NoSeries.Code = NoSeriesCode) = True -> IF (UserSetup.FIND('-')) = True -> CASE NoSeriesCode IN (PurchaseSetup."Order Nos.",          PurchaseSetup."Quote Nos.",          Purchase…
  - Incoming path 3: IF (NoSeries.FIND('-')) = True -> IF (NoSeries.Code = NoSeriesCode) = True -> IF (UserSetup.FIND('-')) = True -> CASE NoSeriesCode IN (ServiceSetup."Service Order Nos.",          ServiceSetup."Service Item Nos.",     …
  - 25 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoSeriesTemp.GET(NoSeriesRelationship."Series Code")
- Source: Codeunit396.txt:221
- Table field references:
  - NoSeriesRelationship -> Table 310 (No. Series Relationship).Series Code [Field 2, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NoSeries.FIND('-')) = True -> IF (NoSeries.Code = NoSeriesCode) = True -> IF (UserSetup.FIND('-')) = True -> CASE NoSeriesCode IN (SalesSetup."Proforma Invoice Nos.",          SalesSetup."Order Nos.",          Sal… -> IF (NoSeriesRelationship.FIND('-')) = True
    - Unresolved incoming values: NoSeriesRelationship."Series Code"
  - Incoming path 2: IF (NoSeries.FIND('-')) = True -> IF (NoSeries.Code = NoSeriesCode) = True -> IF (UserSetup.FIND('-')) = True -> CASE NoSeriesCode IN (PurchaseSetup."Order Nos.",          PurchaseSetup."Quote Nos.",          Purchase… -> IF (NoSeriesRelationship.FIND('-')) = True
    - Unresolved incoming values: NoSeriesRelationship."Series Code"
  - Incoming path 3: IF (NoSeries.FIND('-')) = True -> IF (NoSeries.Code = NoSeriesCode) = True -> IF (UserSetup.FIND('-')) = True -> CASE NoSeriesCode IN (ServiceSetup."Service Order Nos.",          ServiceSetup."Service Item Nos.",     … -> IF (NoSeriesRelationship.FIND('-')) = True
    - Unresolved incoming values: NoSeriesRelationship."Series Code"
  - 53 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 396.TestManual

IF condition: DefaultNoSeriesCode <> ''
- Source: Codeunit396.txt:43
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DefaultNoSeriesCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT NoSeries."Manual Nos."
- Source: Codeunit396.txt:45
- Table field references:
  - NoSeries -> Table 308 (No. Series).Manual Nos. [Field 4, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (DefaultNoSeriesCode <> '') = True
    - Unresolved incoming values: NoSeries."Manual Nos."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CheckDimIDComb

IF condition: DimSetEntry.FINDSET
- Source: Codeunit408.txt:264
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimSetEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CheckDimValuePosting

IF condition: NOT CheckBlockedDimAndValues(DimSetID)
- Source: Codeunit408.txt:285
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimSetID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim.FINDSET
- Source: Codeunit408.txt:297
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = True
    - Unresolved incoming values: DefaultDim.FINDSET
  - Incoming path 2: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False
    - Unresolved incoming values: DefaultDim.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: DefaultDim."Value Posting"
- Source: Codeunit408.txt:300
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).Value Posting [Field 5, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')
- Source: Codeunit408.txt:303
- Table field references:
  - DimSetEntry -> Table 480 (Dimension Set Entry).Dimension Value Code [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory")
    - Unresolved incoming values: DimSetEntry."Dimension Value Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim."No." = ''
- Source: Codeunit408.txt:304
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = True
    - Unresolved incoming values: DefaultDim."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim."Prohibit Dimension Value Code"<>''
- Source: Codeunit408.txt:322
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).Prohibit Dimension Value Code [Field 50001, Code250]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = True -> IF (DefaultDim."No." = '') = True
    - Unresolved incoming values: DefaultDim."Prohibit Dimension Value Code"
  - Incoming path 2: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = True -> IF (DefaultDim."No." = '') = False
    - Unresolved incoming values: DefaultDim."Prohibit Dimension Value Code"
  - Incoming path 3: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = False
    - Unresolved incoming values: DefaultDim."Prohibit Dimension Value Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimSetEntry.FINDFIRST
- Source: Codeunit408.txt:324
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = True -> IF (DefaultDim."No." = '') = True -> IF (DefaultDim."Prohibit Dimension Value Code"<>'') = True
    - Unresolved incoming values: DimSetEntry.FINDFIRST
  - Incoming path 2: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = True -> IF (DefaultDim."No." = '') = False -> IF (DefaultDim."Prohibit Dimension Value Code"<>'') = True
    - Unresolved incoming values: DimSetEntry.FINDFIRST
  - Incoming path 3: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = False -> IF (DefaultDim."Prohibit Dimension Value Code"<>'') = True
    - Unresolved incoming values: DimSetEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimVal.FINDFIRST
- Source: Codeunit408.txt:328
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = True -> IF (DefaultDim."No." = '') = True -> IF (DefaultDim."Prohibit Dimension Value Code"<>'') = True -> IF (DimSetEntry.FINDFIRST) = True
    - Unresolved incoming values: DimVal.FINDFIRST
  - Incoming path 2: IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = True -> IF (DefaultDim."No." = '') = False -> IF (DefaultDim."Prohibit Dimension Value Code"<>'') = True -> IF (DimSetEntry.FINDFIRST) = True
    - Unresolved incoming values: DimVal.FINDFIRST
  - Incoming path 3: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = False -> IF (DefaultDim."Prohibit Dimension Value Code"<>'') = True -> IF (DimSetEntry.FINDFIRST) = True
    - Unresolved incoming values: DimVal.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim."Dimension Value Code" <> ''
- Source: Codeunit408.txt:342
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).Dimension Value Code [Field 4, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Same Code")
    - Unresolved incoming values: DefaultDim."Dimension Value Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimSetEntry.FINDFIRST OR                            (DefaultDim."Dimension Value Code" <> DimSetEntry."Dimension Value Code")
- Source: Codeunit408.txt:343
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).Dimension Value Code [Field 4, Code20]
  - DimSetEntry -> Table 480 (Dimension Set Entry).Dimension Value Code [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Same Code") -> IF (DefaultDim."Dimension Value Code" <> '') = True
    - Unresolved incoming values: DefaultDim."Dimension Value Code", DimSetEntry."Dimension Value Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim."No." = ''
- Source: Codeunit408.txt:346
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Same Code") -> IF (DefaultDim."Dimension Value Code" <> '') = True -> IF (NOT DimSetEntry.FINDFIRST OR                            (DefaultDim."Dimension Value Code" <> DimSe…) = True
    - Unresolved incoming values: DefaultDim."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimSetEntry.FINDFIRST
- Source: Codeunit408.txt:365
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Same Code") -> IF (DefaultDim."Dimension Value Code" <> '') = False
    - Unresolved incoming values: DimSetEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim."No." = ''
- Source: Codeunit408.txt:366
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Same Code") -> IF (DefaultDim."Dimension Value Code" <> '') = False -> IF (DimSetEntry.FINDFIRST) = True
    - Unresolved incoming values: DefaultDim."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimSetEntry.FINDFIRST
- Source: Codeunit408.txt:385
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"No Code")
    - Unresolved incoming values: DimSetEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim."No." = ''
- Source: Codeunit408.txt:386
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"No Code") -> IF (DimSetEntry.FINDFIRST) = True
    - Unresolved incoming values: DefaultDim."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.TypeToTableID5

CASE condition: Type
- Source: Codeunit408.txt:719
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 18.CustBlockedErrorMessage

IF condition: Transaction
- Source: Table18.txt:1485
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Transaction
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

### Codeunit 408.CheckBlockedDimAndValues

IF condition: DimSetID = 0
- Source: Codeunit408.txt:1119
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimSetID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimSetEntry.FINDSET
- Source: Codeunit408.txt:1123
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimSetID = 0) = True
    - Unresolved incoming values: DimSetEntry.FINDSET
  - Incoming path 2: IF (DimSetID = 0) = False
    - Unresolved incoming values: DimSetEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CheckDimComb

IF condition: NOT TempDimCombInitialized
- Source: Codeunit408.txt:440
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempDimCombInitialized
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimComb.ISEMPTY
- Source: Codeunit408.txt:442
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempDimCombInitialized) = True
    - Unresolved incoming values: DimComb.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempDimCombEmpty
- Source: Codeunit408.txt:446
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempDimCombInitialized) = True -> IF (DimComb.ISEMPTY) = True
    - TempDimCombEmpty := TRUE (source line 443)
  - Incoming path 2: IF (NOT TempDimCombInitialized) = True -> IF (DimComb.ISEMPTY) = False
    - Unresolved incoming values: TempDimCombEmpty
  - Incoming path 3: IF (NOT TempDimCombInitialized) = False
    - Unresolved incoming values: TempDimCombEmpty
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempDimBuf1.FINDSET
- Source: Codeunit408.txt:449
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempDimCombInitialized) = True -> IF (DimComb.ISEMPTY) = True -> IF (TempDimCombEmpty) = True
    - Unresolved incoming values: TempDimBuf1.FINDSET
  - Incoming path 2: IF (NOT TempDimCombInitialized) = True -> IF (DimComb.ISEMPTY) = False -> IF (TempDimCombEmpty) = True
    - Unresolved incoming values: TempDimBuf1.FINDSET
  - Incoming path 3: IF (NOT TempDimCombInitialized) = False -> IF (TempDimCombEmpty) = True
    - Unresolved incoming values: TempDimBuf1.FINDSET
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimFilter = ''
- Source: Codeunit408.txt:456
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempDimCombInitialized) = True -> IF (DimComb.ISEMPTY) = True -> IF (TempDimCombEmpty) = True -> IF (NOT TempDimBuf1.FINDSET) = True
    - Unresolved incoming values: DimFilter
  - Incoming path 2: IF (NOT TempDimCombInitialized) = True -> IF (DimComb.ISEMPTY) = False -> IF (TempDimCombEmpty) = True -> IF (NOT TempDimBuf1.FINDSET) = True
    - Unresolved incoming values: DimFilter
  - Incoming path 3: IF (NOT TempDimCombInitialized) = False -> IF (TempDimCombEmpty) = True -> IF (NOT TempDimBuf1.FINDSET) = True
    - Unresolved incoming values: DimFilter
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FilterTooLong
- Source: Codeunit408.txt:462
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempDimCombInitialized) = True -> IF (DimComb.ISEMPTY) = True -> IF (TempDimCombEmpty) = True -> IF (NOT TempDimBuf1.FINDSET) = True -> IF (DimFilter = '') = True
    - Unresolved incoming values: FilterTooLong
  - Incoming path 2: IF (NOT TempDimCombInitialized) = True -> IF (DimComb.ISEMPTY) = False -> IF (TempDimCombEmpty) = True -> IF (NOT TempDimBuf1.FINDSET) = True -> IF (DimFilter = '') = True
    - Unresolved incoming values: FilterTooLong
  - Incoming path 3: IF (NOT TempDimCombInitialized) = False -> IF (TempDimCombEmpty) = True -> IF (NOT TempDimBuf1.FINDSET) = True -> IF (DimFilter = '') = True
    - Unresolved incoming values: FilterTooLong
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimComb.FINDSET
- Source: Codeunit408.txt:465
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempDimCombInitialized) = True -> IF (DimComb.ISEMPTY) = True -> IF (TempDimCombEmpty) = True -> IF (NOT TempDimBuf1.FINDSET) = True -> IF (DimFilter = '') = True -> IF (NOT FilterTooLong) = True
    - Unresolved incoming values: DimComb.FINDSET
  - Incoming path 2: IF (NOT TempDimCombInitialized) = True -> IF (DimComb.ISEMPTY) = False -> IF (TempDimCombEmpty) = True -> IF (NOT TempDimBuf1.FINDSET) = True -> IF (DimFilter = '') = True -> IF (NOT FilterTooLong) = True
    - Unresolved incoming values: DimComb.FINDSET
  - Incoming path 3: IF (NOT TempDimCombInitialized) = False -> IF (TempDimCombEmpty) = True -> IF (NOT TempDimBuf1.FINDSET) = True -> IF (DimFilter = '') = True -> IF (NOT FilterTooLong) = True
    - Unresolved incoming values: DimComb.FINDSET
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT                  CheckDimValueComb(                    TempDimBuf1."Dimension Code",TempDimBuf1."Dimension Value Code",                    CurrentDimCode,CurrentDimValCode)
- Source: Codeunit408.txt:477
- Table field references:
  - TempDimBuf1 -> Table 360 (Dimension Buffer).Dimension Code [Field 3, Code20]
  - TempDimBuf1 -> Table 360 (Dimension Buffer).Dimension Value Code [Field 4, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempDimCombInitialized) = True -> IF (DimComb.ISEMPTY) = True -> IF (TempDimCombEmpty) = True -> IF (NOT TempDimBuf1.FINDSET) = True -> IF (DimFilter = '') = True -> IF (NOT FilterTooLong) = False
    - CurrentDimCode := TempDimBuf1."Dimension Code" (source line 473)
      - Upstream TempDimBuf1."Dimension Code" has no tracked assignment on this path
    - CurrentDimValCode := TempDimBuf1."Dimension Value Code" (source line 474)
      - Upstream TempDimBuf1."Dimension Value Code" has no tracked assignment on this path
    - Unresolved incoming values: TempDimBuf1."Dimension Code", TempDimBuf1."Dimension Value Code"
  - Incoming path 2: IF (NOT TempDimCombInitialized) = True -> IF (DimComb.ISEMPTY) = False -> IF (TempDimCombEmpty) = True -> IF (NOT TempDimBuf1.FINDSET) = True -> IF (DimFilter = '') = True -> IF (NOT FilterTooLong) = False
    - CurrentDimCode := TempDimBuf1."Dimension Code" (source line 473)
      - Upstream TempDimBuf1."Dimension Code" has no tracked assignment on this path
    - CurrentDimValCode := TempDimBuf1."Dimension Value Code" (source line 474)
      - Upstream TempDimBuf1."Dimension Value Code" has no tracked assignment on this path
    - Unresolved incoming values: TempDimBuf1."Dimension Code", TempDimBuf1."Dimension Value Code"
  - Incoming path 3: IF (NOT TempDimCombInitialized) = False -> IF (TempDimCombEmpty) = True -> IF (NOT TempDimBuf1.FINDSET) = True -> IF (DimFilter = '') = True -> IF (NOT FilterTooLong) = False
    - CurrentDimCode := TempDimBuf1."Dimension Code" (source line 473)
      - Upstream TempDimBuf1."Dimension Code" has no tracked assignment on this path
    - CurrentDimValCode := TempDimBuf1."Dimension Value Code" (source line 474)
      - Upstream TempDimBuf1."Dimension Value Code" has no tracked assignment on this path
    - Unresolved incoming values: TempDimBuf1."Dimension Code", TempDimBuf1."Dimension Value Code"
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT                  CheckDimValueComb(                    CurrentDimCode,CurrentDimValCode,                    TempDimBuf1."Dimension Code",TempDimBuf1."Dimension Value Code")
- Source: Codeunit408.txt:483
- Table field references:
  - TempDimBuf1 -> Table 360 (Dimension Buffer).Dimension Code [Field 3, Code20]
  - TempDimBuf1 -> Table 360 (Dimension Buffer).Dimension Value Code [Field 4, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimComb.ISEMPTY) = True -> IF (TempDimCombEmpty) = True -> IF (NOT TempDimBuf1.FINDSET) = True -> IF (DimFilter = '') = True -> IF (NOT FilterTooLong) = False -> IF (NOT                  CheckDimValueComb(                    TempDimBuf1."Dimension Code",TempDimBuf1…) = True
    - Unresolved incoming values: CurrentDimCode, CurrentDimValCode, TempDimBuf1."Dimension Code", TempDimBuf1."Dimension Value Code"
  - Incoming path 2: IF (DimComb.ISEMPTY) = False -> IF (TempDimCombEmpty) = True -> IF (NOT TempDimBuf1.FINDSET) = True -> IF (DimFilter = '') = True -> IF (NOT FilterTooLong) = False -> IF (NOT                  CheckDimValueComb(                    TempDimBuf1."Dimension Code",TempDimBuf1…) = True
    - Unresolved incoming values: CurrentDimCode, CurrentDimValCode, TempDimBuf1."Dimension Code", TempDimBuf1."Dimension Value Code"
  - Incoming path 3: IF (NOT TempDimCombInitialized) = False -> IF (TempDimCombEmpty) = True -> IF (NOT TempDimBuf1.FINDSET) = True -> IF (DimFilter = '') = True -> IF (NOT FilterTooLong) = False -> IF (NOT                  CheckDimValueComb(                    TempDimBuf1."Dimension Code",TempDimBuf1…) = True
    - Unresolved incoming values: CurrentDimCode, CurrentDimValCode, TempDimBuf1."Dimension Code", TempDimBuf1."Dimension Value Code"
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempDimBuf1.FINDSET
- Source: Codeunit408.txt:498
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempDimCombInitialized) = True -> CASE 
    - Unresolved incoming values: TempDimBuf1.FINDSET
  - Incoming path 2: CASE 
    - Unresolved incoming values: TempDimBuf1.FINDSET
  - Incoming path 3: CASE 
    - Unresolved incoming values: TempDimBuf1.FINDSET
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT                    CheckDimValueComb(                      TempDimBuf1."Dimension Code",TempDimBuf1."Dimension Value Code",                      CurrentDimCode,CurrentDimValCode)
- Source: Codeunit408.txt:509
- Table field references:
  - TempDimBuf1 -> Table 360 (Dimension Buffer).Dimension Code [Field 3, Code20]
  - TempDimBuf1 -> Table 360 (Dimension Buffer).Dimension Value Code [Field 4, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: TempDimBuf1."Dimension Code", TempDimBuf1."Dimension Value Code", CurrentDimCode, CurrentDimValCode
  - Incoming path 2: CASE 
    - Unresolved incoming values: TempDimBuf1."Dimension Code", TempDimBuf1."Dimension Value Code", CurrentDimCode, CurrentDimValCode
  - Incoming path 3: CASE  -> IF (TempDimBuf1.FINDSET) = True -> CASE 
    - Unresolved incoming values: TempDimBuf1."Dimension Code", TempDimBuf1."Dimension Value Code", CurrentDimCode, CurrentDimValCode
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimComb.GET(CurrentDimCode,TempDimBuf1."Dimension Code")
- Source: Codeunit408.txt:517
- Table field references:
  - TempDimBuf1 -> Table 360 (Dimension Buffer).Dimension Code [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (NOT                    CheckDimValueComb(                      TempDimBuf1."Dimension Code",TempDim…) = True -> CASE 
    - Unresolved incoming values: CurrentDimCode, TempDimBuf1."Dimension Code"
  - Incoming path 2: CASE 
    - Unresolved incoming values: CurrentDimCode, TempDimBuf1."Dimension Code"
  - Incoming path 3: CASE 
    - Unresolved incoming values: CurrentDimCode, TempDimBuf1."Dimension Code"
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimComb."Combination Restriction" = DimComb."Combination Restriction"::Blocked
- Source: Codeunit408.txt:518
- Table field references:
  - DimComb -> Table 350 (Dimension Combination).Combination Restriction [Field 3, Option]
- Option member: Combination Restriction::Blocked - resolved; allowed values: Limited, Blocked
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (NOT                    CheckDimValueComb(                      TempDimBuf1."Dimension Code",TempDim…) = True -> CASE  -> IF (DimComb.GET(CurrentDimCode,TempDimBuf1."Dimension Code")) = True
    - Unresolved incoming values: DimComb."Combination Restriction"
  - Incoming path 2: CASE  -> IF (DimComb.GET(CurrentDimCode,TempDimBuf1."Dimension Code")) = True
    - Unresolved incoming values: DimComb."Combination Restriction"
  - Incoming path 3: CASE  -> IF (DimComb.GET(CurrentDimCode,TempDimBuf1."Dimension Code")) = True
    - Unresolved incoming values: DimComb."Combination Restriction"
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT                    CheckDimValueComb(                      CurrentDimCode,CurrentDimValCode,TempDimBuf1."Dimension Code",                      TempDimBuf1."Dimension Value Code")
- Source: Codeunit408.txt:525
- Table field references:
  - TempDimBuf1 -> Table 360 (Dimension Buffer).Dimension Code [Field 3, Code20]
  - TempDimBuf1 -> Table 360 (Dimension Buffer).Dimension Value Code [Field 4, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: CurrentDimCode, CurrentDimValCode, TempDimBuf1."Dimension Code", TempDimBuf1."Dimension Value Code"
  - Incoming path 2: CASE 
    - Unresolved incoming values: CurrentDimCode, CurrentDimValCode, TempDimBuf1."Dimension Code", TempDimBuf1."Dimension Value Code"
  - Incoming path 3: CASE  -> IF (DimComb.GET(CurrentDimCode,TempDimBuf1."Dimension Code")) = True -> IF (DimComb."Combination Restriction" = DimComb."Combination Restriction"::Blocked) = True -> CASE 
    - Unresolved incoming values: CurrentDimCode, CurrentDimValCode, TempDimBuf1."Dimension Code", TempDimBuf1."Dimension Value Code"
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5700.GetPurchasesFilter2

IF condition: NOT HasGotPurchUserSetup
- Source: Codeunit5700.txt:68
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HasGotPurchUserSetup
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup.GET(UserCode) AND (UserCode <> '')
- Source: Codeunit5700.txt:72
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HasGotPurchUserSetup) = True
    - Unresolved incoming values: UserCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup."Purchase Resp. Ctr. Filter" <> ''
- Source: Codeunit5700.txt:73
- Table field references:
  - UserSetup -> Table 91 (User Setup).Purchase Resp. Ctr. Filter [Field 5701, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HasGotPurchUserSetup) = True -> IF (UserSetup.GET(UserCode) AND (UserCode <> '')) = True
    - Unresolved incoming values: UserSetup."Purchase Resp. Ctr. Filter"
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

### Codeunit 5700.GetServiceFilter2

IF condition: NOT HasGotServUserSetup
- Source: Codeunit5700.txt:82
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HasGotServUserSetup
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup.GET(UserCode) AND (UserCode <> '')
- Source: Codeunit5700.txt:86
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HasGotServUserSetup) = True
    - Unresolved incoming values: UserCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup."Service Resp. Ctr. Filter" <> ''
- Source: Codeunit5700.txt:87
- Table field references:
  - UserSetup -> Table 91 (User Setup).Service Resp. Ctr. Filter [Field 5900, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HasGotServUserSetup) = True -> IF (UserSetup.GET(UserCode) AND (UserCode <> '')) = True
    - Unresolved incoming values: UserSetup."Service Resp. Ctr. Filter"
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

### Table 377.TranslateObject

IF condition: Object.GET(ObjectType,ObjectID)
- Source: Table377.txt:55
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ObjectType, ObjectID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 5902.GetNextLineNo

IF condition: ServiceLine.FIND('+')
- Source: Table5902.txt:4247
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ServiceLine.GET(ServiceLineSource."Document Type",ServiceLineSource."Document No.",ServiceLineSource."Line No.")
- Source: Table5902.txt:4248
- Table field references:
  - ServiceLineSource -> Table 5902 (Service Line).Document Type [Field 1, Option]
  - ServiceLineSource -> Table 5902 (Service Line).Document No. [Field 3, Code20]
  - ServiceLineSource -> Table 5902 (Service Line).Line No. [Field 4, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ServiceLine.FIND('+')) = True
    - Unresolved incoming values: ServiceLineSource."Document Type", ServiceLineSource."Document No.", ServiceLineSource."Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BelowxRec
- Source: Table5902.txt:4251
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ServiceLine.FIND('+')) = True -> IF (NOT ServiceLine.GET(ServiceLineSource."Document Type",ServiceLineSource."Document No.",ServiceLineS…) = False
    - Unresolved incoming values: BelowxRec
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServiceLine.NEXT(-1) = 0
- Source: Table5902.txt:4255
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ServiceLine.FIND('+')) = True -> IF (NOT ServiceLine.GET(ServiceLineSource."Document Type",ServiceLineSource."Document No.",ServiceLineS…) = False -> IF (BelowxRec) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NextLineNo = 0
- Source: Table5902.txt:4267
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServiceLine.FIND('+')) = True -> IF (NOT ServiceLine.GET(ServiceLineSource."Document Type",ServiceLineSource."Document No.",ServiceLineS…) = True
    - NextLineNo := ServiceLine."Line No." + LineStep (source line 4249)
      - Upstream ServiceLine."Line No." has no tracked assignment on this path
      - Depends on LineStep assigned 10000 at line 4243
  - Incoming path 2: IF (ServiceLine.FIND('+')) = True -> IF (NOT ServiceLine.GET(ServiceLineSource."Document Type",ServiceLineSource."Document No.",ServiceLineS…) = False -> IF (BelowxRec) = True
    - NextLineNo := ServiceLine."Line No." + LineStep (source line 4253)
      - Upstream ServiceLine."Line No." has no tracked assignment on this path
      - Depends on LineStep assigned 10000 at line 4243
  - Incoming path 3: IF (ServiceLine.FIND('+')) = True -> IF (NOT ServiceLine.GET(ServiceLineSource."Document Type",ServiceLineSource."Document No.",ServiceLineS…) = False -> IF (BelowxRec) = False -> IF (ServiceLine.NEXT(-1) = 0) = True
    - NextLineNo := 0 (source line 4242)
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServiceLine.GET("Document Type","Document No.",NextLineNo)
- Source: Table5902.txt:4270
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ServiceLine.FIND('+')) = True -> IF (NOT ServiceLine.GET(ServiceLineSource."Document Type",ServiceLineSource."Document No.",ServiceLineS…) = True -> IF (NextLineNo = 0) = True
    - NextLineNo := ROUND((LowLineNo + HighLineNo) / 2,1,'<') (source line 4268)
      - Upstream LowLineNo has no tracked assignment on this path
      - Upstream HighLineNo has no tracked assignment on this path
  - Incoming path 2: IF (ServiceLine.FIND('+')) = True -> IF (NOT ServiceLine.GET(ServiceLineSource."Document Type",ServiceLineSource."Document No.",ServiceLineS…) = False -> IF (BelowxRec) = True -> IF (NextLineNo = 0) = True
    - NextLineNo := ROUND((LowLineNo + HighLineNo) / 2,1,'<') (source line 4268)
      - Upstream LowLineNo has no tracked assignment on this path
      - Upstream HighLineNo has no tracked assignment on this path
  - Incoming path 3: IF (ServiceLine.FIND('+')) = True -> IF (NOT ServiceLine.GET(ServiceLineSource."Document Type",ServiceLineSource."Document No.",ServiceLineS…) = False -> IF (BelowxRec) = False -> IF (ServiceLine.NEXT(-1) = 0) = True -> IF (NextLineNo = 0) = True
    - NextLineNo := ROUND((LowLineNo + HighLineNo) / 2,1,'<') (source line 4268)
      - Upstream LowLineNo has no tracked assignment on this path
      - Upstream HighLineNo has no tracked assignment on this path
  - 7 additional incoming paths omitted.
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

### Codeunit 408.CheckDim

IF condition: Dim.GET(DimCode)
- Source: Codeunit408.txt:1070
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Dim.Blocked
- Source: Codeunit408.txt:1071
- Table field references:
  - Dim -> Table 348 (Dimension).Blocked [Field 6, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Dim.GET(DimCode)) = True
    - Unresolved incoming values: Dim.Blocked
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CheckDimValue

IF condition: (DimCode <> '') AND (DimValCode <> '')
- Source: Codeunit408.txt:1088
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimCode, DimValCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimVal.GET(DimCode,DimValCode)
- Source: Codeunit408.txt:1089
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((DimCode <> '') AND (DimValCode <> '')) = True
    - Unresolved incoming values: DimCode, DimValCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimVal.Blocked
- Source: Codeunit408.txt:1090
- Table field references:
  - DimVal -> Table 349 (Dimension Value).Blocked [Field 6, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((DimCode <> '') AND (DimValCode <> '')) = True -> IF (DimVal.GET(DimCode,DimValCode)) = True
    - Unresolved incoming values: DimVal.Blocked
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (DimVal."Dimension Value Type" IN                   [DimVal."Dimension Value Type"::Standard,                    DimVal."Dimension Value Type"::"Begin-Total"])
- Source: Codeunit408.txt:1096
- Table field references:
  - DimVal -> Table 349 (Dimension Value).Dimension Value Type [Field 4, Option]
- Option member: Dimension Value Type::Standard - resolved; allowed values: Standard, Heading, Total, Begin-Total, End-Total
- Option member: Dimension Value Type::Begin-Total - resolved; allowed values: Standard, Heading, Total, Begin-Total, End-Total
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((DimCode <> '') AND (DimValCode <> '')) = True -> IF (DimVal.GET(DimCode,DimValCode)) = True -> IF (DimVal.Blocked) = True
    - Unresolved incoming values: DimVal."Dimension Value Type"
  - Incoming path 2: IF ((DimCode <> '') AND (DimValCode <> '')) = True -> IF (DimVal.GET(DimCode,DimValCode)) = True -> IF (DimVal.Blocked) = False
    - Unresolved incoming values: DimVal."Dimension Value Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CheckDimValueComb

IF condition: DimValComb.GET(Dim1,Dim1Value,Dim2,Dim2Value)
- Source: Codeunit408.txt:540
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Dim1, Dim1Value, Dim2, Dim2Value
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 352 — Default Dimension | DELETE | 1 | 0 |
| Table 5901 — Service Item Line | DELETE | 1 | 0 |
| Table 5936 — Service Document Register | DELETE | 1 | 0 |
| Table 5965 — Service Contract Header | DELETE | 1 | 0 |
| Table 5972 — Contract/Service Discount | DELETE | 1 | 0 |
| Table 97 — Comment Line | DELETE | 1 | 1 |
| Table 172 — Standard Customer Sales Code | DELETEALL | 1 | 0 |
| Table 222 — Ship-to Address | DELETEALL | 1 | 0 |
| Table 287 — Customer Bank Account | DELETEALL | 1 | 0 |
| Table 290 — VAT Amount Line | DELETEALL | 1 | 0 |
| Table 330 — Currency Exchange Rate | DELETEALL | 1 | 0 |
| Table 337 — Reservation Entry | DELETEALL | 1 | 0 |
| Table 352 — Default Dimension | DELETEALL | 1 | 0 |
| Table 459 — Sales Prepayment % | DELETEALL | 1 | 0 |
| Table 480 — Dimension Set Entry | DELETEALL | 1 | 0 |
| Table 5717 — Item Cross Reference | DELETEALL | 1 | 0 |
| Table 5765 — Warehouse Request | DELETEALL | 1 | 0 |
| Table 5901 — Service Item Line | DELETEALL | 2 | 0 |
| Table 5902 — Service Line | DELETEALL | 5 | 0 |
| Table 5906 — Service Comment Line | DELETEALL | 3 | 0 |
| Table 5910 — Service Hour | DELETEALL | 1 | 0 |
| Table 5912 — Service Document Log | DELETEALL | 2 | 0 |
| Table 5914 — Loaner Entry | DELETEALL | 1 | 0 |
| Table 5936 — Service Document Register | DELETEALL | 4 | 0 |
| Table 5940 — Service Item | DELETEALL | 1 | 0 |
| Table 5950 — Service Order Allocation | DELETEALL | 1 | 0 |
| Table 5964 — Service Contract Line | DELETEALL | 1 | 0 |
| Table 5965 — Service Contract Header | DELETEALL | 1 | 0 |
| Table 5971 — Filed Contract Line | DELETEALL | 1 | 0 |
| Table 7002 — Sales Price | DELETEALL | 1 | 0 |
| Table 7004 — Sales Line Discount | DELETEALL | 1 | 0 |
| Table 871 — Social Listening Search Topic | DELETEALL | 1 | 0 |
| Table 97 — Comment Line | DELETEALL | 1 | 0 |
| Table 290 — VAT Amount Line | INSERT | 1 | 0 |
| Table 337 — Reservation Entry | INSERT | 1 | 0 |
| Table 352 — Default Dimension | INSERT | 1 | 0 |
| Table 36 — Sales Header | INSERT | 3 | 0 |
| Table 480 — Dimension Set Entry | INSERT | 2 | 0 |
| Table 5900 — Service Header | INSERT | 2 | 0 |
| Table 5902 — Service Line | INSERT | 9 | 0 |
| Table 5906 — Service Comment Line | INSERT | 2 | 1 |
| Table 5907 — Service Ledger Entry | INSERT | 3 | 0 |
| Table 5910 — Service Hour | INSERT | 1 | 0 |
| Table 5934 — Service Register | INSERT | 1 | 0 |
| Table 5936 — Service Document Register | INSERT | 3 | 0 |
| Table 5940 — Service Item | INSERT | 1 | 0 |
| Table 5964 — Service Contract Line | INSERT | 1 | 0 |
| Table 5965 — Service Contract Header | INSERT | 2 | 0 |
| Table 5967 — Contract Change Log | INSERT | 1 | 0 |
| Table 5969 — Contract Gain/Loss Entry | INSERT | 1 | 0 |
| Table 5970 — Filed Service Contract Header | INSERT | 1 | 0 |
| Table 5971 — Filed Contract Line | INSERT | 1 | 0 |
| Table 5972 — Contract/Service Discount | INSERT | 1 | 0 |
| Table 18 — Customer | MODIFY | 5 | 1 |
| Table 290 — VAT Amount Line | MODIFY | 4 | 0 |
| Table 309 — No. Series Line | MODIFY | 3 | 1 |
| Table 337 — Reservation Entry | MODIFY | 1 | 0 |
| Table 352 — Default Dimension | MODIFY | 1 | 0 |
| Table 413 — IC Partner | MODIFY | 2 | 0 |
| Table 5900 — Service Header | MODIFY | 2 | 0 |
| Table 5901 — Service Item Line | MODIFY | 6 | 0 |
| Table 5902 — Service Line | MODIFY | 21 | 0 |
| Table 5907 — Service Ledger Entry | MODIFY | 4 | 0 |
| Table 5940 — Service Item | MODIFY | 1 | 0 |
| Table 5964 — Service Contract Line | MODIFY | 7 | 0 |
| Table 5965 — Service Contract Header | MODIFY | 10 | 0 |
| Table 5970 — Filed Service Contract Header | MODIFY | 1 | 0 |
| Table 2000000068 — Record Link | MODIFYALL | 1 | 0 |
| Table 5902 — Service Line | MODIFYALL | 1 | 0 |
| Table 5940 — Service Item | MODIFYALL | 1 | 0 |
| Table 5964 — Service Contract Line | MODIFYALL | 1 | 0 |
| Table 5965 — Service Contract Header | MODIFYALL | 2 | 0 |
| Table 1003 — Job Planning Line | READ | 9 | 0 |
| Table 14 — Location | READ | 4 | 0 |
| Table 15 — G/L Account | READ | 14 | 0 |
| Table 156 — Resource | READ | 4 | 0 |
| Table 167 — Job | READ | 3 | 0 |
| Table 172 — Standard Customer Sales Code | READ | 1 | 0 |
| Table 18 — Customer | READ | 53 | 1 |
| Table 200 — Work Type | READ | 1 | 0 |
| Table 2000000068 — Record Link | READ | 3 | 0 |
| Table 204 — Unit of Measure | READ | 2 | 0 |
| Table 205 — Resource Unit of Measure | READ | 1 | 0 |
| Table 21 — Cust. Ledger Entry | READ | 34 | 0 |
| Table 222 — Ship-to Address | READ | 3 | 0 |
| Table 225 — Post Code | READ | 3 | 1 |
| Table 242 — Source Code Setup | READ | 3 | 0 |
| Table 25 — Vendor Ledger Entry | READ | 3 | 0 |
| Table 27 — Item | READ | 5 | 0 |
| Table 270 — Bank Account | READ | 1 | 0 |
| Table 287 — Customer Bank Account | READ | 4 | 0 |
| Table 289 — Payment Method | READ | 2 | 0 |
| Table 290 — VAT Amount Line | READ | 3 | 0 |
| Table 3 — Payment Terms | READ | 2 | 0 |
| Table 30 — Item Translation | READ | 1 | 0 |
| Table 308 — No. Series | READ | 14 | 1 |
| Table 309 — No. Series Line | READ | 12 | 1 |
| Table 310 — No. Series Relationship | READ | 8 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 5 | 1 |
| Table 312 — Purchases & Payables Setup | READ | 1 | 1 |
| Table 313 — Inventory Setup | READ | 2 | 1 |
| Table 32 — Item Ledger Entry | READ | 12 | 0 |
| Table 325 — VAT Posting Setup | READ | 1 | 0 |
| Table 330 — Currency Exchange Rate | READ | 4 | 0 |
| Table 337 — Reservation Entry | READ | 17 | 0 |
| Table 349 — Dimension Value | READ | 4 | 1 |
| Table 351 — Dimension Value Combination | READ | 1 | 0 |
| Table 352 — Default Dimension | READ | 25 | 0 |
| Table 36 — Sales Header | READ | 3 | 0 |
| Table 37 — Sales Line | READ | 15 | 1 |
| Table 4 — Currency | READ | 9 | 0 |
| Table 413 — IC Partner | READ | 2 | 0 |
| Table 459 — Sales Prepayment % | READ | 3 | 0 |
| Table 480 — Dimension Set Entry | READ | 39 | 1 |
| Table 50 — Accounting Period | READ | 2 | 0 |
| Table 50022 — KPC Zone | READ | 4 | 1 |
| Table 5050 — Contact | READ | 23 | 0 |
| Table 5054 — Contact Business Relation | READ | 52 | 0 |
| Table 5079 — Marketing Setup | READ | 1 | 0 |
| Table 5401 — Item Variant | READ | 1 | 0 |
| Table 5402 — Unit of Measure Translation | READ | 3 | 0 |
| Table 5700 — Stockkeeping Unit | READ | 1 | 0 |
| Table 5714 — Responsibility Center | READ | 1 | 0 |
| Table 5717 — Item Cross Reference | READ | 3 | 0 |
| Table 5722 — Item Category | READ | 1 | 0 |
| Table 5765 — Warehouse Request | READ | 3 | 0 |
| Table 5767 — Warehouse Activity Line | READ | 5 | 0 |
| Table 5769 — Warehouse Setup | READ | 2 | 1 |
| Table 5790 — Shipping Agent Services | READ | 3 | 0 |
| Table 5802 — Value Entry | READ | 4 | 0 |
| Table 5900 — Service Header | READ | 17 | 0 |
| Table 5901 — Service Item Line | READ | 108 | 0 |
| Table 5902 — Service Line | READ | 158 | 0 |
| Table 5905 — Service Cost | READ | 2 | 0 |
| Table 5906 — Service Comment Line | READ | 18 | 0 |
| Table 5907 — Service Ledger Entry | READ | 31 | 0 |
| Table 5910 — Service Hour | READ | 4 | 0 |
| Table 5911 — Service Mgt. Setup | READ | 30 | 1 |
| Table 5912 — Service Document Log | READ | 4 | 0 |
| Table 5913 — Loaner | READ | 1 | 0 |
| Table 5914 — Loaner Entry | READ | 7 | 0 |
| Table 5917 — Fault Reason Code | READ | 4 | 0 |
| Table 5927 — Repair Status | READ | 1 | 0 |
| Table 5934 — Service Register | READ | 1 | 0 |
| Table 5936 — Service Document Register | READ | 37 | 0 |
| Table 5940 — Service Item | READ | 16 | 0 |
| Table 5941 — Service Item Component | READ | 2 | 0 |
| Table 5950 — Service Order Allocation | READ | 4 | 0 |
| Table 5964 — Service Contract Line | READ | 173 | 0 |
| Table 5965 — Service Contract Header | READ | 47 | 0 |
| Table 5966 — Contract Group | READ | 1 | 0 |
| Table 5967 — Contract Change Log | READ | 2 | 0 |
| Table 5969 — Contract Gain/Loss Entry | READ | 1 | 0 |
| Table 5970 — Filed Service Contract Header | READ | 6 | 0 |
| Table 5971 — Filed Contract Line | READ | 1 | 0 |
| Table 5972 — Contract/Service Discount | READ | 4 | 0 |
| Table 5973 — Service Contract Account Group | READ | 7 | 0 |
| Table 5990 — Service Shipment Header | READ | 14 | 0 |
| Table 5991 — Service Shipment Line | READ | 9 | 0 |
| Table 5992 — Service Invoice Header | READ | 1 | 0 |
| Table 5994 — Service Cr.Memo Header | READ | 1 | 0 |
| Table 6502 — Item Tracking Code | READ | 1 | 0 |
| Table 6635 — Return Reason | READ | 1 | 0 |
| Table 7 — Standard Text | READ | 7 | 0 |
| Table 7002 — Sales Price | READ | 2 | 0 |
| Table 7004 — Sales Line Discount | READ | 2 | 0 |
| Table 7030 — Campaign Target Group | READ | 4 | 0 |
| Table 7301 — Warehouse Employee | READ | 6 | 1 |
| Table 7303 — Bin Type | READ | 1 | 0 |
| Table 7321 — Warehouse Shipment Line | READ | 5 | 0 |
| Table 7354 — Bin | READ | 1 | 0 |
| Table 79 — Company Information | READ | 5 | 1 |
| Table 800 — Online Map Setup | READ | 1 | 0 |
| Table 827 — DO Payment Credit Card | READ | 1 | 0 |
| Table 871 — Social Listening Search Topic | READ | 1 | 0 |
| Table 91 — User Setup | READ | 9 | 1 |
| Table 92 — Customer Posting Group | READ | 1 | 0 |
| Table 97 — Comment Line | READ | 9 | 0 |
| Table 98 — General Ledger Setup | READ | 8 | 0 |
| Table 99000880 — Order Promising Line | READ | 4 | 0 |
| Table 13 — Salesperson/Purchaser | REF | 8 | 0 |
| Table 15 — G/L Account | REF | 6 | 0 |
| Table 152 — Resource Group | REF | 1 | 0 |
| Table 156 — Resource | REF | 5 | 0 |
| Table 167 — Job | REF | 11 | 0 |
| Table 18 — Customer | REF | 15 | 0 |
| Table 23 — Vendor | REF | 2 | 0 |
| Table 27 — Item | REF | 5 | 0 |
| Table 270 — Bank Account | REF | 2 | 0 |
| Table 360 — Dimension Buffer | REF | 2 | 0 |
| Table 413 — IC Partner | REF | 2 | 0 |
| Table 5071 — Campaign | REF | 1 | 0 |
| Table 5105 — Customer Template | REF | 1 | 0 |
| Table 5200 — Employee | REF | 1 | 0 |
| Table 5600 — Fixed Asset | REF | 3 | 0 |
| Table 5628 — Insurance | REF | 1 | 0 |
| Table 5714 — Responsibility Center | REF | 13 | 0 |
| Table 5723 — Product Group | REF | 1 | 1 |
| Table 5800 — Item Charge | REF | 2 | 0 |
| Table 5900 — Service Header | REF | 2 | 0 |
| Table 5902 — Service Line | REF | 12 | 0 |
| Table 5903 — Service Order Type | REF | 7 | 0 |
| Table 5904 — Service Item Group | REF | 1 | 0 |
| Table 5905 — Service Cost | REF | 1 | 0 |
| Table 5940 — Service Item | REF | 1 | 0 |
| Table 5965 — Service Contract Header | REF | 8 | 0 |
| Table 5968 — Service Contract Template | REF | 3 | 0 |
| Table 849 — Cash Flow Manual Revenue | REF | 1 | 0 |
| Table 850 — Cash Flow Manual Expense | REF | 1 | 0 |
| Table 99000754 — Work Center | REF | 1 | 0 |
| Table 10 — Shipment Method | RELATION | 2 | 0 |
| Table 1001 — Job Task | RELATION | 1 | 0 |
| Table 14 — Location | RELATION | 10 | 0 |
| Table 15 — G/L Account | RELATION | 12 | 0 |
| Table 152 — Resource Group | RELATION | 1 | 0 |
| Table 156 — Resource | RELATION | 5 | 0 |
| Table 167 — Job | RELATION | 5 | 1 |
| Table 18 — Customer | RELATION | 31 | 0 |
| Table 200 — Work Type | RELATION | 1 | 0 |
| Table 2000000120 — User | RELATION | 3 | 0 |
| Table 204 — Unit of Measure | RELATION | 2 | 0 |
| Table 205 — Resource Unit of Measure | RELATION | 1 | 0 |
| Table 222 — Ship-to Address | RELATION | 6 | 0 |
| Table 225 — Post Code | RELATION | 23 | 0 |
| Table 23 — Vendor | RELATION | 1 | 0 |
| Table 231 — Reason Code | RELATION | 3 | 0 |
| Table 250 — Gen. Business Posting Group | RELATION | 3 | 0 |
| Table 251 — Gen. Product Posting Group | RELATION | 1 | 0 |
| Table 258 — Transaction Type | RELATION | 2 | 0 |
| Table 259 — Transport Method | RELATION | 2 | 0 |
| Table 27 — Item | RELATION | 23 | 0 |
| Table 270 — Bank Account | RELATION | 1 | 0 |
| Table 282 — Entry/Exit Point | RELATION | 2 | 0 |
| Table 284 — Area | RELATION | 4 | 0 |
| Table 285 — Transaction Specification | RELATION | 2 | 0 |
| Table 286 — Territory | RELATION | 1 | 0 |
| Table 287 — Customer Bank Account | RELATION | 1 | 0 |
| Table 289 — Payment Method | RELATION | 2 | 0 |
| Table 291 — Shipping Agent | RELATION | 3 | 0 |
| Table 292 — Reminder Terms | RELATION | 1 | 0 |
| Table 3 — Payment Terms | RELATION | 4 | 0 |
| Table 308 — No. Series | RELATION | 5 | 0 |
| Table 318 — Tax Area | RELATION | 3 | 0 |
| Table 321 — Tax Group | RELATION | 1 | 0 |
| Table 323 — VAT Business Posting Group | RELATION | 3 | 0 |
| Table 324 — VAT Product Posting Group | RELATION | 1 | 0 |
| Table 340 — Customer Discount Group | RELATION | 3 | 0 |
| Table 348 — Dimension | RELATION | 12 | 0 |
| Table 349 — Dimension Value | RELATION | 12 | 0 |
| Table 4 — Currency | RELATION | 7 | 0 |
| Table 413 — IC Partner | RELATION | 1 | 0 |
| Table 480 — Dimension Set Entry | RELATION | 3 | 0 |
| Table 5 — Finance Charge Terms | RELATION | 1 | 0 |
| Table 5050 — Contact | RELATION | 3 | 0 |
| Table 5401 — Item Variant | RELATION | 2 | 0 |
| Table 5404 — Item Unit of Measure | RELATION | 2 | 0 |
| Table 560 — VAT Clause | RELATION | 1 | 0 |
| Table 5714 — Responsibility Center | RELATION | 5 | 0 |
| Table 5722 — Item Category | RELATION | 1 | 0 |
| Table 5723 — Product Group | RELATION | 1 | 0 |
| Table 5790 — Shipping Agent Services | RELATION | 3 | 0 |
| Table 5900 — Service Header | RELATION | 1 | 0 |
| Table 5901 — Service Item Line | RELATION | 1 | 0 |
| Table 5902 — Service Line | RELATION | 1 | 0 |
| Table 5903 — Service Order Type | RELATION | 2 | 0 |
| Table 5904 — Service Item Group | RELATION | 1 | 0 |
| Table 5905 — Service Cost | RELATION | 1 | 0 |
| Table 5915 — Fault Area | RELATION | 1 | 0 |
| Table 5916 — Symptom Code | RELATION | 1 | 0 |
| Table 5917 — Fault Reason Code | RELATION | 1 | 0 |
| Table 5918 — Fault Code | RELATION | 1 | 0 |
| Table 5919 — Resolution Code | RELATION | 1 | 0 |
| Table 5940 — Service Item | RELATION | 3 | 0 |
| Table 5957 — Service Zone | RELATION | 4 | 0 |
| Table 5965 — Service Contract Header | RELATION | 7 | 0 |
| Table 5966 — Contract Group | RELATION | 2 | 0 |
| Table 5973 — Service Contract Account Group | RELATION | 1 | 0 |
| Table 5990 — Service Shipment Header | RELATION | 1 | 0 |
| Table 5992 — Service Invoice Header | RELATION | 1 | 0 |
| Table 6 — Customer Price Group | RELATION | 3 | 0 |
| Table 6080 — Service Price Group | RELATION | 1 | 0 |
| Table 6082 — Service Price Adjustment Group | RELATION | 1 | 0 |
| Table 6635 — Return Reason | RELATION | 1 | 0 |
| Table 7 — Standard Text | RELATION | 2 | 0 |
| Table 7302 — Bin Content | RELATION | 1 | 0 |
| Table 7354 — Bin | RELATION | 1 | 0 |
| Table 7600 — Base Calendar | RELATION | 1 | 0 |
| Table 8 — Language | RELATION | 3 | 0 |
| Table 91 — User Setup | RELATION | 1 | 0 |
| Table 92 — Customer Posting Group | RELATION | 2 | 0 |
| Table 94 — Inventory Posting Group | RELATION | 1 | 0 |
| Table 950 — Time Sheet Header | RELATION | 1 | 0 |
| Table 951 — Time Sheet Line | RELATION | 1 | 0 |
| Table 952 — Time Sheet Detail | RELATION | 1 | 0 |
| Table 5965 — Service Contract Header | SOURCE | 2 | 0 |
| Table 309 — No. Series Line | VALIDATE | 2 | 1 |
| Table 352 — Default Dimension | VALIDATE | 5 | 0 |
| Table 5900 — Service Header | VALIDATE | 12 | 0 |
| Table 5901 — Service Item Line | VALIDATE | 3 | 0 |
| Table 5902 — Service Line | VALIDATE | 42 | 0 |
| Table 5964 — Service Contract Line | VALIDATE | 1 | 0 |
| Table 5965 — Service Contract Header | VALIDATE | 8 | 0 |
| Table 1003 — Job Planning Line | VAR | 3 | 0 |
| Table 1230 — SEPA Direct Debit Mandate | VAR | 1 | 0 |
| Table 14 — Location | VAR | 6 | 0 |
| Table 15 — G/L Account | VAR | 5 | 0 |
| Table 156 — Resource | VAR | 3 | 0 |
| Table 167 — Job | VAR | 2 | 0 |
| Table 172 — Standard Customer Sales Code | VAR | 1 | 0 |
| Table 18 — Customer | VAR | 25 | 0 |
| Table 200 — Work Type | VAR | 1 | 0 |
| Table 2000000068 — Record Link | VAR | 2 | 0 |
| Table 202 — Resource Cost | VAR | 1 | 0 |
| Table 204 — Unit of Measure | VAR | 1 | 0 |
| Table 205 — Resource Unit of Measure | VAR | 1 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 5 | 0 |
| Table 222 — Ship-to Address | VAR | 2 | 0 |
| Table 225 — Post Code | VAR | 2 | 0 |
| Table 242 — Source Code Setup | VAR | 3 | 0 |
| Table 25 — Vendor Ledger Entry | VAR | 1 | 0 |
| Table 250 — Gen. Business Posting Group | VAR | 3 | 0 |
| Table 251 — Gen. Product Posting Group | VAR | 1 | 0 |
| Table 27 — Item | VAR | 6 | 0 |
| Table 270 — Bank Account | VAR | 1 | 0 |
| Table 287 — Customer Bank Account | VAR | 2 | 0 |
| Table 289 — Payment Method | VAR | 2 | 0 |
| Table 290 — VAT Amount Line | VAR | 3 | 0 |
| Table 3 — Payment Terms | VAR | 1 | 0 |
| Table 30 — Item Translation | VAR | 1 | 0 |
| Table 308 — No. Series | VAR | 2 | 0 |
| Table 309 — No. Series Line | VAR | 6 | 0 |
| Table 310 — No. Series Relationship | VAR | 1 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 3 | 1 |
| Table 312 — Purchases & Payables Setup | VAR | 1 | 1 |
| Table 313 — Inventory Setup | VAR | 2 | 1 |
| Table 32 — Item Ledger Entry | VAR | 7 | 0 |
| Table 325 — VAT Posting Setup | VAR | 1 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 7 | 0 |
| Table 337 — Reservation Entry | VAR | 3 | 0 |
| Table 349 — Dimension Value | VAR | 1 | 1 |
| Table 351 — Dimension Value Combination | VAR | 1 | 0 |
| Table 352 — Default Dimension | VAR | 1 | 0 |
| Table 36 — Sales Header | VAR | 3 | 0 |
| Table 37 — Sales Line | VAR | 4 | 0 |
| Table 377 — Object Translation | VAR | 1 | 0 |
| Table 381 — VAT Registration No. Format | VAR | 1 | 0 |
| Table 383 — Detailed CV Ledg. Entry Buffer | VAR | 1 | 0 |
| Table 4 — Currency | VAR | 15 | 0 |
| Table 413 — IC Partner | VAR | 1 | 0 |
| Table 459 — Sales Prepayment % | VAR | 1 | 0 |
| Table 480 — Dimension Set Entry | VAR | 3 | 0 |
| Table 50 — Accounting Period | VAR | 2 | 0 |
| Table 50022 — KPC Zone | VAR | 1 | 1 |
| Table 5050 — Contact | VAR | 12 | 0 |
| Table 5054 — Contact Business Relation | VAR | 13 | 0 |
| Table 5079 — Marketing Setup | VAR | 1 | 0 |
| Table 5401 — Item Variant | VAR | 1 | 0 |
| Table 5402 — Unit of Measure Translation | VAR | 1 | 0 |
| Table 5700 — Stockkeeping Unit | VAR | 1 | 0 |
| Table 5714 — Responsibility Center | VAR | 3 | 0 |
| Table 5717 — Item Cross Reference | VAR | 1 | 0 |
| Table 5718 — Nonstock Item | VAR | 1 | 0 |
| Table 5722 — Item Category | VAR | 1 | 0 |
| Table 5765 — Warehouse Request | VAR | 1 | 0 |
| Table 5767 — Warehouse Activity Line | VAR | 1 | 0 |
| Table 5769 — Warehouse Setup | VAR | 2 | 1 |
| Table 5790 — Shipping Agent Services | VAR | 3 | 0 |
| Table 5802 — Value Entry | VAR | 2 | 0 |
| Table 5900 — Service Header | VAR | 25 | 0 |
| Table 5901 — Service Item Line | VAR | 4 | 0 |
| Table 5902 — Service Line | VAR | 20 | 0 |
| Table 5905 — Service Cost | VAR | 1 | 0 |
| Table 5906 — Service Comment Line | VAR | 5 | 0 |
| Table 5907 — Service Ledger Entry | VAR | 15 | 0 |
| Table 5910 — Service Hour | VAR | 2 | 0 |
| Table 5911 — Service Mgt. Setup | VAR | 7 | 1 |
| Table 5912 — Service Document Log | VAR | 1 | 0 |
| Table 5913 — Loaner | VAR | 1 | 0 |
| Table 5914 — Loaner Entry | VAR | 1 | 0 |
| Table 5917 — Fault Reason Code | VAR | 1 | 0 |
| Table 5927 — Repair Status | VAR | 1 | 0 |
| Table 5934 — Service Register | VAR | 1 | 0 |
| Table 5936 — Service Document Register | VAR | 10 | 0 |
| Table 5940 — Service Item | VAR | 11 | 0 |
| Table 5941 — Service Item Component | VAR | 1 | 0 |
| Table 5950 — Service Order Allocation | VAR | 1 | 0 |
| Table 5964 — Service Contract Line | VAR | 29 | 0 |
| Table 5965 — Service Contract Header | VAR | 60 | 0 |
| Table 5966 — Contract Group | VAR | 1 | 0 |
| Table 5967 — Contract Change Log | VAR | 4 | 0 |
| Table 5969 — Contract Gain/Loss Entry | VAR | 3 | 0 |
| Table 5970 — Filed Service Contract Header | VAR | 3 | 0 |
| Table 5971 — Filed Contract Line | VAR | 1 | 0 |
| Table 5972 — Contract/Service Discount | VAR | 3 | 0 |
| Table 5973 — Service Contract Account Group | VAR | 3 | 0 |
| Table 5990 — Service Shipment Header | VAR | 3 | 0 |
| Table 5991 — Service Shipment Line | VAR | 1 | 0 |
| Table 5992 — Service Invoice Header | VAR | 1 | 0 |
| Table 5994 — Service Cr.Memo Header | VAR | 1 | 0 |
| Table 6502 — Item Tracking Code | VAR | 1 | 0 |
| Table 6635 — Return Reason | VAR | 1 | 0 |
| Table 7 — Standard Text | VAR | 6 | 0 |
| Table 7002 — Sales Price | VAR | 1 | 0 |
| Table 7004 — Sales Line Discount | VAR | 1 | 0 |
| Table 7030 — Campaign Target Group | VAR | 1 | 0 |
| Table 7301 — Warehouse Employee | VAR | 2 | 1 |
| Table 7303 — Bin Type | VAR | 1 | 0 |
| Table 7321 — Warehouse Shipment Line | VAR | 1 | 0 |
| Table 7354 — Bin | VAR | 1 | 0 |
| Table 79 — Company Information | VAR | 2 | 0 |
| Table 800 — Online Map Setup | VAR | 1 | 0 |
| Table 81 — Gen. Journal Line | VAR | 1 | 0 |
| Table 827 — DO Payment Credit Card | VAR | 1 | 0 |
| Table 871 — Social Listening Search Topic | VAR | 1 | 0 |
| Table 91 — User Setup | VAR | 4 | 1 |
| Table 92 — Customer Posting Group | VAR | 1 | 0 |
| Table 97 — Comment Line | VAR | 2 | 0 |
| Table 98 — General Ledger Setup | VAR | 5 | 0 |
| Table 99000880 — Order Promising Line | VAR | 1 | 0 |
| Table 172 — Standard Customer Sales Code | WRITE | 1 | 0 |
| Table 18 — Customer | WRITE | 5 | 1 |
| Table 2000000068 — Record Link | WRITE | 1 | 0 |
| Table 222 — Ship-to Address | WRITE | 1 | 0 |
| Table 287 — Customer Bank Account | WRITE | 1 | 0 |
| Table 290 — VAT Amount Line | WRITE | 6 | 0 |
| Table 309 — No. Series Line | WRITE | 3 | 1 |
| Table 330 — Currency Exchange Rate | WRITE | 1 | 0 |
| Table 337 — Reservation Entry | WRITE | 3 | 0 |
| Table 352 — Default Dimension | WRITE | 4 | 0 |
| Table 36 — Sales Header | WRITE | 3 | 0 |
| Table 413 — IC Partner | WRITE | 2 | 0 |
| Table 459 — Sales Prepayment % | WRITE | 1 | 0 |
| Table 480 — Dimension Set Entry | WRITE | 3 | 0 |
| Table 5717 — Item Cross Reference | WRITE | 1 | 0 |
| Table 5765 — Warehouse Request | WRITE | 1 | 0 |
| Table 5900 — Service Header | WRITE | 4 | 0 |
| Table 5901 — Service Item Line | WRITE | 9 | 0 |
| Table 5902 — Service Line | WRITE | 36 | 0 |
| Table 5906 — Service Comment Line | WRITE | 5 | 1 |
| Table 5907 — Service Ledger Entry | WRITE | 7 | 0 |
| Table 5910 — Service Hour | WRITE | 2 | 0 |
| Table 5912 — Service Document Log | WRITE | 2 | 0 |
| Table 5914 — Loaner Entry | WRITE | 1 | 0 |
| Table 5934 — Service Register | WRITE | 1 | 0 |
| Table 5936 — Service Document Register | WRITE | 8 | 0 |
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
| Codeunit 396.GetNextNo | CHANGED | Codeunit 396.GetNextNo3 | MODIFIED_STANDARD |
| Codeunit 396.InitSeries | MODIFIED_STANDARD | Codeunit 396.FilterSeries | CHANGED |
| Codeunit 396.InitSeries | MODIFIED_STANDARD | Codeunit 396.GetNextNo | CHANGED |
| Codeunit 408.CheckDimValuePosting | CHANGED | Codeunit 408.CheckBlockedDimAndValues | MODIFIED_STANDARD |
| Codeunit 408.CheckDimValuePosting | CHANGED | Table 377.TranslateObject | STANDARD_UNCHANGED |
| Codeunit 5940.AmountToFCY | STANDARD_UNCHANGED | Table 330.ExchangeAmtLCYToFCY | MODIFIED_STANDARD |
| Codeunit 5940.CheckDimComb | STANDARD_UNCHANGED | Codeunit 408.CheckDimIDComb | MODIFIED_STANDARD |
| Codeunit 5940.CheckDimComb | STANDARD_UNCHANGED | Codeunit 408.GetDimCombErr | MODIFIED_STANDARD |
| Codeunit 5940.CheckDimValuePosting | STANDARD_UNCHANGED | Codeunit 408.CheckDimValuePosting | CHANGED |
| Codeunit 5940.CheckDimValuePosting | STANDARD_UNCHANGED | Codeunit 408.GetDimValuePostingErr | MODIFIED_STANDARD |
| Codeunit 5940.CreateServHeader | STANDARD_UNCHANGED | Codeunit 396.InitSeries | MODIFIED_STANDARD |
| Codeunit 5940.CreateServHeader | STANDARD_UNCHANGED | Codeunit 5700.GetLocation | MODIFIED_STANDARD |
| Codeunit 5940.CreateServHeader | STANDARD_UNCHANGED | Table 18.CheckBlockedCustOnDocs | MODIFIED_STANDARD |
| Codeunit 5940.CreateServHeader | STANDARD_UNCHANGED | Table 330.ExchangeRate | MODIFIED_STANDARD |
| Codeunit 5940.ServLedgEntryToServiceLine | STANDARD_UNCHANGED | Codeunit 408.TypeToTableID5 | MODIFIED_STANDARD |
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
