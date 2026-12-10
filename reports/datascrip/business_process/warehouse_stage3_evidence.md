# Stage 3 — Inventory and Warehouse source-backed evidence register

Status: IN PROGRESS. Source-static Datascrip NAV2015 original ZIP; NAV runtime not tested.

## Stage 3.1 — Location/bin setup and activity handoff (initial source inventory)

Original-ZIP CI [48560831253](https://github.com/ayabenz/nav2015-agent/actions/runs/48560831253) passed **60/60** tests, including focused object and callsite inventory.

- **Location setup (Table14):** `Require Put-away` field validation `:96-117` checks existing warehouse receipts/put-away activities before disabling, and `Require Pick` `:118-140` checks existing warehouse shipments/picks. `Require Receive` validation `:156-173` checks open receipt/activity. `Directed Put-away and Pick` requires Receive/Shipment/Put-away/Pick `:146-149`; the bin mandatory and default bin settings appear at `:46/90`. These settings change permissible activity flows, not simply UI defaults.
- **Bin setup (Table7354):** Bin's `Location Code` and `Zone Code` are fields `:66-86`; directed put-away/pick requires Zone Code `:14-19/25-30`. Zone changes update Bin Content `:75-82`; bin ranking updates Warehouse Activity Line `:131-142`. Bin and location integrity must be respected when tracing activity lines.
- **Warehouse activity (Tables5766/5767):** Table5766 declares Pick, Put-away, Movement, Inventory Pick and Inventory Put-away types `:41-42`. Location validation `:51-68` checks warehouse employee permission and prohibits inventory pick/put-away when the location requires the full warehouse document path. Warehouse Activity Line is Table5767. Inventory Pick creation delegates to Codeunit7322 at `Table5766:170/193-202`.
- **Receipt:** Codeunit5760 `Whse.-Post Receipt` dispatches to Codeunit90 Purchase-Post at `:340-365`, with custom `Receive := TRUE` and `Invoice := TRUE` for purchase source `:341/346`. Posted receipt header/line persistence, put-away via Codeunit7313 and registered quantities via Codeunit7307 were already verified in Stage2.2; re-use evidence `purchase_order_stage2_evidence.md`.
- **Pick and shipment:** Codeunit7307 registers warehouse activities and updates warehouse shipment `Qty. Picked` and `Qty. to Ship` at `:549-568`. Codeunit5763 validates pick/bin/quantity, posts warehouse shipment and invokes Codeunit80 Sales-Post at `:385`; Stage1.3 evidence `sales_order_stage1_evidence.md` contains cross-object source anchors.
- **Datascrip custom WMS:** Codeunit50051 `Custom WMS Management` has location/ownership checks (`:19/164-166/231`) and journal lookups by `Entry Type`, `Item No.`, `Location Code`, `Owner`, `Quantity (Base)` (`:446-450/1342-1346`). Detailed custom branch reconstruction is reserved for Stage3.5.
- **Inventory caveat:** `table/Table7355.txt` is absent in original ZIP. Do not assert that object is available; locate the actual Bin Content object by source index rather than assuming the ID.

**Open Stage3.1:** assert key location/bin/warehouse activity branch anchors, verify receipt/put-away and pick/shipment end-to-end against existing evidence, and document error/COMMIT boundaries before acceptance.
