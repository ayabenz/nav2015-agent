# Warehouse / WMS Process Reconstruction

## 1. Scope and provenance

This reconstruction uses candidate-result artifacts from Hardened run **#121** (run ID `48084430494`). The inspected candidates are:

- Codeunit 5752 — **Get Source Doc. Outbound**
- Codeunit 7313 — **Create Put-away**
- Codeunit 7307 — **Whse.-Activity-Register**
- Codeunit 90 — **Purch.-Post** (including the depth-2 warehouse receipt/shipment posting callees)

All four artifacts carry the same provenance fingerprints:

- Global Analysis fingerprint: `3d940f0853d402390dba00080f81239f5c859c1503a61e92a98fcbdc81159019`
- Analysis fingerprint: `f226e2ea6197a2610aa65703d8d7655e305a8be66393b32a19c16bf99a5395ea`
- Execution fingerprint: `3bfdc84b6627769581c016a0ec1ac8d73f2c4e76ba93bc43fb5843248468cbd4`
- Source fingerprint: `92c48aa8dc07334f9b9a523bc0ac0681b04d246cccc1421c3f105f882011a754`

This is static source/dependency evidence. It does not prove runtime execution, actual document state, physical warehouse movement, or that a particular branch was taken.

## 2. Executive model

The source shows two connected but distinct warehouse lifecycles:

1. **Outbound / sales**: released Sales Order lines can produce an outbound Warehouse Shipment request; releasing the warehouse shipment path can create a pick request. Warehouse activity registration records the handled quantities and updates the linked source document / shipment state. Sales posting later creates the posted shipment documents.
2. **Inbound / purchase**: Purchase posting creates posted warehouse receipt documents and updates warehouse documents. A separate Create Put-away routine consumes posted receipt lines and creates warehouse activity lines for put-away. The inspected call graph does not prove that every purchase receipt automatically invokes Create Put-away; that depends on location setup and the user/process path.

The architecture therefore has at least three separate states that should not be collapsed into one “WMS transaction”: source document release/request, warehouse activity execution/registration, and financial/item posting.

## 3. Outbound flow — Sales Order to warehouse shipment and pick

### 3.1 Create outbound Warehouse Shipment request

Codeunit 5752 `CreateFromSalesOrder` is a changed procedure. Its source call graph shows it calling:

- Codeunit 50107 `BlockStocktakeSalesHeader`
- Codeunit 5752 `CheckSalesHeader`
- Codeunit 5752 `GetRequireShipRqst`
- Codeunit 5752 `OpenWarehouseShipmentPage`

The procedure checks for a warehouse shipment conflict and raises an error when `WhseShpmntConflict("Document Type","No.","Shipping Advice")` is true (source evidence: `Codeunit5752.txt:88`). It then filters Warehouse Request to Outbound, source type Sales Line, the Sales Order document subtype and source document number, and Released status (lines 90–94). The trace also shows conditional modifications to the Sales Header and Warehouse Shipment Header (lines 102 and 111).

This establishes that the outbound request is linked back to the released Sales Order lines; it is not simply a free-standing warehouse document.

### 3.2 Release and create pick request

The same Codeunit 5752 trace contains this call chain:

```
Codeunit 5752.OpenWarehouseShipmentPage
  -> Codeunit 7310.Release
       -> Codeunit 7310.CreateWhsePickRqst
```

A separate trace of Codeunit 7310 (**Whse.-Shipment Release**, 8 procedures / 7 edges, no truncation, zero unresolved calls) confirms the details. Release filters non-zero Warehouse Shipment Lines, requires Item No. and Unit of Measure Code, and for directed put-away/pick locations requires Zone Code; for Bin Mandatory locations it requires Bin Code (source: `Codeunit7310.txt:35–49`). It checks assembly-to-order component bin requirements, then creates or modifies Whse. Pick Request (Table 7325; source: `Codeunit7310.txt:134`). This establishes that the pick request is created as part of releasing a warehouse shipment, subject to location/bin and assembly validations.

### 3.3 Register warehouse activity

Codeunit 7307 is **Whse.-Activity-Register**. Its trace covers 115 procedures and 157 call edges; traversal is not truncated and there are zero unresolved call targets in this candidate trace.

Its `Code` procedure (source lines 73–197) filters Warehouse Activity Line (Table 5767) by activity type, activity number and non-zero Qty. to Handle (lines 80–83). It errors if no eligible line is found (line 85). The call graph then shows it invoking:

- `CheckLines`
- `CheckWhseItemTrkgLine`
- `CreateRegActivHeader` and `CreateRegActivLine`
- `RegisterWhseJnlLine`
- `UpdateWhseDocHeader`
- `UpdateWhseSourceDocLine`
- `DeleteBinContent`
- item-tracking synchronization through Codeunit 6500

The source-level effects include writes to Warehouse Activity Line and registered activity records. The registration logic updates different source families through dedicated procedures, including:
- `UpdateWhseShptLine` for Warehouse Shipment Line (Table 7321)
- `UpdateWhseIntPickLine` for Warehouse Internal Pick Line (Table 7334)
- `UpdateWhseIntPutAwayLine` for Warehouse Internal Put-away Line (Table 7332)
- `UpdatePostedWhseRcptLine` for Posted Whse. Receipt Line (Table 7319)
- `UpdateProdCompLine` / `UpdateAssemblyLine` for production and assembly sources

This is important: registration is not only a status change on the activity header. It reconciles registered quantities and source-document line state, and handles item tracking and bin-content effects.

### 3.4 Posted shipment is a separate posting stage

The prior Sales-Post reconstruction showed Codeunit 80 invoking Codeunit 5763 for posted warehouse shipment header/line creation and document updates. The current Purchase-Post trace also exposes Codeunit 5763 procedures, but does not establish a single universal caller for every sales shipment scenario.

For the Sales Order path already traced, warehouse activity registration should therefore be distinguished from Sales-Post: registering the pick does not itself prove that the Sales Shipment / Sales Invoice has been posted.

### 3.5 Post Warehouse Shipment — distinct from Sales-Post

The standalone Codeunit 5763 trace identifies **Whse.-Post Shipment** (93 procedures / 106 edges, no truncation, zero unresolved calls). Its `Code` routine validates the outbound Warehouse Request, posting date/number series, shipment lines, item tracking and location constraints before it posts source documents.

Important prechecks include:

- The Warehouse Request must exist for the Outbound source document (source: `Codeunit5763.txt:80–81`).
- When Location requires Pick and Shipping Advice is Complete, the picked item tracking must pass `CheckItemTrkgPicked` (lines 84–86).
- Bin Code is required for Bin Mandatory locations (lines 87–88).
- Ownership must be present where Location Ownership applies (lines 90–91).
- Assemble-to-Order lines cannot be posted until the related assembly posting is complete (lines 93–95).
- The header's Posting Date and Shipping No. Series are validated, the posted-header flag is set, and the routine commits at lines 104–114. A second commit occurs at line 129.

The source-document dispatcher in `PostSourceDocument` branches by source type (lines 345–495). For Sales Order it sets SalesHeader.Ship = TRUE, passes the warehouse shipment header to Sales-Post and runs Sales-Post; Purchase Order uses Purch.-Post with Receive/Ship flags; Purchase Return Order, Transfer and Service Order have their respective posting paths. Therefore Warehouse Shipment posting is an orchestration layer over multiple source-document posting engines, not just a routine that inserts a posted warehouse shipment record.

There are two notable Datascrip/custom controls in this codeunit:

- Added `CheckDeptMAS` validates Source Department Code on the Warehouse Shipment Header. It errors if the code is blank (source: `Codeunit5763.txt:1204–1209`), and applies date/responsibility-center-specific department code restrictions (lines 1211–1227).
- `EnsureAuthorization` is called before source-document posting for the Sales Header path; the trace links it to Codeunit 825 payment authorization functions. This is a separate posting guard from warehouse pick/quantity validation.

After source posting, `CreatePostedShptHeader` inserts Posted Whse. Shipment Header (Table 7322) when the Create Posted Header flag allows it (source: `Codeunit5763.txt:593–595, 655`). `PostUpdateWhseDocuments` reduces Qty. Outstanding or deletes fully shipped Warehouse Shipment Lines, then updates/deletes the shipment header depending on remaining lines (lines 533–562).

This gives a clearer distinction between:
- **Pick registration** — Codeunit 7307 updates registered warehouse activity and source-line status.
- **Warehouse Shipment posting** — Codeunit 5763 posts the linked source document, creates posted warehouse shipment records and closes/reduces the warehouse shipment request.
- **Sales-Post** — Codeunit 80 is the sales-document posting engine invoked by the warehouse shipment dispatcher for Sales Order sources. Its earlier reconstructed posting branches remain separate evidence.

## 4. Inbound flow — Purchase receipt and put-away

### 4.1 Warehouse requirement is location-dependent

In the Codeunit 90 (Purch.-Post) trace, the call chain includes Codeunit 5772 `Release` -> `CreateWhseRqst`. The latter uses this condition (source: `Codeunit5772.txt:116`):

- Outbound: `Location.RequireShipment` or `Location.RequirePicking`
- Inbound: `Location.RequireReceive` or `Location.RequirePutaway`

When the condition applies, the source filters purchase lines by location and checks the Unit of Measure Code (line 119). This shows that the warehouse request path depends on Location configuration; not every purchase order necessarily follows the same warehouse process.

### 4.2 Purchase posting creates posted receipt documents

Codeunit 90 has direct call edges to:

- Codeunit 5760 `CreatePostedRcptHeader`
- Codeunit 5760 `CreatePostedRcptLine`
- Codeunit 5760 `PostUpdateWhseDocuments`

The Codeunit 5760 `Code` procedure validates the inbound Warehouse Request and its Released status (source: `Codeunit5760.txt:67–70`), obtains the warehouse receipt header and validates Posting Date and number-series requirements (lines 85–89), modifies the header, and contains COMMIT statements at lines 96 and 108.

The full standalone Codeunit 5760 trace (67 procedures, 80 call edges, no truncation and zero unresolved calls) adds an important connection that the depth-2 Codeunit 90 artifact could not show. In Codeunit 5760.Code, after source documents are posted, the code checks `Location.RequirePutaway("Location Code")` and `NOT Location."Use Put-away Worksheet"` before calling `CreatePutAwayDoc(WhseRcptHeader)` (source: `Codeunit5760.txt:119–122`). Thus automatic put-away document generation is part of warehouse receipt posting when put-away is required and the location is not configured to use the Put-away Worksheet. When the worksheet setting is enabled, this automatic branch is skipped; the alternate worksheet path is not reconstructed here.

The routine also contains explicit transaction boundaries: it modifies the receipt header and commits at source line 96, then commits again at line 108. The overall purchase posting should not be assumed to be one indivisible transaction.

### 4.3 Datascrip custom Penerimaan Barang application

A particularly important customization appears in Codeunit 5760 `PostUpdatePenerimaan`, reached from `PostUpdateWhseDocuments`. It is marked **ADDED**, not merely unchanged standard NAV logic.

The procedure reads custom Tables 50032 and 50033. It filters the Penerimaan Barang Apply records by Warehouse Receipt No. and Warehouse Receipt Line No. (source: `Codeunit5760.txt:816–818`), locates the corresponding Penerimaan Barang Line, updates Qty. Applied and Qty. On Apply (lines 826–827), modifies the Penerimaan Barang Line (line 828), and modifies the Apply record (line 834).

This is direct evidence that posted warehouse receipt processing is integrated with a separate Datascrip Penerimaan Barang application.

The user-facing **Page 50095 — Penerimaan Barang Application** trace adds the operational side of this integration (12 procedures / 11 edges, no truncation, zero unresolved calls). Its root calls `QtyApplyValid`, `SaveToDetail` and `UpdateWhseRcpt`; `SaveToDetail` calls `UpdatePenerimaan`. It works directly with Table 50032 (Penerimaan Barang Line) and Table 50033 (Penerimaan Barang Application), as well as Warehouse Receipt Header/Line (Tables 7316/7317).

- `SaveToDetail` keys application rows by Warehouse Receipt No./Line No., Penerimaan No./Line No. and Item No.; it modifies an existing application row or inserts a new one (source: `Page50095.txt:113–147`).
- `UpdateWhseRcpt` aggregates apply quantities by Warehouse Receipt line and item, including lot number and expiration date, and calls `OpenItemTrackingLines2` to reconcile tracking (source: `Page50095.txt:200–227`).
- `QtyApplyValid` rejects an applied quantity exceeding the receipt quantity (source: `Page50095.txt:372–377`).
- `UpdatePenerimaan` updates the corresponding Penerimaan Barang Line (source: `Page50095.txt:160–173`).

Together with Codeunit 5760.PostUpdatePenerimaan, this shows a two-sided integration: the receiving application allocates/applies quantities against warehouse receipt lines, and warehouse receipt posting updates the custom application quantities. This is more than a simple note or status flag. The trace still does not prove approval policy or the complete lifecycle of the Penerimaan Barang header.



### 4.4 Automatic put-away generation and activity creation

The full Codeunit 5760 trace shows this call path:

```
Codeunit 5760.Code
  -> [if Location.RequirePutaway AND NOT Use Put-away Worksheet]
     Codeunit 5760.CreatePutAwayDoc
       -> Codeunit 7313 (Create Put-away).RUN(TempPostedWhseRcptLine)
       -> Codeunit 7313.GetFirstPutAwayDocument / GetNextPutAwayDocument
```

The source-level condition is at `Codeunit5760.txt:119–122`. Inside `CreatePutAwayDoc`, the code filters Posted Whse. Receipt Line by the receiving number (line 737), exits if no lines exist (line 739), iterates the receipt lines, initializes item tracking where required, splits posted receipt lines, and calls `CreatePutAway.RUN(TempPostedWhseRcptLine2)` (lines 741–765). It then iterates the resulting put-away documents via GetFirst/GetNextPutAwayDocument (lines 768–771). The dispatch target is explicitly recorded as Codeunit 7313 in the Codeunit 5760 artifact's object-dispatch metadata.

Codeunit 7313 is **Create Put-away**. Its `Code` procedure:

- Clears temporary Warehouse Activity Lines (source: `Codeunit7313.txt:78`)
- Exits when Location is not Bin Mandatory (line 84)
- For Directed Put-away and Pick locations, requires a put-away template and matching template lines (lines 93–100)
- Uses bin content, warehouse class and location/bin selection logic to determine placement
- Calls `CalcQtyToPutAway`, `FindBin`, `FindBinContent`, `MakeCrossDockPutAway` and `CreateNewWhseActivity`

Its changed `CreateNewWhseActivity` procedure reads Posted Whse. Receipt Header (Table 7318) and writes Warehouse Activity Line (Table 5767). It validates Quantity and the Qty. per Unit of Measure for serial-tracked items, then inserts/modifies the activity line (source: `Codeunit7313.txt:264–265, 332, 345, 350, 354`).

A custom receiving/bin branch is also visible: `AssignPlaceBinZone` checks `Location.IsBWReceive`, cross-dock information and `Location.IsBinBWReceiveOrShip` (source condition around `Codeunit7313.txt:370–372`). It excludes the configured receipt/shipment bins and the source receipt bin when filtering candidate bins. This is evidence of Datascrip-specific bin zoning behavior; it is not sufficient to infer the full meaning of the BW acronym or the operational policy behind it.

The resulting conclusion is now stronger and conditional: warehouse receipt posting invokes put-away generation automatically when the Location requires put-away and is not configured for the Put-away Worksheet. Actual activity-line creation remains subject to Codeunit 7313's own location, bin, template, quantity and tracking checks.

## 5. Handheld warehouse pick — Page 50165

The handheld entrypoint is now identified directly: **Page 50165 — Warehouse Pick - Handheld**. Its trace has 7 procedures / 7 edges, no truncation and zero unresolved calls. It reads Warehouse Activity Header/Line (Tables 5766/5767), Warehouse Receipt Header, Posted Whse. Receipt Header, Warehouse Shipment Header and Posted Whse. Shipment Header. It writes Warehouse Activity Line.

The page delegates the main handheld actions to its warehouse-activity subpage:

- `AutofillQtyToHandle` delegates to `CurrPage.WhseActivityLines.PAGE.AutofillQtyToHandle` (source: `Page50165.txt:349`).
- `DeleteQtyToHandle` delegates to the subpage's corresponding method (line 354).
- `RegisterActivityYesNo` passes the finish flag, calls the subpage registration routine and clears the flag (lines 359–361).
- Sorting and breakbulk filter changes refresh the page (lines 366 and 371).
- The page also invokes Codeunit 7306 `CheckAllLineProcessed` and Codeunit 5776 `PrintPickHeader`.

Codeunit 7306 is **Whse.-Act.-Register (Yes/No)** (12 procedures / 14 edges, no truncation, zero unresolved calls). Its `Code` procedure provides the concrete handheld registration sequence:

1. Update the Place line's Qty. to Handle from the sum of the related Take lines for a Pick activity when the current line is marked `From Handheld` (source: `Codeunit7306.txt:82–110`).
2. Run `WMSMgt.CheckBalanceQtyToHandle` (line 46).
3. If GUI is allowed, request confirmation before continuing (lines 48–50).
4. Call Codeunit 7307 `PickFinished`, set the activity header assignment, and pass the handheld user/flag into Codeunit 7307 `setFromHH` (lines 54–62).
5. Run Codeunit 7307 to register the warehouse activity (line 63).

The added `CheckAllLineProcessed` routine filters activity lines by activity type and number; for Pick it checks Take lines, and for Put-away it checks Place lines (lines 122–128). It returns false if any selected line is not Processed (lines 129–132). When `gVar_FromHH` is true, it also returns false if `Confirmed Item No.` is blank (lines 135–136). The field is Table 5767 Warehouse Activity Line field 50051. This is direct source evidence of a handheld confirmation gate: a line must be processed and have a confirmed item number before the check can pass.

The added `UpdateQtyToHandlePlace` routine is also significant. For a Pick/Take line with `From Handheld = TRUE`, it totals Qty. to Handle across the corresponding Take lines, finds the matching Place line for the same warehouse document/activity line, and sets the Place Qty. to Handle (Base) to that total (lines 82–110). This keeps Take/Place quantities aligned in the handheld pick flow.

Codeunit 7307 contains the added `setFromHH` and `SetAssigned` procedures; `SetAssigned` modifies Warehouse Activity Header (Table 5766) at source line 1872. The trace therefore establishes a concrete UI-to-registration path for handheld pick processing. It does not establish the external mobile transport/API, authentication contract, device payload format, or all scan validations outside these NAV objects.

## 6. Evidence coverage and limitations

| Candidate | Procedures | CALL edges | Truncated | Unresolved calls |
|---|---:|---:|---|---:|
| Codeunit 5752 — Get Source Doc. Outbound | 30 | 32 | No | 0 |
| Codeunit 7310 — Whse.-Shipment Release | 8 | 7 | No | 0 |
| Codeunit 5763 — Whse.-Post Shipment | 93 | 106 | No | 0 |
| Codeunit 7313 — Create Put-away | 36 | 44 | No | 0 |
| Codeunit 7307 — Whse.-Activity-Register | 115 | 157 | No | 0 |
| Codeunit 90 — Purch.-Post | 319 | 437 | No | 0 |
| Codeunit 5760 — Whse.-Post Receipt | 67 | 80 | No | 0 |
| Page 50095 — Penerimaan Barang Application | 12 | 11 | No | 0 |
| Page 50165 — Warehouse Pick - Handheld | 7 | 7 | No | 0 |
| Codeunit 7306 — Whse.-Act.-Register (Yes/No) | 12 | 14 | No | 0 |

- The Codeunit 90 artifact includes some warehouse callees at depth 2; separate Codeunit 5760 and 5763 artifacts provide deeper inbound receipt/put-away and outbound shipment-posting paths.
- A zero unresolved-call count applies only to each candidate's bounded trace, not to the entire NAV application.
- Conditions are symbolic and not evaluated. A source branch being represented does not prove it ran.
- Automatic put-away is conditional on Location.RequirePutaway and Use Put-away Worksheet; actual activity creation also depends on Codeunit 7313's own location, bin, template, quantity and tracking checks.
- The handheld flow is traced through Page 50165 and Codeunit 7306, but its external mobile transport/API, authentication contract and device payload format are outside these artifacts.
- No database snapshot, live NAV execution, scanner session, or physical inventory movement was tested.

## 7. Next analysis targets

Remaining WMS gaps are the external handheld transport/API contract, the alternate Put-away Worksheet branch, and deeper page-level navigation for warehouse receipt/shipment/pick. After those, the next major business family to reconstruct is Purchase-to-Pay, including purchase approval, receipt, invoice posting and vendor ledger integration.
