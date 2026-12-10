# Stage 2 — Purchase to Pay source-backed evidence register

Status: IN PROGRESS. Original Datascrip NAV 2015 C/AL ZIP; source-static only.

## Stage 2.1 Purchase Order entry, approval and release — initial anchors

Focused CI [48556537305](https://github.com/ayabenz/nav2015-agent/actions/runs/48556537305) succeeded with 44/44 tests. Source `page/Page50.txt` is **Purchase Order**. It applies the user's purchase Responsibility Center filter at `Page50:26` and defaults the responsibility center at `:37`. Manual release uses `ReleasePurchDoc : Codeunit 415` (`:190`) and `PerformManualRelease(Rec)` (`:195`); manual reopen uses Codeunit415 (`:241`) and `PerformManualReopen(Rec)` (`:243`), resetting custom approval metadata (`:246–252`).

Custom approval request at `Page50:281–317` checks responsibility center and vendor exclusions: `RespCenter."Approval PO"` (`:302`), vendor `"Not Include Approval PO"` (`:309`), existing `"Approval Now"` (`:311`), then `ReqApproval.SendApprove(Rec)` and `UpdatePurchCommReqApprv(Rec)` (`:313–314`). Standard ApprovalMgt Codeunit439 is also used for purchase approval request and cancellation (`:455–466`), and `PrePostApprovalCheck` guards actions (`:438–440`, `:582–645`). These are **multiple UI approval paths**; do not assume one replaces the other.

Page50 exposes `Buy-from Vendor No.` (`:683`), `Pay-to Vendor No.` (`:823`), `Vendor Invoice No.` (`:762–763`), `Posting Date` (`:735`), `Responsibility Center` (`:773`) and shortcut dimensions (`:859–868`). Field visibility alone does not prove a mandatory validation; follow the corresponding table validation and Codeunit415/90 callsites.

**Open before acceptance 2.1:** Codeunit415 release/reopen guard internals; Table38/39 vendor, dimensions and document status validation; actual custom approval state transitions and all source-cited rejection branches. CI coverage is original ZIP source inventory, not NAV runtime posting.
