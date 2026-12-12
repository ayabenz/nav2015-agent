# Stage 4 — Sales Return / Credit Memo

Static original ZIP evidence; no NAV runtime execution. CI 48575816144 passed 76/76 (7.909s), commit 80507069. Prior failed CI 48575528642 corrected Page6630 anchor 377 to 378.

## 4.1 Entry and authorization
Page6630:14 return filter, :22 responsibility center filter, :34 default, :47–65 charge editability by status, :355/:364 approval request/cancel, :411/:424 custom posting actions. :418–421 rejects positive additional incentive with zero invoice quantity; :780–785 responsibility center required specifically on Sales Charge Amount validation, KPC DAERAH special editability. Page9304:233 standard posting alternative; Page44:233/:261 approval and posting. CU439:1092 routes prepost approval, :1096–1098 checks sales approval. Approval action existence does not prove all custom posting paths enforce it.

## 4.2 Return receipt
Page6630:378 CU5751 CreateFromSalesReturnOrder (:117 procedure). CU5760:381/:386 calls SalesPost under two receipt posting error policies; :96/:108 commits before source posting. Direct CU50081:56–57 Receive TRUE Invoice FALSE, :100 SalesPost.RUN. CU80:263–265 selects nonzero return qty; :756/:1512 inserts receipt header/line; :1461–1465 receipt quantities; :2044–2048 updates received quantities.

## 4.3 Credit memo and ledger
CU50082:48–49 Receive FALSE Invoice TRUE, :58 SalesPost.RUN. CU80:206 received less invoiced, :871/:1588 credit memo header/line inserts, :883–885 journal document identity, :999–1002 existing receipt avoids receiving again, :1283–1284 PostItemJnlLine quantities, :1647 value entry relation, :6244 PostCustomerEntry invokes GenJnlPostLine.RunWithCheck. CU22:1982 item ledger insert, :2608 value entry insert; CU12:1248 G/L insert. These are source posting paths, not proof of exact account amounts or runtime balances. CU80 commits :440/:459/:2292/:2443/:6082; conditional boundaries preclude blanket atomicity claims.

## 4.4 Reversal and edge cases
CU80:2788 maps Appl.-from Item Entry; :2828–2830 exact cost reversing for item return/credit memo, :2849 requires application when applicable and not service item. :1150–1152 excess receipt/invoice quantity error; :2062–2067 clamps invoice qty to received less invoiced; :2188–2190 excess invoiced error; :3741–3742 reverses return qty sign. CU22:4810 tracking application mapping; :3822/:3887 correction item/value inserts (generic correction paths, not asserted direct return calls). Stage3 tracking evidence reused. Focused static contracts and source contexts verified in CI; no runtime test of reversal or customer balances.

## 4.5 Undo return receipt — bounded source and graph witness

Page6661:153-159 copies the selected Record6661 lines and dispatches `Undo Return Receipt Line` (Codeunit5816). Codeunit5816:18-24 restricts Item lines and permits confirmation cancellation; :69 excludes correction lines, :74 checks each selected line before posting. The guard at :146-153 requires Item type, full uninvoiced received quantity, and Codeunit5817 item-ledger checks; invoiced receipts are rejected.

Codeunit5816:99 invokes PostItemJnlLine. It sets Sale entry type :184, original receipt application :193 and Correction TRUE :194. When Item Rcpt. Entry No. is nonzero (:212), typed Codeunit22 (:41) receives RUN at :213. Otherwise :216-220 collects applications and delegates to Codeunit5817.PostItemJnlLineAppliedToList (:509-547), which calls PostItemJnlLine :539 and typed Codeunit22 RUN :776 (additional job branch :766-772). Codeunit22:26-28 routes OnRun to RunWithCheck; generic persistent writers remain :1982/:2608, subject to posting guards.

Codeunit5816:236-243 inserts a negative-quantity correction Record6661, distinct from temporary ledger/application buffers. Original receipt is marked Correction and modified :120-125; warehouse undo is conditional on a matched posted receipt :112-118. Sales line updates delegate to Codeunit5817 :254-255. Cost adjustment remains configuration-dependent :128-135.

The pinned graph contains Codeunit5816.PostItemJnlLine → Codeunit22 and → Codeunit5817.PostItemJnlLineAppliedToList CALL edges. The exact Page6661.UndoReturnReceipt graph root has no matching CALL edge in this snapshot; the UI dispatch above is independently source-backed. This bounded proof does not establish every downstream correction ledger branch, actual balances, or runtime rollback.
