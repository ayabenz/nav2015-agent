# P2B — Datascrip static business-process reconstruction (partial)

Status: **PARTIAL — source-backed candidate report, not NAV runtime proof**.
Source of evidence: `reports/datascrip/business_process/candidates/Codeunit_50100.md`, `Codeunit_50051.md`, `Page_50062.md`; source locations below refer to the C/AL export `Codeunit50100.txt` or `Codeunit50051.txt`. The exact expansion of the abbreviation P2B is **not established** by these reports. Do not equate P2B with Process to Billing.

## Entry points and orchestration

- `Page 50062 P2B Approval` has static paths to `Codeunit 50100.Approved`, `.Canceled`, `.Posted`, `.CancelTransaction`, and `.ProcessWorkflow`. The page also defines `GetPermissionApprove`, `GetPermissionPosting`, `GetPermissionSkipApprove`; static paths alone do not prove which UI action executes in production.
- `Codeunit 50100.ProcessWorkflow` filters P2B workflow by document type, requester, requester subdepartment, owner, owner subdepartment, confirmation, and warehouse code (`Codeunit50100.txt:990-997`). Workflow tables 50055 and 50056 appear as READ candidates; their schemas and transitions still require direct source verification.
- `Approved` rejects a non-current approver unless administrator or skip-approval-level condition applies (`Codeunit50100.txt:3313`). `Canceled` has a similar check with a different exception condition (`Codeunit50100.txt:3383`). Do not conflate these two predicates.
- `CancelTransaction` opens P2B comment entry and rejects cancellation if no additional comment is supplied or the dialog is canceled (`Codeunit50100.txt:4584-4604`). Whether this is a precondition for all cancellation paths is unresolved.

## Posting branches (not necessarily sequential)

| Static procedure | Evidence and potential effect | Remaining question |
|---|---|---|
| `Codeunit 50100.Posted` | Approval authorization error at `Codeunit50100.txt:3697`; explicit `COMMIT` at line 3749; posted-document message at line 3751 | Exact dispatch conditions and transaction boundaries before commit |
| `PostingItemJournal` | Item Journal Line Table 83 READ/WRITE; cleanup of prior lines matching P2B document and `COMMIT` (`Codeunit50100.txt:3927-3934`) | Actual journal posting codeunit and ledger effects |
| `PostingOwnerTransfer` | Ownership transfer journal Table 50037 READ/WRITE; cleanup and `COMMIT` (`Codeunit50100.txt:4109-4114`); branch-specific status errors around line 4128 | Ledger posting, duplicate prevention and partial-failure behavior |
| `PostingTransferOrder` | Creates Transfer Header Table 5740 and Transfer Line Table 5741; validates P2B document, posting date, source/destination locations (`Codeunit50100.txt:4256-4266`) | Whether transfer shipment/receipt is invoked |
| `PostingTransferOrderWMS` | Creates Transfer Header with P2B number; destination uses inventory setup P2B location (`Codeunit50100.txt:3811-3818`) | Warehouse dispatch and location-dependent branches |
| `PostingLoan` | Creates Transfer Header with P2B document and loan due date (`Codeunit50100.txt:4388-4395`) | Loan-specific lifecycle and reverse flow |
| `Codeunit 50051.PostingOwnershipTransfer` | Ownership ledger duplicate check by P2B document (`Codeunit50051.txt:181-184`); ownership transfer balance validation (`Codeunit50051.txt:195-217`) | Actual ledger mutations and link from P2B posting |

## Evidence and coverage

The Codeunit 50100 candidate report indexes 144 procedures, 164 CALL edges, 121 referenced tables, 46 table WRITE usages and 8 COMMIT effects; no unresolved call targets **within this bounded candidate analysis**. These counts do not establish complete process coverage. `Page_50062.md` provides an additional UI-rooted static path, not a runtime execution trace.

Unverified: exact P2B meaning, header/line field definitions, complete state machine, all dispatch predicates, ledger entries, error rollback semantics, integrations, full source compatibility and MCP production retrieval. **Never present this artifact as a complete end-to-end process.**

## Next validation

1. Read full C/AL `Page50062.txt`, `Codeunit50100.txt`, `Codeunit50051.txt`, P2B header/line tables and relevant posting codeunits; compare exact line ranges and branches.
2. Resolve document-type-specific dispatch from `Posted` to the six posting helpers and map status changes and data mutations.
3. Verify source fingerprint/digest against current deployment and index this artifact in MCP only after provenance checks.
4. Add focused tests for P2B natural-language discovery, incomplete coverage, and stale/missing evidence.
