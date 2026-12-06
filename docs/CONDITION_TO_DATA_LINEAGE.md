# NAV C/AL Condition-to-Data Lineage

## Objective

Explain why an IF/ELSE/CASE branch can be selected by connecting its predicate to the NAV data model and the source-level values that feed it.

The analysis is deliberately layered. A dependency-graph edge is not proof of execution, and a static predicate is not proof that its condition was true for a production record.

## Evidence layers

1. **Source predicate** — the IF/ELSE/CASE expression and source line.
2. **Record binding** — explicit C/AL variables declared as `Record <TableID>`.
3. **Implicit current record** — Page/Report/XMLport `SourceTable=Table<ID>`, used for unqualified fields such as `"Department Code"`.
4. **Table metadata** — Table name, field ID, field name, data type, and OptionString values.
5. **Assignment provenance** — visible prior assignments, branch-specific incoming paths, and tracked dependency chains.
6. **Record filters and lookups** — SETRANGE/SETFILTER inputs, GET/FINDFIRST/FINDSET/ISEMPTY/COUNT, and supported filter-value aliases.
7. **Snapshot evaluation** — supported predicates evaluated against a caller-supplied JSON snapshot. Missing values remain UNKNOWN.

## Explicit and implicit Record fields

For an explicit variable:

```al
IF SalesHeader."Document Type" = SalesHeader."Document Type"::Order THEN
  ...
```

The analyzer resolves `SalesHeader` from its Record declaration and then resolves the field through the Table metadata.

For a Page or Report current record:

```al
IF "Department Code" = '' THEN
  ...
```

The analyzer reads the object's `SourceTable` property and resolves the quoted field against that Table. It reports the implicit record as `Rec`. It does not infer a SourceTable when the property is absent or ambiguous.

Unqualified Option expressions are also checked against the current Table's OptionString. A member is marked resolved only when the option exists in the metadata.

## Assignment provenance

For each parsed condition, the report can show:

- Assignments visible before the condition.
- Branch-specific incoming paths where assignments differ.
- Simple aliases and supported dependency chains.
- Unresolved incoming references where no reliable assignment is available.

This is symbolic source provenance, not C/AL execution. VAR side effects, unknown/custom procedure calls, database reads, implicit NAV behavior, and unsupported expressions can prevent a value from being resolved. Unresolved values must not be interpreted as FALSE or empty.

## Snapshot contract

The snapshot evaluator is offline and deterministic for its supported predicate grammar. It does not connect to NAV or SQL Server and does not execute C/AL.

For an explicit Record variable, use its declared name as the JSON key. For an object's current record, use the reserved key `Rec` when a static SourceTable is available. The optional SQL extractor can now discover all resolved Record.Field references used in IF/CASE predicates and build a combined snapshot for `Rec` plus explicit Record variables. Each explicit variable still requires an explicit physical SQL table mapping and a unique `VARIABLE.FIELD=VALUE` filter; the tool does not infer related-record keys or active C/AL filters. See [SQL_SERVER_SNAPSHOT_EXTRACTOR.md](SQL_SERVER_SNAPSHOT_EXTRACTOR.md).

Example Page snapshot:

```json
{
  "Rec": {
    "Department Code": "",
    "Tipe Franco": 1,
    "Warehouse Code": "PLG"
  }
}
```

Option values may be supplied as labels or as zero-based integer ordinals, which are mapped through the Table's OptionString. Values must match their NAV field types. Missing Record/field, null, unsupported expressions, missing metadata, invalid Option ordinals, and incompatible types yield an indeterminate result.

A successful snapshot evaluation means only that the supplied values satisfy the parsed predicate. It does not prove that the record was loaded by the traced process or that NAV executed the branch in production.

Full input/output semantics: [RECORD_SNAPSHOT_CONTRACT.md](RECORD_SNAPSHOT_CONTRACT.md).

## CLI

Generate a bounded static process report with condition analysis:

```bash
nav-intel --company datascrip document "Page 50054" \
  --source-root data/input/datascrip/datascrip.zip \
  --max-depth 2 --max-nodes 100 \
  --max-interprocedural-depth 1 \
  --analyze-conditions \
  --output reports/datascrip/business_process/Page_50054.md
```

Evaluate a specific procedure using a supplied snapshot:

```bash
nav-intel conditions \
  --source-file <object-export.txt> \
  --procedure <ProcedureName> \
  --table-source <table-export.txt> \
  --snapshot-json <snapshot.json> \
  --json
```

Repeat `--table-source` for each referenced Table. Snapshot input is caller-supplied; the tool does not query the NAV database.

## Report interpretation

| Status/evidence | Meaning |
|---|---|
| `resolved` Table.Field | The Record binding and field metadata were found |
| `unverified` Option | The field was found, but the supplied member could not be confirmed in OptionString |
| `unresolved` | Required source declaration or metadata was unavailable |
| `UNKNOWN` | No sufficient runtime snapshot value was supplied |
| `THEN` / `ELSE` | Predicate selected from the supplied snapshot only |
| `runtime_executed=false` | No claim that NAV executed the branch |

## Known limitations

- The snapshot evaluator supports a controlled predicate subset, not arbitrary C/AL.
- Dynamic RecordRef/FieldRef, complex expressions, implicit conversions, SQL query semantics, and unknown VAR side effects are not generally evaluated.
- SourceTable-aware implicit resolution currently targets quoted unqualified field names; ambiguous unquoted identifiers are not guessed.
- CALL graph reachability does not prove execution order or runtime invocation.
- Source-level INSERT/MODIFY/DELETE does not prove transaction commit.


## Record lookup-to-snapshot lineage

The condition-analysis command now annotates path-specific Record lookups when a filter explicitly takes its value from another declared Record field. For example:

```pascal
Customer.SETRANGE("No.", SalesHeader."Sell-to Customer No.");
IF Customer.FINDFIRST THEN
  ...
```

The lookup metadata records the target Table/field (`Customer.No.`) and source Table/field (`SalesHeader.Sell-to Customer No.`), including source line and static path conditions. The same conservative rule supports only the exact `SETFILTER('%1', Record.Field)` form. If the filter argument is a simple local variable alias, its existing assignment provenance is followed only when it resolves directly to a qualified `Record.Field` expression. This is a proven source-code data dependency, not proof that the lookup found a row.

This is the first stage of automated related-record extraction. It identifies which field value must be obtained from a source-record snapshot, but does not yet issue the dependent SQL SELECT. Source records still need to be supplied by an explicit snapshot. It intentionally does not infer relationships from similar field names, TableRelation metadata, arbitrary expressions, multi-placeholder filters, or runtime state. Unsupported cases remain unlinked rather than guessed.


## Record lookup snapshot chaining

The SQL snapshot discovery now includes fields used only as proven source values
for another Record lookup. For example,
`Customer.SETRANGE("No.", SalesHeader."Sell-to Customer No.")` adds
`SalesHeader."Sell-to Customer No."` to the source snapshot field set and
attaches the lookup path to the Customer snapshot plan.

During `snapshot-sql`, a Record with an explicit `--record-where` or the
Page/Report `Rec` snapshot can act as a seed. The extractor then derives a
related Record's WHERE values only from the explicit field-to-field lineage,
waits for source snapshots when necessary, and repeats until all requested
Records are extracted or no further safe progress is possible.

A related Record still needs an explicit physical SQL table mapping. If there
are multiple conflicting lookup paths, missing source values, or no unique
proven filter, extraction stops and asks for an explicit seed `--record-where`.
No inferred TableRelation, same-name field match, arbitrary expression, or
runtime execution is used. Each SELECT must return exactly one row.


## Direct inter-procedure Record argument mapping

The lineage layer exposes `remap_record_lookup_lineage_through_call(lookups, binding)` to map lookup lineage expressed in callee Record parameter names back to direct caller Record variables. It accepts only arguments that the direct-call binder has identified as a simple Record variable with an exact Table type match. For example, a callee parameter `SalesHeader : Record 36` passed the caller variable `SalesHdr : Record 36` is mapped from `SalesHeader.Field` to `SalesHdr.Field`.

The helper preserves the original lookup records, adds direct call-site provenance, and marks the result `runtime_evaluated=False`. It rejects symbolic expressions and mismatched or unresolved Record types. This is a bounded source-analysis primitive; it does not yet make `snapshot-sql` automatically traverse arbitrary procedure calls. Caller/callee resolution, VAR semantics, call-path selection, and source snapshot seeding must be established before using the mapping to derive SQL WHERE values. In particular, a static call site does not prove that the procedure ran.


### Composed direct-call analysis helper

`analyze_interprocedural_record_lookup_lineage(...)` now composes the direct-call binder and the Record lineage remapper. Inputs are deliberately explicit: caller source, callee source, exact callee procedure name, and the callee's already-computed lookup analysis. Each matching direct call site yields a separate propagated lookup alternative, preserving its caller object, source file and line.

This is not yet automatic repository-wide interprocedural analysis: it does not discover every caller from the dependency graph, infer unqualified/WITH calls, or derive the callee lookup analysis by itself. It also does not execute the SQL reads. The caller must still provide the appropriate caller snapshot and use the propagated source-field names only after confirming the necessary values are present.


### Dependency-graph-assisted direct-call binding

The interprocedural module now exposes
`discover_direct_call_bindings_from_graph(graph, source_catalog, start, ...)`.
It traverses bounded SQLite `CALL` edges, resolves caller and callee objects
through the exact type/ID source catalog, and joins each procedure-level graph
edge to direct `Receiver.Procedure(...)` source syntax. It restricts matched
call sites to the caller procedure named by the graph edge. Duplicate or
missing source exports, unresolved procedure names, and graph edges without a
matching direct call remain explicit unresolved records.

The result is a navigation and argument-binding aid for the next lineage stage;
it does not yet run the callee's filter analysis or automatically construct SQL
snapshots. It deliberately does not interpret a graph edge as proof of runtime
invocation. WITH-scoped and unqualified calls, dynamic RUN, events, job queue
entry points, and indirect calls remain outside this direct-call join.


### Graph-assisted Record filter lineage composition

`discover_direct_call_bindings_from_graph(graph, source_catalog, start, ...)`
now composes the bounded dependency-graph CALL traversal with
`trace_filters.analyze_trace_filter_edges`. Its result contains both the
resolved direct source call-site bindings and a `filter_analysis` section.
That section analyzes callee Record filter operations and maps supported
`VAR Record` effects back to caller variables across bounded call hops.

Callers may supply parsed Table metadata through the optional `tables`
argument to resolve filter fields. Without metadata, source-level operations
and argument lineage can still be reported, but field metadata may remain
unresolved. `max_filter_call_depth` independently bounds filter-effect
composition.

Only explicit `RESET`, `SETRANGE`, `SETFILTER`, and supported field-clearing
operations are propagated. Simple typed `VAR Record` arguments are required;
Boolean path specialization requires supported Boolean literals. Filter
expressions remain symbolic. This does not execute filters, query SQL, prove
that a lookup found a row, or establish that a graph-reachable call actually
ran. The graph edge and matching source syntax remain static evidence.


The graph-assisted filter composition also exposes `caller_lookup_effect_map`.
When a callee performs `FINDFIRST`, `FINDSET`, `FINDLAST` or `FIND` on a
supported `VAR Record` parameter, the lookup is mapped to the caller's actual
Record variable at the matching call-site line. Its active filter snapshot and
path conditions are preserved as symbolic evidence. The lookup result remains
`unknown_static`; this mapping does not assert that a row was found.


### Multi-hop lookup lineage and SQL predicate preparation

Graph-assisted lookup summaries now annotate each callee lookup with explicit
field-to-field lineage using its declared Record variables. When a callee
parameter is bound to a caller `VAR Record`, the lookup map carries that
lineage back to the caller, including remapping both target and source Record
parameters where exact typed bindings exist.

`build_graph_lookup_select_plans(filter_analysis, source_snapshot)` consumes
those caller-side lookup effects and a caller snapshot keyed by Record variable.
It returns separate predicate plans per call site. A plan is
`ready_for_select` only when every required source field exists and is
non-null in the supplied snapshot. Missing values remain unresolved; conflicting
target values are rejected by the underlying lineage builder.

These plans are not SQL executions. To perform a SELECT-only extraction, the
caller must still supply a trusted physical SQL table mapping, schema, Table
metadata and selected fields to the existing `extract_record_snapshot`
function. The extractor enforces exact-one-row cardinality. No SQL connection
or database read is initiated by graph analysis or predicate preparation.


`extract_graph_lookup_snapshot(connection, plan, schema, sql_table,
table_metadata, field_names)` is the final optional bridge for a prepared plan.
It requires `status=ready_for_select`, a caller Record variable, a resolved NAV
Table ID, and matching supplied Table metadata. It delegates to the existing
parameterized SELECT-only exact-one-row extractor and keys the returned
snapshot by the caller variable (for example `Cust`). A zero-row or
multi-row result is rejected. This function does not open a connection; the
caller supplies a connection configured with a SELECT-only SQL login and
must provide the physical table mapping explicitly.


### Bounded multi-hop SQL snapshot orchestration

`extract_graph_lookup_chain(connection, filter_analysis, initial_snapshot,
table_configs, max_hops=8, max_queries=100)` repeatedly prepares graph lookup
predicates from the snapshots currently available, then executes eligible
lookups through the existing exact-one-row SELECT extractor. A successful
target snapshot is added under its target Record variable name and can supply
source-field values to a later graph edge. Each executed query records its hop,
call site, lookup line and SQL snapshot metadata.

The caller supplies `table_configs` keyed by NAV Table ID. Each value must
contain `schema`, `sql_table`, `table_metadata`, and `field_names`.
No physical table name or selected column is inferred. Missing mappings,
metadata mismatches, SQL errors and invalid row cardinality are returned as
failures rather than silently treated as absent records.

The orchestration is bounded by hop and query limits. It does not overwrite an
existing Record snapshot key: duplicate variable names are reported as
`record_variable_collision`. Consequently, a combined analysis must use a
consistent Record-variable namespace; this first version does not disambiguate
same-named variables across unrelated procedures. A chain is a static
data-lineage hypothesis driven by supplied source snapshots and graph edges,
not evidence of NAV runtime call order, transaction visibility or process
execution. SQL access still requires the caller to provide a connection whose
database principal has SELECT-only permissions.


### Evaluating IF branches with accumulated SQL snapshots

`evaluate_control_flow_snapshot(nodes, snapshot, variables, tables,
default_table_id=None)` attaches the existing conservative predicate evaluator
to a normalized control-flow tree. It can consume the `snapshots` returned by
`extract_graph_lookup_chain`, so IF conditions may refer to multiple Record
variables populated across successive SELECT lookups.

A resolved true condition selects THEN; false selects ELSE; missing fields,
unsupported expressions or unresolved metadata select UNKNOWN and preserve
both branches as possible effects. Branch effects remain source-level
summaries with `runtime_executed=False`. This does not simulate C/AL execution,
short-circuit side effects, trigger invocation, database writes or transaction
commit. The evaluator is also reused by the existing intelligence snapshot
analysis path to keep branch semantics consistent.


### End-to-end process evidence reconstruction

`nav_ai.analysis.process_evidence.reconstruct_process_evidence(trace, ...)` composes
an existing static source/dependency trace with optional per-procedure snapshots,
Table metadata, source-declared entry-point evidence and a multi-hop SQL chain.
Snapshots are keyed by exact procedure node (not just Record variable name) to
avoid accidental sharing between unrelated procedures.

For each traced procedure the evidence ledger records source resolution,
condition outcomes, source line references, table usage and branch effects.
A supplied snapshot can select THEN/ELSE for supported predicates; without a
snapshot or when values are missing/unsupported, the outcome remains UNKNOWN
and both branch effects remain possible. CALL graph edges are emitted as
static reachability evidence with invocation and execution order explicitly
unproven.

`business_docs.render_process_evidence_markdown` and
`write_process_evidence_report` render Markdown and JSON artifacts. The report
does not assert runtime execution, event invocation, write commit, transaction
visibility or business outcome. Source line order is not treated as a runtime
timeline. SQL snapshots are optional inputs; this reconstruction function does
not initiate database connections or SQL queries.


SQL-chain snapshots can be associated with a procedure only through the
explicit `snapshot_record_bindings` argument, keyed by the exact graph
procedure node and listing exact Record-variable keys from
`sql_chain["snapshots"]`. For example,
`{"Codeunit 50107.CheckStocktake": ["tblStocktake"]}`.
No automatic name matching is attempted across procedures. If any requested
Record key is missing, the procedure remains without a supplied snapshot and
its conditions remain UNKNOWN unless a separate per-procedure snapshot was
provided. This prevents same-named Record variables in different procedures
from being conflated.


### Company-wide object entry-point coverage

`nav_ai.analysis.object_coverage.build_object_entrypoint_coverage` classifies every
object in the dependency graph against exact, indexed source evidence from
trigger/RunObject declarations, typed object calls, statically resolved RUN
targets, EventSubscriber/Event publisher declarations, Table field triggers,
and per-entrypoint direct/reachable call mappings.

The business-process inventory now writes
`object_entrypoint_coverage.json` and embeds its summary in
`process_inventory.json/.md`. This report is intended to expose the objects
that remain outside the currently mapped entry-point evidence, so they can be
prioritized for further analysis. It does not label such objects unused:
dynamic calls, external integrations, runtime configuration, unindexed
triggers and other indirect invocation mechanisms may not appear in the
static evidence. The coverage ratio measures evidence presence, not business
process coverage or runtime execution.

## Unified static invocation graph

The business-process inventory now emits `invocation_graph.json` and
`invocation_coverage.json`. The graph keeps evidence classes separate:

- `static_call`: indexed dependency-graph CALL edge.
- `typed_object_run`: call through a statically typed Codeunit/Page/Report/XMLport/Query variable.
- `dynamic_run_resolved`: RUN target resolved from a typed variable, constant/alias, or unique named object.
- `dynamic_run_unresolved`: unresolved expression retained in the unresolved ledger; it is not traversed.
- `event_subscription`: publisher-to-subscriber relationship only when publisher object and event name match exactly.
- `declared_run_target` / `entrypoint_direct_target`: explicit source entrypoint references.
- `table_trigger_branch_call`: call mapped inside an individual Table field-trigger branch.
- Job Queue declarations and Table field triggers are represented as *possible roots*, not as ordinary calls.

Traversal is bounded by the configured depth and node limits. Each traversal records its root,
reached nodes, reached edges and truncation status. Object coverage may include a distinct
`invocation_graph:transitive_static_reachability` evidence kind; this does not change the
direct-entrypoint flags.

Important limits: the graph is static, not an execution trace. Event matching does not validate
parameter signatures or prove event dispatch. Job Queue source references do not establish a
configured Job Queue Entry. Table trigger declarations do not establish that a user action or
record operation fired the trigger. CALL edges do not establish invocation order. Every graph
edge and traversal therefore carries `runtime_invoked=false` and
`execution_order_proven=false`.

### Typed object method semantics

The extended entry-point extractor now distinguishes three typed-variable method classes:

- Resolved NAV procedure calls: a unique method node exists in the indexed procedure catalog.
- Object-dispatch methods: supported RUN/RUNMODAL, Query.OPEN, and XMLport IMPORT/EXPORT methods can produce a typed object-dispatch edge when the target object is indexed.
- Platform API methods: methods such as Page.SETTABLEVIEW, SETRECORD, GETRECORD, LOOKUPMODE, Report.SETTABLEVIEW, Query.SETRANGE/SETFILTER and similar configuration/accessor methods are retained as object references, not object invocations.

Methods that are neither a resolved procedure nor a recognized platform API remain unresolved. This prevents the invocation graph and object coverage from treating every typed Page/Report/Query API call as proof that the target object was run.

Dynamic RUN targets are traversed only when the exact target exists in the dependency graph. A numeric expression that resolves to an unindexed target such as Page 0 remains in the unresolved ledger and is not traversed.
