# Stage 2 — Purchase to Pay source-backed evidence register

Status: IN PROGRESS. Original Datascrip NAV 2015 C/AL ZIP; source-static only.

## Stage 2.1 Purchase Order entry, approval and release — initial anchors

Focused CI [48556537305](https://github.com/ayabenz/nav2015-agent/actions/runs/48556537305) succeeded with 44/44 tests. Source `page/Page50.txt` is **Purchase Order**. It applies the user's purchase Responsibility Center filter at `Page50:26` and defaults the responsibility center at `:37`. Manual release uses `ReleasePurchDoc : Codeunit 415` (`:190`) and `PerformManualRelease(Rec)` (`:195`); manual reopen uses Codeunit415 (`:241`) and `PerformManualReopen(Rec)` (`:243`), resetting custom approval metadata (`:246–252`).

Custom approval request at `Page50:281–317` checks responsibility center and vendor exclusions: `RespCenter."Approval PO"` (`:302`), vendor `"Not Include Approval PO"` (`:309`), existing `"Approval Now"` (`:311`), then `ReqApproval.SendApprove(Rec)` and `UpdatePurchCommReqApprv(Rec)` (`:313–314`). Standard ApprovalMgt Codeunit439 is also used for purchase approval request and cancellation (`:455–466`), and `PrePostApprovalCheck` guards actions (`:438–440`, `:582–645`). These are **multiple UI approval paths**; do not assume one replaces the other.

Page50 exposes `Buy-from Vendor No.` (`:683`), `Pay-to Vendor No.` (`:823`), `Vendor Invoice No.` (`:762–763`), `Posting Date` (`:735`), `Responsibility Center` (`:773`) and shortcut dimensions (`:859–868`). Field visibility alone does not prove a mandatory validation; follow the corresponding table validation and Codeunit415/90 callsites.

**Open before acceptance 2.1:** Codeunit415 release/reopen guard internals; Table38/39 vendor, dimensions and document status validation; actual custom approval state transitions and all source-cited rejection branches. CI coverage is original ZIP source inventory, not NAV runtime posting.

## Stage 2.1 — Verified release, vendor and dimension gate details

Original ZIP focused workflow [48557005579](https://github.com/ayabenz/nav2015-agent/actions/runs/48557005579) passed **45/45** tests. Evidence below distinguishes user-interface dispatch from source-level validation:

- **Release/reopen dispatch:** Page50 `ReleasePurchDoc : Codeunit 415` at `:190`, `PerformManualRelease(Rec)` at `:195`, and reopen at `:241-243`. In Codeunit415 `PerformManualRelease` begins at `:215`; its department check errors `'Department Code harus diisi'` at `:224`, rejects pending approval at `:263-264`, checks Approval Entry statuses at `:274-284`, and guards prepayment `Status := Pending Prepayment` at `:253-258`, with **`COMMIT` at `:256` followed by `ERROR` at `:258`**. The latter is a potential committed intermediate state, not a full rollback.
- **Release status:** Codeunit415 `Status := Released` at `:93`, `Pending Prepayment` at `:88`, and `Status := Open` at `:209`; `PerformManualReopen` at `:294-303` rejects `Pending Approval` at `:301-302`. A custom approval-in-progress gate at `:199-204` rejects reopening with a request to seek rejection from `Approval Now`.
- **Mandatory vendor:** Codeunit415 `TESTFIELD("Buy-from Vendor No.")` at `:46`. Table38 validates vendor `Gen. Bus. Posting Group` at `:254`, `Vendor Posting Group` for Pay-to at `:370`, and checks responsibility center `UserSetupMgt.CheckRespCenter` at `:57`. Buy-from vendor change requires Open status `:166` and guards existing received/return/prepayment lines `:217-243`. Pay-to vendor changes have analogous checks at `:321-361`.
- **Purchase line custom controls:** Table39 `Quantity` OnValidate rejects negative quantity at `:565`, requires `Location Code` at `:573` and `Owner` at `:576` for the guarded positive-quantity branch, and calls custom `CU_CWM.CekQuantity(2,...)` at `:593-605`. This is a **Datascrip customization**, not generic NAV purchase behavior. Table39 validates Item blocked and inventory posting groups at `:339-342`.
- **Dimensions:** Table38 `ValidateShortcutDimCode(1/2,...)` at `:637/644`, with department/shortcut dimension constraints in Codeunit415 `:434-445` (including a historical year restriction); Table39 initializes line shortcut dimensions from header at `:288-289`. Do not confuse field availability with successful dimension validation.
- **Approval alternatives:** Page50 custom `ReqApproval.SendApprove` and `UpdatePurchCommReqApprv` at `:313-314` coexist with standard Codeunit439 ApprovalMgt dispatch `:455-466`. The request/rejection and release guards above are branch-dependent, not one unconditional approval path.

**Remaining Stage2.1 gate:** verify the exact persisted approval/status writes in custom approval management, identify whether historical department checks are currently reachable, and provide a compact end-to-end PO creation/release state transition narrative before acceptance.
