# Stage 12 — Feedback Sales Delivery / Undo / Cancel (source-static)

Status: **original-source verified, bounded path reconstruction**. Source: `data/input/datascrip/datascrip.zip` SHA256 `d448bdcbd167f8fbd906f1e4823d2ed7cf6ee42757f75b18be7f186f82005e86`. Source-only GitHub Actions workflow **48989611612 SUCCESS**, job 150680889284. No NAV runtime execution. Not an exhaustive process reconstruction.

## Entry and typed dispatch

- `page/Page130.txt:122-130` Posted Sales Shipment **Feedback** action requires nonzero `Customer Receipt Date` (:127-128) then `CODEUNIT.RUN(CODEUNIT::"Feedback Sales Delivery",Rec)` (:130) → `codeunit/Codeunit50000.txt`.
- `page/Page130.txt:135-139` **Undo Feedback** action calls `CODEUNIT.RUN(CODEUNIT::"Undo Feedback Sales Delivery",Rec)` (:139) → `codeunit/Codeunit50002.txt`.
- `page/Page130.txt:144-149` **Cancel Feedback** action calls typed variable `CUFBCancel.FBCancel(Rec)` (:149); declaration `CUFBCancel : Codeunit 50000` (:570). This is a distinct entry into Codeunit50000's `FBCancel` procedure (:58), **not** Codeunit50002.
- `page/Page142.txt:90-110/115-119/124-129` provides corresponding Feedback/Undo/Cancel actions; Feedback checks Customer Receipt Date at :108 and invokes Codeunit50000 at :110; Undo invokes Codeunit50002 at :119; Cancel invokes CUFBCancel.FBCancel at :129. CUFBCancel is declared as Codeunit50000 at :456.
- `page/Page50168.txt:1/15-17` is a separate **Feedback Batch** page with `Customer Receipt Date` and `Feedback=No` source view filters; **FOLLOW-UP VERIFIED:** `Page50168.UpdateTTF:296-311` declares `cuFeedbackSalesDelivery : Codeunit 50000` (:302), copies page filters to Record110 (:304-305), loops `FINDSET` (:306-311), and invokes `cuFeedbackSalesDelivery.RUN(lRec_SalesShipH)` (:309). Thus the batch path **does invoke Codeunit50000**; it is not Codeunit50002 and is not the same UI action as Page130/142. `FilterPage:317-337` applies additional responsibility/feedback/web/date filters. The batch action trigger calling `UpdateTTF` must still be checked before claiming end-to-end reachability.

## Persisted effects and branches

| Branch | Source evidence | Conditional effects |
|---|---|---|
| Feedback | `Codeunit50000:16-47` | Header `Delivery Status::Feedback` :42, `Feedback=TRUE` :43, datetime/user :44-45, header `MODIFY` :46. Shipment line feedback quantities assigned :28-30, Sales Order line quantities **incremented** :35-37, each persisted via `MODIFY`. Existing Feedback status causes immediate `EXIT` at :18-21; only non-Feedback records proceed to writes. |
| Cancel Feedback | `Codeunit50000.FBCancel:58-95` | Guard at :65-68 compares **`SalesShptHeader."Delivery Status"`** against `TableSSH."Delivery Status"::"Feedback Cancel"`, despite `TableSSH := RecSSH` at :62-63. Since `SalesShptHeader` is a separate global Record110 variable and is not assigned from `RecSSH` in this procedure, **this is a potential incorrect-record guard**; do not claim it reliably prevents repeat Cancel. Shipment line feedback quantities assigned from shipment quantity :76-78, Sales Order line feedback quantities **incremented** :83-85; header `Delivery Status::"Feedback Cancel"` :91, `Feedback=TRUE` :92, datetime/user :93-94, header `MODIFY` :95. **Cancel is not a synonym for Undo.** |
| Undo Feedback | `Codeunit50002:16-48` | Guard exits immediately when status is `Delivery` at :18-19; matched Sales Order line feedback quantities **set to zero** :31-33, shipment line feedback quantities zeroed :35-37; header status set to `Delivery` :40, `Feedback=FALSE` :41, datetime/user/customer receipt date cleared :42-44, undo datetime/user recorded :45-46, header `MODIFY` :47. |

**Important source caveat:** Feedback and Cancel both use additive Sales Order line updates; Undo resets quantities to zero rather than subtracting the shipment quantity. Repeated or multi-shipment effects must not be assumed correct without branch/record-context analysis. The source-only probe identifies persistent `MODIFY` calls, but does not establish transaction isolation, effective UI permissions, record-trigger effects, COMMIT/ERROR semantics outside these object spans, or NAV runtime balances.

## Evidence reuse and remaining work

- This is an **extension of the existing Sales Order / cross-cutting canonical evidence**, not a ninth canonical family. Preserve existing eight-family registry until focused resolver tests and manifest digest updates are complete.
- Stage 12.4: check graph compatibility and source-qualified correlation; inspect full branch guards, Page50168 batch processing, possible duplicate increments, and related Table110/111/37 field validation; classify remaining unknowns.
- Stage 12.5–12.7: integrate this bounded report into canonical retrieval with exact digest and focused MCP regressions; no runtime assertion.

## Stage 12.3 second source probe — full branch semantics (2026-12-12)

Workflow **48990065748 SUCCESS**, source context printed from original ZIP; focused **7/7** tests pass. This corrects the earlier bounded batch search: `Page50168.UpdateTTF` **does call CU50000** at line 309 via typed variable declared at line 302. `Page50168:304-311` loops filtered Record110 records. Page50168 does **not** directly call CU50002 in the inspected spans.

**High-priority static risk:** `Codeunit50000.FBCancel:65` tests the separate global `SalesShptHeader` variable rather than the local `TableSSH` loaded from `RecSSH`; no assignment to `SalesShptHeader` occurs within `FBCancel:58-96`. This is a potential incorrect-record idempotency guard, **not** proof of a runtime defect. Both Feedback and Cancel add to `SalesLine."Qty. Feedback"`, whereas Undo resets it to zero. No COMMIT was observed in inspected CU50000/50002 OnRun and FBCancel spans; do not infer transaction behavior in callers or triggers.

**Remaining evidence gates:** prove Page50168 action-to-`UpdateTTF` trigger; verify graph provenance/correlation, source line associations and ambiguity routing. Do not close Stage12.3 yet.

## Stage 12.3 action reachability closure (2026-12-12)

Original ZIP workflow **48990413102 SUCCESS** confirmed `Page50168:43-55` batch action `OnAction` calls `UpdateTTF` directly at :53; the nearby `IF CONFIRM(...)` at :52 is **commented out**, not an active confirmation gate. `UpdateTTF:296-311` copies page filters to Record110, iterates `FINDSET`, and invokes typed `Codeunit50000.RUN` at :309. This establishes a bounded source-static action → local procedure → Codeunit50000 path, **not** actual user execution or production permissions.

**Graph provenance limitation:** The focused repository graph-manifest name probe found no JSON file matching `*graph*manifest*.json` under `reports/datascrip`. This is **not proof of absence of the dependency graph**: existing graph may be promoted elsewhere or served through MCP. Stage 12.4 must query the actual graph artifact/API and classify source-backed edges as graph-backed or source-only. Do not claim a verified graph edge yet.

**Stage 12.3 acceptance:** original ZIP identity, three distinct direct UI actions, batch action-to-CU50000 dispatch, header/line writes, and key status guards are source-verified. Remaining graph correlation and semantic risk classification are Stage 12.4; no need to re-trace candidate inventory or execute NAV runtime.


## Stage 12.4–12.8 closure (2026-12-12)

The graph/source gate is closed for the bounded batch path. Workflow **48992410485 SUCCESS (14/14)** verified the graph manifest's source ZIP and graph SHA-256, the object-qualified `CALL` from `Page 50168.UpdateTTF` to `Codeunit 50000`, and graph write-usage rows for Tables 37, 110 and 111. The same tests check only the cited source spans for local COMMIT/ERROR tokens; caller-side transaction behavior remains unknown.

The cross-cutting canonical evidence now includes these findings and its manifest blob digest is synchronized. `PROCESS_REGISTRY.md` aliases Feedback/Undo/Cancel under the existing `cross_cutting` key; no ninth canonical family was added. Workflow **48993149555 SUCCESS** passed 71 orchestrator, 94 reader, and 15 MCP stdio/HTTP tests, including Feedback routing, report-line citations, and WMS ambiguity. The 785/785 persisted inventory and source-analysis fingerprint gates passed; no candidate retrace or full suite ran.

**Remaining limits:** Page130/142 typed calls are source-cited, not graph CALL evidence. No NAV runtime, permissions, trigger firing, rollback, or complete repeated/multi-shipment behavior is verified. `runtime_verified=false`; retain the potential FBCancel wrong-record guard as a static risk only.
