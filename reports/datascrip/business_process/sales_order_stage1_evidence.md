# Stage 1 — Sales Order to Cash: source-backed evidence register

Status: IN PROGRESS. Static C/AL export only; not a claim of successful NAV posting.
Source identity: commit `5845d2897ba41e8cda5c230eb9d2ee1014e4aa0d`; ZIP SHA-256 `d448bdcbd167f8fbd906f1e4823d2ed7cf6ee42757f75b18be7f186f82005e86`.
Evidence: `reconstructed/sales_order.md`, source-level reconstruction section; original archive `data/input/datascrip/datascrip.zip`. Candidate manifest integrity passed Stage 0 CI #48531179280.

## 1.1 Sales Order entry and validation (partial)

| Object/procedure | Exact C/AL source lines | Observed static behavior |
|---|---|---|
| Page 42, object scope | `page/Page42.txt:29-32` | Responsibility Center filter from user sales filter; optional Shortcut Dimension 2 filter. |
| Page 42, object scope | `page/Page42.txt:339-361` | Conditional DTS Mall shipment ID, KTP/Passport, VAT Registration, freight department and Franco type validation errors. |
| Page 42, object scope | `page/Page42.txt:403-425` | Conditional External Document No., promised delivery date, tax invoice type, salesperson, payment terms, Ship-to Post Code and Department Code validations. |
| Page 42, CheckDeptMAS | `page/Page42.txt:2247-2248` | Empty Shortcut Dimension 1 Code triggers `Dept. Code masih kosong`. |
| Codeunit 80, CheckDeptMAS | `codeunit/Codeunit80.txt:7772-7775` | Sales Order branch checks empty Shortcut Dimension 1 Code; separate posting-side validation. |

These are observed statements, not proof that every UI action executes every object-scope branch. Approval/release transitions and responsibility-center authorization need direct callsite/trigger verification.

## 1.2 Direct posting (partial)

- Codeunit 82, `Code`: `codeunit/Codeunit82.txt:50-67` contains document-type-dependent selection/branching. `codeunit/Codeunit82.txt:81` contains `COMMIT;`. The enclosing execution path and transaction timing must be established before claiming a committed posting.
- Codeunit 80, `OnRun`: `codeunit/Codeunit80.txt:88-94` contains posting-date and document-date validation/assignment conditions. The complete ship/invoice branch predicates and ledger effects remain to be reconstructed.
- Codeunit 80, `PostItemJnlLine`: `codeunit/Codeunit80.txt:2682-2738` includes `ItemJnlRollRndg`, `IsATO` and `QtyToBeShipped` branches. This is not proof that an item journal was posted in a particular run.

## 1.3 Warehouse shipment (partial)

- Codeunit 5763, `Code`: `codeunit/Codeunit5763.txt:73-76` filters shipment lines with positive Qty. to Ship.
- Codeunit 5763, `GetSourceDocument`: `codeunit/Codeunit5763.txt:150` dispatches on Source Type.
- Codeunit 5763, `MakePreliminaryChecks`: `codeunit/Codeunit5763.txt:167` rejects disallowed posting dates through `GenJnlCheckLine.DateNotAllowed`.
- Codeunit 5763, `InitSourceDocumentHeader`: `codeunit/Codeunit5763.txt:180-188` branches by Source Type and validates SalesHeader Posting Date from warehouse shipment header.
- Codeunit 5763, `CheckDeptMAS`: `codeunit/Codeunit5763.txt:1205-1209` checks blank Source Department Code and raises an error.

The actual Warehouse Shipment -> Sales-Post callsite and conditions, pick/warehouse status transitions, and partial shipment handling are **unverified**.

## Unresolved acceptance gates

1. Verify action triggers, approval/release/reopen state transitions and conditional responsibility-center permissions.
2. Verify Codeunit 80 direct Ship, Invoice, Ship-and-Invoice and credit/return branches with precise source-line predicates.
3. Verify WMS pick/warehouse shipment handoff and source-document updates.
4. Verify item tracking/reservation, item/value/customer/G/L entries, document numbering and dimension propagation with typed write evidence.
5. Verify failure paths, transaction boundaries, COMMIT, rollback uncertainty, partial posting and custom checks.
6. Run focused evidence-consistency tests and only then mark Stage 1 subtask(s) complete.

Do not infer runtime success or complete control-flow coverage from the static source-level report.

## Expanded verified static branches — direct vs WMS

### Page 42: shipping action and approval precheck

- `page/Page42.txt:2087-2107` (`ActionPostShipClick`): item and resource lines with missing No. trigger validation errors.
- `page/Page42.txt:2118-2121`: blocked salesperson check is present under the surrounding source condition.
- `page/Page42.txt:2124`: Promised Delivery Date must be present.
- `page/Page42.txt:2127-2137`: `ApprovalMgt.PrePostApprovalCheck`, `TestSalesPrepayment`, `TestSalesPayment` and a symbolic `Sales-Post (Y/N) Ship` dispatch are present. This supports a pre-post approval gate, **not** proof of the entire release/approval state machine.

### Direct posting: Codeunit 80 and Codeunit 82

- `codeunit/Codeunit80.txt:101-105` (`OnRun`): document type, sell-to/bill-to customers and posting/document dates checked.
- `codeunit/Codeunit80.txt:109-111`: for Order + Invoice + partial tax invoice type, `Completely Shipped` is required.
- `codeunit/Codeunit80.txt:132-159`: document-type branching and rejection when none of Ship, Invoice, Receive is selected.
- `codeunit/Codeunit80.txt:192-207`: separate Order and Return Order invoice-without-ship/receive conditions.
- `codeunit/Codeunit80.txt:215-216`: Due Date requirement on invoice outside Return Order/Credit Memo.
- `codeunit/Codeunit82.txt:68-81` (`Code`): confirmation branch, job-queue alternative, direct symbolic `Sales-Post` dispatch and `COMMIT`. **Not** evidence that all paths reach COMMIT.

### Warehouse: Codeunit 5763

- `codeunit/Codeunit5763.txt:77-95` (`Code`): UOM, complete-shipping quantity, pick/bin, ownership and Assemble-to-Order checks.
- `codeunit/Codeunit5763.txt:105-114`: posting date, shipping number series and `COMMIT` after initial number handling.
- `codeunit/Codeunit5763.txt:117-129`: grouped source lines and a second `COMMIT`; potential partial transaction boundary requiring path-sensitive review.
- `codeunit/Codeunit5763.txt:150`: source type dispatch, but the exact Sales-Post receiver and callsite still require direct source verification.

### Interpretation and non-claims

These references are static source statements present in the checked-in report. The source archive is the authority for exact line contents; a separate regression test checks selected anchors against the original ZIP. The static analyzer can truncate traversal (max_nodes=1200 and max_lines=1200), so this register does not assert full graph reachability, complete ledger effects, or absence of other branches. Stage 1 remains open until the acceptance contract is met.

## Expanded cross-object handoff and ledger observations

### WMS to Sales-Post (verified static callsite)

- `codeunit/Codeunit5763.txt:348-385` (`PostSourceDocument`): dispatch by Source Type; Sales Order-specific branch at line 366; Shipment Posting Policy branch at line 382; **`IF SalesPost.RUN(SalesHeader) THEN` at line 385**. This is a direct variable receiver callsite, not merely a symbolic guess. Resolving the variable's declared Codeunit ID and all assignments remains necessary to establish a complete typed edge.
- `codeunit/Codeunit5763.txt:417-420`, `:446-449`, `:469-472`: the same routine has separate purchase, transfer and service posting paths. These are alternatives, not Sales Order effects.
- `codeunit/Codeunit5763.txt:105-114` and `:117-129`: two explicit `COMMIT` sites in warehouse shipment posting. Earlier changes may survive later failure; actual rollback and partial state must be evaluated by path.

### Posting quantity and ledger handoff (verified static statements)

- `codeunit/Codeunit80.txt:2738-2766` (`PostItemJnlLine`): distinct zero-shipped and nonzero-shipped quantity branches, with Return Order/Credit Memo differentiation and conditional invoicing.
- `codeunit/Codeunit80.txt:2775`: `ItemJnlLine.Quantity := -QtyToBeShipped` sets journal sign in the observed branch; this is **not** a ledger insert.
- `codeunit/Codeunit22.txt:137-141` (`RunWithCheck`): item-journal posting and splitting loop are conditional.
- `codeunit/Codeunit22.txt:163-205` (`Code`): Item Ledger Entry and Value Entry number initialization branches; further typed insert evidence is needed.
- `codeunit/Codeunit12.txt:124-170` (`Code`): journal-line validation and account/balancing branch setup; no inference of G/L or customer ledger insert until typed operations are established.

### Coverage gaps that prevent full acceptance

- **1.1** Release/reopen and approval status transitions not proven as a complete state machine.
- **1.2** Complete Codeunit 80 ship/invoice document lifecycle and conditional persistence not proven.
- **1.3** SalesPost variable declaration and all WMS pick/status transitions not proven.
- **1.4** Item tracking, reservations, customer/value/G/L ledger typed writes, dimensions and numbering still need source-backed mapping.
- **1.5** All error exits, transaction boundaries and idempotency behavior remain only partially reconstructed.
- **1.6** Focused source-line tests cover selected evidence, not exhaustive CFG or transaction tests.

Static evidence is not equivalent to NAV runtime execution.

## Stage 1 deeper path-specific findings — Sales-Post OnRun

**Direct posting decision points (Codeunit 80, OnRun):**
- `codeunit/Codeunit80.txt:218-254`: Ship branch selects Sales Lines, filters `Qty. to Ship` for Orders, and differentiates direct posting from `WhseShip OR WhseReceive OR InvtPickPutaway`. A failed quantity condition can raise a custom `Quantity to ship` error at lines 243–244.
- `codeunit/Codeunit80.txt:258-271`: Receive branch filters `Return Qty. to Receive`, excludes previously assigned Return Receipt No., and distinguishes direct from warehouse/inventory pick-putaway.
- `codeunit/Codeunit80.txt:279-312`: complete shipping policy and independent shipping, return receipt, invoice posting number series requirements.
- `codeunit/Codeunit80.txt:319-397`: custom tax invoice series, code transaction/status and posting number conditions. These are Datascrip-specific branches and should not be described as generic NAV posting behavior.
- `codeunit/Codeunit80.txt:403-428`: purchase-linked Sales Lines include a `Release Purchase Document` dispatch at line 419, an additional cross-process dependency.
- `codeunit/Codeunit80.txt:438-464`: explicit `COMMIT` at 440 and 459, and `ArchiveUnpostedOrder` call at 464 with comment that it contains a COMMIT. **Do not claim a failed downstream posting rolls back these earlier committed changes.** Whether each commit is reachable depends on preceding branch conditions.

**Tracking and journal effects (Codeunit 80, PostItemJnlLine):**
- `codeunit/Codeunit80.txt:2827-2849`: exact-cost reversal, warehouse journal and application-from-entry conditions.
- `codeunit/Codeunit80.txt:2854-2879`: tracking specifications collected via `ItemJnlPostLine.CollectTrackingSpecification`; temporary tracking and warehouse-tracking records are conditionally inserted. **Temporary inserts are not persistent Item Ledger Entry writes.**
- `codeunit/Codeunit80.txt:2883-2902`: invoice item-charge assignment checks. Ledger posting downstream is not established solely by these lines.

**Additional proof still required:** typed declarations and call receiver binding; source-level INSERT/MODIFY targets for posted shipment/invoice, Item Ledger Entry, Value Entry, Cust. Ledger Entry and G/L Entry; complete approval/release transitions and authorization; reservations and posted number effects; exhaustive transaction-path semantics. This is a partial static reconstruction, not complete Stage 1 acceptance.

## Stage 1: invoice-specific Datascrip controls and dimension enforcement

The **Page 42 / ActionPostInvoiceClick** action differs from Ship. Its observed branch-specific preconditions include:

- `page/Page42.txt:1950-1973`: BUMN VAT Business Posting Group applies a total-value threshold of 10,000,000 and checks Code Transaction `04` for the lower/equal range versus `03` for the greater range. This is a custom Datascrip business rule; threshold interpretation requires the surrounding original expression and currency conversion branch.
- `page/Page42.txt:1979-1999`: rejects Item and Resource lines with blank No.
- `page/Page42.txt:2003-2010`: rejects an additional-incentive amount when Qty. to Invoice is zero.
- `page/Page42.txt:2015-2022`: rejects Qty. to Invoice greater than Quantity Shipped.
- `page/Page42.txt:2026-2034`: requires Promised Delivery Date, pre-post approval and prepayment/payment checks, then dispatches `Sales-Post (Y/N) Invoice` only on the relevant branch.
- `codeunit/Codeunit80.txt:4307-4321` (`CheckDim`): compares Sales Header and nonblank-type Sales Line Shortcut Dimension 1 and errors on a mismatch. This is distinct from Page42's blank department check.
- `codeunit/Codeunit80.txt:4803-4860` (`CheckWarehouse`): item/non-drop-shipment and Directed Put-away and Pick branches, adjustment-bin check and error branch.

### Provenance and interpretation

The citation-integrity test validates emitted source excerpts against the original ZIP; it does not establish that every procedure is reachable on every action. In particular, **posting is not necessarily a single atomic transaction** because the source includes multiple explicit COMMIT sites in Codeunit 80 and Codeunit 5763. The exact state surviving an error requires per-path analysis. This register must not be presented as a completed process while typed ledger inserts, release/reopen and the full warehouse pick lifecycle remain unverified.

## Stage 1 continuation — Codeunit 414 release/reopen and approval evidence

Evidence below is taken from the existing generated `reconstructed/sales_order.md` source-line register. The register's source excerpts were previously checked against the original ZIP in focused CI; this update does **not** independently prove the UI-to-Codeunit 414 callsite or execution of every branch.

- `codeunit/Codeunit414.txt:236-245` (`PerformManualRelease`): for Responsibility Center `MAS JKT` or `KPC DAERAH`, Item Category prefix `103` requires End User Information, otherwise raises an error.
- `codeunit/Codeunit414.txt:249-257`: prepayment and payment checks; Order payment branch assigns `Pending Prepayment`, contains explicit `COMMIT` at line 255, and then raises an error at 257. This is a potential durable intermediate state; no blanket rollback claim is valid.
- `codeunit/Codeunit414.txt:260-295`: `CheckApprSalesDocument`, approval-entry status filtering (Rejected/Canceled excluded), `ApprovedOnly`/approval-limit gate and multiple explicit `CODEUNIT.RUN(CODEUNIT::"Release Sales Document",SalesHeader)` sites at 265, 283 and 295. The target's own state mutation and all caller paths still require proof.
- `codeunit/Codeunit414.txt:210-222` (`Reopen`): checks Open state, assigns `Status::Open`, and invokes `MODIFY(TRUE)` at line 221. Reopen behavior depends on document-type branches.
- `codeunit/Codeunit414.txt:305-312` (`PerformManualReopen`): approval-dependent status CASE and error gate; complete branch interpretation requires original enclosing source.
- `codeunit/Codeunit414.txt:354-375`: Assemble-to-Order release/reopen companion routines; `ReleaseATOs` dispatches `Release Assembly Document` for matching Sales Lines.

**Acceptance impact:** This resolves important source locations for 1.1 but does not close 1.1 until Page 42 release/reopen actions, Codeunit 414 OnRun/typed callsites, downstream status writes and complete authorization branches are verified. No other Stage 1 subtask is marked complete by this addition.

## Release Sales Document — downstream state writes and Datascrip dimension gates

The generated source register identifies the target of Codeunit 414 `CODEUNIT.RUN(CODEUNIT::"Release Sales Document",SalesHeader)` (414:265/283/295) as Codeunit 414 `OnRun`. This is a **symbolic named-object resolution**; the original source header and callsite remain the authority for target binding.

- `codeunit/Codeunit414.txt:80-86`: release validates Sell-to Customer No., Payment Terms Code, Salesperson Code, Responsibility Center and Location Code.
- `codeunit/Codeunit414.txt:100-126`: for nonzero-quantity Item/Resource order lines, checks Dimension Set Entry for `DEPARTMENT`, `AREA`, `PRODUCTGROUP`, `SLSPERSON`; the first two error branches additionally test populated shortcut dimension codes. Do not describe all four as unconditional in the same way.
- `codeunit/Codeunit414.txt:129-145`: requires a nonzero-quantity nonblank Sales Line; when Location Mandatory, requires Location Code on non-service Item lines.
- `codeunit/Codeunit414.txt:150-157`: optional invoice-discount calculation and Posting Date validation.
- `codeunit/Codeunit414.txt:160-162`: `TestPrepayment` on an Order can set `Pending Prepayment` and persist via `MODIFY(TRUE)`.
- `codeunit/Codeunit414.txt:168-184`: normal release path sets `Status := Status::Released` at 174 and persists with `MODIFY(TRUE)` at 184. This is a concrete downstream status-write witness, unlike merely locating the dispatch.
- `codeunit/Codeunit414.txt:210-221`: `Reopen` sets `Status::Open` and persists with `MODIFY(TRUE)`.

**Still unresolved for 1.1:** Page 42 action-to-414 routing, full branch predicates including comment-block context and complete approval/reopen authorization. Source-only analysis cannot prove a NAV runtime transition. The remaining 1.2–1.6 acceptance items are not affected by these findings.

## Stage 1 inventory posting and warehouse item-tracking gates (static source register)

The following references extend the earlier Codeunit 80/22/12/5763 call-chain inventory. They distinguish **a procedure's presence** from **a proven persistent insert**: the generated reconstruction's filtered event register does not itself expose the INSERT statements inside all named insert procedures, so no ledger insertion is asserted as executed.

| Object and source line | Evidence | Interpretation / remaining verification |
| --- | --- | --- |
| `Codeunit22.txt:1920-1941` | `InsertItemLedgEntry` includes open-entry and serial-specific checks, with errors at 1928, 1934, 1937 and 1941. | Item Ledger Entry posting is subject to serial/lot validation; need actual INSERT and typed record binding from unfiltered original source. |
| `Codeunit22.txt:2521-2587` | `InsertValueEntry` branches for transfer, rounding, first value entry, expected cost, revaluation and zero invoiced quantity. | Value Entry path is conditional, not necessarily one entry per posted Sales Line. Need actual INSERT and callsite proof. |
| `Codeunit12.txt:795-854` | `PostCust` checks Customer Posting Group, payment tolerance, currency factor and detailed ledger conditions. | Customer ledger posting can be gated; do not infer persistent Customer Ledger Entry INSERT from procedure name alone. |
| `Codeunit12.txt:1404-1423` | `InsertGLEntry` tests G/L Account No. and rounding before downstream handling. | G/L ledger write path requires unfiltered INSERT witness and call chain. |
| `Codeunit5763.txt:85-95` | Warehouse shipment checks Require Pick, Complete shipping advice, mandatory bin, ownership and Assemble-to-Order completion. | Shipping readiness differs by location and shipment policy. |
| `Codeunit5763.txt:857-878` | `CheckItemTrkgPicked` checks whether warehouse serial/lot tracking is required and filters Reservation Entry by source document/line, serial and lot. | Tracking validation connects warehouse shipment to reservations, but does not alone establish the complete pick registration state machine. |
| `Codeunit5763.txt:592-667` | `CreatePostedShptHeader` branches on Create Posted Header and copies warehouse comments. | Need explicit typed posted warehouse header INSERT evidence. |
| `Codeunit5763.txt:675-686` | `CreatePostedShptLine` transfers warehouse line fields, sets Quantity from Qty. to Ship and branches on Source Document. | Need explicit posted warehouse line INSERT and update order. |

**Evidence limitations:** These are source-line witnesses in `reconstructed/sales_order.md`, not new runtime tests. They narrow 1.3/1.4/1.5 but do not complete 1.2–1.6. Next verification must extract unfiltered source from `data/input/datascrip/datascrip.zip` inside a focused workflow, assert typed INSERT targets and verify callsite/guard edges, without rerunning 785 candidate traces.

## Verified typed ledger INSERT candidates — focused CI run 48545677472

The focused original-ZIP test `test_sales_order_ledger_insert_receiver_inventory` passed in workflow run [48545677472](https://github.com/ayabenz/nav2015-agent/actions/runs/48545677472) (29 tests passed). Its log reports these **typed receiver/source-line INSERT candidates**:

| Typed table | Source line | Receiver | Source operation |
| --- | --- | --- | --- |
| Table 32 — Item Ledger Entry | `codeunit/Codeunit22.txt:1982` | `ItemLedgEntry` | `INSERT` |
| Table 32 — Item Ledger Entry | `codeunit/Codeunit22.txt:3822` | `NewItemLedgEntry` | `INSERT` |
| Table 5802 — Value Entry | `codeunit/Codeunit22.txt:906` | `ValueEntry` | `INSERT` |
| Table 5802 — Value Entry | `codeunit/Codeunit22.txt:2608` | `ValueEntry` | `INSERT` |
| Table 5802 — Value Entry | `codeunit/Codeunit22.txt:3887` | `NewValueEntry` | `INSERT` |
| Table 17 — G/L Entry | `codeunit/Codeunit12.txt:1248` | `GlobalGLEntry` | `INSERT` |
| Table 21 — Cust. Ledger Entry | `codeunit/Codeunit12.txt:845` | `CustLedgEntry` | `INSERT` |

The test resolves the receiver against record declarations in the same C/AL object and records original ZIP line numbers. **Limitation:** this is an object-level inventory, not procedure-scoped dataflow or a proof of reachability from Codeunit 80 Sales-Post. Source guard/COMMIT placement, posted sales document inserts, and WMS Pick registration remain open. No NAV runtime transaction was executed.

## Stage 1.1 — Reconstructed release and approval decision table (source-static)

This section is a **business-flow reconstruction**, not a list of isolated line assertions. It separates the UI request, release decision, persisted state and exceptional transaction boundary. Exact source excerpts are in `reconstructed/sales_order.md` and original `datascrip.zip`.

| Entry / condition | Static decision and consequence | Evidence |
| --- | --- | --- |
| Sales Order UI approval request | Page 42 calls `ApprovalMgt.SendSalesApprovalRequest(Rec)`; no implication that the document is already Released. | `page/Page42.txt:718` |
| Sales Order UI cancel approval | Page 42 calls `ApprovalMgt.CancelSalesApprovalRequest(Rec,TRUE,TRUE)`; downstream approval state mutation must be traced in ApprovalMgt. | `page/Page42.txt:727` |
| Header prerequisites during release | Customer, Payment Terms, Salesperson, Responsibility Center and Location must be populated. | `codeunit/Codeunit414.txt:80-86` |
| Dimension and line prerequisites | Department/Area/Productgroup/Salesperson dimension checks are conditional on relevant nonzero Item/Resource lines; nonzero sales lines and location-mandatory conditions are separately checked. | `codeunit/Codeunit414.txt:100-145` |
| Datascrip end-user validation | Under the enclosing Responsibility Center branch, an empty End User Information field and an Item Category prefix `103` on a matching line can cause an error. The location of the category predicate is **line 244**, not line 236. | `codeunit/Codeunit414.txt:236-245` |
| Prepayment check fails | `TestSalesPrepayment` raises an error before normal release. | `codeunit/Codeunit414.txt:249-250` |
| Order payment check fails | `TestSalesPayment` path sets `Pending Prepayment` if not already set, then has `COMMIT` and `ERROR`. An error does **not** imply the status update was rolled back. | `codeunit/Codeunit414.txt:251-257` |
| Approval required; Pending Approval | `CheckApprSalesDocument` branches by Status; Pending Approval errors instead of releasing. | `codeunit/Codeunit414.txt:260-263` |
| Approval required; approval entries | Filters Approval Entry for this Sales Header and excludes Rejected/Canceled; remaining entries must satisfy ApprovedOnly and approval-limit conditions before named release dispatch. | `codeunit/Codeunit414.txt:270-286` |
| No approval gate | The alternative branch dispatches release only when Status is not Released. | `codeunit/Codeunit414.txt:291-295` |
| Actual release transition | Codeunit 414 OnRun validates header/lines, can persist `Pending Prepayment`, otherwise assigns `Status::Released` and `MODIFY(TRUE)`. | `codeunit/Codeunit414.txt:160-184` |
| Reopen | Codeunit 414 Reopen checks current state and persists `Status::Open` via `MODIFY(TRUE)`; PerformManualReopen has a separate approval-dependent guard. | `codeunit/Codeunit414.txt:210-221,305-312` |

**Supported static path:** Page 42 can initiate approval request/cancellation; Codeunit 414 `PerformManualRelease` gates release on custom validations, payment and approvals; it dispatches named `Release Sales Document` at `414:265/283/295`; Codeunit 414 OnRun performs header/line validation and persists Released at `414:174/184`. This is a **source-derived composite**, not a proven Page42 action-to-PerformManualRelease call chain. Page 42 release/reopen action routing and the concrete `ApprovalMgt` implementation remain the decisive 1.1 gaps.

**Why the distinction matters:** The UI approval-request actions (`42:718/727`) are not interchangeable with `PerformManualRelease` or with the final status write. A document can be Pending Approval or Pending Prepayment rather than Released; a payment failure can include a prior COMMIT. Do not flatten these into `Open -> Released` without branch predicates.

Focused CI: [48548173116](https://github.com/ayabenz/nav2015-agent/actions/runs/48548173116) passed 30/30 tests including original-source release/reopen witnesses. This confirms selected anchors, not every inferred cross-object edge.

## Stage 1.1 acceptance — verified Page42 to Codeunit414 typed dispatch

**Direct source-typed UI call chain (no longer inferred):**
1. Page 42 declares `ReleaseSalesDoc@1003 : Codeunit 414` at `page/Page42.txt:331`, then calls `ReleaseSalesDoc.PerformManualRelease(Rec)` at `:512`.
2. The Page 42 reopen action declares `ReleaseSalesDoc@1001 : Codeunit 414` at `:523` and calls `ReleaseSalesDoc.PerformManualReopen(Rec)` at `:525`.
3. Codeunit 414's source header is `OBJECT Codeunit 414 Release Sales Document` (`codeunit/Codeunit414.txt:1`), with `PerformManualRelease` declared at `:227` and `PerformManualReopen` at `:300`.
4. The release procedure's approval/payment decision table is documented above; named release dispatch is at `414:265/283/295`. The target Codeunit 414 `OnRun` persists Released at `414:174/184`; `Reopen` persists Open at `414:212/221`.
5. Page 42 independently sends/cancels approval requests at `:718/727`. These are separate from manual release/reopen and must not be treated as guaranteed successful approvals.

**Focused CI proof:** run [48549971253](https://github.com/ayabenz/nav2015-agent/actions/runs/48549971253), 32/32 tests passed, including `test_sales_order_page42_release_reopen_typed_call_chain` asserting both receiver declarations, both Page42 callsites, Codeunit414 target declarations, and Released/Open writes against original ZIP. Earlier run 48549880920 exposed the exact typed callsites (31/31 tests passed).

**Acceptance scope:** 1.1 is accepted as a **source-static reconstruction** of Page42 creation/validation/approval entrypoints and Codeunit414 manual release/reopen state transitions. This is not proof of NAV runtime success; the internals of `ApprovalMgt.SendSalesApprovalRequest` / `CancelSalesApprovalRequest`, every alternative caller and external authorization policy remain documented follow-up gaps for cross-cutting Stage 8.1. Stage 1.2–1.6 are independent and remain open.

## Stage 1.2 — Direct Sales-Post branch matrix (Codeunit 80 OnRun)

This matrix is a static control-flow reconstruction from original C/AL lines; it is not a runtime posting result. The *document type* and *Ship/Invoice/Receive* flags must be treated as separate decision dimensions.

| Document and requested operation | OnRun branch predicate / guard | Outcome or next gate | Original source |
| --- | --- | --- | --- |
| Any supported Sales Header | Mandatory Document Type, Sell-to, Bill-to, Posting Date and Document Date | Validation errors precede posting | `Codeunit80:101-105` |
| Order + Invoice + partial tax-invoice type | `Invoice AND ("Tipe FP." = Parsial)` | Requires `Completely Shipped = TRUE`; **custom Datascrip restriction** | `Codeunit80:109-111` |
| Any document without posting flags | `NOT (Ship OR Invoice OR Receive)` | Error, except separately guarded assignment-only posting case later | `Codeunit80:132-159,275-277` |
| Order + Ship | Filter Sales Lines by Order and nonzero `Qty. to Ship`; exclude assigned Shipment No. | Direct shipping is distinguished from `WhseShip OR WhseReceive OR InvtPickPutaway`; quantity error can occur | `Codeunit80:218-254` |
| Order + Invoice, no Ship | `Invoice AND NOT Ship` | Examines invoice-eligible Sales Lines; due date required outside Return Order/Credit Memo | `Codeunit80:189-216` |
| Order + Ship + Invoice | Both flags enabled | Passes applicable ship and invoice gates; shipping and posting number series checked separately; do not assume both complete on error | `Codeunit80:218-254,287-312` |
| Return Order + Receive | `Receive` with nonzero `Return Qty. to Receive` and blank Return Receipt No. | Direct receiving is distinguished from warehouse/inventory pick-putaway | `Codeunit80:258-271` |
| Return Order + Invoice, no Receive | `Invoice AND NOT Receive` | Separate return-order invoice eligibility branch | `Codeunit80:202-207` |
| Credit Memo + Invoice | Document Type is Credit Memo, invoice selected | Due Date gate explicitly excludes Credit Memo; return/credit effects require downstream posting evidence | `Codeunit80:132-159,215-216` |
| Complete Shipping Advice + Ship | `Shipping Advice = Complete AND Ship` | Additional complete-shipment policy gate | `Codeunit80:279-286` |
| Ship / Receive / Invoice numbering | Corresponding flag and missing number | Shipping No. Series, Return Receipt No. Series, Posting No. Series checked independently | `Codeunit80:287-312` |
| Datascrip tax invoice handling | Standard tax series, Code Transaction/Code Status, posting number conditions | Custom tax invoice allocation and validations; not standard NAV invariant | `Codeunit80:173-183,319-397` |
| Purchase-linked Sales Line | Purch. Order Line No. nonzero and Ship branch | Cross-process `Release Purchase Document` dispatch before continuing | `Codeunit80:403-428` |
| Posting transaction boundaries | ModifyHeader / later posting preparation | Explicit `COMMIT` at 440 and 459; `ArchiveUnpostedOrder` at 464 is annotated as containing COMMIT | `Codeunit80:438-464` |

**Page 42 UI dispatch is operation-specific:** invoice action validates tax threshold, line quantities, prepayment/payment and calls `Sales-Post (Y/N) Invoice` (`Page42:1950-2034`); ship action checks item/resource numbers, salesperson, promised date, approval/payment and calls `Sales-Post (Y/N) Ship` (`Page42:2087-2137`). Codeunit 82 `Code` handles generic confirmation/queue/direct `Sales-Post` dispatch (`Codeunit82:50-81`). The exact mapping of each *named* custom posting wrapper to Codeunit 80 must be resolved from its object header and OnRun.

**Remaining acceptance gates for 1.2:** distinguish downstream posted shipment/invoice header and line INSERTs, persisted Sales Header/Line updates, Codeunit 80 nested procedure call order and wrapper codeunit identity. Until those are checked, this branch matrix is a documented partial reconstruction rather than an accepted completed posting lifecycle.

## Stage 1.2 — Persistent posted-document write targets and custom wrapper identity

Original ZIP inspection in CI [48550665510](https://github.com/ayabenz/nav2015-agent/actions/runs/48550665510) (34/34 tests passed) identified the following **non-temporary receiver INSERT statements** in Codeunit 80:

| Posted document | Header INSERT | Line INSERT | Notes |
| --- | --- | --- | --- |
| Sales Shipment | `SalesShptHeader.INSERT` at `Codeunit80:656` | `SalesShptLine.INSERT` at `:1430` | Additional document-copy INSERTs at `:4094/4099` must not be counted as a separate runtime posting without caller-path evidence. |
| Sales Invoice | `SalesInvHeader.INSERT` at `:832` | `SalesInvLine.INSERT` at `:1525` | Subsequent line/header MODIFYs at `:1538/1541`, `:1558/1561`, `:1572/1575`. |
| Sales Credit Memo | `SalesCrMemoHeader.INSERT` at `:871` | `SalesCrMemoLine.INSERT` at `:1588` | Additional MODIFYs at `:1603/1606`, `:1624/1627`, `:1638/1641`. |
| Sales Return Receipt | `ReturnRcptHeader.INSERT(TRUE)` at `:756` | `ReturnRcptLine.INSERT` at `:1512` | Return receipt line MODIFY at `:1129`. |

The source ZIP also resolves the **actual custom wrapper object IDs** rather than guessing by NAV terminology: `Codeunit50081.txt` = `Sales-Post (Y/N) Ship`, `Codeunit50082.txt` = `Sales-Post (Y/N) Invoice`, `Codeunit50084.txt` = `Sales-Post + Print Invoice`. Standard `Codeunit81.txt` = `Sales-Post (Yes/No)`, `Codeunit82.txt` = `Sales-Post + Print`; these are distinct objects. Page 42 calls the custom ship/invoice wrappers at `Page42:2137/2034`.

**Important limit:** receiver INSERTs prove persistent write *statements* exist in Codeunit 80; they do not by themselves prove a specific wrapper invokes Codeunit 80 on every branch or that the transaction commits. Next gate: inspect custom Codeunits 50081/50082 OnRun and Codeunit 80 procedure dispatch, including document-type branch predicates and transaction boundaries.

## Stage 1.2 — Verified custom wrapper-to-posting call chain

Original ZIP workflow [48551144296](https://github.com/ayabenz/nav2015-agent/actions/runs/48551144296) succeeded (35/35 tests) and exposed exact callsites:

- **Ship-only:** Page42 `CODEUNIT.RUN(CODEUNIT::"Sales-Post (Y/N) Ship",Rec)` at `Page42:2137` → Codeunit 50081 sets `Ship := TRUE`, `Invoice := FALSE` at `Codeunit50081:50-51` (or `Receive := TRUE`, `Invoice := FALSE` for return at `:56-57`) → `SalesPost.RUN(SalesHeader)` at `:100`.
- **Invoice-only:** Page42 `CODEUNIT.RUN(CODEUNIT::"Sales-Post (Y/N) Invoice",Rec)` at `Page42:2034` → Codeunit 50082 sets `Ship := FALSE`, `Invoice := TRUE` at `Codeunit50082:43-44` (or `Receive := FALSE`, `Invoice := TRUE` at `:48-49`) → `SalesPost.RUN(SalesHeader)` at `:58`.
- **Combined / print:** Codeunit 50084 selects `Ship := Selection IN [1,3]` and `Invoice := Selection IN [2,3]` at `Codeunit50084:52-53` (return counterpart `Receive := Selection IN [1,3]` at `:67-68`) → `SalesPost.RUN(SalesHeader)` at `:84`.
- **Standard alternative:** Codeunit 81 dispatches `CODEUNIT.RUN(CODEUNIT::"Sales-Post",SalesHeader)` at `:71`; Codeunit 82 dispatches same at `:78`, then `COMMIT` at `:81`.

These wrapper calls establish the *actual posting invocation*; Codeunit 80 is the named `Sales-Post` object and contains the document/flag branch matrix and typed posted-document INSERTs documented above. The evidence is **source-static** and should not be interpreted as a NAV execution trace.

**Acceptance decision 1.2:** source-static direct posting path from Page42 through custom wrapper flags and Codeunit80 persistent shipment/invoice/return/credit header+line writes is now reconstructed, including independent numbering, tax, and COMMIT guards. Unresolved NAV runtime outcomes and exhaustive nested-procedure ordering are explicitly out of scope for source-static acceptance and remain cross-cutting follow-up.

## Stage 1.3 — Warehouse Shipment / Pick / WMS handoff reconstruction

**Warehouse shipment path:** `Codeunit5763` validates nonzero quantities, UOM, bin and pick-related requirements at `5763:73-129`; it contains explicit `COMMIT` boundaries at `:114` and `:129`. `PostSourceDocument` (`5763:348-385`) invokes `IF SalesPost.RUN(SalesHeader) THEN` at `:385`, transferring the posting responsibility to Sales-Post/Codeunit80 rather than inserting a Sales Invoice itself. The posted warehouse shipment header/line preparation and numbering are in `CreatePostedShptHeader` (`5763:592-667`) and subsequent line logic (`:675-686`). Datascrip-specific department enforcement `CheckDeptMAS` is at `:1205-1209`; picked item tracking checks are at `CheckItemTrkgPicked` (`:857-878`) for serial/lot fields.

**Branch separation:** Warehouse Shipment posting and Page42 direct Ship action are different entrypoints. The former routes via Codeunit5763 and only later calls SalesPost; the latter routes via custom Codeunit50081. Codeunit80 checks `WhseShip OR WhseReceive OR InvtPickPutaway` at `:254` and `:271` to distinguish direct versus warehouse/inventory handling.

**Warehouse Pick boundary:** Pick validation and item-tracking-picked checks are source-backed, but the full Warehouse Activity/registered pick chain upstream of `Codeunit5763` is not yet reconstructed here. Stage 1.3 remains open until that upstream chain and posted warehouse records are traced.

## Stage 1.3 — Upstream Warehouse Pick registration identified

Original ZIP inventory in focused CI [48551368460](https://github.com/ayabenz/nav2015-agent/actions/runs/48551368460) (36/36 passed) identifies `Codeunit7307.txt` as **Whse.-Activity-Register**. It declares `RegisteredWhseActivHeader : Record 5772` and `RegisteredWhseActivLine : Record 5773` (`7307:39-40`), invokes `RegisterWhseJnlLine(WhseActivLine)` at `:109`, and `WhseJnlRegisterLine.RUN(WhseJnlLine)` at `:281`. Registered activity header is initialized/transferred from Warehouse Activity Header at `:312-317`; inventory-movement alternative inserts `RegisteredInvtMovementHdr` at `:302-306`.

Warehouse Shipment posting is a separate downstream operation in Codeunit5763; its print wrapper `Codeunit5765 Whse.-Post Shipment + Print` declares `WhsePostShipment : Codeunit 5763` at `5765:23` and calls `WhsePostShipment.RUN(WhseShipLine)` at `:41`. Codeunit5763 eventually dispatches SalesPost at `:385`. **These are two connected warehouse concepts, but the causal edge from a particular registered pick line to the corresponding shipment line still requires explicit key/quantity linkage proof.** Do not claim that registering a pick automatically posts a Sales Invoice.

## Stage 1.3 — Verified registered pick → shipment quantity/key lineage

Focused original-source CI [48552036476](https://github.com/ayabenz/nav2015-agent/actions/runs/48552036476) (37/37 tests) verifies the previously missing linkage:

1. `Codeunit7307:377-383` creates a **Registered Warehouse Activity Line** by transferring fields from the current Warehouse Activity Line, assigning registered document No., `Quantity := "Qty. to Handle"`, `"Qty. (Base)" := "Qty. to Handle (Base)"`, then `RegisteredWhseActivLine.INSERT`.
2. `Codeunit7307:549-550` uses `WhseShptLine.GET(WhseDocNo,WhseDocLineNo)`, a **compound warehouse shipment document/line key**.
3. `Codeunit7307:551-568` adds handled base quantity to `"Qty. Picked (Base)"`, converts UOM if necessary, computes `"Completely Picked"`, derives `"Qty. to Ship" := "Qty. Picked" - "Qty. Shipped"` and corresponding base quantities, recalculates status, then persists `WhseShptLine.MODIFY`.
4. `Codeunit5763:74-79` requires positive Qty. to Ship and checks total base quantity; `5763:537-543` updates Qty. Shipped/Outstanding when shipment posting proceeds.
5. `Codeunit5763:677-685` transfers shipment quantities and source document identity to the posted shipment line; `5763:701-702` preserves original Warehouse Shipment No. and Line No. for traceability.
6. `Codeunit5763:385` invokes SalesPost with the source Sales Header; `5763:857-886` checks tracking and picked quantities, including `"Qty. Registered (Base)"`.

**Stage 1.3 accepted as source-static:** the registered pick → Warehouse Shipment Line compound key, handled/picked/shipped quantity lineage, posted shipment source lineage and SalesPost handoff are all evidenced. This is not proof of runtime warehouse configuration or end-to-end transaction success.

## Stage 1.4 — Tracking, reservation, ledgers, and numbering: cross-object static lineage

**Warehouse tracking gate:** `Codeunit5763:857-886` checks warehouse serial/lot requirements, filters `ReservationEntry` by source ID/ref/type/subtype (`:864-867`), filters Warehouse Item Tracking Lines by warehouse shipment No./Line No. (`:878-879`), and accumulates `"Qty. Registered (Base)"` (`:882`). This is a *guard*, not a reservation creation claim.

**Item posting:** `Codeunit22 RunWithCheck` (`22:137-141`) leads to item journal processing (`22:163-205`), `InsertItemLedgEntry` (`22:1920-1941`) and `InsertValueEntry` (`22:2521-2587`). Original ZIP persistent receiver writes include `ItemLedgEntry.INSERT` (`22:1982`) and `ValueEntry.INSERT` (`22:906/2608`). Item tracking identifiers are handled in `InsertItemLedgEntry`; do not infer serial/lot existence for all sales lines.

**General/customer ledger:** `Codeunit12 Code` (`12:124-170`) posts journal lines; `PostCust` (`12:795-854`) resolves customer posting groups; original source writes `CustLedgEntry.INSERT` (`12:845`) and `GlobalGLEntry.INSERT` (`12:1248`), with `InsertGLEntry` logic at `12:1404-1423`.

**Number series:** Codeunit80 checks Shipping No. Series (`:291`), Return Receipt No. Series (`:300`) and Posting No. Series (`:310`), while warehouse shipment posted header numbering is handled separately in Codeunit5763 `CreatePostedShptHeader` (`:592-667`). No assumption that the source order number equals the posted invoice number.

**Unresolved:** a complete typed Codeunit80 → Codeunit22/12 invocation chain and the reservation creation/modification callsites still need original-source verification. Accordingly Stage1.4 remains open.

## Stage 1.4 — Typed posting-engine callsites verified

Focused original ZIP CI [48552259955](https://github.com/ayabenz/nav2015-agent/actions/runs/48552259955) passed 38/38 and identifies actual **typed** dispatch:

- `Codeunit80:2564` declares `ItemJnlPostLine : Codeunit 22`; `ItemJnlPostLine.RunWithCheck` occurs at `80:2853/3004/3031/3046/3244`. Codeunit22 invokes `InsertItemLedgEntry` at `22:967/1810` and `InsertValueEntry` at `22:996/1811`, with typed persistent `ItemLedgEntry.INSERT` at `:1982` and `ValueEntry.INSERT` at `:2608`.
- `Codeunit80:2562` declares `GenJnlPostLine : Codeunit 12`; `GenJnlPostLine.RunWithCheck` occurs at `80:4296/5977/6244/6365/7475/7529`. Codeunit12 `PostCust` at `12:187` calls procedure defined at `:780`, with `CustLedgEntry.INSERT` at `:845`; `GlobalGLEntry.INSERT` at `:1248` and `InsertGLEntry` at `:1401`.
- `Codeunit80:5025-5026` sets ReservationEntry source type/subtype to Sales Line and Sales Header Document Type. The reservation lifecycle must be interpreted with its own guarded writes; these assignments alone are not evidence of a new Reservation Entry.

This closes the missing typed Codeunit80→Codeunit22/12 edge and downstream ledger persistence witness. **Stage1.4 remains open until reservation create/modify/delete semantics and item-tracking propagation are verified against original source.**

## Stage 1.4 — Tracking specification persistence and reservation distinction

Original-source CI [48552402407](https://github.com/ayabenz/nav2015-agent/actions/runs/48552402407) passed 39/39. Codeunit80 `PostItemJnlLine` at `80:2672` copies `TrackingSpecification."Serial No."`, `"Lot No."`, and expiration date to Item Journal Line at `:2734-2736`, calls `ItemJnlPostLine.RunWithCheck` at `:2853`, and collects tracking output at `:2854`. It assigns source type/subtype/ID/ref to **temporary** tracking records at `:2858-2867`; those INSERTs are not persisted Table336 writes. Crucially `InsertTrackingSpecification` (`80:5138-5155`) copies temporary rows into **non-temporary** `TrackingSpecification : Record 336`, then `TrackingSpecification.MODIFY` at `:5151` or `TrackingSpecification.INSERT` at `:5153`. Callsites include `80:2030/2168/2197/2204`.

Reservation Entry source assignment `80:5025-5026` and warehouse filtering `5763:864-867` are **not** sufficient evidence of `ReservationEntry.INSERT`; no such INSERT was surfaced by the focused Codeunit80 inventory. Reservation creation may occur in another management codeunit. This distinction prevents falsely reporting reservation creation as an unconditional Sales-Post effect.

The source-static item-tracking → Item Journal → Codeunit22 ledger path, GL/customer ledger path, number series and tracking-specification persisted writes are reconstructed. Reservation creation remains a separate cross-cutting investigation, not an asserted direct posting side effect.

## Stage 1.5 — Failure, partial posting and transaction boundary matrix

Source inventory CI [48552994649](https://github.com/ayabenz/nav2015-agent/actions/runs/48552994649) passed 40/40 and confirms the following **explicit transaction boundaries**. This is a source-static risk matrix; it does not claim a particular NAV runtime error leaves a particular persisted row without call-order analysis.

| Operation | Source gate | Boundary | Correct interpretation |
| --- | --- | --- | --- |
| Manual release with prepayment/payment restriction | `Codeunit414:249-257` | `COMMIT` at 255 then `ERROR` at 257 | The status written before COMMIT can survive the later error. Do not label it a complete rollback. |
| Direct Sales-Post preliminary steps | `Codeunit80:403-464` | `COMMIT` at 440 and 459, `ArchiveUnpostedOrder` at 464 (comment notes COMMIT) | Explicit commit sites split the logical posting workflow into transaction segments. |
| Direct Sales-Post later update/cleanup | `Codeunit80:2280-2292`, `:2442-2443` | `COMMIT` at 2292 conditional on `NOT InvtPickPutaway`, and 2443 in a similar conditional branch | Warehouse/inventory pick-putaway changes transaction behavior; never assume same rollback scope for all routes. |
| Warehouse shipment | `Codeunit5763:73-129` | `COMMIT` at 114 and 129 | Warehouse pre/post operations have their own transaction boundaries before downstream SalesPost call `:385/390`. |
| Shipment/return document reference errors | `Codeunit80:3067-3083`, `:3127-3143` | `ERROR(Text013/Text040)` when shipment/return line or item entry relation cannot be resolved | A failed invoice relation check is a separate failure branch, not successful invoice posting. |
| Datascrip dimension validation | `Codeunit80:4319-4363` | Explicit `ERROR` on invalid Sales Header/Line dimension and posting values | These custom/standard checks can prevent posting; their relative timing to COMMIT must be preserved. |
| Warehouse tracking validation | `Codeunit5763:857-886` | Serial/lot/registered picked quantity validation and `ERROR(Text006)` | Missing warehouse tracking blocks the guarded branch. |
| Partial posting | `Codeunit80:218-271` and `5763:537-543` | `Qty. to Ship` / `Return Qty. to Receive` and `Qty. Shipped` / `Qty. Outstanding` | Quantity updates are conditional; shipping less than ordered does not mean full completion. |

**Reservation distinction:** Codeunit80 uses ReservationEntry source fields at `:5025-5026` and tracking specifications at `:5138-5155`; Codeunit6500 inventory surfaced `TempReservationEntry.INSERT` at `:436`, which is *temporary*. Neither should be presented as unconditional creation of persistent Reservation Entry Table337 by Sales-Post. Reservation management write ownership needs a separate typed callsite trace.

**Scope to verify for 1.5 acceptance:** full post-commit failure classification (including wrapper-specific `IF SalesPost.RUN` handling), document lifecycle after partial ship/invoice, and focused regression assertions for boundaries.

## Stage 1.4 — Persistent Reservation Entry ownership resolved across source objects

The source-wide Table337 inventory in CI [48553930433](https://github.com/ayabenz/nav2015-agent/actions/runs/48553930433) passed 41/41 and resolves **actual persisted writers** outside Sales-Post. `Codeunit6502:334/341/356` performs non-temporary `ReservEntry.DELETE/MODIFY/INSERT`; `Codeunit5706:326/358` performs `ReservEntry.INSERT`; `Codeunit50035:964/1047/1064` modifies a non-temporary `ReservEntry1` and `Codeunit6500:767/823/878/927` inserts `ReservEntry`. By contrast `Codeunit6500:436` inserts `TempReservationEntry` declared TEMPORARY, and is **not** a persisted reservation. The same inventory identifies Codeunit22 `ReservMgt.DeleteReservEntries` at `:3358`, a posting-related reservation-management dispatch, not an unconditional direct INSERT.

**Causal classification:** Codeunit80 tracks and filters reservation/source keys; Codeunit22 invokes reservation management in a guarded posting path; reservation/tracking management objects own the actual Table337 mutations. The specific Codeunit22 → reservation management → writer branch and quantity effects remain conditional and must not be presented as universally executed on all Sales Orders.

**Stage1.4 acceptance (source-static):** typed Codeunit80→22/12→item/value/customer/GL ledger persistence, persisted TrackingSpecification and serial/lot propagation, separate reservation writer ownership and warehouse tracking guard, and independent number-series handling are all identified with source locations. Reservation creation is **not** an invariant of posting; the remaining per-branch reservation management behavior is a documented conditional extension, not an acceptance blocker for the general Sales Order process map.

## Stage 1.5 — Verified transaction boundary regression and explicit uncertainty

CI [48554090830](https://github.com/ayabenz/nav2015-agent/actions/runs/48554090830) passed **42/42** source-static tests. The focused boundary regression asserts original ZIP source `Codeunit414:255 COMMIT`, `:257 ERROR`, `Codeunit80:440/459/2292/2443 COMMIT`, `:464 ArchiveUnpostedOrder`, `Codeunit5763:114/129 COMMIT`, and `:385 IF SalesPost.RUN(SalesHeader) THEN`. The evidence establishes the *presence and order of textual sites*, not that all sites are reached by one transaction.

**Error semantics:** NAV C/AL `COMMIT` ends the current transaction; later `ERROR` rolls back only uncommitted changes in the current transaction. Consequently the Codeunit414 commit-before-error path must be treated as potentially persisted state despite a surfaced failure. `IF SalesPost.RUN(SalesHeader) THEN` is a conditional invocation that may follow success or failure branches; it is not evidence of successful Sales-Post in every execution. Partial quantity handling and outstanding calculations are documented above.

**Outstanding Stage1.5 acceptance gap:** an integrated *complete source-cited narrative* in the primary reconstruction artifact, including the post-COMMIT failure state per reachable branch, remains necessary. This evidence register and focused tests are supporting material, not a replacement for the reconstructed process document.
