# P0 Evidence Sufficiency + P1 Model-Led Investigation (2026-12-22)

## Source-indexed signature retrieval (2026-12-22)

The optional discovery recovery reads the existing immutable source symbol
SQLite index's `name`, `object_name`, and (when present) `detail`
**procedure signature** fields. It uses bounded query/source inflection
matching and emits `recovery_evidence.signature_match` and source file/line
provenance. This does **not** require a full source or Hardened rebuild.

Signature matches are *retrieval hypotheses*, not parsed CFG, observed record
mutation, complete business answer, or active runtime configuration. Explicit
`signature_source_line_independently_attested=false` means that index
signatures are not independently re-read from the original archive by this
recovery tool. Any causal or classification claim still requires original
C/AL inspection and an appropriate claim audit.

Do not confuse a retrieved procedure whose parameter happens to mention a
field with a proven explanation of a user's question. Whole-source
conditions/effects and caller relationships remain separate verification
obligations. Query-specific examples consumed in development are regression
data, never fresh semantic acceptance holdouts.


## Discovery relevance and source scanner boundaries (2026-12-22)

`discover_nav_entrypoint_candidates` now returns candidate-level
`question_relevance` with `matched_query_terms`, `unmatched_query_terms`,
`query_term_coverage`, and explicit `causal_answer_verified=false`,
`complete_question_answer_verified=false`. These are **lexical coverage
diagnostics**, not a semantic similarity score or a ground-truth answer.
An indexed procedure with matching name and CALL edges must not be presented
as the business cause without original-source, CFG/data-flow and caller checks.
The response also explicitly says `question_answer_verified=false`.

`analyze_predicate_source` now recognizes bounded multiline C/AL
`SETFILTER/SETRANGE` calls and strips single-line comments, plus brace
comments when the excerpt is an isolated procedure. It preserves source line
numbers and filter-to-record-operation order. Unclosed or unsupported calls
return `predicate_scan_gaps` and `status=partial`, not a fabricated
predicate. Whole-object structural braces are not treated as comments
without a verified procedure boundary. No source-only result proves active
business configuration, runtime path, entity category or final answer.

The previous WMS case and the three new Transfer/Sales/Finance discovery
diagnostics are **development/regression observations**, not untouched
holdout evidence. Independently derived original-source expected answers must
be fixed before a fresh holdout is evaluated. A new test cannot be counted
again as untouched after use in debugging.


## Automatic per-tool Evidence Metadata Contract (2026-12-22)

With an immutable knowledge generation configured, every public MCP tool
result includes a bounded top-level `evidence_metadata` object even if the AI
never calls `assess_nav_evidence_sufficiency`. Without a knowledge snapshot,
contract-envelope tools still include metadata through MCP dispatch, while
some direct-return local tools do not yet emit it. The wrapper preserves the existing input
schema, output payload, knowledge generation, transport, and optional manual
audit API. Hidden BPR endpoints remain unregistered.

The metadata reports **only observed facts about this one tool response**:
`evidence_kind`, `source_reference_present`, `observed_gaps`,
`next_investigation`, `stop_decision=model_owned`. Explicit
`truncated`, `has_more`, `partial`, `next_line`, `next_offset`,
unresolved targets, and error statuses are recognized where present.
No tool-level result is automatically considered enough to answer the user's
whole question. `answer_semantically_verified=false`,
`source_line_independently_attested=false`, and
`coverage_complete_for_user_question=not_assessed` deliberately fail closed.

A clean source read with no reported gaps does **not** imply that all caller,
CFG, data-flow or active configuration questions have been checked. The model
can investigate them separately when relevant. `assess_nav_evidence_sufficiency`
remains an optional independent re-read of the references the client supplies,
not a mandatory prerequisite.

### Example metadata (illustrative, not a tested business answer)

```json
{
  "schema_version": "nav-tool-evidence-metadata-v1",
  "scope": "single_tool_result",
  "evidence_kind": "original_source",
  "source_reference_present": true,
  "source_line_independently_attested": false,
  "answer_semantically_verified": false,
  "coverage_complete_for_user_question": "not_assessed",
  "observed_gaps": [],
  "next_investigation": "model_assesses_question_requirements",
  "optional_audit_tool": "assess_nav_evidence_sufficiency",
  "stop_decision": "model_owned"
}
```


This is an OPTIONAL capability. It does not select a first tool, force a
business-process orchestrator, claim that a citation proves business semantics,
or decide when the AI stops.

## Investigation contract for any model

1. Interpret the complete user question and identify distinct required
   assertions (positive, negative, conditional, enumeration, or causal).
   Do not silently omit subquestions.
2. Select any useful independent tool(s) based on evidence needs. A source
   index hit is an identity hypothesis; a CALL edge is possible static
   reachability. Check original C/AL and relevant branch/assignment effects.
3. When a source read is truncated, a target unresolved, or a traversal budget
   reached, consider pagination, another source reader, symbol disambiguation,
   graph continuation/checkpoint, or a reverse caller query. Errors are gaps,
   not evidence of absence.
4. Optionally call `assess_nav_evidence_sufficiency` with requirements
   and original-source references that the model has already collected.
   Read its per-requirement gaps; it can suggest useful tool capabilities,
   but NEVER automatically executes further investigation.
5. Distinguish attested source statements, conditional static paths, possible
   runtime effects, active configuration, and unknowns in the final answer.
   The AI owns the answer and stopping decision. Explicitly explain only
   material uncertainty and avoid repeated caveats.

## Source reference audit input

`assess_nav_evidence_sufficiency(company, requirements, observations, unresolved)`

`requirements` is a list (1–24) of
`{"id": "local-id", "evidence_kind": "mutation"}`.
Supported kinds: `source_statement`, `branch_condition`, `call_relation`,
`data_lineage`, `mutation`, `enumeration`, `configuration`, `runtime`.

`observations` is a list (up to 48) of
`{"requirement_id":"local-id", "target":"Codeunit N",
"line":123, "source_sha256":"64-hex-digest",
"statement":"exact substring of original C/AL source line"}`.
Replace `N` with an identity grounded through source/search; `line` is an
absolute export line. SHA-256 is from the original-source reader, NOT a
candidate evidence digest. No special question, object, procedure, value
or business-domain mapping is built into the auditor.

`unresolved` optionally records `requirement_id` and `reason` when
the model already knows a limit (missing caller, graph budget, unknown runtime
configuration). Do not claim an unobserved limit exists.

The auditor independently re-reads the source under the configured immutable
knowledge snapshot, checks exact source SHA-256, line and substring, and returns
`source_reference_coverage`, `observations`, `requirements`,
`unresolved`, and suggested tools by evidence kind. Invalid/missing references
fail closed. Tool suggestions are OPTIONAL and not a forced sequence.

**Scope boundary:** A source line can be independently attested while being
irrelevant to the claim, unreachable in the stated branch, a comment, or not
executed at runtime. A complete client-submitted requirements list cannot be
verified exhaustive without independent semantic expected answers.
`independent_semantic_answer_verified` and `runtime_verified` therefore
remain false. Exhaustive enumeration, transitive dataflow and runtime behavior
need additional independent evidence, not just a 100% reference-coverage score.

## Acceptance

- Unit tests: `tests/test_evidence_sufficiency.py` plus focused MCP
  tool visibility/docs parity and server/API suites.
- Authenticated staging: actual model-facing `tools/list` includes
  the optional tool, and its returned audit is checked on real C/AL.
- Generalization: independent expected answers prepared before evaluation;
  untouched NAV questions across multiple domains, with different AI
  investigation strategies and a shared immutable generation.
- Claim evidence precision, causal correctness, semantic completeness,
  unsupported-claim rate, abstention accuracy and performance must be scored
  independently. A successful connection, hash attestation, or CI is not enough.
