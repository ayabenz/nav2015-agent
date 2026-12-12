# Stage 5 — P2B and Ownership

Original ZIP static reconstruction. CI 48579426587 passed 78/78 in 10.864s, commit d3ad5b1. P2B is the custom internal request/approval and downstream document generation process; the acronym expansion is not established by source.

## 5.1 Schema
Table50013 P2B Header, Table50014 P2B Line; header posting type :121 Item Journal, Transfer Order, Loan; status :333 Open, Release, Cancel, Approve, Close; :599 initializes Open; :36 propagates posting type. Table50055/50056 workflow header/line, line :38 Requester, Owner, Confirmation. Table50054 approval log; Table50035 ownership ledger; Table50037 ownership transfer.

## 5.2 Entry and permissions
Page50054:63 initializes user, :67 missing requester error, :69 requester filter, :89/:92 defaults, :204 Released. CU50100:389 IsOwner, :997 warehouse workflow filter, :1007 workflow line filter. Page50062:98 Approved, :121 Canceled, :166 Posted, :469/:477/:485 permission procedures, :490 skip level. CU50101:22 unregistered user error, :26 skip permission. Workflow setup cannot be edited/deleted in applicable conditions (Table50055:30/:38, Table50056:18/:27).

## 5.3 State machine
Open initialization; Released CU50100:3338–3356 requires requester, user and posting-specific fields, system/physical choice; :3363 updates lines. Approved :3300 requires Release, :3309–3313 current approver or administrator or skip level; :1044–1046 terminal approval branch updates status and log; :1055–1078 intermediate approver and notification. Canceled :3374 requires Release, :3381–3383 current approver or administrator (no skip exception shown), :3389 Cancel, :3396 CancelTransaction, :3398 line status; :4597 comment required, :4604 cancellation aborted. Rejection is represented by cancellation path; no separate Reject status evidenced. Posted :3686 requires Release, :3695–3697 approver/admin guard, :3701–3703 loan type fields, :3745–3749 Close, line update, date and commit. Do not infer Approve is a prerequisite to Posted: actual guard is Release.

## 5.4 Dispatch
CU50100:3712–3719 Item Journal checks location type; WMS invokes CheckingLine(2) and PostingTransferOrderWMS, otherwise PostingItemJournal. :3725–3728 Transfer Order with both locations WMS and equal invokes PostingOwnerTransfer, otherwise PostingTransferOrder. :3733 Loan invokes PostingLoan. WMS transfer header :3811–3818 P2B reference and destination setup, :3845 transfer-to-item-journal, :3874 line insert. Item journal :3971 P2B reference, :3983–3991 item/UOM/location/owner/quantity and insert. Ownership :4188/:4212 inserts, :4216 posted document. Transfer :4264/:4322 header/line inserts. Loan :4392/:4464 inserts, :4400–4402 loan type/customer, :4435 ex-loan reference.

## 5.5 Provenance and transaction boundaries
Posted Doc No. :3851/:4007/:4216/:4439. Item journal :3933–3934 deletes previous same-P2B lines and commits; :3948–3954 checks residual batch state. Ownership :4113–4114 deletes and commits; :4127–4133 checks residual batch. Header/line boundaries :3853/:4009/:4218/:4301/:4441; final :3749 commit. No global rollback guarantee. :4034 automatic Item Jnl.-Post commented; :4223 automatic ownership posting commented, manual posting noted :4221. Close therefore proves dispatch completion, not ledger posting. CU50051:184 duplicate P2B ownership ledger guard, :176 owner exclusivity, :216 quantity balance.

## 5.6 Downstream
CU50051:59 PostingOwnershipTransfer, :69 CekPostOwnTransfer; CU22:4911 ownership insert, :1982 item ledger, :2608 value entry (generic posting paths, not proof every P2B branch invokes them directly). Stage3 source evidence applies to downstream item/transfer posting; explicit manual handoff above. Table50014:222/:238/:339/:433 WMS quantity checks, header fallback :238; Table50037:94 ownership validation. Runtime quantities, duplicate concurrency and rollback not tested.

## 5.7 Validation
77/77 discovery CI 48578969980; 78/78 focused source contract CI 48579426587. Static source anchors and branch conditions checked; no NAV runtime claims. No analysis fingerprint or candidate retracing changes.

## 5.8 Manual ledger handoff — bounded source witness

Codeunit50100:3991 creates Item Journal Line; the automatic Item Jnl.-Post invocation at :4034 is commented. The separate manual Page40:275 posting action invokes Codeunit241, whose typed Codeunit23 declaration :42 and RUN :60 lead to Codeunit23 typed Codeunit22 :48 and RunWithCheck :268/:544. Codeunit22 persistent Item Ledger/Value Entry writers :1982/:2608 are conditional downstream paths. P2B Close or Posted Doc No. alone does not prove that manual action occurred.

Ownership generation similarly leaves Codeunit50100:4223 PostingOwnershipTransfer commented. The actual manual Page50152:58 action calls cWMS_Mgt.PostingOwnershipTransfer; its variable is Codeunit50051 (:160). Codeunit50051:59-144 checks CekPostOwnTransfer :69, permits dialog cancellation :72-73, locks non-temporary Record50035 :61/:75, and processes nonzero quantity :88. Transfer-from owner gets negative base quantity :107 and INSERT :116; the alternate branch gets positive base quantity :126 and INSERT :135. Both preserve P2B reference :115/:134; processed ownership-transfer lines are deleted :141. These are ownership ledger writes, not proof of a simultaneous Item Ledger or G/L write.

Graph confirms Page50152 → Codeunit50051.PostingOwnershipTransfer and Codeunit50051 WRITE usage of Table50035. Graph absence of direct automatic P2B posting is consistent with the commented callsites, but source is authoritative. Manual selection, runtime concurrency, downstream cost/account amounts and whole-transaction rollback remain unverified.
