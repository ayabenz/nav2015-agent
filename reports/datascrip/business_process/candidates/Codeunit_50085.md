# NAV Business Process: Codeunit 50085

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 50085`
- Maximum call depth: `5`
- Procedures discovered: `26`
- CALL edges: `21`
- Procedures with condition analysis: `26`
- Table metadata loaded: `99`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 26 |
| Call edges | 21 |
| Tables referenced | 97 |
| Unresolved call targets | 0 |
| Table usage DELETE | 5 |
| Table usage DELETEALL | 19 |
| Table usage INSERT | 13 |
| Table usage MODIFY | 18 |
| Table usage MODIFYALL | 6 |
| Table usage READ | 745 |
| Table usage REF | 28 |
| Table usage RELATION | 135 |
| Table usage SOURCE | 1 |
| Table usage VALIDATE | 55 |
| Table usage VAR | 265 |
| Table usage WRITE | 61 |
| Source effect commit | 7 |
| Source effect error | 5 |
| Source effect exit | 9 |
| Source effect message | 2 |
| Source effect object_run | 2 |
| Source effect record_filter | 78 |
| Source effect record_lookup | 19 |
| Source effect record_validation | 39 |
| Source effect record_write | 29 |

## 3. Procedure call paths

### Codeunit 50085.ApplyEntries

- Depth: 0
- Call path: Codeunit 50085.ApplyEntries
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 81 | DELETEALL | 1 |
| Table 81 | INSERT | 1 |
| Table 50008 | MODIFY | 1 |
| Table 81 | READ | 4 |
| Table 98 | READ | 1 |
| Table 50008 | VALIDATE | 2 |
| Table 50008 | WRITE | 1 |
| Table 81 | WRITE | 2 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:388` — `GenJnlLine.INSERT;`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:389` — `COMMIT;`
- **record_validation** — IF (GenJnlLine."Applies-to ID" = PostDatedCheckLine."Document No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:393` — `PostDatedCheckLine.VALIDATE(Amount,GenJnlLine.Amount);`
- **record_validation** — IF (GenJnlLine."Applies-to ID" = PostDatedCheckLine."Document No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:394` — `PostDatedCheckLine.VALIDATE("Applies-to ID",PostDatedCheckLine."Document No.");`
- **record_write** — IF (GenJnlLine."Applies-to ID" = PostDatedCheckLine."Document No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:397` — `PostDatedCheckLine.MODIFY;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:399` — `GLSetup.GET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:400` — `GenJnlLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:401` — `GenJnlLine.SETRANGE("Journal Template Name",GLSetup."Post Dated Journal Template");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:402` — `GenJnlLine.SETRANGE("Journal Batch Name",GLSetup."Post Dated Journal Batch");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:403` — `GenJnlLine.SETRANGE("Post Dated Check",TRUE);`
- **record_write** — IF (GenJnlLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:405` — `GenJnlLine.DELETEALL;`

---

### Codeunit 50085.ArchiveLines

- Depth: 0
- Call path: Codeunit 50085.ArchiveLines
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50009 | INSERT | 1 |
| Table 50009 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:516` — `Rec_PDCLineArchive.INSERT;`

---

### Codeunit 50085.AssignGenJnlLine

- Depth: 0
- Call path: Codeunit 50085.AssignGenJnlLine
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 81 | DELETEALL | 1 |
| Table 81 | READ | 4 |
| Table 98 | READ | 1 |
| Table 81 | VALIDATE | 2 |
| Table 81 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:333-334` — `WITH PostDatedCheck DO BEGIN
        GLSetup.GET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:335` — `GenJnlLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:336` — `GenJnlLine.SETRANGE("Journal Template Name",GLSetup."Post Dated Journal Template");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:337` — `GenJnlLine.SETRANGE("Journal Batch Name",GLSetup."Post Dated Journal Batch");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:338` — `GenJnlLine.SETRANGE("Post Dated Check",TRUE);`
- **record_write** — IF (GenJnlLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:340` — `GenJnlLine.DELETEALL;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:349` — `GenJnlLine.VALIDATE("Currency Code","Currency Code");`
- **record_validation** — IF ("Account Type" = "Account Type"::Customer) ELSE → IF ("Account Type" = "Account Type"::"G/L Account") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:366` — `GenJnlLine.VALIDATE(Amount,Amount);`

---

### Codeunit 50085.CancelCheck

- Depth: 0
- Call path: Codeunit 50085.CancelCheck
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 20

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 81 | DELETE | 1 |
| Table 50008 | INSERT | 1 |
| Table 21 | MODIFY | 1 |
| Table 25 | MODIFY | 1 |
| Table 21 | READ | 3 |
| Table 25 | READ | 3 |
| Table 50008 | READ | 5 |
| Table 81 | READ | 1 |
| Table 50008 | VALIDATE | 7 |
| Table 21 | WRITE | 1 |
| Table 25 | WRITE | 1 |
| Table 50008 | WRITE | 1 |
| Table 81 | WRITE | 1 |

**Source-level effects by branch**

- **error** — IF (NOT GenJnlLine."Post Dated Check") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:184` — `ERROR(Text1500001,GenJnlLine."Journal Template Name",GenJnlLine."Journal Batch Name",GenJnlLine."Line No.");`
- **exit** — IF (NOT CONFIRM(Text1500002,FALSE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:186` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:187` — `PostDatedCheck.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:188` — `PostDatedCheck.SETCURRENTKEY("Line Number");`
- **record_filter** — CASE (GenJnlLine."Account Type") = GenJnlLine."Account Type"::"G/L Account" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:195` — `PostDatedCheck.SETRANGE("Account Type",PostDatedCheck."Account Type"::"G/L Account");`
- **record_filter** — CASE (GenJnlLine."Account Type") = GenJnlLine."Account Type"::Customer (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:197` — `PostDatedCheck.SETRANGE("Account Type",PostDatedCheck."Account Type"::Customer);`
- **record_filter** — CASE (GenJnlLine."Account Type") = GenJnlLine."Account Type"::Vendor (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:199` — `PostDatedCheck.SETRANGE("Account Type",PostDatedCheck."Account Type"::Vendor);`
- **record_validation** — CASE (GenJnlLine."Account Type") = GenJnlLine."Account Type"::"G/L Account" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:205` — `PostDatedCheck.VALIDATE("Account Type",PostDatedCheck."Account Type"::"G/L Account");`
- **record_validation** — CASE (GenJnlLine."Account Type") = GenJnlLine."Account Type"::Customer (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:207` — `PostDatedCheck.VALIDATE("Account Type",PostDatedCheck."Account Type"::Customer);`
- **record_validation** — CASE (GenJnlLine."Account Type") = GenJnlLine."Account Type"::Vendor (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:209` — `PostDatedCheck.VALIDATE("Account Type",PostDatedCheck."Account Type"::Vendor);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:211` — `PostDatedCheck.VALIDATE("Batch Name",GenJnlLine."Journal Batch Name");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:212` — `PostDatedCheck.VALIDATE("Account No.",GenJnlLine."Account No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:215` — `PostDatedCheck.VALIDATE("Currency Code",GenJnlLine."Currency Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:219` — `PostDatedCheck.VALIDATE(Amount,GenJnlLine.Amount);`
- **record_filter** — IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Customer) THEN → IF (GenJnlLine."Applies-to ID" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:230` — `CustLedgEntry.SETRANGE("Applies-to ID",GenJnlLine."Applies-to ID");`
- **record_write** — IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Customer) THEN → IF (GenJnlLine."Applies-to ID" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:234` — `CustLedgEntry.MODIFY;`
- **record_filter** — IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Customer) ELSE → IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Vendor) THEN → IF (GenJnlLine."Applies-to ID" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:241` — `VendLedgEntry.SETRANGE("Applies-to ID",GenJnlLine."Applies-to ID");`
- **record_write** — IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Customer) ELSE → IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Vendor) THEN → IF (GenJnlLine."Applies-to ID" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:245` — `VendLedgEntry.MODIFY;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:261` — `PostDatedCheck.INSERT;`
- **record_write** — IF (GenJnlLine.FIND) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:263` — `GenJnlLine.DELETE;`

---

### Codeunit 50085.CheckLines

- Depth: 0
- Call path: Codeunit 50085.CheckLines
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50008 | READ | 2 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:498` — `PostDatedCheck.FINDFIRST;`
- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:499-501` — `REPEAT
        IF NOT (PostDatedCheck.Status IN [PostDatedCheck.Status::C,PostDatedCheck.Status::M]) THEN
          ERROR(Text50000, PostDatedCheck.Status);`

---

### Codeunit 50085.CopySuggestedVendorPayments

- Depth: 0
- Call path: Codeunit 50085.CopySuggestedVendorPayments
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 23

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 81 | DELETEALL | 1 |
| Table 50008 | INSERT | 1 |
| Table 50008 | READ | 10 |
| Table 81 | READ | 5 |
| Table 98 | READ | 1 |
| Table 50008 | VALIDATE | 6 |
| Table 50008 | WRITE | 1 |
| Table 81 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:270` — `GLSetup.GET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:271` — `GenJnlLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:272` — `GenJnlLine.SETRANGE("Journal Template Name",GLSetup."Post Dated Journal Template");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:273` — `GenJnlLine.SETRANGE("Journal Batch Name",GLSetup."Post Dated Journal Batch");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:274` — `GenJnlLine.SETFILTER("Account No.",'<>%1','');`
- **record_filter** — IF (GenJnlLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:276-277` — `REPEAT
          PostDatedCheck.RESET;`
- **record_filter** — IF (GenJnlLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:278` — `PostDatedCheck.SETRANGE("Account Type",GenJnlLine."Account Type"::Vendor);`
- **record_filter** — IF (GenJnlLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:279` — `PostDatedCheck.SETRANGE("Account No.",GenJnlLine."Account No.");`
- **record_filter** — IF (GenJnlLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:280` — `PostDatedCheck.SETRANGE("Applies-to Doc. Type",GenJnlLine."Applies-to Doc. Type");`
- **record_filter** — IF (GenJnlLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:281` — `PostDatedCheck.SETRANGE("Applies-to Doc. No.",GenJnlLine."Applies-to Doc. No.");`
- **record_filter** — IF (GenJnlLine.FINDSET) THEN → IF (NOT PostDatedCheck.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:283` — `PostDatedCheck.RESET;`
- **record_filter** — IF (GenJnlLine.FINDSET) THEN → IF (NOT PostDatedCheck.FINDFIRST) THEN → CASE (GenJnlLine."Account Type") = GenJnlLine."Account Type"::"G/L Account" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:286` — `PostDatedCheck.SETRANGE("Account Type",PostDatedCheck."Account Type"::"G/L Account");`
- **record_filter** — IF (GenJnlLine.FINDSET) THEN → IF (NOT PostDatedCheck.FINDFIRST) THEN → CASE (GenJnlLine."Account Type") = GenJnlLine."Account Type"::Customer (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:288` — `PostDatedCheck.SETRANGE("Account Type",PostDatedCheck."Account Type"::Customer);`
- **record_filter** — IF (GenJnlLine.FINDSET) THEN → IF (NOT PostDatedCheck.FINDFIRST) THEN → CASE (GenJnlLine."Account Type") = GenJnlLine."Account Type"::Vendor (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:290` — `PostDatedCheck.SETRANGE("Account Type",PostDatedCheck."Account Type"::Vendor);`
- **record_filter** — IF (GenJnlLine.FINDSET) THEN → IF (NOT PostDatedCheck.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:292` — `PostDatedCheck.SETRANGE("Account No.",GenJnlLine."Account No.");`
- **record_validation** — IF (GenJnlLine.FINDSET) THEN → IF (NOT PostDatedCheck.FINDFIRST) THEN → CASE (GenJnlLine."Account Type") = GenJnlLine."Account Type"::"G/L Account" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:301` — `PostDatedCheck.VALIDATE("Account Type",PostDatedCheck."Account Type"::"G/L Account");`
- **record_validation** — IF (GenJnlLine.FINDSET) THEN → IF (NOT PostDatedCheck.FINDFIRST) THEN → CASE (GenJnlLine."Account Type") = GenJnlLine."Account Type"::Customer (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:303` — `PostDatedCheck.VALIDATE("Account Type",PostDatedCheck."Account Type"::Customer);`
- **record_validation** — IF (GenJnlLine.FINDSET) THEN → IF (NOT PostDatedCheck.FINDFIRST) THEN → CASE (GenJnlLine."Account Type") = GenJnlLine."Account Type"::Vendor (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:305` — `PostDatedCheck.VALIDATE("Account Type",PostDatedCheck."Account Type"::Vendor);`
- **record_validation** — IF (GenJnlLine.FINDSET) THEN → IF (NOT PostDatedCheck.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:307` — `PostDatedCheck.VALIDATE("Account No.",GenJnlLine."Account No.");`
- **record_validation** — IF (GenJnlLine.FINDSET) THEN → IF (NOT PostDatedCheck.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:311` — `PostDatedCheck.VALIDATE("Currency Code",GenJnlLine."Currency Code");`
- **record_validation** — IF (GenJnlLine.FINDSET) THEN → IF (NOT PostDatedCheck.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:316` — `PostDatedCheck.VALIDATE(Amount,GenJnlLine.Amount);`
- **record_write** — IF (GenJnlLine.FINDSET) THEN → IF (NOT PostDatedCheck.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:324` — `PostDatedCheck.INSERT;`
- **record_write** — IF (GenJnlLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:327` — `GenJnlLine.DELETEALL;`

---

### Codeunit 50085.GetLastVersionNo

- Depth: 0
- Call path: Codeunit 50085.GetLastVersionNo
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50009 | READ | 8 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:522` — `gRec_PDCLinesArchive.SETCURRENTKEY("Template Name","Batch Name","Account Type","Account No.","Line Number","Document No.","Version No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:523` — `gRec_PDCLinesArchive.SETRANGE("Template Name", Cod_TemplateName);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:524` — `gRec_PDCLinesArchive.SETRANGE("Batch Name", Cod_BatchName);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:525` — `gRec_PDCLinesArchive.SETRANGE("Account Type", Opt_AccType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:526` — `gRec_PDCLinesArchive.SETRANGE("Account No.", Cod_AccNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:527` — `gRec_PDCLinesArchive.SETRANGE("Line Number", Int_LineNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:528` — `gRec_PDCLinesArchive.SETRANGE("Document No.", Cod_DocNo);`
- **exit** — IF (gRec_PDCLinesArchive.FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:530` — `EXIT(gRec_PDCLinesArchive."Version No." + 1)`
- **exit** — IF (gRec_PDCLinesArchive.FINDLAST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:532` — `EXIT(1);`

---

### Codeunit 50085.Post

- Depth: 0
- Call path: Codeunit 50085.Post
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 40

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50008 | DELETEALL | 1 |
| Table 81 | INSERT | 1 |
| Table 21 | MODIFY | 1 |
| Table 25 | MODIFY | 1 |
| Table 21 | READ | 3 |
| Table 232 | READ | 1 |
| Table 25 | READ | 3 |
| Table 311 | READ | 1 |
| Table 312 | READ | 1 |
| Table 50008 | READ | 3 |
| Table 81 | READ | 7 |
| Table 81 | VALIDATE | 14 |
| Table 21 | WRITE | 1 |
| Table 25 | WRITE | 1 |
| Table 50008 | WRITE | 1 |
| Table 81 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:51` — `PostDatedCheck.FINDFIRST;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:52` — `CheckCount := PostDatedCheck.COUNT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:53-54` — `REPEAT
        GenJnlLine.RESET;`
- **record_lookup** — IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:56` — `SalesSetup.GET;`
- **record_validation** — IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:57` — `SalesSetup.TESTFIELD("Post Dated Check Template");`
- **record_validation** — IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:58` — `SalesSetup.TESTFIELD("Post Dated Check Batch");`
- **record_filter** — IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:59` — `GenJnlLine.SETRANGE("Journal Template Name",SalesSetup."Post Dated Check Template");`
- **record_filter** — IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) THEN → IF (PostDatedCheck."Batch Name" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:61` — `GenJnlLine.SETRANGE("Journal Batch Name",PostDatedCheck."Batch Name")`
- **record_filter** — IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) THEN → IF (PostDatedCheck."Batch Name" <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:63` — `GenJnlLine.SETRANGE("Journal Batch Name",SalesSetup."Post Dated Check Batch");`
- **record_lookup** — IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) ELSE → IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Vendor) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:66` — `PurchSetup.GET;`
- **record_validation** — IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) ELSE → IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Vendor) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:67` — `PurchSetup.TESTFIELD("Post Dated Check Template");`
- **record_validation** — IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) ELSE → IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Vendor) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:68` — `PurchSetup.TESTFIELD("Post Dated Check Batch");`
- **record_filter** — IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) ELSE → IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Vendor) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:69` — `GenJnlLine.SETRANGE("Journal Template Name",PurchSetup."Post Dated Check Template");`
- **record_filter** — IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) ELSE → IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Vendor) THEN → IF (PostDatedCheck."Batch Name" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:71` — `GenJnlLine.SETRANGE("Journal Batch Name",PostDatedCheck."Batch Name")`
- **record_filter** — IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) ELSE → IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Vendor) THEN → IF (PostDatedCheck."Batch Name" <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:73` — `GenJnlLine.SETRANGE("Journal Batch Name",PurchSetup."Post Dated Check Batch");`
- **commit** — IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:83` — `COMMIT;`
- **record_validation** — IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) THEN → IF (PostDatedCheck."Batch Name" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:87` — `GenJnlLine.VALIDATE("Journal Batch Name",PostDatedCheck."Batch Name")`
- **record_validation** — IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) THEN → IF (PostDatedCheck."Batch Name" <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:89` — `GenJnlLine.VALIDATE("Journal Batch Name",SalesSetup."Post Dated Check Batch");`
- **record_validation** — IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) ELSE → IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Vendor) THEN → IF (PostDatedCheck."Batch Name" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:96` — `GenJnlLine.VALIDATE("Journal Batch Name",PostDatedCheck."Batch Name")`
- **record_validation** — IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) ELSE → IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Vendor) THEN → IF (PostDatedCheck."Batch Name" <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:98` — `GenJnlLine.VALIDATE("Journal Batch Name",PurchSetup."Post Dated Check Batch");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:101` — `Rec_GenJnlBatch.GET(GenJnlLine."Journal Template Name",GenJnlLine."Journal Batch Name");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:105` — `GenJnlLine.VALIDATE("Posting Date",PostDatedCheck."Check Date");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:106` — `GenJnlLine.VALIDATE("Document Date",PostDatedCheck."Check Date");`
- **record_validation** — IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:108` — `GenJnlLine.VALIDATE("Account Type",GenJnlLine."Account Type"::Customer);`
- **record_validation** — IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Vendor) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:110` — `GenJnlLine.VALIDATE("Account Type",GenJnlLine."Account Type"::Vendor);`
- **record_validation** — IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::"G/L Account") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:112` — `GenJnlLine.VALIDATE("Account Type",GenJnlLine."Account Type"::"G/L Account");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:113` — `GenJnlLine.VALIDATE("Account No.",PostDatedCheck."Account No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:114` — `GenJnlLine.VALIDATE("Document Type",GenJnlLine."Document Type"::Payment);`
- **record_filter** — IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) THEN → IF (PostDatedCheck."Applies-to ID" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:126` — `CustLedgEntry.SETRANGE("Applies-to ID",PostDatedCheck."Applies-to ID");`
- **record_write** — IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) THEN → IF (PostDatedCheck."Applies-to ID" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:130` — `CustLedgEntry.MODIFY;`
- **record_filter** — IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) ELSE → IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Vendor) THEN → IF (PostDatedCheck."Applies-to ID" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:138` — `VendLedgEntry.SETRANGE("Applies-to ID",PostDatedCheck."Applies-to ID");`
- **record_write** — IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) ELSE → IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Vendor) THEN → IF (PostDatedCheck."Applies-to ID" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:142` — `VendLedgEntry.MODIFY;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:148` — `GenJnlLine.VALIDATE("Currency Code",PostDatedCheck."Currency Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:149` — `GenJnlLine.VALIDATE(Amount,PostDatedCheck.Amount);`
- **record_validation** — IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Vendor) THEN → IF (PostDatedCheck."Bank Account" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:154` — `GenJnlLine.VALIDATE("Bal. Account No.",PostDatedCheck."Bank Account");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:158` — `GenJnlLine.INSERT(TRUE);`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:161` — `COMMIT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:163` — `PostDatedCheck.DELETEALL;`
- **message** — CASE (GenJnlLine."Account Type") = GenJnlLine."Account Type"::Customer → IF (CheckCount > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:169-170` — `MESSAGE(Text1500000,CheckCount,SalesSetup."Post Dated Check Template",
                SalesSetup."Post Dated Check Batch");`
- **message** — CASE (GenJnlLine."Account Type") = GenJnlLine."Account Type"::Vendor → IF (CheckCount > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:175-176` — `MESSAGE(Text1500000,CheckCount,PurchSetup."Post Dated Check Template",
                PurchSetup."Post Dated Check Batch");`

---

### Codeunit 50085.PreviewCheck

- Depth: 0
- Call path: Codeunit 50085.PreviewCheck
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 81 | DELETEALL | 1 |
| Table 81 | INSERT | 1 |
| Table 81 | READ | 4 |
| Table 98 | READ | 1 |
| Table 81 | WRITE | 2 |

**Source-level effects by branch**

- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:427-429` — `WITH PostDatedCheckLine DO BEGIN
        IF "Account Type" <> "Account Type"::Vendor THEN
          ERROR(Text1500005);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:432` — `GenJnlLine.INSERT;`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:433` — `COMMIT;`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:434` — `PAGE.RUNMODAL(PAGE::"Check Preview",GenJnlLine);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:435` — `GLSetup.GET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:436` — `GenJnlLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:437` — `GenJnlLine.SETRANGE("Journal Template Name",GLSetup."Post Dated Journal Template");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:438` — `GenJnlLine.SETRANGE("Journal Batch Name",GLSetup."Post Dated Journal Batch");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:439` — `GenJnlLine.SETRANGE("Post Dated Check",TRUE);`
- **record_write** — IF (GenJnlLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:441` — `GenJnlLine.DELETEALL;`

---

### Codeunit 50085.PrintCheck

- Depth: 0
- Call path: Codeunit 50085.PrintCheck
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 81 | DELETEALL | 2 |
| Table 81 | INSERT | 1 |
| Table 50008 | MODIFY | 1 |
| Table 81 | READ | 5 |
| Table 98 | READ | 1 |
| Table 50008 | WRITE | 1 |
| Table 81 | WRITE | 3 |

**Source-level effects by branch**

- **error** — IF (PostDatedCheckLine."Account Type" <> PostDatedCheckLine."Account Type"::Vendor) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:448` — `ERROR(Text1500005);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:451` — `GenJnlLine.INSERT;`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:452` — `COMMIT;`
- **record_write** — IF (GenJnlLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:458` — `PostDatedCheckLine.MODIFY;`
- **record_write** — IF (GenJnlLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:459` — `GenJnlLine.DELETEALL;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:461` — `GLSetup.GET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:462` — `GenJnlLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:463` — `GenJnlLine.SETRANGE("Journal Template Name",GLSetup."Post Dated Journal Template");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:464` — `GenJnlLine.SETRANGE("Journal Batch Name",GLSetup."Post Dated Journal Batch");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:465` — `GenJnlLine.SETRANGE("Post Dated Check",TRUE);`
- **record_write** — IF (GenJnlLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:467` — `GenJnlLine.DELETEALL;`

---

### Codeunit 50085.SuggestVendorPayments

- Depth: 0
- Call path: Codeunit 50085.SuggestVendorPayments
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 81 | DELETEALL | 1 |
| Table 81 | READ | 3 |
| Table 98 | READ | 1 |
| Table 81 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:410` — `GLSetup.GET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:418` — `GenJnlLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:419` — `GenJnlLine.SETRANGE("Journal Template Name",GLSetup."Post Dated Journal Template");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:420` — `GenJnlLine.SETRANGE("Journal Batch Name",GLSetup."Post Dated Journal Batch");`
- **record_write** — IF (GenJnlLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:422` — `GenJnlLine.DELETEALL;`

---

### Codeunit 50085.VoidCheck

- Depth: 0
- Call path: Codeunit 50085.VoidCheck
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 81 | DELETEALL | 1 |
| Table 81 | INSERT | 1 |
| Table 81 | READ | 4 |
| Table 98 | READ | 1 |
| Table 81 | WRITE | 2 |

**Source-level effects by branch**

- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:472-474` — `WITH PostDatedCheckLine DO BEGIN
        IF "Account Type" <> "Account Type"::Vendor THEN
          ERROR(Text1500000);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:479` — `GenJnlLine.INSERT;`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:480` — `COMMIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:483` — `GLSetup.GET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:484` — `GenJnlLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:485` — `GenJnlLine.SETRANGE("Journal Template Name",GLSetup."Post Dated Journal Template");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:486` — `GenJnlLine.SETRANGE("Journal Batch Name",GLSetup."Post Dated Journal Batch");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:487` — `GenJnlLine.SETRANGE("Post Dated Check",TRUE);`
- **record_write** — IF (GenJnlLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50085.txt:491` — `GenJnlLine.DELETEALL;`

---

### Codeunit 229.PrintCheck

- Depth: 1
- Call path: Codeunit 50085.PrintCheck → Codeunit 229.PrintCheck
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 77 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:149` — `ReportSelection.SETRANGE(Usage,ReportSelection.Usage::"B.Check");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:150` — `ReportSelection.SETFILTER("Report ID",'<>0');`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:151` — `ReportSelection.FIND('-');`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit229.txt:152-153` — `REPEAT
        REPORT.RUNMODAL(ReportSelection."Report ID",TRUE,FALSE,GenJnlLine);`

---

### Codeunit 230.OpenJnl

- Depth: 1
- Call path: Codeunit 50085.Post → Codeunit 230.OpenJnl
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 81 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:101` — `GenJnlLine.SETRANGE("Journal Batch Name",CurrentJnlBatchName);`

---

### Codeunit 367.VoidCheck

- Depth: 1
- Call path: Codeunit 50085.VoidCheck → Codeunit 367.VoidCheck
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 22

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 81 | DELETE | 2 |
| Table 272 | MODIFY | 1 |
| Table 81 | MODIFY | 1 |
| Table 272 | READ | 6 |
| Table 4 | READ | 1 |
| Table 81 | READ | 7 |
| Table 81 | VALIDATE | 1 |
| Table 272 | WRITE | 1 |
| Table 81 | WRITE | 3 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit367.txt:76` — `GenJnlLine.TESTFIELD("Bank Payment Type",GenJnlLine2."Bank Payment Type"::"Computer Check");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit367.txt:77` — `GenJnlLine.TESTFIELD("Check Printed",TRUE);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit367.txt:78` — `GenJnlLine.TESTFIELD("Document No.");`
- **record_write** — IF (GenJnlLine."Bal. Account No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit367.txt:82` — `GenJnlLine.DELETE(TRUE);`
- **record_lookup** — IF (GenJnlLine."Currency Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit367.txt:87` — `Currency.GET(GenJnlLine."Currency Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit367.txt:89` — `GenJnlLine2.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit367.txt:90` — `GenJnlLine2.SETCURRENTKEY("Journal Template Name","Journal Batch Name","Posting Date","Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit367.txt:91` — `GenJnlLine2.SETRANGE("Journal Template Name",GenJnlLine."Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit367.txt:92` — `GenJnlLine2.SETRANGE("Journal Batch Name",GenJnlLine."Journal Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit367.txt:93` — `GenJnlLine2.SETRANGE("Posting Date",GenJnlLine."Posting Date");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit367.txt:94` — `GenJnlLine2.SETRANGE("Document No.",GenJnlLine."Document No.");`
- **record_write** — IF (GenJnlLine2.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit367.txt:96-105` — `REPEAT
          IF (GenJnlLine2."Line No." > GenJnlLine."Line No.") AND
             (CheckAmountLCY = -GenJnlLine2."Amount (LCY)") AND
             (GenJnlLine2."Currency Code" = '') AND (GenJnlLine."Currency Code" <> '') AND
             (GenJnlLine2."Account Type" = GenJnlLine2."Account Type"::"G/L Account") AND
             (GenJnlLine2."Account No." IN
              [Currency."Conv. LCY Rndg. Debit Acc.",Currency."Conv. LCY Rndg. Credit Acc."]) AND
             (GenJnlLine2."Bal. Account No." = '') AND NOT GenJnlLine2."Check Printed"
          THEN
            GenJnlLine2.DELETE`
- **record_validation** — IF (GenJnlLine2.FIND('-')) ELSE → IF (GenJnlLine."Bal. Account No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit367.txt:115` — `GenJnlLine2.VALIDATE(Amount);`
- **record_write** — IF (GenJnlLine2.FIND('-')) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit367.txt:121` — `GenJnlLine2.MODIFY;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit367.txt:125` — `CheckLedgEntry2.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit367.txt:126` — `CheckLedgEntry2.SETCURRENTKEY("Bank Account No.","Entry Status","Check No.");`
- **record_filter** — IF (GenJnlLine.Amount <= 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit367.txt:128` — `CheckLedgEntry2.SETRANGE("Bank Account No.",GenJnlLine."Account No.")`
- **record_filter** — IF (GenJnlLine.Amount <= 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit367.txt:130` — `CheckLedgEntry2.SETRANGE("Bank Account No.",GenJnlLine."Bal. Account No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit367.txt:131` — `CheckLedgEntry2.SETRANGE("Entry Status",CheckLedgEntry2."Entry Status"::Printed);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit367.txt:132` — `CheckLedgEntry2.SETRANGE("Check No.",GenJnlLine."Document No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit367.txt:133` — `CheckLedgEntry2.FINDFIRST;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit367.txt:137` — `CheckLedgEntry2.MODIFY;`

---

### Report 393.SetGenJnlLine

- Depth: 1
- Call path: Codeunit 50085.SuggestVendorPayments → Report 393.SetGenJnlLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 330.ExchangeAmtFCYToLCY

- Depth: 1
- Call path: Codeunit 50085.AssignGenJnlLine → Table 330.ExchangeAmtFCYToLCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (CurrencyCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table330.txt:184` — `EXIT(Amount);`
- **exit** — IF ("Relational Currency Code" = '') ELSE → CASE (FixExchangeRateAmt) = "Fix Exchange Rate Amount"::Both → CASE ("Fix Exchange Rate Amount") = "Fix Exchange Rate Amount"::Both (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table330.txt:238` — `EXIT(Amount);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table330.txt:245` — `EXIT(Amount);`

---

### Table 81.SetUpNewLine

- Depth: 1
- Call path: Codeunit 50085.Post → Table 81.SetUpNewLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 232 | READ | 1 |
| Table 80 | READ | 1 |
| Table 81 | READ | 3 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table81.txt:2385` — `GenJnlTemplate.GET("Journal Template Name");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table81.txt:2386` — `GenJnlBatch.GET("Journal Template Name","Journal Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table81.txt:2387` — `GenJnlLine.SETRANGE("Journal Template Name","Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table81.txt:2388` — `GenJnlLine.SETRANGE("Journal Batch Name","Journal Batch Name");`

---

### Codeunit 230.CheckTemplateName

- Depth: 2
- Call path: Codeunit 50085.Post → Codeunit 230.OpenJnl → Codeunit 230.CheckTemplateName
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 232 | INSERT | 1 |
| Table 232 | READ | 3 |
| Table 232 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:163` — `GenJnlBatch.SETRANGE("Journal Template Name",CurrentJnlTemplateName);`
- **record_write** — IF (NOT GenJnlBatch.GET(CurrentJnlTemplateName,CurrentJnlBatchName)) THEN → IF (NOT GenJnlBatch.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:171` — `GenJnlBatch.INSERT(TRUE);`
- **commit** — IF (NOT GenJnlBatch.GET(CurrentJnlTemplateName,CurrentJnlBatchName)) THEN → IF (NOT GenJnlBatch.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:172` — `COMMIT;`

---

### Codeunit 396.TryGetNextNo

- Depth: 2
- Call path: Codeunit 50085.Post → Table 81.SetUpNewLine → Codeunit 396.TryGetNextNo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (NoSeriesMgt.RUN) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:319` — `EXIT(NoSeriesMgt.GetNextNo2);`

---

### Table 330.FindCurrency

- Depth: 2
- Call path: Codeunit 50085.AssignGenJnlLine → Table 330.ExchangeAmtFCYToLCY → Table 330.FindCurrency
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 81.EmptyLine

- Depth: 2
- Call path: Codeunit 50085.Post → Table 81.SetUpNewLine → Table 81.EmptyLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table81.txt:2350-2352` — `EXIT(
        ("Account No." = '') AND (Amount = 0) AND
        (("Bal. Account No." = '') OR NOT "System-Created Entry"));`

---

### Table 81.UpdateSource

- Depth: 2
- Call path: Codeunit 50085.VoidCheck → Codeunit 367.VoidCheck → Table 81.UpdateSource
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 396.GetNextNo1

- Depth: 3
- Call path: Codeunit 50085.Post → Table 81.SetUpNewLine → Codeunit 396.TryGetNextNo → Codeunit 396.GetNextNo1
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 396.GetNextNo2

- Depth: 3
- Call path: Codeunit 50085.Post → Table 81.SetUpNewLine → Codeunit 396.TryGetNextNo → Codeunit 396.GetNextNo2
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:330` — `EXIT(TryNo);`

---

### Table 232.SetupNewBatch

- Depth: 3
- Call path: Codeunit 50085.Post → Codeunit 230.OpenJnl → Codeunit 230.CheckTemplateName → Table 232.SetupNewBatch
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 80 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table232.txt:141` — `GenJnlTemplate.GET("Journal Template Name");`

---

## 4. Condition-to-data lineage

### Codeunit 50085.ApplyEntries

IF condition: GenJnlLine."Applies-to ID" = PostDatedCheckLine."Document No."
- Source: Codeunit50085.txt:392
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Applies-to ID [Field 48, Code50]
  - PostDatedCheckLine -> Table 50008 (Post Dated Check Line).Document No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlLine."Applies-to ID", PostDatedCheckLine."Document No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine.FINDFIRST
- Source: Codeunit50085.txt:404
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine."Applies-to ID" = PostDatedCheckLine."Document No.") = True
    - Unresolved incoming values: GenJnlLine.FINDFIRST
  - Incoming path 2: IF (GenJnlLine."Applies-to ID" = PostDatedCheckLine."Document No.") = False
    - Unresolved incoming values: GenJnlLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50085.AssignGenJnlLine

IF condition: GenJnlLine.FINDFIRST
- Source: Codeunit50085.txt:339
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Account Type" = "Account Type"::Customer
- Source: Codeunit50085.txt:350
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine.FINDFIRST) = True
  - Incoming path 2: IF (GenJnlLine.FINDFIRST) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Currency Code" = ''
- Source: Codeunit50085.txt:353
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine.FINDFIRST) = True -> IF ("Account Type" = "Account Type"::Customer) = True
  - Incoming path 2: IF (GenJnlLine.FINDFIRST) = False -> IF ("Account Type" = "Account Type"::Customer) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Account Type" = "Account Type"::"G/L Account"
- Source: Codeunit50085.txt:361
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine.FINDFIRST) = True -> IF ("Account Type" = "Account Type"::Customer) = False
  - Incoming path 2: IF (GenJnlLine.FINDFIRST) = False -> IF ("Account Type" = "Account Type"::Customer) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Account Type" = "Account Type"::Vendor
- Source: Codeunit50085.txt:364
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine.FINDFIRST) = True -> IF ("Account Type" = "Account Type"::Customer) = False -> IF ("Account Type" = "Account Type"::"G/L Account") = False
  - Incoming path 2: IF (GenJnlLine.FINDFIRST) = False -> IF ("Account Type" = "Account Type"::Customer) = False -> IF ("Account Type" = "Account Type"::"G/L Account") = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50085.CancelCheck

IF condition: NOT GenJnlLine."Post Dated Check"
- Source: Codeunit50085.txt:183
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Post Dated Check [Field 50055, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlLine."Post Dated Check"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CONFIRM(Text1500002,FALSE)
- Source: Codeunit50085.txt:185
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GenJnlLine."Post Dated Check") = True
    - Unresolved incoming values: Text1500002
  - Incoming path 2: IF (NOT GenJnlLine."Post Dated Check") = False
    - Unresolved incoming values: Text1500002
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostDatedCheck.FINDLAST
- Source: Codeunit50085.txt:189
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GenJnlLine."Post Dated Check") = True -> IF (NOT CONFIRM(Text1500002,FALSE)) = True
    - Unresolved incoming values: PostDatedCheck.FINDLAST
  - Incoming path 2: IF (NOT GenJnlLine."Post Dated Check") = False -> IF (NOT CONFIRM(Text1500002,FALSE)) = True
    - Unresolved incoming values: PostDatedCheck.FINDLAST
  - Incoming path 3: IF (NOT GenJnlLine."Post Dated Check") = True -> IF (NOT CONFIRM(Text1500002,FALSE)) = False
    - Unresolved incoming values: PostDatedCheck.FINDLAST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: GenJnlLine."Account Type"
- Source: Codeunit50085.txt:193
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Account Type [Field 3, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: GenJnlLine."Account Type"
- Source: Codeunit50085.txt:203
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Account Type [Field 3, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine."Account Type" = GenJnlLine."Account Type"::Customer
- Source: Codeunit50085.txt:228
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Account Type [Field 3, Option]
- Option member: Account Type::Customer - resolved; allowed values: G/L Account, Customer, Vendor, Bank Account, Fixed Asset, IC Partner
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GenJnlLine."Post Dated Check") = True -> IF (NOT CONFIRM(Text1500002,FALSE)) = True -> IF (PostDatedCheck.FINDLAST) = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account") -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account")
    - Unresolved incoming values: GenJnlLine."Account Type"
  - Incoming path 2: IF (NOT GenJnlLine."Post Dated Check") = True -> IF (NOT CONFIRM(Text1500002,FALSE)) = True -> IF (PostDatedCheck.FINDLAST) = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account") -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::Customer)
    - Unresolved incoming values: GenJnlLine."Account Type"
  - Incoming path 3: IF (NOT GenJnlLine."Post Dated Check") = True -> IF (NOT CONFIRM(Text1500002,FALSE)) = True -> IF (PostDatedCheck.FINDLAST) = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account") -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::Vendor)
    - Unresolved incoming values: GenJnlLine."Account Type"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine."Applies-to ID" <> ''
- Source: Codeunit50085.txt:229
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Applies-to ID [Field 48, Code50]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GenJnlLine."Post Dated Check") = True -> IF (NOT CONFIRM(Text1500002,FALSE)) = True -> IF (PostDatedCheck.FINDLAST) = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account") -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account") -> IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Customer) = True
    - Unresolved incoming values: GenJnlLine."Applies-to ID"
  - Incoming path 2: IF (NOT GenJnlLine."Post Dated Check") = True -> IF (NOT CONFIRM(Text1500002,FALSE)) = True -> IF (PostDatedCheck.FINDLAST) = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account") -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::Customer) -> IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Customer) = True
    - Unresolved incoming values: GenJnlLine."Applies-to ID"
  - Incoming path 3: IF (NOT GenJnlLine."Post Dated Check") = True -> IF (NOT CONFIRM(Text1500002,FALSE)) = True -> IF (PostDatedCheck.FINDLAST) = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account") -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::Vendor) -> IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Customer) = True
    - Unresolved incoming values: GenJnlLine."Applies-to ID"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustLedgEntry.FINDSET
- Source: Codeunit50085.txt:231
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CONFIRM(Text1500002,FALSE)) = True -> IF (PostDatedCheck.FINDLAST) = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account") -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account") -> IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Customer) = True -> IF (GenJnlLine."Applies-to ID" <> '') = True
    - Unresolved incoming values: CustLedgEntry.FINDSET
  - Incoming path 2: IF (NOT CONFIRM(Text1500002,FALSE)) = True -> IF (PostDatedCheck.FINDLAST) = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account") -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::Customer) -> IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Customer) = True -> IF (GenJnlLine."Applies-to ID" <> '') = True
    - Unresolved incoming values: CustLedgEntry.FINDSET
  - Incoming path 3: IF (NOT CONFIRM(Text1500002,FALSE)) = True -> IF (PostDatedCheck.FINDLAST) = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account") -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::Vendor) -> IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Customer) = True -> IF (GenJnlLine."Applies-to ID" <> '') = True
    - Unresolved incoming values: CustLedgEntry.FINDSET
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine."Account Type" = GenJnlLine."Account Type"::Vendor
- Source: Codeunit50085.txt:239
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Account Type [Field 3, Option]
- Option member: Account Type::Vendor - resolved; allowed values: G/L Account, Customer, Vendor, Bank Account, Fixed Asset, IC Partner
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GenJnlLine."Post Dated Check") = True -> IF (NOT CONFIRM(Text1500002,FALSE)) = True -> IF (PostDatedCheck.FINDLAST) = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account") -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account") -> IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Customer) = False
    - Unresolved incoming values: GenJnlLine."Account Type"
  - Incoming path 2: IF (NOT GenJnlLine."Post Dated Check") = True -> IF (NOT CONFIRM(Text1500002,FALSE)) = True -> IF (PostDatedCheck.FINDLAST) = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account") -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::Customer) -> IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Customer) = False
    - Unresolved incoming values: GenJnlLine."Account Type"
  - Incoming path 3: IF (NOT GenJnlLine."Post Dated Check") = True -> IF (NOT CONFIRM(Text1500002,FALSE)) = True -> IF (PostDatedCheck.FINDLAST) = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account") -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::Vendor) -> IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Customer) = False
    - Unresolved incoming values: GenJnlLine."Account Type"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine."Applies-to ID" <> ''
- Source: Codeunit50085.txt:240
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Applies-to ID [Field 48, Code50]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CONFIRM(Text1500002,FALSE)) = True -> IF (PostDatedCheck.FINDLAST) = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account") -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account") -> IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Customer) = False -> IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Vendor) = True
    - Unresolved incoming values: GenJnlLine."Applies-to ID"
  - Incoming path 2: IF (NOT CONFIRM(Text1500002,FALSE)) = True -> IF (PostDatedCheck.FINDLAST) = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account") -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::Customer) -> IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Customer) = False -> IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Vendor) = True
    - Unresolved incoming values: GenJnlLine."Applies-to ID"
  - Incoming path 3: IF (NOT CONFIRM(Text1500002,FALSE)) = True -> IF (PostDatedCheck.FINDLAST) = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account") -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::Vendor) -> IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Customer) = False -> IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Vendor) = True
    - Unresolved incoming values: GenJnlLine."Applies-to ID"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VendLedgEntry.FINDSET
- Source: Codeunit50085.txt:242
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostDatedCheck.FINDLAST) = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account") -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account") -> IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Customer) = False -> IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Vendor) = True -> IF (GenJnlLine."Applies-to ID" <> '') = True
    - Unresolved incoming values: VendLedgEntry.FINDSET
  - Incoming path 2: IF (PostDatedCheck.FINDLAST) = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account") -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::Customer) -> IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Customer) = False -> IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Vendor) = True -> IF (GenJnlLine."Applies-to ID" <> '') = True
    - Unresolved incoming values: VendLedgEntry.FINDSET
  - Incoming path 3: IF (PostDatedCheck.FINDLAST) = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account") -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::Vendor) -> IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Customer) = False -> IF (GenJnlLine."Account Type" = GenJnlLine."Account Type"::Vendor) = True -> IF (GenJnlLine."Applies-to ID" <> '') = True
    - Unresolved incoming values: VendLedgEntry.FINDSET
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine."Check Printed"
- Source: Codeunit50085.txt:250
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Check Printed [Field 75, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GenJnlLine."Post Dated Check") = True -> IF (NOT CONFIRM(Text1500002,FALSE)) = True -> IF (PostDatedCheck.FINDLAST) = True -> CASE 
    - Unresolved incoming values: GenJnlLine."Check Printed"
  - Incoming path 2: IF (NOT GenJnlLine."Post Dated Check") = True -> IF (NOT CONFIRM(Text1500002,FALSE)) = True -> IF (PostDatedCheck.FINDLAST) = True -> CASE 
    - Unresolved incoming values: GenJnlLine."Check Printed"
  - Incoming path 3: IF (NOT GenJnlLine."Post Dated Check") = False -> IF (NOT CONFIRM(Text1500002,FALSE)) = True -> IF (PostDatedCheck.FINDLAST) = True -> CASE 
    - Unresolved incoming values: GenJnlLine."Check Printed"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer
- Source: Codeunit50085.txt:255
- Table field references:
  - PostDatedCheck -> Table 50008 (Post Dated Check Line).Account Type [Field 9, Option]
- Option member: Account Type::Customer - resolved; allowed values: [, Customer, Vendor, G/L Account]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GenJnlLine."Post Dated Check") = True -> IF (NOT CONFIRM(Text1500002,FALSE)) = True -> IF (PostDatedCheck.FINDLAST) = True -> CASE  -> IF (GenJnlLine."Check Printed") = True -> CASE 
    - Unresolved incoming values: PostDatedCheck."Account Type"
  - Incoming path 2: IF (NOT GenJnlLine."Post Dated Check") = False -> IF (NOT CONFIRM(Text1500002,FALSE)) = True -> IF (PostDatedCheck.FINDLAST) = True -> CASE  -> IF (GenJnlLine."Check Printed") = True -> CASE 
    - Unresolved incoming values: PostDatedCheck."Account Type"
  - Incoming path 3: IF (NOT GenJnlLine."Post Dated Check") = True -> IF (NOT CONFIRM(Text1500002,FALSE)) = False -> IF (PostDatedCheck.FINDLAST) = True -> CASE  -> IF (GenJnlLine."Check Printed") = True -> CASE 
    - Unresolved incoming values: PostDatedCheck."Account Type"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Vendor
- Source: Codeunit50085.txt:258
- Table field references:
  - PostDatedCheck -> Table 50008 (Post Dated Check Line).Account Type [Field 9, Option]
- Option member: Account Type::Vendor - resolved; allowed values: [, Customer, Vendor, G/L Account]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CONFIRM(Text1500002,FALSE)) = True -> IF (PostDatedCheck.FINDLAST) = True -> CASE  -> IF (GenJnlLine."Check Printed") = True -> CASE  -> IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = False
    - Unresolved incoming values: PostDatedCheck."Account Type"
  - Incoming path 2: IF (NOT CONFIRM(Text1500002,FALSE)) = True -> IF (PostDatedCheck.FINDLAST) = True -> CASE  -> IF (GenJnlLine."Check Printed") = True -> CASE  -> IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = False
    - Unresolved incoming values: PostDatedCheck."Account Type"
  - Incoming path 3: IF (NOT CONFIRM(Text1500002,FALSE)) = False -> IF (PostDatedCheck.FINDLAST) = True -> CASE  -> IF (GenJnlLine."Check Printed") = True -> CASE  -> IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = False
    - Unresolved incoming values: PostDatedCheck."Account Type"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine.FIND
- Source: Codeunit50085.txt:262
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: GenJnlLine.FIND
  - Incoming path 2: CASE 
    - Unresolved incoming values: GenJnlLine.FIND
  - Incoming path 3: CASE 
    - Unresolved incoming values: GenJnlLine.FIND
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50085.CopySuggestedVendorPayments

IF condition: GenJnlLine.FINDSET
- Source: Codeunit50085.txt:275
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT PostDatedCheck.FINDFIRST
- Source: Codeunit50085.txt:282
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine.FINDSET) = True
    - Unresolved incoming values: PostDatedCheck.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: GenJnlLine."Account Type"
- Source: Codeunit50085.txt:284
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Account Type [Field 3, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostDatedCheck.FINDLAST
- Source: Codeunit50085.txt:293
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine.FINDSET) = True -> IF (NOT PostDatedCheck.FINDFIRST) = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account")
    - Unresolved incoming values: PostDatedCheck.FINDLAST
  - Incoming path 2: IF (GenJnlLine.FINDSET) = True -> IF (NOT PostDatedCheck.FINDFIRST) = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::Customer)
    - Unresolved incoming values: PostDatedCheck.FINDLAST
  - Incoming path 3: IF (GenJnlLine.FINDSET) = True -> IF (NOT PostDatedCheck.FINDFIRST) = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::Vendor)
    - Unresolved incoming values: PostDatedCheck.FINDLAST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: GenJnlLine."Account Type"
- Source: Codeunit50085.txt:299
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Account Type [Field 3, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine."Bal. Account Type" = GenJnlLine."Bal. Account Type"::"Bank Account"
- Source: Codeunit50085.txt:319
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Bal. Account Type [Field 63, Option]
- Option member: Bal. Account Type::Bank Account - resolved; allowed values: G/L Account, Customer, Vendor, Bank Account, Fixed Asset, IC Partner
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine.FINDSET) = True -> IF (NOT PostDatedCheck.FINDFIRST) = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account") -> IF (PostDatedCheck.FINDLAST) = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account")
    - Unresolved incoming values: GenJnlLine."Bal. Account Type"
  - Incoming path 2: IF (GenJnlLine.FINDSET) = True -> IF (NOT PostDatedCheck.FINDFIRST) = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account") -> IF (PostDatedCheck.FINDLAST) = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::Customer)
    - Unresolved incoming values: GenJnlLine."Bal. Account Type"
  - Incoming path 3: IF (GenJnlLine.FINDSET) = True -> IF (NOT PostDatedCheck.FINDFIRST) = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account") -> IF (PostDatedCheck.FINDLAST) = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::Vendor)
    - Unresolved incoming values: GenJnlLine."Bal. Account Type"
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50085.GetLastVersionNo

IF condition: gRec_PDCLinesArchive.FINDLAST
- Source: Codeunit50085.txt:529
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: gRec_PDCLinesArchive.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50085.Post

IF condition: PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer
- Source: Codeunit50085.txt:55
- Table field references:
  - PostDatedCheck -> Table 50008 (Post Dated Check Line).Account Type [Field 9, Option]
- Option member: Account Type::Customer - resolved; allowed values: [, Customer, Vendor, G/L Account]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PostDatedCheck."Account Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostDatedCheck."Batch Name" <> ''
- Source: Codeunit50085.txt:60
- Table field references:
  - PostDatedCheck -> Table 50008 (Post Dated Check Line).Batch Name [Field 41, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = True
    - Unresolved incoming values: PostDatedCheck."Batch Name"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Vendor
- Source: Codeunit50085.txt:65
- Table field references:
  - PostDatedCheck -> Table 50008 (Post Dated Check Line).Account Type [Field 9, Option]
- Option member: Account Type::Vendor - resolved; allowed values: [, Customer, Vendor, G/L Account]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = False
    - Unresolved incoming values: PostDatedCheck."Account Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostDatedCheck."Batch Name" <> ''
- Source: Codeunit50085.txt:70
- Table field references:
  - PostDatedCheck -> Table 50008 (Post Dated Check Line).Batch Name [Field 41, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = False -> IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Vendor) = True
    - Unresolved incoming values: PostDatedCheck."Batch Name"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine.FINDLAST
- Source: Codeunit50085.txt:76
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = True -> IF (PostDatedCheck."Batch Name" <> '') = True
    - Unresolved incoming values: GenJnlLine.FINDLAST
  - Incoming path 2: IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = True -> IF (PostDatedCheck."Batch Name" <> '') = False
    - Unresolved incoming values: GenJnlLine.FINDLAST
  - Incoming path 3: IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = False -> IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Vendor) = True -> IF (PostDatedCheck."Batch Name" <> '') = True
    - Unresolved incoming values: GenJnlLine.FINDLAST
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer
- Source: Codeunit50085.txt:81
- Table field references:
  - PostDatedCheck -> Table 50008 (Post Dated Check Line).Account Type [Field 9, Option]
- Option member: Account Type::Customer - resolved; allowed values: [, Customer, Vendor, G/L Account]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = True -> IF (PostDatedCheck."Batch Name" <> '') = True -> IF (GenJnlLine.FINDLAST) = True
    - Unresolved incoming values: PostDatedCheck."Account Type"
  - Incoming path 2: IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = True -> IF (PostDatedCheck."Batch Name" <> '') = False -> IF (GenJnlLine.FINDLAST) = True
    - Unresolved incoming values: PostDatedCheck."Account Type"
  - Incoming path 3: IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = False -> IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Vendor) = True -> IF (PostDatedCheck."Batch Name" <> '') = True -> IF (GenJnlLine.FINDLAST) = True
    - Unresolved incoming values: PostDatedCheck."Account Type"
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostDatedCheck."Batch Name" <> ''
- Source: Codeunit50085.txt:86
- Table field references:
  - PostDatedCheck -> Table 50008 (Post Dated Check Line).Batch Name [Field 41, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = True -> IF (PostDatedCheck."Batch Name" <> '') = True -> IF (GenJnlLine.FINDLAST) = True -> IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = True
    - Unresolved incoming values: PostDatedCheck."Batch Name"
  - Incoming path 2: IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = True -> IF (PostDatedCheck."Batch Name" <> '') = False -> IF (GenJnlLine.FINDLAST) = True -> IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = True
    - Unresolved incoming values: PostDatedCheck."Batch Name"
  - Incoming path 3: IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = False -> IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Vendor) = True -> IF (PostDatedCheck."Batch Name" <> '') = True -> IF (GenJnlLine.FINDLAST) = True -> IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = True
    - Unresolved incoming values: PostDatedCheck."Batch Name"
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Vendor
- Source: Codeunit50085.txt:91
- Table field references:
  - PostDatedCheck -> Table 50008 (Post Dated Check Line).Account Type [Field 9, Option]
- Option member: Account Type::Vendor - resolved; allowed values: [, Customer, Vendor, G/L Account]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = True -> IF (PostDatedCheck."Batch Name" <> '') = True -> IF (GenJnlLine.FINDLAST) = True -> IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = False
    - Unresolved incoming values: PostDatedCheck."Account Type"
  - Incoming path 2: IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = True -> IF (PostDatedCheck."Batch Name" <> '') = False -> IF (GenJnlLine.FINDLAST) = True -> IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = False
    - Unresolved incoming values: PostDatedCheck."Account Type"
  - Incoming path 3: IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = False -> IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Vendor) = True -> IF (PostDatedCheck."Batch Name" <> '') = True -> IF (GenJnlLine.FINDLAST) = True -> IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = False
    - Unresolved incoming values: PostDatedCheck."Account Type"
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostDatedCheck."Batch Name" <> ''
- Source: Codeunit50085.txt:95
- Table field references:
  - PostDatedCheck -> Table 50008 (Post Dated Check Line).Batch Name [Field 41, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = True -> IF (PostDatedCheck."Batch Name" <> '') = True -> IF (GenJnlLine.FINDLAST) = True -> IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = False -> IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Vendor) = True
    - Unresolved incoming values: PostDatedCheck."Batch Name"
  - Incoming path 2: IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = True -> IF (PostDatedCheck."Batch Name" <> '') = False -> IF (GenJnlLine.FINDLAST) = True -> IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = False -> IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Vendor) = True
    - Unresolved incoming values: PostDatedCheck."Batch Name"
  - Incoming path 3: IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = False -> IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Vendor) = True -> IF (PostDatedCheck."Batch Name" <> '') = True -> IF (GenJnlLine.FINDLAST) = True -> IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = False -> IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Vendor) = True
    - Unresolved incoming values: PostDatedCheck."Batch Name"
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer
- Source: Codeunit50085.txt:107
- Table field references:
  - PostDatedCheck -> Table 50008 (Post Dated Check Line).Account Type [Field 9, Option]
- Option member: Account Type::Customer - resolved; allowed values: [, Customer, Vendor, G/L Account]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = True -> IF (PostDatedCheck."Batch Name" <> '') = True -> IF (GenJnlLine.FINDLAST) = True -> IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = True -> IF (PostDatedCheck."Batch Name" <> '') = True
    - Unresolved incoming values: PostDatedCheck."Account Type"
  - Incoming path 2: IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = True -> IF (PostDatedCheck."Batch Name" <> '') = False -> IF (GenJnlLine.FINDLAST) = True -> IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = True -> IF (PostDatedCheck."Batch Name" <> '') = True
    - Unresolved incoming values: PostDatedCheck."Account Type"
  - Incoming path 3: IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = False -> IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Vendor) = True -> IF (PostDatedCheck."Batch Name" <> '') = True -> IF (GenJnlLine.FINDLAST) = True -> IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = True -> IF (PostDatedCheck."Batch Name" <> '') = True
    - Unresolved incoming values: PostDatedCheck."Account Type"
  - 47 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Vendor
- Source: Codeunit50085.txt:109
- Table field references:
  - PostDatedCheck -> Table 50008 (Post Dated Check Line).Account Type [Field 9, Option]
- Option member: Account Type::Vendor - resolved; allowed values: [, Customer, Vendor, G/L Account]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = True -> IF (PostDatedCheck."Batch Name" <> '') = True -> IF (GenJnlLine.FINDLAST) = True -> IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = True -> IF (PostDatedCheck."Batch Name" <> '') = True -> IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = True
    - Unresolved incoming values: PostDatedCheck."Account Type"
  - Incoming path 2: IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = True -> IF (PostDatedCheck."Batch Name" <> '') = False -> IF (GenJnlLine.FINDLAST) = True -> IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = True -> IF (PostDatedCheck."Batch Name" <> '') = True -> IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = True
    - Unresolved incoming values: PostDatedCheck."Account Type"
  - Incoming path 3: IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Vendor) = True -> IF (PostDatedCheck."Batch Name" <> '') = True -> IF (GenJnlLine.FINDLAST) = True -> IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = True -> IF (PostDatedCheck."Batch Name" <> '') = True -> IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = True
    - Unresolved incoming values: PostDatedCheck."Account Type"
  - 97 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::"G/L Account"
- Source: Codeunit50085.txt:111
- Table field references:
  - PostDatedCheck -> Table 50008 (Post Dated Check Line).Account Type [Field 9, Option]
- Option member: Account Type::G/L Account - unverified; allowed values: [, Customer, Vendor, G/L Account]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = True -> CASE 
    - Unresolved incoming values: PostDatedCheck."Account Type"
  - Incoming path 2: IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = False -> IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Vendor) = True -> CASE 
    - Unresolved incoming values: PostDatedCheck."Account Type"
  - Incoming path 3: CASE 
    - Unresolved incoming values: PostDatedCheck."Account Type"
  - 97 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rec_GenJnlBatch."No. Series" = ''
- Source: Codeunit50085.txt:119
- Table field references:
  - Rec_GenJnlBatch -> Table 232 (Gen. Journal Batch).No. Series [Field 7, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: Rec_GenJnlBatch."No. Series"
  - Incoming path 2: CASE  -> IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::"G/L Account") = True -> CASE 
    - Unresolved incoming values: Rec_GenJnlBatch."No. Series"
  - Incoming path 3: CASE 
    - Unresolved incoming values: Rec_GenJnlBatch."No. Series"
  - 97 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (PostDatedCheck."Document No." <> '') OR PostDatedCheck."Check Printed"
- Source: Codeunit50085.txt:120
- Table field references:
  - PostDatedCheck -> Table 50008 (Post Dated Check Line).Document No. [Field 3, Code20]
  - PostDatedCheck -> Table 50008 (Post Dated Check Line).Check Printed [Field 51, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (Rec_GenJnlBatch."No. Series" = '') = True
    - Unresolved incoming values: PostDatedCheck."Document No.", PostDatedCheck."Check Printed"
  - Incoming path 2: CASE  -> IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::"G/L Account") = True -> CASE  -> IF (Rec_GenJnlBatch."No. Series" = '') = True
    - Unresolved incoming values: PostDatedCheck."Document No.", PostDatedCheck."Check Printed"
  - Incoming path 3: CASE  -> IF (Rec_GenJnlBatch."No. Series" = '') = True
    - Unresolved incoming values: PostDatedCheck."Document No.", PostDatedCheck."Check Printed"
  - 97 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer
- Source: Codeunit50085.txt:124
- Table field references:
  - PostDatedCheck -> Table 50008 (Post Dated Check Line).Account Type [Field 9, Option]
- Option member: Account Type::Customer - resolved; allowed values: [, Customer, Vendor, G/L Account]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: PostDatedCheck."Account Type"
  - Incoming path 2: CASE 
    - Unresolved incoming values: PostDatedCheck."Account Type"
  - Incoming path 3: CASE 
    - Unresolved incoming values: PostDatedCheck."Account Type"
  - 97 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostDatedCheck."Applies-to ID" <> ''
- Source: Codeunit50085.txt:125
- Table field references:
  - PostDatedCheck -> Table 50008 (Post Dated Check Line).Applies-to ID [Field 48, Code50]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = True
    - Unresolved incoming values: PostDatedCheck."Applies-to ID"
  - Incoming path 2: CASE  -> IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = True
    - Unresolved incoming values: PostDatedCheck."Applies-to ID"
  - Incoming path 3: CASE  -> IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = True
    - Unresolved incoming values: PostDatedCheck."Applies-to ID"
  - 97 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustLedgEntry.FINDSET
- Source: Codeunit50085.txt:127
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = True -> IF (PostDatedCheck."Applies-to ID" <> '') = True
    - Unresolved incoming values: CustLedgEntry.FINDSET
  - Incoming path 2: CASE  -> IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = True -> IF (PostDatedCheck."Applies-to ID" <> '') = True
    - Unresolved incoming values: CustLedgEntry.FINDSET
  - Incoming path 3: CASE  -> IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = True -> IF (PostDatedCheck."Applies-to ID" <> '') = True
    - Unresolved incoming values: CustLedgEntry.FINDSET
  - 97 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Vendor
- Source: Codeunit50085.txt:136
- Table field references:
  - PostDatedCheck -> Table 50008 (Post Dated Check Line).Account Type [Field 9, Option]
- Option member: Account Type::Vendor - resolved; allowed values: [, Customer, Vendor, G/L Account]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = False
    - Unresolved incoming values: PostDatedCheck."Account Type"
  - Incoming path 2: CASE  -> IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = False
    - Unresolved incoming values: PostDatedCheck."Account Type"
  - Incoming path 3: CASE  -> IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = False
    - Unresolved incoming values: PostDatedCheck."Account Type"
  - 97 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostDatedCheck."Applies-to ID" <> ''
- Source: Codeunit50085.txt:137
- Table field references:
  - PostDatedCheck -> Table 50008 (Post Dated Check Line).Applies-to ID [Field 48, Code50]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = False -> IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Vendor) = True
    - Unresolved incoming values: PostDatedCheck."Applies-to ID"
  - Incoming path 2: CASE  -> IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = False -> IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Vendor) = True
    - Unresolved incoming values: PostDatedCheck."Applies-to ID"
  - Incoming path 3: CASE  -> IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = False -> IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Vendor) = True
    - Unresolved incoming values: PostDatedCheck."Applies-to ID"
  - 97 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VendLedgEntry.FINDSET
- Source: Codeunit50085.txt:139
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = False -> IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Vendor) = True -> IF (PostDatedCheck."Applies-to ID" <> '') = True
    - Unresolved incoming values: VendLedgEntry.FINDSET
  - Incoming path 2: CASE  -> IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = False -> IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Vendor) = True -> IF (PostDatedCheck."Applies-to ID" <> '') = True
    - Unresolved incoming values: VendLedgEntry.FINDSET
  - Incoming path 3: CASE  -> IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Customer) = False -> IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Vendor) = True -> IF (PostDatedCheck."Applies-to ID" <> '') = True
    - Unresolved incoming values: VendLedgEntry.FINDSET
  - 97 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Vendor
- Source: Codeunit50085.txt:152
- Table field references:
  - PostDatedCheck -> Table 50008 (Post Dated Check Line).Account Type [Field 9, Option]
- Option member: Account Type::Vendor - resolved; allowed values: [, Customer, Vendor, G/L Account]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: PostDatedCheck."Account Type"
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: PostDatedCheck."Account Type"
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: PostDatedCheck."Account Type"
  - 97 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostDatedCheck."Bank Account" <> ''
- Source: Codeunit50085.txt:153
- Table field references:
  - PostDatedCheck -> Table 50008 (Post Dated Check Line).Bank Account [Field 30, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Vendor) = True
    - Unresolved incoming values: PostDatedCheck."Bank Account"
  - Incoming path 2: CASE  -> CASE  -> IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Vendor) = True
    - Unresolved incoming values: PostDatedCheck."Bank Account"
  - Incoming path 3: CASE  -> CASE  -> IF (PostDatedCheck."Account Type" = PostDatedCheck."Account Type"::Vendor) = True
    - Unresolved incoming values: PostDatedCheck."Bank Account"
  - 97 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: GenJnlLine."Account Type"
- Source: Codeunit50085.txt:165
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Account Type [Field 3, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CheckCount > 0
- Source: Codeunit50085.txt:168
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::Customer)
    - Unresolved incoming values: CheckCount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CheckCount > 0
- Source: Codeunit50085.txt:174
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::Vendor)
    - Unresolved incoming values: CheckCount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50085.PreviewCheck

IF condition: GenJnlLine.FINDFIRST
- Source: Codeunit50085.txt:440
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50085.PrintCheck

IF condition: PostDatedCheckLine."Account Type" <> PostDatedCheckLine."Account Type"::Vendor
- Source: Codeunit50085.txt:447
- Table field references:
  - PostDatedCheckLine -> Table 50008 (Post Dated Check Line).Account Type [Field 9, Option]
- Option member: Account Type::Vendor - resolved; allowed values: [, Customer, Vendor, G/L Account]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PostDatedCheckLine."Account Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine.FINDFIRST
- Source: Codeunit50085.txt:454
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostDatedCheckLine."Account Type" <> PostDatedCheckLine."Account Type"::Vendor) = True
    - Unresolved incoming values: GenJnlLine.FINDFIRST
  - Incoming path 2: IF (PostDatedCheckLine."Account Type" <> PostDatedCheckLine."Account Type"::Vendor) = False
    - Unresolved incoming values: GenJnlLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine.FINDFIRST
- Source: Codeunit50085.txt:466
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostDatedCheckLine."Account Type" <> PostDatedCheckLine."Account Type"::Vendor) = True -> IF (GenJnlLine.FINDFIRST) = True
    - Unresolved incoming values: GenJnlLine.FINDFIRST
  - Incoming path 2: IF (PostDatedCheckLine."Account Type" <> PostDatedCheckLine."Account Type"::Vendor) = False -> IF (GenJnlLine.FINDFIRST) = True
    - Unresolved incoming values: GenJnlLine.FINDFIRST
  - Incoming path 3: IF (PostDatedCheckLine."Account Type" <> PostDatedCheckLine."Account Type"::Vendor) = True -> IF (GenJnlLine.FINDFIRST) = False
    - Unresolved incoming values: GenJnlLine.FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50085.SuggestVendorPayments

IF condition: GenJnlLine.FINDFIRST
- Source: Codeunit50085.txt:421
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50085.VoidCheck

IF condition: CONFIRM(Text1500006,FALSE,"Document No.")
- Source: Codeunit50085.txt:481
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Text1500006
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine.FINDFIRST
- Source: Codeunit50085.txt:488
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CONFIRM(Text1500006,FALSE,"Document No.")) = True
    - Unresolved incoming values: GenJnlLine.FINDFIRST
  - Incoming path 2: IF (CONFIRM(Text1500006,FALSE,"Document No.")) = False
    - Unresolved incoming values: GenJnlLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 367.VoidCheck

IF condition: GenJnlLine."Bal. Account No." = ''
- Source: Codeunit367.txt:80
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Bal. Account No. [Field 11, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlLine."Bal. Account No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine."Currency Code" <> ''
- Source: Codeunit367.txt:86
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Currency Code [Field 12, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine."Bal. Account No." = '') = True
    - Unresolved incoming values: GenJnlLine."Currency Code"
  - Incoming path 2: IF (GenJnlLine."Bal. Account No." = '') = False
    - Unresolved incoming values: GenJnlLine."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine2.FIND('-')
- Source: Codeunit367.txt:95
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine."Bal. Account No." = '') = True -> IF (GenJnlLine."Currency Code" <> '') = True
  - Incoming path 2: IF (GenJnlLine."Bal. Account No." = '') = False -> IF (GenJnlLine."Currency Code" <> '') = True
  - Incoming path 3: IF (GenJnlLine."Bal. Account No." = '') = True -> IF (GenJnlLine."Currency Code" <> '') = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine."Bal. Account No." = ''
- Source: Codeunit367.txt:107
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Bal. Account No. [Field 11, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine."Bal. Account No." = '') = True -> IF (GenJnlLine."Currency Code" <> '') = True -> IF (GenJnlLine2.FIND('-')) = False
    - Unresolved incoming values: GenJnlLine."Bal. Account No."
  - Incoming path 2: IF (GenJnlLine."Bal. Account No." = '') = False -> IF (GenJnlLine."Currency Code" <> '') = True -> IF (GenJnlLine2.FIND('-')) = False
    - Unresolved incoming values: GenJnlLine."Bal. Account No."
  - Incoming path 3: IF (GenJnlLine."Bal. Account No." = '') = True -> IF (GenJnlLine."Currency Code" <> '') = False -> IF (GenJnlLine2.FIND('-')) = False
    - Unresolved incoming values: GenJnlLine."Bal. Account No."
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine2."Account No." = ''
- Source: Codeunit367.txt:108
- Table field references:
  - GenJnlLine2 -> Table 81 (Gen. Journal Line).Account No. [Field 4, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine."Bal. Account No." = '') = True -> IF (GenJnlLine."Currency Code" <> '') = True -> IF (GenJnlLine2.FIND('-')) = False -> IF (GenJnlLine."Bal. Account No." = '') = True
    - Unresolved incoming values: GenJnlLine2."Account No."
  - Incoming path 2: IF (GenJnlLine."Bal. Account No." = '') = False -> IF (GenJnlLine."Currency Code" <> '') = True -> IF (GenJnlLine2.FIND('-')) = False -> IF (GenJnlLine."Bal. Account No." = '') = True
    - Unresolved incoming values: GenJnlLine2."Account No."
  - Incoming path 3: IF (GenJnlLine."Bal. Account No." = '') = True -> IF (GenJnlLine."Currency Code" <> '') = False -> IF (GenJnlLine2.FIND('-')) = False -> IF (GenJnlLine."Bal. Account No." = '') = True
    - Unresolved incoming values: GenJnlLine2."Account No."
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine.Amount <= 0
- Source: Codeunit367.txt:127
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Amount [Field 13, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine."Bal. Account No." = '') = True -> IF (GenJnlLine."Currency Code" <> '') = True -> IF (GenJnlLine2.FIND('-')) = True
    - Unresolved incoming values: GenJnlLine.Amount
  - Incoming path 2: IF (GenJnlLine."Bal. Account No." = '') = False -> IF (GenJnlLine."Currency Code" <> '') = True -> IF (GenJnlLine2.FIND('-')) = True
    - Unresolved incoming values: GenJnlLine.Amount
  - Incoming path 3: IF (GenJnlLine."Bal. Account No." = '') = True -> IF (GenJnlLine."Currency Code" <> '') = False -> IF (GenJnlLine2.FIND('-')) = True
    - Unresolved incoming values: GenJnlLine.Amount
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 330.ExchangeAmtFCYToLCY

IF condition: CurrencyCode = ''
- Source: Table330.txt:183
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UseAdjmtAmounts
- Source: Table330.txt:186
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True
    - Unresolved incoming values: UseAdjmtAmounts
  - Incoming path 2: IF (CurrencyCode = '') = False
    - Unresolved incoming values: UseAdjmtAmounts
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Relational Currency Code" = ''
- Source: Table330.txt:195
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = True
  - Incoming path 2: IF (CurrencyCode = '') = False -> IF (NOT UseAdjmtAmounts) = True
  - Incoming path 3: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Fix Exchange Rate Amount" = "Fix Exchange Rate Amount"::Both
- Source: Table330.txt:196
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = True -> IF ("Relational Currency Code" = '') = True
  - Incoming path 2: IF (CurrencyCode = '') = False -> IF (NOT UseAdjmtAmounts) = True -> IF ("Relational Currency Code" = '') = True
  - Incoming path 3: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = False -> IF ("Relational Currency Code" = '') = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UseAdjmtAmounts
- Source: Table330.txt:206
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = True -> IF ("Relational Currency Code" = '') = False
    - Unresolved incoming values: UseAdjmtAmounts
  - Incoming path 2: IF (CurrencyCode = '') = False -> IF (NOT UseAdjmtAmounts) = True -> IF ("Relational Currency Code" = '') = False
    - Unresolved incoming values: UseAdjmtAmounts
  - Incoming path 3: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = False -> IF ("Relational Currency Code" = '') = False
    - Unresolved incoming values: UseAdjmtAmounts
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: FixExchangeRateAmt
- Source: Table330.txt:215
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Fix Exchange Rate Amount"
- Source: Table330.txt:225
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 81.SetUpNewLine

IF condition: GenJnlLine.FINDFIRST
- Source: Table81.txt:2389
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BottomLine AND            (Balance - LastGenJnlLine."Balance (LCY)" = 0) AND            NOT LastGenJnlLine.EmptyLine
- Source: Table81.txt:2393
- Table field references:
  - LastGenJnlLine -> Table 81 (Gen. Journal Line).Balance (LCY) [Field 17, Decimal]
  - LastGenJnlLine.EmptyLine: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine.FINDFIRST) = True
    - Unresolved incoming values: BottomLine, Balance, LastGenJnlLine."Balance (LCY)", LastGenJnlLine.EmptyLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlBatch."No. Series" <> ''
- Source: Table81.txt:2401
- Table field references:
  - GenJnlBatch -> Table 232 (Gen. Journal Batch).No. Series [Field 7, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine.FINDFIRST) = False
    - Unresolved incoming values: GenJnlBatch."No. Series"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlTemplate.Recurring
- Source: Table81.txt:2406
- Table field references:
  - GenJnlTemplate -> Table 80 (Gen. Journal Template).Recurring [Field 12, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine.FINDFIRST) = True -> IF (BottomLine AND            (Balance - LastGenJnlLine."Balance (LCY)" = 0) AND            NOT LastGen…) = True
    - Unresolved incoming values: GenJnlTemplate.Recurring
  - Incoming path 2: IF (GenJnlLine.FINDFIRST) = True -> IF (BottomLine AND            (Balance - LastGenJnlLine."Balance (LCY)" = 0) AND            NOT LastGen…) = False
    - Unresolved incoming values: GenJnlTemplate.Recurring
  - Incoming path 3: IF (GenJnlLine.FINDFIRST) = False -> IF (GenJnlBatch."No. Series" <> '') = True
    - Unresolved incoming values: GenJnlTemplate.Recurring
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Account Type" IN ["Account Type"::Customer,"Account Type"::Vendor,"Account Type"::"Fixed Asset"]) AND          ("Bal. Account Type" IN ["Bal. Account Type"::Customer,"Bal. Account Type"::Vendor,"Bal. Account Type"::"Fixed Asset"])
- Source: Table81.txt:2414
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlLine.FINDFIRST) = True -> IF (BottomLine AND            (Balance - LastGenJnlLine."Balance (LCY)" = 0) AND            NOT LastGen…) = True -> IF (GenJnlTemplate.Recurring) = True
  - Incoming path 2: IF (GenJnlLine.FINDFIRST) = True -> IF (BottomLine AND            (Balance - LastGenJnlLine."Balance (LCY)" = 0) AND            NOT LastGen…) = False -> IF (GenJnlTemplate.Recurring) = True
  - Incoming path 3: IF (GenJnlLine.FINDFIRST) = False -> IF (GenJnlBatch."No. Series" <> '') = True -> IF (GenJnlTemplate.Recurring) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 230.CheckTemplateName

IF condition: NOT GenJnlBatch.GET(CurrentJnlTemplateName,CurrentJnlBatchName)
- Source: Codeunit230.txt:164
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrentJnlTemplateName, CurrentJnlBatchName
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT GenJnlBatch.FINDFIRST
- Source: Codeunit230.txt:165
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GenJnlBatch.GET(CurrentJnlTemplateName,CurrentJnlBatchName)) = True
    - Unresolved incoming values: GenJnlBatch.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 396.TryGetNextNo

IF condition: NoSeriesMgt.RUN
- Source: Codeunit396.txt:318
- Table field references:
  - NoSeriesMgt.RUN: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NoSeriesMgt.RUN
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

### Table 81.UpdateSource

CASE condition: TRUE
- Source: Table81.txt:2627
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 317 — Payable Vendor Ledger Entry | DELETE | 2 | 0 |
| Table 81 — Gen. Journal Line | DELETE | 3 | 1 |
| Table 221 — Gen. Jnl. Allocation | DELETEALL | 2 | 0 |
| Table 317 — Payable Vendor Ledger Entry | DELETEALL | 4 | 0 |
| Table 360 — Dimension Buffer | DELETEALL | 2 | 0 |
| Table 50008 — Post Dated Check Line | DELETEALL | 1 | 1 |
| Table 50027 — Gen. Jnl. Line Comment Line | DELETEALL | 1 | 1 |
| Table 81 — Gen. Journal Line | DELETEALL | 9 | 1 |
| Table 232 — Gen. Journal Batch | INSERT | 1 | 0 |
| Table 272 — Check Ledger Entry | INSERT | 1 | 0 |
| Table 317 — Payable Vendor Ledger Entry | INSERT | 1 | 0 |
| Table 360 — Dimension Buffer | INSERT | 1 | 0 |
| Table 50008 — Post Dated Check Line | INSERT | 2 | 1 |
| Table 50009 — Post Dated Check Line Archive | INSERT | 1 | 1 |
| Table 80 — Gen. Journal Template | INSERT | 1 | 0 |
| Table 81 — Gen. Journal Line | INSERT | 5 | 1 |
| Table 21 — Cust. Ledger Entry | MODIFY | 2 | 1 |
| Table 25 — Vendor Ledger Entry | MODIFY | 2 | 1 |
| Table 271 — Bank Account Ledger Entry | MODIFY | 2 | 0 |
| Table 272 — Check Ledger Entry | MODIFY | 2 | 0 |
| Table 309 — No. Series Line | MODIFY | 3 | 1 |
| Table 50008 — Post Dated Check Line | MODIFY | 2 | 1 |
| Table 81 — Gen. Journal Line | MODIFY | 5 | 0 |
| Table 21 — Cust. Ledger Entry | MODIFYALL | 1 | 1 |
| Table 25 — Vendor Ledger Entry | MODIFYALL | 1 | 1 |
| Table 81 — Gen. Journal Line | MODIFYALL | 4 | 0 |
| Table 1003 — Job Planning Line | READ | 8 | 0 |
| Table 1206 — Credit Transfer Entry | READ | 9 | 0 |
| Table 1230 — SEPA Direct Debit Mandate | READ | 1 | 0 |
| Table 130 — Incoming Document | READ | 1 | 0 |
| Table 15 — G/L Account | READ | 11 | 0 |
| Table 167 — Job | READ | 1 | 0 |
| Table 18 — Customer | READ | 8 | 0 |
| Table 21 — Cust. Ledger Entry | READ | 83 | 1 |
| Table 221 — Gen. Jnl. Allocation | READ | 10 | 0 |
| Table 23 — Vendor | READ | 10 | 0 |
| Table 232 — Gen. Journal Batch | READ | 26 | 1 |
| Table 242 — Source Code Setup | READ | 2 | 0 |
| Table 25 — Vendor Ledger Entry | READ | 117 | 1 |
| Table 270 — Bank Account | READ | 13 | 0 |
| Table 271 — Bank Account Ledger Entry | READ | 4 | 0 |
| Table 272 — Check Ledger Entry | READ | 12 | 0 |
| Table 275 — Bank Account Statement | READ | 1 | 0 |
| Table 3 — Payment Terms | READ | 2 | 0 |
| Table 308 — No. Series | READ | 13 | 1 |
| Table 309 — No. Series Line | READ | 12 | 1 |
| Table 310 — No. Series Relationship | READ | 8 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 6 | 1 |
| Table 312 — Purchases & Payables Setup | READ | 3 | 1 |
| Table 313 — Inventory Setup | READ | 1 | 1 |
| Table 317 — Payable Vendor Ledger Entry | READ | 23 | 0 |
| Table 325 — VAT Posting Setup | READ | 3 | 0 |
| Table 330 — Currency Exchange Rate | READ | 5 | 0 |
| Table 349 — Dimension Value | READ | 1 | 0 |
| Table 36 — Sales Header | READ | 6 | 1 |
| Table 360 — Dimension Buffer | READ | 4 | 0 |
| Table 369 — Selected Dimension | READ | 8 | 0 |
| Table 37 — Sales Line | READ | 9 | 1 |
| Table 379 — Detailed Cust. Ledg. Entry | READ | 6 | 0 |
| Table 38 — Purchase Header | READ | 2 | 0 |
| Table 380 — Detailed Vendor Ledg. Entry | READ | 6 | 0 |
| Table 39 — Purchase Line | READ | 3 | 0 |
| Table 4 — Currency | READ | 5 | 0 |
| Table 410 — IC G/L Account | READ | 1 | 0 |
| Table 413 — IC Partner | READ | 9 | 0 |
| Table 480 — Dimension Set Entry | READ | 1 | 0 |
| Table 50008 — Post Dated Check Line | READ | 20 | 1 |
| Table 50009 — Post Dated Check Line Archive | READ | 8 | 1 |
| Table 50027 — Gen. Jnl. Line Comment Line | READ | 5 | 1 |
| Table 5107 — Sales Header Archive | READ | 6 | 0 |
| Table 5109 — Purchase Header Archive | READ | 6 | 0 |
| Table 5600 — Fixed Asset | READ | 6 | 0 |
| Table 5603 — FA Setup | READ | 2 | 0 |
| Table 5606 — FA Posting Group | READ | 1 | 0 |
| Table 5611 — Depreciation Book | READ | 1 | 0 |
| Table 5612 — FA Depreciation Book | READ | 7 | 0 |
| Table 5740 — Transfer Header | READ | 1 | 0 |
| Table 5769 — Warehouse Setup | READ | 1 | 1 |
| Table 5900 — Service Header | READ | 2 | 0 |
| Table 5902 — Service Line | READ | 3 | 0 |
| Table 5911 — Service Mgt. Setup | READ | 1 | 1 |
| Table 5965 — Service Contract Header | READ | 1 | 0 |
| Table 7301 — Warehouse Employee | READ | 3 | 1 |
| Table 77 — Report Selections | READ | 60 | 0 |
| Table 79 — Company Information | READ | 1 | 0 |
| Table 80 — Gen. Journal Template | READ | 30 | 0 |
| Table 81 — Gen. Journal Line | READ | 107 | 1 |
| Table 829 — DO Payment Trans. Log Entry | READ | 6 | 0 |
| Table 900 — Assembly Header | READ | 1 | 0 |
| Table 91 — User Setup | READ | 2 | 1 |
| Table 98 — General Ledger Setup | READ | 10 | 1 |
| Table 13 — Salesperson/Purchaser | REF | 9 | 0 |
| Table 167 — Job | REF | 9 | 0 |
| Table 360 — Dimension Buffer | REF | 1 | 0 |
| Table 5071 — Campaign | REF | 9 | 0 |
| Table 1001 — Job Task | RELATION | 1 | 0 |
| Table 1200 — Bank Export/Import Setup | RELATION | 1 | 0 |
| Table 1220 — Posting Exch. | RELATION | 1 | 0 |
| Table 1230 — SEPA Direct Debit Mandate | RELATION | 1 | 0 |
| Table 130 — Incoming Document | RELATION | 1 | 0 |
| Table 15 — G/L Account | RELATION | 3 | 0 |
| Table 167 — Job | RELATION | 3 | 0 |
| Table 18 — Customer | RELATION | 31 | 0 |
| Table 204 — Unit of Measure | RELATION | 1 | 0 |
| Table 220 — Business Unit | RELATION | 1 | 0 |
| Table 222 — Ship-to Address | RELATION | 2 | 0 |
| Table 224 — Order Address | RELATION | 2 | 0 |
| Table 23 — Vendor | RELATION | 25 | 0 |
| Table 230 — Source Code | RELATION | 1 | 0 |
| Table 231 — Reason Code | RELATION | 2 | 0 |
| Table 232 — Gen. Journal Batch | RELATION | 1 | 0 |
| Table 250 — Gen. Business Posting Group | RELATION | 2 | 0 |
| Table 251 — Gen. Product Posting Group | RELATION | 2 | 0 |
| Table 270 — Bank Account | RELATION | 4 | 0 |
| Table 287 — Customer Bank Account | RELATION | 3 | 0 |
| Table 288 — Vendor Bank Account | RELATION | 2 | 0 |
| Table 289 — Payment Method | RELATION | 1 | 0 |
| Table 3 — Payment Terms | RELATION | 1 | 0 |
| Table 308 — No. Series | RELATION | 3 | 0 |
| Table 318 — Tax Area | RELATION | 2 | 0 |
| Table 321 — Tax Group | RELATION | 2 | 0 |
| Table 323 — VAT Business Posting Group | RELATION | 2 | 0 |
| Table 324 — VAT Product Posting Group | RELATION | 2 | 0 |
| Table 348 — Dimension | RELATION | 3 | 0 |
| Table 349 — Dimension Value | RELATION | 3 | 0 |
| Table 4 — Currency | RELATION | 4 | 0 |
| Table 410 — IC G/L Account | RELATION | 1 | 0 |
| Table 413 — IC Partner | RELATION | 3 | 0 |
| Table 480 — Dimension Set Entry | RELATION | 1 | 0 |
| Table 5071 — Campaign | RELATION | 1 | 0 |
| Table 5600 — Fixed Asset | RELATION | 5 | 0 |
| Table 5601 — FA Ledger Entry | RELATION | 1 | 0 |
| Table 5606 — FA Posting Group | RELATION | 1 | 0 |
| Table 5611 — Depreciation Book | RELATION | 2 | 0 |
| Table 5626 — Maintenance | RELATION | 1 | 0 |
| Table 5628 — Insurance | RELATION | 1 | 0 |
| Table 80 — Gen. Journal Template | RELATION | 2 | 0 |
| Table 827 — DO Payment Credit Card | RELATION | 1 | 0 |
| Table 92 — Customer Posting Group | RELATION | 1 | 0 |
| Table 93 — Vendor Posting Group | RELATION | 1 | 0 |
| Table 23 — Vendor | SOURCE | 1 | 0 |
| Table 309 — No. Series Line | VALIDATE | 2 | 1 |
| Table 50008 — Post Dated Check Line | VALIDATE | 15 | 1 |
| Table 80 — Gen. Journal Template | VALIDATE | 1 | 0 |
| Table 81 — Gen. Journal Line | VALIDATE | 37 | 1 |
| Table 1003 — Job Planning Line | VAR | 3 | 0 |
| Table 1206 — Credit Transfer Entry | VAR | 3 | 0 |
| Table 1221 — Posting Exch. Field | VAR | 1 | 0 |
| Table 1228 — Payment Jnl. Export Error Text | VAR | 6 | 0 |
| Table 1230 — SEPA Direct Debit Mandate | VAR | 1 | 0 |
| Table 130 — Incoming Document | VAR | 2 | 0 |
| Table 15 — G/L Account | VAR | 7 | 0 |
| Table 167 — Job | VAR | 1 | 0 |
| Table 17 — G/L Entry | VAR | 1 | 0 |
| Table 18 — Customer | VAR | 3 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 14 | 1 |
| Table 221 — Gen. Jnl. Allocation | VAR | 2 | 0 |
| Table 23 — Vendor | VAR | 5 | 0 |
| Table 232 — Gen. Journal Batch | VAR | 10 | 1 |
| Table 242 — Source Code Setup | VAR | 2 | 0 |
| Table 25 — Vendor Ledger Entry | VAR | 18 | 1 |
| Table 250 — Gen. Business Posting Group | VAR | 1 | 0 |
| Table 251 — Gen. Product Posting Group | VAR | 1 | 0 |
| Table 270 — Bank Account | VAR | 9 | 0 |
| Table 271 — Bank Account Ledger Entry | VAR | 4 | 0 |
| Table 272 — Check Ledger Entry | VAR | 8 | 0 |
| Table 275 — Bank Account Statement | VAR | 1 | 0 |
| Table 3 — Payment Terms | VAR | 1 | 0 |
| Table 308 — No. Series | VAR | 1 | 0 |
| Table 309 — No. Series Line | VAR | 6 | 0 |
| Table 310 — No. Series Relationship | VAR | 1 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 3 | 1 |
| Table 312 — Purchases & Payables Setup | VAR | 3 | 1 |
| Table 313 — Inventory Setup | VAR | 1 | 1 |
| Table 317 — Payable Vendor Ledger Entry | VAR | 3 | 0 |
| Table 325 — VAT Posting Setup | VAR | 2 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 4 | 1 |
| Table 349 — Dimension Value | VAR | 1 | 0 |
| Table 36 — Sales Header | VAR | 7 | 0 |
| Table 360 — Dimension Buffer | VAR | 5 | 0 |
| Table 368 — Dimension Selection Buffer | VAR | 1 | 0 |
| Table 369 — Selected Dimension | VAR | 1 | 0 |
| Table 37 — Sales Line | VAR | 1 | 0 |
| Table 379 — Detailed Cust. Ledg. Entry | VAR | 1 | 0 |
| Table 38 — Purchase Header | VAR | 1 | 0 |
| Table 380 — Detailed Vendor Ledg. Entry | VAR | 1 | 0 |
| Table 381 — VAT Registration No. Format | VAR | 1 | 0 |
| Table 39 — Purchase Line | VAR | 1 | 0 |
| Table 4 — Currency | VAR | 5 | 0 |
| Table 410 — IC G/L Account | VAR | 1 | 0 |
| Table 413 — IC Partner | VAR | 3 | 0 |
| Table 480 — Dimension Set Entry | VAR | 1 | 0 |
| Table 50008 — Post Dated Check Line | VAR | 9 | 1 |
| Table 50009 — Post Dated Check Line Archive | VAR | 2 | 1 |
| Table 50027 — Gen. Jnl. Line Comment Line | VAR | 1 | 1 |
| Table 5107 — Sales Header Archive | VAR | 1 | 0 |
| Table 5109 — Purchase Header Archive | VAR | 1 | 0 |
| Table 5600 — Fixed Asset | VAR | 3 | 0 |
| Table 5601 — FA Ledger Entry | VAR | 1 | 0 |
| Table 5603 — FA Setup | VAR | 1 | 0 |
| Table 5606 — FA Posting Group | VAR | 1 | 0 |
| Table 5611 — Depreciation Book | VAR | 1 | 0 |
| Table 5612 — FA Depreciation Book | VAR | 1 | 0 |
| Table 5740 — Transfer Header | VAR | 1 | 0 |
| Table 5769 — Warehouse Setup | VAR | 1 | 1 |
| Table 5900 — Service Header | VAR | 1 | 0 |
| Table 5902 — Service Line | VAR | 1 | 0 |
| Table 5911 — Service Mgt. Setup | VAR | 1 | 1 |
| Table 5965 — Service Contract Header | VAR | 1 | 0 |
| Table 7301 — Warehouse Employee | VAR | 1 | 1 |
| Table 77 — Report Selections | VAR | 12 | 0 |
| Table 79 — Company Information | VAR | 1 | 0 |
| Table 80 — Gen. Journal Template | VAR | 6 | 0 |
| Table 81 — Gen. Journal Line | VAR | 49 | 1 |
| Table 829 — DO Payment Trans. Log Entry | VAR | 2 | 0 |
| Table 900 — Assembly Header | VAR | 1 | 0 |
| Table 91 — User Setup | VAR | 1 | 1 |
| Table 98 — General Ledger Setup | VAR | 5 | 1 |
| Table 21 — Cust. Ledger Entry | WRITE | 3 | 1 |
| Table 221 — Gen. Jnl. Allocation | WRITE | 2 | 0 |
| Table 232 — Gen. Journal Batch | WRITE | 1 | 0 |
| Table 25 — Vendor Ledger Entry | WRITE | 3 | 1 |
| Table 271 — Bank Account Ledger Entry | WRITE | 2 | 0 |
| Table 272 — Check Ledger Entry | WRITE | 3 | 0 |
| Table 309 — No. Series Line | WRITE | 3 | 1 |
| Table 317 — Payable Vendor Ledger Entry | WRITE | 7 | 0 |
| Table 360 — Dimension Buffer | WRITE | 3 | 0 |
| Table 50008 — Post Dated Check Line | WRITE | 5 | 1 |
| Table 50009 — Post Dated Check Line Archive | WRITE | 1 | 1 |
| Table 50027 — Gen. Jnl. Line Comment Line | WRITE | 1 | 1 |
| Table 80 — Gen. Journal Template | WRITE | 1 | 0 |
| Table 81 — Gen. Journal Line | WRITE | 26 | 1 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 230.CheckTemplateName | MODIFIED_STANDARD | Table 232.SetupNewBatch | STANDARD_UNCHANGED |
| Codeunit 367.VoidCheck | STANDARD_UNCHANGED | Table 81.UpdateSource | MODIFIED_STANDARD |
| Codeunit 50085.AssignGenJnlLine | CUSTOM | Table 330.ExchangeAmtFCYToLCY | MODIFIED_STANDARD |
| Codeunit 50085.Post | CUSTOM | Codeunit 230.OpenJnl | MODIFIED_STANDARD |
| Codeunit 50085.Post | CUSTOM | Table 81.SetUpNewLine | MODIFIED_STANDARD |
| Codeunit 50085.PrintCheck | CUSTOM | Codeunit 229.PrintCheck | MODIFIED_STANDARD |
| Codeunit 50085.SuggestVendorPayments | CUSTOM | Report 393.SetGenJnlLine | STANDARD_UNCHANGED |
| Codeunit 50085.VoidCheck | CUSTOM | Codeunit 367.VoidCheck | STANDARD_UNCHANGED |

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
