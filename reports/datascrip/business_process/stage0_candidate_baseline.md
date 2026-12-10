# Stage 0 — Fresh candidate baseline (2026-12-10)

## Scope and source
- Original archive: `data/input/datascrip/datascrip.zip` (Git blob `7264aa4b9c93a48d8a076349be4081e6f3ba4a60`, 13,974,879 bytes). The archive is **preserved** and was not decompressed in this audit. Its Git blob SHA and byte length **match exactly** the archive at the manifest's source commit `5845d2897ba41e8cda5c230eb9d2ee1014e4aa0d`; `batch_state.json.source_archive_sha` also matches.
- Canonical reusable candidate evidence: `candidate_manifest.json`, `candidate_inventory_summary.json`, `candidates/*.md`.
- Manifest source commit: `5845d2897ba41e8cda5c230eb9d2ee1014e4aa0d`; verified this SHA resolves to an existing Git commit (2026-12-09). This does **not** verify that current ZIP bytes match the commit's source archive.
- Global Analysis fingerprint: `9fe850b617324e1c45a9a997f1acaff553c0acfee077e0494468344452582607`.
- Candidate analysis fingerprint: `dac7f527305ac3b9542ccd71e3508a8c250af5bce15000c19d147b87d6fb697f`.
- 785 manifest candidates, all marked completed and generated; all 785 corresponding Markdown reports are tracked. For every candidate, source SHA and both fingerprints match the manifest; no missing report path.
- Candidate types: 98 Codeunits, 368 Pages, 296 Reports, 23 XMLports. Analysis kinds: 579 call graph, 174 object structure, 7 source entrypoint, 25 UI navigation.

## Checks executed
| Check | Observed result |
|---|---|
| Manifest and summary identity fields (source SHA, fingerprints, totals) | PASS |
| Manifest source SHA resolves to Git commit | PASS |
| Source archive Git blob at current branch equals source commit and batch_state archive SHA | PASS |
| 785 candidate entries marked completed | PASS |
| Every candidate references manifest-matching source SHA and fingerprints | PASS |
| All 785 candidate report paths exist in Git tree | PASS |
| Batch state `complete` agrees with manifest | **FAIL**: `batch_state.json` says false |
| Candidate report SHA-256 against manifest | NOT RUN; Git blob SHA is not file SHA-256 |
| Archive extraction and source identity verification | NOT RUN; binary ZIP not decoded |
| NAV runtime transaction validation | NOT RUN |

The batch state is **not** treated as a successful completion receipt. Its fingerprint/source fields match the manifest, but `complete=false` and `runtime_evaluated=false` require understanding its separate batch lifecycle. Do not delete or invalidate 785 successful candidate traces merely because batch_state is incomplete.

## Acceptance
0.1 is complete at Git archive-identity level: current ZIP Git blob is identical to ZIP in the manifest source commit, and its Git blob SHA matches batch_state. The internal ZIP member structure remains to be independently inspected as part of 0.3. 0.2 (old reconstruction report classification) is satisfied by the user-directed deletion: no old narrative reports remain; candidate traces are evidence inputs, not process reconstructions. 0.3 remains open until candidate report hashes and source lines are checked. 0.4 registry can be built from the current manifest. 0.5 requires focused automated tests.

This document is a **new** Stage 0 baseline; no historical business-process reconstruction was reused.
