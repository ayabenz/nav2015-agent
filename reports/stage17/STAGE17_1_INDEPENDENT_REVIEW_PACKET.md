# Stage 17.1 — Independent Native Answer Review Packet

Status: **AWAITING INDEPENDENT REVIEW** (no scores assigned).

## Immutable review inputs
- Corpus: `reports/stage17/native_answer_corpus_generation_176d4139.json`
- Four native user-visible answers, source generation `176d41396a620be9094f4857b8b3aa8899bfc0728225eb355cd0cff5dc8e52dd`.
- Capture limitation: transcribed authored Markdown; rendered-client byte equivalence not independently attested.
- Candidate reconstruction: `reports/stage17/staging_candidate_reconstruction/reconstructed/sales_order.md`.
- Candidate SHA256: `46fcdcd547ac8e0dd74ed71ddff034486b4268098d5f0dec746e9952df6936aa`.
- Candidate source SHA: `1fbf0e4b4c25b0a3dc01b0dfcce6f882d7bf20cd`.
- Canonical source SHA: `5845d2897ba41e8cda5c230eb9d2ee1014e4aa0d`; do not conflate with candidate.
- Authenticated remote MCP probe: GitHub Actions run [49509970571](https://github.com/ayabenz/nav2015-agent/actions/runs/49509970571), PASS; generation `936c8602cec28aee8c716b6c7b2b1bc4c6754e1ec00c28b7f4370d642071c0d2`.
- MCP probe verifies artifact identity and retrieval, **not answer correctness**.

## Independent reviewer tasks
Review each corpus answer against the exact cited NAV C/AL source (not just the reconstructed narrative). Confirm call direction, conditional branches, comment boundaries, object identity, and whether each citation supports the exact claim. For the Codeunit 80 impact question, verify the provenance and counting semantics of the 118-node transitive caller figure; distinguish graph reachability from runtime impact. Mark unsupported or contradictory claims and the severity of each.

Apply the frozen rubric **per answer**: intent match /20, relevant evidence /25, claim provenance /25, completeness and uncertainty /20, usefulness /10. Record scores and exact source locations, reviewer identity, review date, and critical unsupported claim count. Do not populate `review`, `review_status`, or `critical_unsupported_claims` in the corpus without actual independent reviewer evidence.

## Acceptance conditions
1. Independent reviewer supplies a source-backed score for all four answers and resolves critical unsupported claims.
2. The accepted scoring threshold and critical-claim gate in the authoritative plan are satisfied.
3. Any correction is evaluated with focused regression and an authenticated staging MCP check, not automatic Hardened or full-suite runs.
4. Only then update Stage17.1 acceptance state and logs. Production remains unchanged.

This packet is a handoff, **not** an independent review or acceptance receipt.

## Source precheck findings (author self-check, not independent reviewer scores)
- `datascrip.zip!/page/Page42.txt:2124-2137`: active Page 42 posting action calls **Codeunit 50081, Sales-Post (Y/N) Ship**, not Codeunit 81. The original `Sales-Post (Yes/No)` call is commented out at line 2136. The first native corpus answer mentions Codeunit 81 after Page 42 without distinguishing this active custom dispatch; reviewer must assess whether that wording implies an unsupported Page42→81 path. This is a material source-grounding risk, not a confirmed runtime trace.
- `datascrip.zip!/codeunit/Codeunit50081.txt:100`: custom Codeunit 50081 calls `SalesPost.RUN(SalesHeader)`; the `SalesPost` variable is declared as **Codeunit 80** at `Codeunit50081.txt:27-29`, establishing a source-static Page42→Codeunit50081→Codeunit80 path (not runtime execution).
- `datascrip.zip!/codeunit/Codeunit81.txt:38-71`: Codeunit 81 selects Ship/Invoice or Receive/Invoice, then chooses Codeunit 88 job queue or Codeunit 80 direct posting. This is a valid Codeunit 81 flow but does **not** establish Page42's active dispatch to 81.
- `datascrip.zip!/codeunit/Codeunit80.txt:100-154`: header checks and flag cases confirmed. The `Completely Shipped` test at lines 109-111 is inside a C/AL block comment (108-112).
- `datascrip.zip!/codeunit/Codeunit5763.txt:73-114`: warehouse shipment quantity and posting-date checks confirmed.
- `analyze_impact(company=datascrip,target=Codeunit 80)` returns 118 **transitive graph nodes**, including procedures and objects; it does not establish 118 unique NAV objects, affected production transactions, or executed paths. Runtime flag false; incomplete edges possible.

These checks are recorded for reviewer efficiency. They do not assign a score or claim independent review completion.

## Corrected answer comparison ready
The source-backed correction is at `reports/stage17/sales_order_corrected_answer_candidate.md` (commit `b96a366`). It preserves the original four-answer corpus and does not count as an independently reviewed native output. Compare its Page42→Codeunit50081→Codeunit80 chain against original answer #1 before assigning completeness/provenance scores. The historical baseline must be scored as originally captured; a corrected draft cannot retroactively change its score.
