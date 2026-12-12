# Stage 8 cross-cutting reconstruction

Static evidence from original Datascrip archive. Discovery 48582709857 (83 tests), focused 48603547414 (84 tests, 22.885s), commit 46f8fe25c5e1f1784f8c9768b6af26b119d98462.

## 8.1 Approval and authorization
CU439:79/197 sales/purchase request; :144/261 cancellation; :364/633 approver selection; :899 approval entry; :938 approve; :992 reject; :1048 delegate; :1089–1110 pre-post checks; :1114 move approval to posted; :1626/1678 finish approval. CU414:44/55/92 Map Address errors; :111/116/120/124 dimension errors; :227 manual release; :245 end-user information error. Conditions vary by path; not universal mandatory fields. CU415:20/345 declares custom Approval PO CU50104. Page50:1090 and Page50201:299/1061 reference same. CU50104:60 send, :94 cancel, :282/310 substitute, :339/362/385 comment updates. Stage1/2/4/6 evidence provides posting-specific gates; role permissions and actual approval configuration unresolved.

## 8.2 Pricing, discount and taxes
CU7000:46 sales price, :184 line discount, :265 best unit price, :312 best line discount, :335/381 candidate lookup with customer/group/campaign/item/variant/UOM/currency/date. CU7010:561 purchase price, :607 purchase line discount. Table37:925/940 line discount calculation and currency rounding, :3955 VAT remainder, :4140/4152 VAT calculation branches, :4210 calculated VAT excludes VAT difference. Table39:836/853 purchase line discount and rounding. These are conditional calculations, not a single universal tax formula. Stage4 sales charge and additional incentive and Stage7 journal validation are cross-cutting custom controls. Actual rates/configuration not inferred.

## 8.3 Closing and correction
Table50:92 average item update, :99/113 fiscal year boundaries. Report94 Close Income Statement :457 date validation, :486 journal validation, :494 journal handling, :516 G/L sums, :557 dimension posting rules, :589 inventory period closed check, :74 commit. This is journal generation/handling, not proof that every close automatically posts. CU17:34 reverse, :96 cannot reverse, :184–188 ledger mismatch errors, :210 customer, :285 vendor, :359 bank, :399 VAT reversal, :514 dimension check. Stage7 CU11 posting dates and Report795/CU5895 costing, CU226/227 unapply; Stage6 CU5814 undo return shipment. Distinguish reversal, unapplication and inventory correction. Inventory closing source traced below.

## 8.4 Custom inventory triage
Priority is proposed based on financial/transaction impact and static reference breadth, not measured production usage. Declarations are references, not proof of invocation.
- P1 CU50085 PostDatedCheckMgt :47 Post, :181 CancelCheck, :331 AssignGenJnlLine, :384 ApplyEntries, :408 SuggestVendorPayments, :470 VoidCheck; references Pages255/256/50082/50084.
- P1 CU50104 Approval PO, evidence above.
- P1 CU50107 Block Stocktake :21 purchase, :68 sales, :125 transfer, :182 warehouse receipt; references CU50081,5704,5705,5751,5752,91,92, Pages42/5768.
- P2 CU50105 STBU :26 Register, :38 RegisterTrukJalan, :111 unregister, :178 unregister per DO, :236 cubic volume, :291 reopen; Pages50101/50102/50105/50106 and Table50050 references.
- P2 CU50000 Feedback Sales Delivery :58 FBCancel; Pages130/142/50168 references. CU50002 Undo Feedback Sales Delivery has bounded source-verified page dispatch and zero/reset writes in the Stage 12.4 section below; repeated-operation/runtime behavior remains unresolved.
- P2 CU50106 Sales Inv.-Printed Bayangan :60 SetFirstPrint; Reports50250/50251/50252 references.
- Already reconstructed: P2B CU50100, WMS CU50051/50052/50053, ownership CU50200 and split posting CU50081/50082; refer to prior stages. Remaining custom object names in CUSTOM_OBJECT discovery log are inventory-only, not confirmed process flows.

## 8.5 Unresolved register
U8-01 runtime permissions and approval configuration; U8-02 pricing precedence and actual tax setup; U8-03 runtime inventory period closing and reconciliation; U8-04 actual call-site activation and production usage; full lexical inventory triage published; U8-05 full PDC/STBU/stocktake transaction paths and Feedback runtime/multi-shipment effects; bounded Feedback source paths are verified below; U8-06 runtime rollback and concurrency. Static anchors pass 84/84; no NAV runtime or production telemetry. No fingerprint change or retracing. Stage9 must preserve these limits and avoid treating inventory-only candidates as reconstructed.

## Closing verification supplement
CI 48604211033: 85/85 tests, 24.967s. CU5820:27 status guard, :29 ending date, :30 cost adjustment check, :33 accounting period reopening warning, :69–73 unadjusted valuation entries, :75–88 unadjusted orders, :92–101 open outbound entries through ending date, :128–134 status updates, :138–164 inventory period entry creation. Table5814:71 valid date, :83 posting error, :88 closed check. Report1004 diagnostic buffer :270/292/323. G/L posting reminder at CU5820:53 is not evidence of an enforced reconciliation gate. Full 527-object lexical triage in custom_inventory_stage8_triage.md (20 P1, 308 P2, 199 P3); semantic priorities override heuristic. Runtime and indirect calls remain unresolved.


## Stage 12.4 — Feedback Sales Delivery source and graph correlation (source-static)

Source ZIP: `data/input/datascrip/datascrip.zip`, SHA-256 `d448bdcbd167f8fbd906f1e4823d2ed7cf6ee42757f75b18be7f186f82005e86`. Graph provenance: `data/depgraph/datascrip/depgraph_manifest.json`; the focused regression recomputed the graph SHA-256 and verified both the graph bytes and ZIP digest against the manifest. No NAV runtime was used.

- **Batch path, source:** `page/Page50168.txt:43-55` invokes local `UpdateTTF` from its action at :53; the nearby `CONFIRM` is commented out at :52. `UpdateTTF:296-311` declares `cuFeedbackSalesDelivery : Codeunit 50000` (:302), copies the page filters to Record110 (:304-305), iterates with `FINDSET` (:306-311), and invokes `RUN` (:309).
- **Batch path, graph:** the source-bound dependency graph contains the object-qualified `CALL` edge `Page 50168.UpdateTTF → Codeunit 50000`. Graph `table_usage` also correlates Codeunit50000 writes to Tables 37, 110 and 111. Tests require the graph/source digests and these edge/table witnesses to match. This is a static dependency, not runtime dispatch or write execution.
- **Page130/142 paths, source:** their Feedback actions require Customer Receipt Date and invoke Codeunit50000; Undo invokes Codeunit50002; Cancel calls the typed Codeunit50000 `FBCancel` procedure. These direct C/AL callsites remain source-cited. They are not represented as a verified graph CALL by this batch assertion; no graph edge is inferred from a type/reference alone.
- **Branch and persistent effects:** Codeunit50000 exits when the shipment is already Feedback, otherwise modifies shipment line, Sales Order line, and shipment header. FBCancel updates shipment and Sales Order line feedback quantities and sets Feedback Cancel status. Codeunit50002 exits for Delivery status, zeros Sales Order and shipment line feedback quantities, resets the header to Delivery / Feedback=FALSE and clears customer receipt date, then modifies the header.
- **Static risk:** FBCancel's guard at `codeunit/Codeunit50000.txt:65-68` reads the global `SalesShptHeader` while its local `TableSSH` is loaded from `RecSSH` at :62-63; no assignment from `RecSSH` to that global appears in the inspected procedure. This is a potential wrong-record guard, not a proven runtime defect. Feedback and Cancel increment Sales Order line feedback quantities; Undo assigns zero, so multi-shipment/repeated-operation behavior remains unresolved.
- **Transaction/error boundary:** no `COMMIT` or `ERROR` token appears in inspected Codeunit50000 OnRun lines 16-47, FBCancel lines 58-95, or Codeunit50002 lines 16-48. This does not establish caller, trigger, or transaction behavior outside those spans.

Focused source/graph workflow **48992410485 SUCCESS**; 14 tests pass, including original ZIP identity, exact graph digest, the Page50168→Codeunit50000 CALL edge, typed write table targets, source branches and absence of local COMMIT/ERROR in the reviewed spans. An earlier run 48992325909 failed because the boundary regression referenced a fixture attribute from another test class; loading the original ZIP in that test fixed the test-only defect.

Coverage remains bounded: exact source callsites and graph correlation are verified for the batch route; page direct calls are source-only; hidden subscribers, effective permissions, runtime execution, rollback and repeated multi-shipment semantics remain unknown.
