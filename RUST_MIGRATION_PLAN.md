# NAV2015 Full Native Rust Engine Migration

Updated 2026-12-16. Testing branch: `optimize-candidate-pipeline`. This is a staged replacement of the **analysis computation engine**, not an instruction to remove useful Python-based orchestration, AI/ML integrations, or compatibility tools from the repository before their consumers have Rust equivalents.

## Invariants
- Keep accepted production `datascrip` artifacts and Hardened unchanged; automatic production rebuild stays disabled until Stage 15 acceptance and explicitly authorized production promotion.
- No Python–Rust per-binding JSON adapter in the target runtime. Standalone `nav-intel-rs` will own typed in-process representations, graph traversal, analysis, and output serialization.
- Existing NAV 2015 TXT object source semantics, bounded tracing, ambiguity/unknown handling and deterministic output order must be preserved.
- Source fingerprints, exact provenance, manifests, immutable generations, selective rebuild rules and candidate evidence must be respected; never silently rewrite historical artifacts or turn an unverified mismatch into a pass.
- Every migrated step requires tests against real Datascrip inputs, same-runner A/B CPU/wall/RSS, artifact/evidence equality and fail-closed behavior before default switch.
- Target testing should reuse immutable source/index artifacts and cached Rust binaries; no full Hardened or 785-candidate rebuild just to prove a small parser change.

## Migration queue (do not confuse commit with acceptance)

| ID | Scope | Depends | Gate | Current status |
|---|---|---|---|---|
| R-01 | Standalone native CLI and ZIP/TXT source + procedure catalog | none | 4,696 Datascrip object/procedure exact parity, Rust focused tests, artifact evidence | **VERIFIED** CI 49800386594 |
| R-02 | Native SQLite graph ingestion and bounded CALL traversal | R-01 | read-only, exact Codeunit 80 graph traversal output parity, focused CI | **VERIFIED** CI 49800903869 |
| R-03 | Port NAV source symbol resolution, object dependency index and caller/callee bindings | R-02 | real call edge and ambiguity parity | PENDING |
| R-04 | Port VAR mutation propagation and complete interprocedural CALL effects in native engine | R-03 | multihop/cycle parity, Codeunit 80 full evidence equality | PENDING |
| R-05 | Port record filters, value resolution, lookup lineage | R-03 | scoped reference parity | PENDING |
| R-06 | Port condition expression/control-flow/assignment effects | R-04,R-05 | exact reachable branch/evidence parity | PENDING |
| R-07 | Port entrypoint analysis, process mapping and inventory composition | R-03,R-06 | representative E2E candidates and output schema | PENDING |
| R-08 | Port immutable candidate output and checkpoint, manifests, reproducible JSON/writer | R-07 | artifact digests/semantic equality + provenance gates | PENDING |
| R-09 | Integrate Rust CLI into isolated candidate-testing workflow with shared runtime cache | R-08 | same-runner A/B, no forced full rebuild, all required functional tests | PENDING |
| R-10 | Comprehensive 785-candidate acceptance on testing; security/compatibility/recovery | R-09 | full-source E2E, rollback, exact source/analysis fingerprints and artifact validation | PENDING |
| R-11 | Production promotion under separate approval and authenticated remote deployment evidence | R-10 | approval + deployment attestation; no auto rebuild before Stage 15 acceptance | BLOCKED/PENDING |

## Evidence and latest observations
- Initial single Rust CALL effect PyO3/JSON adapter was semantically valid but **5.93x slower** on same-runner Codeunit 80 direct mapping (GitHub Actions 49795001378), dominated by serializing 122 MB of JSON. Do not reuse its JSON adapter in the target native runtime.
- R-01 standalone Rust `native/nav_intel_rs`, `nav-intel-rs catalog SOURCE --output JSON`, catalog input from actual Datascrip archive. CI 49800386594 SUCCESS: 4,696/4,696 objects, zero mismatches against Python source and procedure regex, unit tests PASS; artifact 17000234426 (outer SHA256 `25af7f5ee2fab95bb9b3961c3fc652c49c3dd209c913cafa8e76e28383f58e83`). Rust wall 5.04s/RSS 16,264KB on that runner; no controlled Python A/B claim.
- R-02 `graph-call-reachability` VERIFIED in CI 49800903869, immutable SQLite input from producer 49434873295: Codeunit 80 depth 3, **479 nodes / 610 CALL edges**, no truncation; exact Python parity; artifact 17001365105, SHA256 `80eb80e4378d401fcc5966181dc290b54b2253c04cf6e7683db32377931ddd10`.
- R-01 recovery: new crate initially failed due no Cargo.lock and test workflow `--locked`; changed initial build to resolve dependency lock. Python reference runner had no pandas because importing semantic_diff; removed that import. Reference regex escaped incorrectly once; fixed. R-02 first graph code compilation failed due crate doc comment ordering, corrected.
- Exact next action: start R-03 source-level CALL receiver/binding resolution against real Codeunit 80, using the immutable graph and source catalog; keep production unchanged.

## Usage (testing)
```bash
cargo test --manifest-path native/nav_intel_rs/Cargo.toml
cargo build --release --manifest-path native/nav_intel_rs/Cargo.toml
native/nav_intel_rs/target/release/nav-intel-rs catalog data/input/datascrip/datascrip.zip --output rust-engine-artifacts/source_catalog.json
native/nav_intel_rs/target/release/nav-intel-rs graph-call-reachability data/depgraph/datascrip/depgraph.db "Codeunit 80" --max-depth 3 --max-nodes 5000 rust-engine-artifacts/codeunit80_call_graph.json
```

## Work intentionally not yet migrated
Python `nav-intel` still owns source resolution, condition/control-flow, candidate generation, report schemas, checkpoints, and Python/GitHub Actions orchestrator. **Do not label overall Rust migration complete** until R-10 passes. The current CLI supports source catalog and bounded graph reachability only.
