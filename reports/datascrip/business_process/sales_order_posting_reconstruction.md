# Datascrip — Sales Order Posting and Fulfilment Reconstruction

> Static source reconstruction from the matching Global Analysis and Hardened candidate artifacts. This describes reachable code paths and branch conditions; it does not claim that any transaction was executed in production.

## Provenance and integrity

- Source SHA: `2290720a82bf99915239b507d9b221941d4e7673`
- Global Analysis fingerprint: `3d940f0853d402390dba00080f81239f5c859c1503a61e92a98fcbdc81159019`
- Analysis fingerprint: `f226e2ea6197a2610aa65703d8d7655e305a8be66393b32a19c16bf99a5395ea`
- Candidate artifacts: Page 42, Page 46, Page 47, Codeunit 80, Codeunit 82, Codeunit 12, Codeunit 22
- Candidate traces used: Page 42 (100 procedures), Page 46 (93), Page 47 (74), Codeunit 80 (422), Codeunit 82 (14), Codeunit 12 (280), Codeunit 22 (308)
- All listed candidate traces: generated; source procedures resolved; no unresolved CALL targets; not truncated.

## Reconstructed path

<CodeBlock language="mermaid" editable>
flowchart TD
    A["Page 42 — Sales Order"] --> B{"User posting action"}
    B -->|"Ship"| C["ActionPostShipClick"]
    B -->|"Invoice"| D["ActionPostInvoiceClick"]
    C --> E["Approval / payment / prepayment checks"]
    D --> E
    E --> F["Codeunit 82 — Sales-Post (Y/N)"]
    F -->|"Selected direct posting branch"| G["Codeunit 80 — Sales-Post"]
    G --> H{"Posting flags / document type"}
    H --> I["Shipment branch"]
    H --> J["Invoice branch"]
    H --> K["Return receipt / credit memo branch"]
    I --> L["Codeunit 5763 — Warehouse shipment posting"]
    J --> M["Codeunit 12 — General journal / customer posting"]
    J --> N["Codeunit 22 — Item journal / inventory posting"]
    K --> O["Return receipt and credit memo records"]
</CodeBlock>

### 1. User action and pre-post validation

Page 42 is the parent Sales Order page.

- `ActionPostShipClick` checks pre-post approval, payment and prepayment conditions, performs the custom `CheckTipeFranco` check, then declares `CODEUNIT.RUN(CODEUNIT::"Sales-Post (Y/N) Ship",Rec)` at Page 42 source line 2137.
- `ActionPostInvoiceClick` runs the same approval/payment/prepayment checks, plus custom invoice checks, then declares `CODEUNIT.RUN(CODEUNIT::"Sales-Post (Y/N) Invoice",Rec)` at Page 42 source line 2034.
- Both actions contain branch-dependent errors and exits. The analyzer marks their conditions as not evaluated; the selected path depends on document state and setup.

The Sales Order Subform (Page 46) and Sales Invoice Subform (Page 47) provide line-level editing and calculations. Their traces contain 93 and 74 reachable procedures respectively. Page 46 also calls custom Codeunit 80 routines for incentive and sales-charge calculations. These subforms are not themselves proof of a posting transaction.

### 2. Posting confirmation wrapper

Codeunit 82 is the Sales-Post (Y/N) wrapper.

- `Codeunit 82.Code` contains selection and confirmation exits.
- On its direct-posting branch, it calls `CODEUNIT.RUN(CODEUNIT::"Sales-Post",SalesHeader)` at source line 78.
- It contains a `COMMIT` at source line 81.
- The code also has a Job Queue / post-and-print branch. Therefore, the direct call is conditional; it is not correct to say every click necessarily runs Codeunit 80 synchronously.

### 3. Core Sales-Post logic

Codeunit 80 is the central posting engine. Its candidate trace contains 422 procedures, 581 static call edges, 387 table references, 1,263 IF nodes, 54 CASE nodes, 831 write usages and 16 commit effects. All 422 procedure sources were resolved; the candidate traversal was not truncated.

Its OnRun source body begins at source line 32. The document-type CASE around source lines 132–149 sets the posting flags:

- Invoice: Ship = TRUE, Invoice = TRUE, Receive = FALSE.
- Credit Memo: Ship = FALSE, Invoice = TRUE, Receive = TRUE.
- Return Order: Ship = FALSE; remaining flags depend on the calling mode.
- Order: Receive = FALSE; Ship/Invoice depend on the posting mode passed to the engine.

Before creating posted documents, the code validates document/customer/posting dates, dimensions, customer blocking, tax transaction information, item tracking, warehouse conditions and quantities. The shipping path includes a custom `ValidateQuantity` call; if it returns false, posting raises an error indicating that the item quantity at the location is insufficient.

### 4. Shipment and warehouse effects

When the Ship flag is active:

- Codeunit 80 prepares a Sales Shipment Header and inserts it at source line 656.
- For warehouse-driven shipments, it copies warehouse shipment details into the posted Sales Shipment Header, including location, ship-to details and custom delivery fields.
- The custom WMS fields include `Truck Status = Belum Jalan` and warehouse-document creation metadata.
- Codeunit 80 has static calls to Codeunit 5763 for posted warehouse shipment header/line creation and warehouse-document updates.
- The `PostWhseShptLines` procedure calls `Codeunit 5763.CreatePostedShptLine`.

This is evidence of a warehouse-integrated shipment path, not evidence that every Sales Order uses WMS. The branch depends on warehouse shipment/receipt and inventory pick/put-away state.

### 5. Invoice, customer ledger and inventory posting

When the Invoice flag is active:

- For Order/Invoice document types, Codeunit 80 creates and inserts a Sales Invoice Header; the insertion is at source line 832.
- For Return Order/Credit Memo paths, it creates a Sales Credit Memo Header instead; insertion is at source line 871.
- The code updates the incoming-document link and iterates Sales Line records for the invoice/shipment quantities.
- `Codeunit 80.PostCustomerEntry` statically calls `Codeunit 12.RunWithCheck`.
- `Codeunit 80.PostBalanceEntry` and `RunGenJnlPostLine` also call Codeunit 12.
- `Codeunit 80.PostItemJnlLine` statically calls `Codeunit 22.RunWithCheck`, as well as tracking and warehouse helpers.

The downstream Codeunit 12 trace covers 280 procedures and 183 tables; its dominant ledger evidence includes Customer Ledger Entry (Table 21), G/L Entry (Table 17), Gen. Journal Line (Table 81) and VAT Entry (Table 254).

The Codeunit 22 trace covers 308 procedures and 226 tables; its dominant inventory evidence includes Reservation Entry (Table 337), Item Ledger Entry (Table 32), Value Entry (Table 5802), Item Journal Line (Table 83) and Warehouse Entry (Table 7312).

### 6. Return and credit-memo path

For Receive/return processing, Codeunit 80 creates a Return Receipt Header and can invoke Codeunit 5760 to create posted warehouse receipt records. The custom Datascrip extension also reads Penerimaan Barang Header (Table 50031) and copies its receipt number into the Return Receipt Header. The invoice/credit-memo branch then creates the corresponding Sales Credit Memo Header where applicable.

## Important branch and transaction boundaries

- Page 42 gates posting through approval, payment and prepayment checks.
- Codeunit 82 has both direct-post and Job Queue/post-and-print paths.
- Codeunit 80 branches on Ship, Invoice and Receive flags, document type, warehouse document state, tracking and quantities.
- Static analysis identifies COMMIT sites in the Codeunit 80 OnRun body (source lines 440 and 459) and an archive path that itself contains a COMMIT; Codeunit 82 also has a COMMIT at source line 81.
- Because commits exist at multiple points, the entire process must not be modelled as one guaranteed atomic transaction.

## Evidence gaps before calling this a confirmed end-to-end process

1. The extracted Codeunit 80 OnRun trigger body ends at source line 950; later posting behavior is represented through the indexed procedure/call graph, but the trigger-body excerpt itself does not show the complete remainder of OnRun.
2. Static CALL and explicit CODEUNIT.RUN mappings do not prove that a user actually selected the action or that a branch condition evaluated true.
3. No production execution log, Job Queue configuration snapshot, user action log, posted document sample or transaction correlation ID was available.
4. No live data was used to establish actual document numbers, quantities, posting outcomes or branch values.
5. The report does not infer that every Sales Order is shipped and invoiced in the same posting run.

## Next validation targets

- Confirm the exact source code of Codeunit 82's Job Queue branch and the caller path for Sales-Post (Y/N) Ship/Invoice.
- Trace the complete Codeunit 80 line-posting loop and map Sales Line to posted shipment/invoice lines.
- Correlate Sales Shipment Header/Line, Sales Invoice Header/Line, Item Ledger Entry, Value Entry, Customer Ledger Entry and G/L Entry by document and entry references.
- Reconstruct the warehouse-dependent and non-WMS paths separately.
- Validate with at least one real posted Sales Order and its corresponding shipment/invoice/ledger records.
