# EXECUTION_PLAN — Unified Knowledge Retrieval & Business Process Orchestration
Date: 2026-12-10
Repository: ayabenz/nav2015-agent
Target branch: datascrip
Status: PLANNED — implementation not started
Scope: MCP Datascrip; artifact-first, source-verified, trace-on-demand.
Primary regression query: "jelaskan alur posting order di datascrip".
Known gap: Claude did not consult sales_order_posting_reconstruction.md and trace_process timed out. File location and actual MCP accessibility remain unverified; do not assume the artifact exists at repository root.

## Non-negotiable invariants
- Reuse current source resolver, terminology resolver, candidate registry, graph, checkpoints, and 785-candidate inventory; no parallel tracing engine.
- Do not alter existing semantic/candidate fingerprints for retrieval-only changes. New retrieval/index fingerprint may change independently.
- Do not invalidate or rebuild candidate artifacts unless their semantic/source dependency proof actually changes.
- Fail closed on missing, stale, incompatible, ambiguous, incomplete, or tampered artifacts. Never present changelog as executable evidence.
- Source-of-truth: C/AL source and verified provenance; reconstructions are derived evidence, not runtime proof.
- No full pipeline or full suite for narrow changes; focused tests first, then relevant integration, production smoke last.
- Record real SHA, run ID, acceptance evidence, and failure diagnostics in STATE/LOG; never mark a task complete from implementation alone.

## Stage 1 — Artifact and MCP access audit
- [ ] 1.1 Locate sales_order_posting_reconstruction.md in repo, artifact store, deployment, and/or generated reports; record exact path, producer, consumer, digest.
- [ ] 1.2 Inventory Global Analysis, Hardened, recursive checkpoints, graph, conditions, assignments, table usage, cycle and source indexes.
- [ ] 1.3 Audit current MCP tool definitions, tool descriptions, search routing, artifact packaging, permissions, stdio/HTTP parity.
- [ ] 1.4 Reproduce natural-language posting query and trace_process timeout with bounded diagnostics.
- [ ] 1.5 Establish baseline query-to-artifact discovery latency, tracing cost, source identity and existing fingerprint.
Acceptance: evidence-based gap matrix; reproducible failure or explicit non-reproducible explanation; artifact provenance verified.

## Stage 2 — Unified Artifact Registry
- [ ] 2.1 Define canonical artifact IDs, type, producer, version, source/semantic fingerprint, digest, coverage, generated_at and URI.
- [ ] 2.2 Register existing persisted artifacts without copying or re-running tracing.
- [ ] 2.3 Validate existence, digest, scope, source compatibility and access before serving.
- [ ] 2.4 Expose artifact listing, bounded fetch, and structured missing/stale diagnostics.
Acceptance: deterministic registry, tamper/missing/stale tests, no candidate fingerprint change.

## Stage 3 — Business Knowledge Index
- [ ] 3.1 Index reconstruction titles, headings, entities, object/procedure references and source citations.
- [ ] 3.2 Integrate terminology aliases and custom names with contextual ambiguity handling.
- [ ] 3.3 Link queries such as posting order, sales order posting, shipment posting to relevant artifacts and alternate paths.
- [ ] 3.4 Add incremental digest-bound indexing, pagination and bounded result ranking.
Acceptance: natural-language query retrieves the reconstruction if accessible, with exact artifact identity; no unrelated retracing.

## Stage 4 — Artifact-first Retrieval
- [ ] 4.1 Implement retrieval priority: verified process reconstruction -> compatible analysis artifacts -> source -> targeted trace.
- [ ] 4.2 Return evidence snippets, provenance, freshness, confidence classification (verified/inferred/unresolved), and coverage gaps.
- [ ] 4.3 Detect conflicting/stale reconstructions; do not silently prefer newer timestamps over semantic proof.
- [ ] 4.4 Implement graceful missing-artifact fallback with actionable diagnostics.
Acceptance: warm query avoids tracing where sufficient verified evidence exists; no unsupported completeness claims.

## Stage 5 — Business Process Orchestrator
- [ ] 5.1 Discover multiple entry points and distinguish direct posting, warehouse, batch, and custom variants from actual source.
- [ ] 5.2 Compose existing resolver, graph, artifact retrieval, and source reader without duplicate traversal.
- [ ] 5.3 Build condition-aware call paths, data mutations, transaction boundaries, side effects, and unresolved edges.
- [ ] 5.4 Return structured process phases and evidence for every claimed step.
Acceptance: all supported posting paths identified or explicitly unresolved; no inferred path represented as verified.

## Stage 6 — Freshness, Provenance, Coverage
- [ ] 6.1 Define independent source, semantic candidate, artifact, and retrieval-index identities.
- [ ] 6.2 Validate provenance chain and per-claim source line references.
- [ ] 6.3 Compute coverage for discovered entry points, reachable procedures, unresolved dynamic calls, and missing artifacts.
- [ ] 6.4 Implement selective invalidation and cold/warm equivalence tests.
Acceptance: stale artifact rejected; retrieval-only edits preserve existing candidate fingerprint and inventory.

## Stage 7 — MCP API and Tool Routing
- [ ] 7.1 Audit existing tool names before introducing search_knowledge/get_business_process/get_analysis_artifact/get_analysis_coverage/analyze_business_process.
- [ ] 7.2 Expose minimal backward-compatible APIs with bounded output, pagination, clear descriptions and schema validation.
- [ ] 7.3 Ensure stdio and HTTP parity and authenticated production deployment packaging.
- [ ] 7.4 Make business-process discovery usable without user-provided filenames or object IDs.
Acceptance: tool contracts and transport parity tests; no duplicate or breaking API.

## Stage 8 — Resumable Targeted Tracing
- [ ] 8.1 Profile trace_process timeout; distinguish transport timeout, graph expansion, I/O, payload and missing indexes.
- [ ] 8.2 Reuse existing incremental traversal/checkpoint engine; add bounded response and continuation token if needed.
- [ ] 8.3 Ensure global depth/node/time budgets, deterministic dedup, cycle detection and partial result provenance.
- [ ] 8.4 Verify resume equals fresh analysis on controlled fixtures and real target where accessible.
Acceptance: no total evidence loss on timeout; no unnecessary candidate retracing.

## Stage 9 — Query and Regression Validation
- [ ] 9.1 Test exact query "jelaskan alur posting order di datascrip" through MCP.
- [ ] 9.2 Verify reconstruction is retrieved automatically when present and compatible.
- [ ] 9.3 Verify Codeunit 80/5763 and direct/warehouse posting branches against actual source evidence.
- [ ] 9.4 Test ambiguous query, missing/stale reconstruction, custom object, oversized source, dynamic dispatch and partial coverage.
- [ ] 9.5 Run focused suite, targeted integration, and regression checks; capture latency and cache reuse metrics.
Acceptance: cited, bounded, coverage-aware answer; correct fallbacks; no regression.

## Stage 10 — Production Gate and Closure
- [ ] 10.1 Production MCP smoke (stdio/HTTP as deployed) with real artifact discovery and source verification.
- [ ] 10.2 Confirm fingerprint unchanged for retrieval-only code; 785 candidate inventory remains intact/reusable.
- [ ] 10.3 Confirm no unwanted Global Analysis/Hardened retrigger; record run IDs and measured cost.
- [ ] 10.4 Update documentation, STATE, LOG and final verification matrix; close only after all gates pass.
Acceptance: all checks green and verified with commit SHA/workflow IDs; otherwise explicit blocker and resumable checkpoint.

## Execution order
Stages 1 -> 2 -> 3 -> 4 -> 5 -> 6 -> 7 -> 8 -> 9 -> 10. Parallelize independent tests only when safe. No completion percentage based on unchecked tasks.

## Historical records
Completed historical execution records: docs/archive/completed-execution-2026-12-10/. Do not treat archived checklists as active. This root plan is the active workstream.


## Added scope — Frequently used Datascrip business processes (2026-12-10)
This scope extends, not replaces, Stages 1–10. Priority is provisional until measured against actual Datascrip usage; source-only reconstruction is not runtime proof.
- [ ] BP-1 Inventory and deduplicate existing reconstructions and source-backed candidate families. Preserve reports/datascrip/business_process as canonical; do not duplicate under docs.
- [ ] BP-2 P0 Sales Order to Cash: complete direct and warehouse posting branches and verify Codeunit 80, 82, 5763.
- [ ] BP-3 P0 Purchase to Pay: receipt, invoice, payment and alternative posting paths.
- [ ] BP-4 P0 Inventory and Warehouse: picks, put-away, transfer, adjustments and inventory ledger.
- [ ] BP-5 P0 Sales Return: receipt, credit memo, ledger effects.
- [ ] BP-6 P0 P2B/Ownership: discover exact business meaning from source, starting Codeunit 50100 P2B Management, Codeunit 50051 Custom WMS Management and Page 50062 P2B Approval; trace related tables, approvals, status transitions, posting, reversal and effects. Do not assume P2B means Process to Billing.
- [ ] BP-7 P1 Purchase Return, General Journal Posting, Settlement, Item Tracking and Costing.
- [ ] BP-8 P2 Approval/Release, Pricing, Period Closing.
- [ ] BP-9 Index these process families into artifact-first MCP discovery with terminology aliases and provenance checks.
- [ ] BP-10 Validate targeted source references, uncovered branches, missing evidence, stale artifact behavior, and MCP natural-language answers.

Acceptance for each reconstructed process: explicit entry points and alternative branches; source-linked procedure call paths; validation/error branches; writes and posting effects; unresolved references; source identity and coverage status (complete/partial/unverified). Existing candidate inventory and fingerprints must remain reusable. Reconstruct only missing or demonstrably incomplete paths.
