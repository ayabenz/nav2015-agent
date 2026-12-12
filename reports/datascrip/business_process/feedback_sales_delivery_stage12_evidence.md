# Stage 12 — Feedback Sales Delivery / Undo / Cancel (source-static)

Status: **original-source verified, bounded path reconstruction**. Source: `data/input/datascrip/datascrip.zip` SHA256 `d448bdcbd167f8fbd906f1e4823d2ed7cf6ee42757f75b18be7f186f82005e86`. Source-only GitHub Actions workflow **48989611612 SUCCESS**, job 150680889284. No NAV runtime execution. Not an exhaustive process reconstruction.

## Entry and typed dispatch

- `page/Page130.txt:122-130` Posted Sales Shipment **Feedback** action requires nonzero `Customer Receipt Date` (:127-128) then `CODEUNIT.RUN(CODEUNIT::"Feedback Sales Delivery",Rec)` (:130) → `codeunit/Codeunit50000.txt`.
- `page/Page130.txt:135-139` **Undo Feedback** action calls `CODEUNIT.RUN(CODEUNIT::"Undo Feedback Sales Delivery",Rec)` (:139) → `codeunit/Codeunit50002.txt`.
- `page/Page130.txt:144-149` **Cancel Feedback** action calls typed variable `CUFBCancel.FBCancel(Rec)` (:149); declaration `CUFBCancel : Codeunit 50000` (:570). This is a distinct entry into Codeunit50000's `FBCancel` procedure (:58), **not** Codeunit50002.
- `page/Page142.txt:90-110/115-119/124-129` provides corresponding Feedback/Undo/Cancel actions; Feedback checks Customer Receipt Date at :108 and invokes Codeunit50000 at :110; Undo invokes Codeunit50002 at :119; Cancel invokes CUFBCancel.FBCancel at :129. CUFBCancel is declared as Codeunit50000 at :456.
- `page/Page50168.txt:1/15-17` is a separate **Feedback Batch** page with `Customer Receipt Date` and `Feedback=No` source view filters; this page is **not** proven to call Codeunit50000/50002 by the bounded search. Do not conflate batch selection with the direct page action.

## Persisted effects and branches

| Branch | Source evidence | Conditional effects |
|---|---|---|
| Feedback | `Codeunit50000:16-47` | Header `Delivery Status::Feedback` :42, `Feedback=TRUE` :43, datetime/user :44-45, header `MODIFY` :46. Shipment line feedback quantities assigned :28-30, Sales Order line quantities **incremented** :35-37, each persisted via `MODIFY`. Existing Feedback status is checked at :18; exact guard response requires complete branch context. |
| Cancel Feedback | `Codeunit50000.FBCancel:58-95` | Guard on `Delivery Status::"Feedback Cancel"` :65. Shipment line feedback quantities assigned from shipment quantity :76-78, Sales Order line feedback quantities **incremented** :83-85; header `Delivery Status::"Feedback Cancel"` :91, `Feedback=TRUE` :92, datetime/user :93-94, header `MODIFY` :95. **Cancel is not a synonym for Undo.** |
| Undo Feedback | `Codeunit50002:16-48` | Guard checks `Delivery Status::Delivery` :18; matched Sales Order line feedback quantities **set to zero** :31-33, shipment line feedback quantities zeroed :35-37; header status set to `Delivery` :40, `Feedback=FALSE` :41, datetime/user/customer receipt date cleared :42-44, undo datetime/user recorded :45-46, header `MODIFY` :47. |

**Important source caveat:** Feedback and Cancel both use additive Sales Order line updates; Undo resets quantities to zero rather than subtracting the shipment quantity. Repeated or multi-shipment effects must not be assumed correct without branch/record-context analysis. The source-only probe identifies persistent `MODIFY` calls, but does not establish transaction isolation, effective UI permissions, record-trigger effects, COMMIT/ERROR semantics outside these object spans, or NAV runtime balances.

## Evidence reuse and remaining work

- This is an **extension of the existing Sales Order / cross-cutting canonical evidence**, not a ninth canonical family. Preserve existing eight-family registry until focused resolver tests and manifest digest updates are complete.
- Stage 12.4: check graph compatibility and source-qualified correlation; inspect full branch guards, Page50168 batch processing, possible duplicate increments, and related Table110/111/37 field validation; classify remaining unknowns.
- Stage 12.5–12.7: integrate this bounded report into canonical retrieval with exact digest and focused MCP regressions; no runtime assertion.
