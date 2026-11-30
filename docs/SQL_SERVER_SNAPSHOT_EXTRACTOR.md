# SQL Server Record Snapshot Extractor

## Purpose

`nav-intel snapshot-sql` reads one or more explicitly identified SQL Server rows from NAV company tables and writes a combined JSON snapshot. It supports the Page/Report current record (`Rec`) and declared C/AL Record variables used by IF/CASE conditions. It is an optional, read-only data acquisition step for the existing condition snapshot evaluator.

It does not execute C/AL, invoke NAV, reproduce NAV filters/FlowFields/security filters, or prove that the row was loaded by a particular business process. A snapshot is evidence of values returned by one SQL SELECT at read time only.

## Install

Install the optional SQL Server driver dependency:

```bash
pip install -e ".[sql]"
```

A Microsoft ODBC Driver for SQL Server must also be installed.

## Connection

Set `NAV_SQL_CONNECTION_STRING` to a connection string for a dedicated SQL login with SELECT-only permissions. The client adds `ApplicationIntent=ReadOnly` when absent. This is a client intent, not a substitute for database permissions. Never use a write-capable production credential.

Example (use the actual server, database, driver and authentication available):

```text
NAV_SQL_CONNECTION_STRING=DRIVER={ODBC Driver 18 for SQL Server};SERVER=TNAV2015;DATABASE=TIPANAVDB2024_DEMO;Trusted_Connection=yes;TrustServerCertificate=yes
```

## Extract one record

```bash
nav-intel --company datascrip snapshot-sql \
  --source-file path/to/Page_50054.txt \
  --table-source path/to/Table_50013.txt \
  --sql-schema dbo \
  --sql-table "PT DATASCRIP$P2B Transaction" \
  --where "No.=P2B-000123" \
  --output reports/datascrip/snapshots/Page_50054.json
```

The SQL table name, schema and unique WHERE values are explicit because NAV company prefixes and physical names vary. When `--field` is omitted, the command discovers current-record fields referenced by IF/CASE predicates and selects those fields automatically. Repeat `--field` to override the discovered field list. The command validates selected and filter fields against Table TXT metadata, quotes SQL identifiers (including NAV names such as `No.`), and binds WHERE values as parameters. Exactly one returned row is required; zero or multiple rows are errors.

WHERE values are strings in this first version, suitable for NAV Code/Text keys. Numeric/date typed filters and multi-table snapshots are not yet supported. SQL Decimal values are converted to JSON numbers (integral values to integers and fractional values to floats); be aware of floating-point precision for high-precision amounts. Date/time values are serialized with ISO 8601 formatting.

## Safety and interpretation

- The generated data query is a single SELECT; no arbitrary SQL input is accepted.
- At least one WHERE filter is mandatory and must identify exactly one row.
- Use a database login independently restricted to SELECT. `ApplicationIntent=ReadOnly` alone does not enforce permissions.
- Snapshot values are emitted under `Rec`, matching Page/Report current-record evaluation.
- `_snapshot_metadata.runtime_evaluated` is always false.
- This adapter does not infer physical company table names, primary keys, NAV security filters, FlowField values, or related Record variables.

## Extract multiple explicit Record variables

The extractor also discovers qualified fields used by IF/CASE conditions, for declared C/AL Record variables. Supply the Table TXT files for the SourceTable and every referenced Record table using repeatable `--table-source`. Each explicit Record variable needs an exact physical SQL table mapping and at least one unique filter. The selected fields are discovered from source conditions.

Example (illustrative physical names and keys; replace them with the real NAV company table names and unique record keys):

```bash
nav-intel --company datascrip snapshot-sql \
  --source-file path/to/Page_50054.txt \
  --table-source path/to/Table_50013.txt \
  --table-source path/to/Table_18.txt \
  --sql-table "PT DATASCRIP$P2B Transaction" \
  --where "No.=P2B-000123" \
  --record-sql-table "Customer=PT DATASCRIP$Customer" \
  --record-where "Customer.No.=C-001" \
  --output reports/datascrip/snapshots/Page_50054.json
```

Use one `--record-sql-table VARIABLE=PHYSICAL_TABLE` and one or more `--record-where VARIABLE.FIELD=VALUE` arguments per explicit Record variable. The variable must be declared as `Record <TableID>` and referenced in a supported IF/CASE condition. A missing mapping, missing filter, or unknown Table metadata is an error; the extractor does not guess which related record a variable should point to. Multiple filters for a variable are combined with AND, and each query must return exactly one row. The resulting JSON contains one object per variable (for example `Rec` and `Customer`) plus per-record extraction metadata.

The evaluator already resolves qualified expressions such as `Customer.Blocked` against the matching snapshot key. Missing records or fields remain indeterminate. This feature reads explicitly selected rows only; it does not infer NAV relation keys, FlowFilters, filters accumulated by C/AL `SETRANGE`/`SETFILTER`, or the runtime state of a Record variable.


## Derive related-record lookup keys from a source snapshot

Condition analysis now exposes `field_to_field_lineage` for direct, statically proven Record filters. A planning API, `build_lookup_where_from_snapshot(lookup, snapshot)`, converts those links into target WHERE values only when the source Record snapshot contains every required non-null field.

For example, if the source snapshot contains `SalesHeader["Sell-to Customer No."] = "C-001"` and source code explicitly applies `Customer.SETRANGE("No.", SalesHeader."Sell-to Customer No.")`, the planner returns `{"No.": "C-001"}` for a subsequent Customer SELECT. Missing source records/fields and conflicting values return a non-ready status and an empty WHERE map. It never falls back to guessed keys.

This planner does not execute SQL itself. The caller must still provide the target variable's physical SQL table mapping, validate target field names against Table metadata, parameterize the SELECT, and require exactly one row. A ready plan means only that source-derived WHERE values are available; it does not mean the target record exists or that NAV's lookup succeeded.


## Automatic related-Record lookup lineage

When a filter on one Record uses a field from another declared Record, the
extractor now discovers that source field and can derive the target lookup's
SQL WHERE value from an already extracted source snapshot.

For example:

```al
SalesHeader : Record 36;
Customer : Record 18;

Customer.SETRANGE("No.", SalesHeader."Sell-to Customer No.");
IF Customer.FINDFIRST THEN
  IF Customer.Blocked THEN
    ERROR('Customer is blocked');
```

The extractor includes `SalesHeader."Sell-to Customer No."` in the required
source snapshot fields even though it is not itself an IF/CASE condition field.
Provide the physical SQL table mapping for both Records and a unique seed
filter for the source Record:

```powershell
nav-intel snapshot-sql --source-file Page_50054.txt --table-source Table_18.txt --table-source Table_36.txt --table-source Table_50063.txt --sql-table "PT DATASCRIP$SourceTableName" --where "Primary Key=..." --record-sql-table "SalesHeader=PT DATASCRIP$Sales Header" --record-where "SalesHeader.No.=..." --record-sql-table "Customer=PT DATASCRIP$Customer" --output snapshot.json
```

If the source Record is the Page/Report current record, its `Rec` snapshot is
the seed instead; omit the explicit mapping and WHERE for that Record. The
Customer lookup WHERE can then be derived from the source field value. For
explicit Record seeds, `--record-where` remains available and is required
when no earlier snapshot proves the lookup value.

Automatic derivation is deliberately narrow: it accepts only direct
`SETRANGE(Field, OtherRecord.Field)` or the exact
`SETFILTER(Field, '%1', OtherRecord.Field)` form, including supported simple
assignment aliases. It does not infer relationships from matching field names,
TableRelation metadata, SQL schema, arbitrary expressions, or ambiguous
branch paths. Every SQL lookup still uses parameterized SELECT and must return
exactly one row. A missing source record/value or conflicting lookup paths
stop extraction rather than being treated as false or guessed. This remains
static source lineage plus database snapshot evidence, not proof that NAV
executed the lookup.


## Chained related-Record lookups

The extractor can resolve a chain when each hop has explicit source-field evidence and the preceding Record has already been snapshotted. For example:

```al
IF Customer.GET(SalesHeader."Sell-to Customer No.") THEN
  IF Customer.Blocked THEN
    ERROR('Customer is blocked');

Contact.SETRANGE("No.", Customer."Primary Contact No.");
IF Contact.FINDFIRST THEN
  IF Contact.Blocked THEN
    ERROR('Contact is blocked');
```

For this chain, seed the source `SalesHeader` snapshot with a unique `--where` filter and provide physical SQL table mappings for `Customer` and `Contact`. The extractor first reads the seed, then derives the Customer primary-key WHERE from the SalesHeader field, and finally derives the Contact WHERE from the Customer field. It repeats pending lookups until all discoverable records have been read or no further lookup can be resolved.

Every hop still requires a declared Record variable, supplied Table metadata, a physical SQL table mapping, and a source expression that can be proven statically. Composite GET keys must match the declared primary-key field order exactly. A missing source value, unresolved chain, conflicting lookup path, or missing mapping stops extraction; provide an explicit `--record-where` only when the record is intentionally a separately seeded input or the source relationship cannot be proven.

This is chained SELECT snapshot acquisition, not execution of C/AL. A successful SQL row read does not prove that NAV called GET/FINDFIRST, that the target lookup succeeded in the NAV session, or that either IF branch executed.
