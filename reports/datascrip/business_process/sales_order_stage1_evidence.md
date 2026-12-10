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
