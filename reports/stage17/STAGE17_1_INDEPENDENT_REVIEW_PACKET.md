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
