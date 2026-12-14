# NAV Business Process: Codeunit 400

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 400`
- Maximum call depth: `5`
- Procedures discovered: `17`
- CALL edges: `8`
- Procedures with condition analysis: `17`
- Table metadata loaded: `9`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 17 |
| Call edges | 8 |
| Tables referenced | 8 |
| Unresolved call targets | 0 |
| Table usage DELETEALL | 1 |
| Table usage READ | 16 |
| Table usage VAR | 13 |
| Table usage WRITE | 1 |
| Source effect error | 12 |
| Source effect exit | 7 |
| Source effect record_lookup | 1 |
| Source effect record_validation | 1 |

## 3. Procedure call paths

### Codeunit 400.AddAttachment

- Depth: 0
- Call path: Codeunit 400.AddAttachment
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (Attachment = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit400.txt:122` — `EXIT;`
- **error** — IF (NOT EXISTS(Attachment)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit400.txt:124` — `ERROR(Text002,Attachment);`
- **error** — IF (Result <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit400.txt:127` — `ERROR(Text003,Result);`

---

### Codeunit 400.AddAttachmentStream

- Depth: 0
- Call path: Codeunit 400.AddAttachmentStream
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 400.AddBCC

- Depth: 0
- Call path: Codeunit 400.AddBCC
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (Result <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit400.txt:105` — `ERROR(Text003,Result);`

---

### Codeunit 400.AddCC

- Depth: 0
- Call path: Codeunit 400.AddCC
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (Result <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit400.txt:95` — `ERROR(Text003,Result);`

---

### Codeunit 400.AddRecipients

- Depth: 0
- Call path: Codeunit 400.AddRecipients
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (Result <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit400.txt:85` — `ERROR(Text003,Result);`

---

### Codeunit 400.AppendBody

- Depth: 0
- Call path: Codeunit 400.AppendBody
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (Result <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit400.txt:114` — `ERROR(Text003,Result);`

---

### Codeunit 400.ApplyOffice365Smtp

- Depth: 0
- Call path: Codeunit 400.ApplyOffice365Smtp
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 400.CheckValidEmailAddresses

- Depth: 0
- Call path: Codeunit 400.CheckValidEmailAddresses
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 400.CreateMessage

- Depth: 0
- Call path: Codeunit 400.CreateMessage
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

### Codeunit 400.GetLastSendMailErrorText

- Depth: 0
- Call path: Codeunit 400.GetLastSendMailErrorText
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit400.txt:144` — `EXIT(SendResult);`

---

### Codeunit 400.GetSMTPMessage

- Depth: 0
- Call path: Codeunit 400.GetSMTPMessage
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 400.IsEnabled

- Depth: 0
- Call path: Codeunit 400.IsEnabled
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 409 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (SMTPMailSetup.FIND) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit400.txt:155` — `EXIT(NOT (SMTPMailSetup."SMTP Server" = ''));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit400.txt:157` — `EXIT(FALSE);`

---

### Codeunit 400.Send

- Depth: 0
- Call path: Codeunit 400.Send
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (NOT TrySend) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit400.txt:75` — `ERROR(Text003,SendResult+' : '+RecipientList);`

---

### Codeunit 400.TrySend

- Depth: 0
- Call path: Codeunit 400.TrySend
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit400.txt:69` — `EXIT(SendResult = '');`

---

### Codeunit 397.FormatTextForHtml

- Depth: 1
- Call path: Codeunit 400.CreateMessage → Codeunit 397.FormatTextForHtml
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

### Codeunit 9520.CheckValidEmailAddresses

- Depth: 1
- Call path: Codeunit 400.CheckValidEmailAddresses → Codeunit 9520.CheckValidEmailAddresses
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (Recipients = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit9520.txt:112` — `ERROR(InvalidEmailAddressErr,Recipients);`

---

### Codeunit 9520.CheckValidEmailAddress

- Depth: 2
- Call path: Codeunit 400.CheckValidEmailAddresses → Codeunit 9520.CheckValidEmailAddresses → Codeunit 9520.CheckValidEmailAddress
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

### Codeunit 400.AddAttachment

IF condition: Attachment = ''
- Source: Codeunit400.txt:121
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Attachment
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT EXISTS(Attachment)
- Source: Codeunit400.txt:123
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Attachment = '') = True
    - Unresolved incoming values: Attachment
  - Incoming path 2: IF (Attachment = '') = False
    - Unresolved incoming values: Attachment
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Result <> ''
- Source: Codeunit400.txt:126
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Attachment = '') = True -> IF (NOT EXISTS(Attachment)) = True
    - Result := Mail.AddAttachmentWithName(Attachment,FileName) (source line 125)
      - Upstream Attachment has no tracked assignment on this path
      - Upstream FileName has no tracked assignment on this path
  - Incoming path 2: IF (Attachment = '') = False -> IF (NOT EXISTS(Attachment)) = True
    - Result := Mail.AddAttachmentWithName(Attachment,FileName) (source line 125)
      - Upstream Attachment has no tracked assignment on this path
      - Upstream FileName has no tracked assignment on this path
  - Incoming path 3: IF (Attachment = '') = True -> IF (NOT EXISTS(Attachment)) = False
    - Result := Mail.AddAttachmentWithName(Attachment,FileName) (source line 125)
      - Upstream Attachment has no tracked assignment on this path
      - Upstream FileName has no tracked assignment on this path
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 400.AddBCC

IF condition: Result <> ''
- Source: Codeunit400.txt:104
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Result := Mail.AddBCC(Recipients) (source line 103)
      - Upstream Recipients has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 400.AddCC

IF condition: Result <> ''
- Source: Codeunit400.txt:94
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Result := Mail.AddCC(Recipients) (source line 93)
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

### Codeunit 400.IsEnabled

IF condition: SMTPMailSetup.FIND
- Source: Codeunit400.txt:154
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SMTPMailSetup.FIND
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
| Table 2000000120 — User | READ | 2 | 0 |
| Table 409 — SMTP Mail Setup | READ | 2 | 0 |
| Table 5050 — Contact | READ | 2 | 0 |
| Table 5051 — Contact Alt. Address | READ | 1 | 0 |
| Table 5052 — Contact Alt. Addr. Date Range | READ | 6 | 0 |
| Table 5100 — Communication Method | READ | 1 | 0 |
| Table 91 — User Setup | READ | 2 | 0 |
| Table 2000000120 — User | VAR | 1 | 0 |
| Table 409 — SMTP Mail Setup | VAR | 3 | 0 |
| Table 5050 — Contact | VAR | 2 | 0 |
| Table 5051 — Contact Alt. Address | VAR | 1 | 0 |
| Table 5052 — Contact Alt. Addr. Date Range | VAR | 1 | 0 |
| Table 5100 — Communication Method | VAR | 3 | 0 |
| Table 91 — User Setup | VAR | 1 | 0 |
| Table 9500 — Email Item | VAR | 1 | 0 |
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
