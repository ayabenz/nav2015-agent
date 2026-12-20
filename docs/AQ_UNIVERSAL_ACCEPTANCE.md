# Universal NAV Answer Quality (AQ1-AQ10)

Branch: stage-trial-public-mcp-20261220. Evidence is source-static, not runtime execution.

## Scope and acceptance

The existing BPR-first generator provides bounded literal source attestation but has not measured semantic answer correctness. This stage introduces question-agnostic retrieval without hardcoded user questions, answers, NAV object names, or warehouse codes.

| ID | Deliverable | Current verified scope | Remaining acceptance |
| --- | --- | --- | --- |
| AQ1 | Audit source/graph/native/BPR coverage | Existing handoff reports 4696 source objects, 20293 procedures, 77482 edges, 785 native candidate files, 8 BPR; deployment receipts historical | Verify current full generation and source/index row coverage remotely |
| AQ2 | Universal source/structural index | SHA-256-bound source archive FTS5 index with object, procedure, original line and statement | Performance/resource measurements on full original archive; source exclusion accounting |
| AQ3 | Hybrid retrieval | FTS5 lexical + procedure name + structural statement scoring + bilingual NAV domain terms | Verified native catalog/graph/semantic dense retrieval fusion |
| AQ4 | Dynamic query planner | Token discovery, limited bilingual expansion, enumeration/causal cues | Adaptive evidence-type routing for arbitrary questions with calibrated thresholds |
| AQ5 | Multi-hop | Bounded original query then expanded-term retrieval, source neighbor context | Graph-backed iterative cross-object traversal and convergence policy |
| AQ6 | Cross-object reasoning | Diversified source evidence across object files | Verified cross-object CALL, variable, filter and field lineage |
| AQ7 | Completeness | Original archive line audit and explicit incomplete-coverage gates | Independent semantic evidence evaluation before answer complete |
| AQ8 | Recovery | Bounded expansion and no-evidence/unavailable status | Verified fallback to graph/native/BPR on primary index failure |
| AQ9 | Generalization | Synthetic unseen-domain, changed-source and FTS-injection regression fixtures | Independently held-out real user questions with measured semantic accuracy |
| AQ10 | Staging integration | MCP tool registered and focused branch CI defined | Pinned public GHCR build, authenticated Railway staging E2E, health/latency/rollback evidence |

No item is to be represented as fully accepted until its *remaining acceptance* has passed. Never infer semantic accuracy from citation integrity. Preserve existing OAuth env, immutable Hardened receipts, private NAV data isolation, and automatic production rebuild OFF.

## Interface

MCP tool: retrieve_universal_evidence(query, data_dir="data", limit=12, max_hops=2, max_candidates=160)

Returns query_plan, index provenance (archive SHA), indexed source count, original-line-verified cited evidence with bounded statement context, score, hops, and explicit limitations. Requires the source ZIP; automatically generates an index under the source archive directory or NAV_UNIVERSAL_INDEX_DIR. No source evidence is embedded in GHCR image.

## Operational risks

- FTS indexes source statements, not arbitrary graph transitive paths or runtime behavior.
- Source processing may require additional ephemeral space/time; full deployment footprint remains unbenchmarked.
- When index build is missing, the response fails closed rather than inventing an answer.
- Source verification is line-exact; compressed archive integrity is verified by SHA-256 before index reuse.
- Never publish private source strings in public CI logs or artifacts.
- The index is generation-specific. Never use the index for a different source ZIP SHA.

## Next actions

1. Verify focused CI and fix failures using targeted changes.
2. Benchmark full real-source index/recall and memory with current immutable source generation.
3. Integrate source, graph, native catalog, BPR retrieval with cross-generation provenance checks.
4. Add independent semantic oracle, held-out dataset and latency budget.
5. Build only runtime public GHCR, deploy to Railway staging using existing OAuth names and existing sealed archive.
6. Run authenticated E2E and rollback checks, record exact SHA, image digest, workflow run, artifact receipts.
7. Keep AQ1-AQ10 acceptance OPEN if semantic completeness and staging evidence remain absent.
