# NAV2015 MCP — Cold-Start, Model-Agnostic Tool Usability Evaluation

## Target and boundary

Test how a **fresh, unprimed AI model** understands NAV MCP tool names,
capabilities, parameters and evidence limitations using only MCP `tools/list`
and its input question. AI controls tool choice; NAV MCP does **not** route
questions to tools or store expected answers.

This is a **protocol and evaluator**, not evidence that any untested model
already achieves correct autonomous investigation.

## Four contract components

1. **Self-describing tool descriptions**: every one of 39 advertised tools
   explains `Use when`, `Contrast` (distinction from similar tools),
   `Inputs` (where identifiers come from), `Returns` and
   `Evidence boundary`. These are served via MCP `tools/list`.
2. **Source-analysis vocabulary**: `describe_datascrip_source_inventory` exposes optional
   `terminology`. All candidate-named tools self-define `candidate` as a
   persisted *internal analysis unit*, never an NAV business record or object
   type. Entrypoint ranking hypotheses and persisted analysis candidates are
   explicitly distinguished.
3. **Parameter/output guidance**: descriptions explain how to obtain NAV
   object/procedure identities versus candidate_id, section, ordinal, evidence
   digest and article/report ID; output scope and static/runtime limitations
   are named. Existing MCP schemas and output formats are preserved.
   `data_dir` is an **optional advanced local source/index root**, default
   `data`; immutable deployments resolve it and disallow inconsistent
   overrides. Do not let AI invent physical paths for ordinary questions.
4. **Cold-start evaluation**: `scripts/workflows/evaluate_mcp_cold_start.py`
   scores **externally captured tool traces and independently scored answers**.
   It contains tool capability families, **not question-to-tool mappings**.

## How to collect a real trial

- Use an identical **verified original-source generation and same tool
  contracts** across models/sessions. Record the branch/release separately;
  do not compare old deployed plugin to new branch without version alignment.
- In a fresh conversation, provide only the business question and exposed MCP
  tools. Do **not** inject development history, known object IDs or ideal tool
  sequences.
- Record tool selection, redacted argument metadata, `event_id`,
  generation, result status, source spans, follow-up source inspections,
  and final answer. Keep confidential source and user queries out of
  public GitHub logs.
- An **independent evaluator** labels intent, expected kinds of evidence,
  expected answer, source-level proof obligations and answer correctness
  **before** observing AI output. Keep untouched holdout questions separate
  from development and regression; a question used during repair can no
  longer count as untouched.
- Compare semantics and provenance, not just the number of tool calls,
  citations or fluency. Track abstention on unanswerable prompts.
- Do not award credit merely because a tool returned `status=success`;
  successful tool *family selection* can still return no relevant evidence.

## External JSONL format and evaluator

Each line represents one completed external session with:

```json
{
  "case_id": "assigned-by-independent-evaluator",
  "model": "fresh-model-label",
  "split": "holdout",
  "generation": "actual-verified-generation",
  "expected_evidence_kinds": ["source_statements", "branch_conditions"],
  "tool_calls": [
    {"name": "read_nav_procedure_cal_source", "status": "success", "event_id": "from-MCP-response"}
  ],
  "semantic_score": 0.0,
  "unsupported_claims": 0,
  "answer_complete": false
}
```

Run after exporting transcripts locally:

```text
python scripts/workflows/evaluate_mcp_cold_start.py external_session_trials.jsonl --out external_session_report.json
```

The scorer reports `tool_family_coverage`, semantic score supplied by an
independent assessor, unsupported claims, unknown tool calls, failures, and
cross-model comparability across identical cases/generation/objectives.
**Tool family coverage is not evidence recall**. The scorer does not create
business gold answers or decide which tool an AI should call.

A genuine cross-model conclusion requires multiple fresh model runs on
matched untouched cases. No live model run is implied by passing unit tests.

## Validation

Focused regression: `tests/test_mcp_ai_tool_discoverability.py`.
Authenticated contract: `scripts/workflows/aq_isolated_authenticated_smoke.py`
checks that the **actual** `tools/list` descriptions all expose five
sections, metadata-vs-source differences, candidate semantics, and optional
storage path guidance, and that the context tool returns vocabulary.

Existing workflows `answer-quality-p0-p2-focused.yml` and
`answer-quality-isolated-e2e.yml` use **workflow_dispatch only**; do not
trigger automatic workflows, rebuild Hardened, or deploy source without
separate authorization. The focused test can be invoked at the exact AQ
branch commit from GitHub Actions. No staging or production changes.

## Acceptance

Static contract completeness, semantic cross-model understanding, source
verification, and untouched semantic answer accuracy are *different gates*.
Until independent fresh-session runs demonstrate semantic correctness and
coverage, **Answer Quality remains PARTIAL / NOT ACCEPTED**.
