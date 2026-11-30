"""Read-only SQL Server extraction of a single NAV Record snapshot."""
from __future__ import annotations
import os, re
from decimal import Decimal
from typing import Any
from .control_flow import analyze_control_flow
from .parser import parse_nav_text, split_objects
from .semantic_conditions import enrich_control_flow, parse_record_variables, parse_source_table_id
def _quote_identifier(value: str) -> str:
    # Bracket quoting supports NAV names such as "No." and
    # "Gen. Bus. Posting Group"; escape closing brackets and reject controls.
    if not isinstance(value, str) or not value or any(ord(char) < 32 for char in value):
        raise ValueError(f"Unsafe SQL identifier: {value!r}")
    return "[" + value.replace("]", "]]") + "]"
def _metadata_fields(table: dict[str, Any]) -> dict[str, str]:
    return {str(f.get("name","")).casefold(): str(f.get("name","")).strip()
            for f in table.get("fields", {}).values() if str(f.get("name","")).strip()}
def build_select_query(schema: str, sql_table: str, table_metadata: dict[str, Any],
                       field_names: list[str], where: dict[str, Any]) -> tuple[str,list[Any],list[str]]:
    if not field_names: raise ValueError("At least one --field is required")
    known=_metadata_fields(table_metadata); selected=[]
    for requested in field_names:
        actual=known.get(str(requested).casefold())
        if actual is None: raise ValueError(f"Field not found in NAV Table metadata: {requested}")
        if actual.casefold() not in {n.casefold() for n in selected}: selected.append(actual)
    if not where: raise ValueError("At least one --where FIELD=VALUE filter is required")
    predicates=[]; parameters=[]
    for requested,value in where.items():
        actual=known.get(str(requested).casefold())
        if actual is None: raise ValueError(f"WHERE field not found in NAV Table metadata: {requested}")
        predicates.append(f"{_quote_identifier(actual)} = ?"); parameters.append(value)
    qualified=f"{_quote_identifier(schema)}.{_quote_identifier(sql_table)}"
    query=f"SELECT {', '.join(_quote_identifier(n) for n in selected)} FROM {qualified} WHERE "+" AND ".join(predicates)
    return query,parameters,selected
def extract_record_snapshot(connection: Any, schema: str, sql_table: str,
                            table_metadata: dict[str, Any], field_names: list[str],
                            where: dict[str, Any], *, record_key: str="Rec") -> dict[str, Any]:
    query,parameters,selected=build_select_query(schema,sql_table,table_metadata,field_names,where)
    cursor=connection.cursor()
    try:
        cursor.execute(query,parameters); rows=cursor.fetchmany(2)
        if not rows: raise ValueError("No SQL record matched the supplied WHERE filters")
        if len(rows)>1: raise ValueError("WHERE filters matched multiple records; add key fields to identify one record")
        normalized={}
        for index,name in enumerate(selected):
            value=rows[0][index]
            if value is None or isinstance(value,(str,int,float,bool)): normalized[name]=value
            elif isinstance(value, Decimal): normalized[name] = int(value) if value == value.to_integral_value() else float(value)
            elif hasattr(value,"isoformat"): normalized[name]=value.isoformat()
            else: raise ValueError(f"Unsupported SQL value type for {name}: {type(value).__name__}")
        return {record_key:normalized,"_snapshot_metadata":{
            "source":"sql_server_read_only_select","schema":schema,"sql_table":sql_table,
            "nav_table_id":table_metadata.get("table_id"),"nav_table_name":table_metadata.get("table_name"),
            "where_fields":list(where),"selected_fields":selected,"row_count":1,"runtime_evaluated":False}}
    finally: cursor.close()
def connect_sql_server(connection_string: str|None=None) -> Any:
    value=connection_string or os.environ.get("NAV_SQL_CONNECTION_STRING")
    if not value: raise ValueError("Set NAV_SQL_CONNECTION_STRING or pass --connection-string; use a SELECT-only SQL login")
    try: import pyodbc
    except ImportError as exc: raise ValueError("SQL extraction requires pyodbc. Install: pip install nav2015-agent[sql]") from exc
    if "applicationintent=" not in value.casefold(): value=value.rstrip(";")+";ApplicationIntent=ReadOnly"
    connection=pyodbc.connect(value,autocommit=False,timeout=10)
    connection.execute("SET TRANSACTION ISOLATION LEVEL READ COMMITTED")
    return connection
def parse_where_arguments(items: list[str]) -> dict[str,str]:
    result={}
    for item in items:
        if "=" not in item: raise ValueError(f"Invalid --where {item!r}; expected FIELD=VALUE")
        field,value=item.split("=",1); field=field.strip()
        if not field: raise ValueError(f"Invalid --where {item!r}; field name is empty")
        if field.casefold() in {key.casefold() for key in result}: raise ValueError(f"Duplicate --where field: {field}")
        result[field]=value
    return result

def discover_condition_record_fields(
    source_text: str, source_file: str, table_metadata: dict[int, dict[str, Any]]
) -> dict[str, dict[str, Any]]:
    """Discover resolved Record.Field references used by IF/CASE conditions.

    Returns variable names with their NAV Table IDs and deduplicated field names.
    Rec is included for unqualified fields on a static SourceTable.
    """
    objects = split_objects(source_text)
    if len(objects) != 1:
        raise ValueError("Source file must contain exactly one NAV object")
    _, block = objects[0]
    parsed = parse_nav_text(block, source_file)
    default_table_id = parse_source_table_id(block)
    if default_table_id is not None and default_table_id not in table_metadata:
        raise ValueError(f"Table metadata for SourceTable {default_table_id} was not supplied")
    section = parsed.get("sections", {}).get("CODE")
    if not section:
        raise ValueError("NAV object has no CODE section to inspect")
    lines = block.splitlines()
    body_lines: list[str] = []
    depth = 0
    started = False
    for line in lines[section["line_start"]:]:
        depth += line.count("{") - line.count("}")
        if not started:
            if depth > 0:
                started = True
            continue
        if depth <= 0:
            break
        body_lines.append(line)
    if not started:
        raise ValueError("Malformed CODE section: opening brace not found")
    code = "\n".join(body_lines)
    code = re.sub(
        r"(?m)^\s*(?:LOCAL\s+)?(?:PROCEDURE\s+)?[A-Za-z_][A-Za-z0-9_ .]*"
        r"\s*\([^;\r\n]*\)\s*;?\s*$", "", code, flags=re.I
    )
    obj = parsed["object"]
    tree = analyze_control_flow(
        code, obj["type"], obj["id"], obj["name"], None, source_file,
        line_offset=section["line_start"] - 1,
    )
    variables = parse_record_variables(block)
    if default_table_id is not None:
        variables.setdefault("rec", default_table_id)
    enrich_control_flow(tree["nodes"], variables, table_metadata, default_table_id)

    # A related Record may be needed only to supply a filter value for another
    # Record lookup, not because it appears directly in an IF/CASE predicate.
    # Reuse the existing path-sensitive filter and assignment analyzers so
    # discovery and the later explanation share the same evidence rules.
    from .assignment_flow import analyze_assignment_flow
    from .filter_value_resolution import enrich_record_filter_values
    from .record_filters import analyze_record_filter_paths
    from .record_lookup_lineage import annotate_record_lookup_lineage

    assignment_flow = analyze_assignment_flow(tree["nodes"], source_file)
    filter_flow = analyze_record_filter_paths(
        tree["nodes"], variables, table_metadata, source_file
    )
    enrich_record_filter_values(filter_flow, assignment_flow)
    annotate_record_lookup_lineage(filter_flow, variables)

    # Defensive source-level fallback: preserve direct field-to-field filter
    # references even when the control-flow statement parser cannot attach
    # argument provenance to the lookup node (for example nested IF predicates).
    # Both Record declarations and both Table fields must resolve from metadata.
    direct_filter = re.compile(
        r'(?P<target>[A-Za-z_][A-Za-z0-9_@]*)\s*\.\s*'
        r'(?P<method>SETRANGE|SETFILTER)\s*\(\s*'
        r'(?P<target_field>"(?:[^"]|"")*"|[A-Za-z_][A-Za-z0-9_ ]*)\s*,\s*'
        r"(?:(?P<placeholder>'%1'|\"%1\")\s*,\s*)?"
        r'(?P<source>[A-Za-z_][A-Za-z0-9_@]*\s*\.\s*'
        r'"(?:[^"]|"")*"|[A-Za-z_][A-Za-z0-9_@]*\s*\.\s*[A-Za-z_][A-Za-z0-9_ ]*)',
        re.I,
    )
    source_links: dict[str, list[dict[str, Any]]] = {}
    for match in direct_filter.finditer(block):
        target = match.group("target")
        source_ref = re.fullmatch(
            r'(?P<variable>[A-Za-z_][A-Za-z0-9_@]*)\s*\.\s*'
            r'(?P<field>"(?:[^"]|"")*"|[A-Za-z_][A-Za-z0-9_ ]*)',
            match.group("source").strip(),
        )
        if not source_ref:
            continue
        target_key = target.casefold()
        source_variable = source_ref.group("variable")
        source_key = source_variable.casefold()
        target_table_id = variables.get(target_key)
        source_table_id = variables.get(source_key)
        if (target_table_id not in table_metadata or
                source_table_id not in table_metadata or target_key == source_key):
            continue
        def unquote_field(value: str) -> str:
            if value.startswith('"') and value.endswith('"'):
                return value[1:-1].replace('""', '"')
            return value
        target_field = unquote_field(match.group("target_field")).strip()
        source_field = unquote_field(source_ref.group("field")).strip()
        target_fields = _metadata_fields(table_metadata[target_table_id])
        source_fields = _metadata_fields(table_metadata[source_table_id])
        if target_field.casefold() not in target_fields or source_field.casefold() not in source_fields:
            continue
        filter_line = block[:match.start()].count("\n") + 1
        source_links.setdefault(target_key, []).append({
            "target_variable": target,
            "target_table_id": target_table_id,
            "target_field": target_fields[target_field.casefold()],
            "source_variable": source_variable,
            "source_table_id": source_table_id,
            "source_field": source_fields[source_field.casefold()],
            "filter_operation": match.group("method").upper(),
            "filter_line": filter_line,
            "status": "explicit_field_reference",
            "evidence": "direct_source_call_and_resolved_table_metadata",
            "runtime_evaluated": False,
        })
    # GET arguments are positional primary-key values. Resolve them only
    # when the target Table TXT declares a primary key and every argument is
    # a direct field reference on another declared Record variable.
    get_call = re.compile(
        r'(?P<target>[A-Za-z_][A-Za-z0-9_@]*)\s*\.\s*GET\s*\((?P<args>[^()]*)\)',
        re.I,
    )
    field_ref_pattern = re.compile(
        r'^(?P<variable>[A-Za-z_][A-Za-z0-9_@]*)\s*\.\s*'
        r'(?P<field>"(?:[^"]|"")*"|[A-Za-z_][A-Za-z0-9_ ]*)$'
    )
    for match in get_call.finditer(block):
        target = match.group("target")
        target_key = target.casefold()
        target_table_id = variables.get(target_key)
        if target_table_id not in table_metadata:
            continue
        keys = table_metadata[target_table_id].get("keys", [])
        primary = next(
            (key for key in keys if str(key.get("name", "")).casefold() == "primary key"),
            None,
        )
        if primary is None and len(keys) == 1:
            primary = keys[0]
        if not primary:
            continue
        key_fields = primary.get("fields", [])
        arguments = [part.strip() for part in match.group("args").split(",")]
        if not key_fields or len(arguments) != len(key_fields):
            continue
        links = []
        valid = True
        for target_field, argument in zip(key_fields, arguments):
            source_ref = field_ref_pattern.fullmatch(argument)
            if not source_ref:
                valid = False
                break
            source_variable = source_ref.group("variable")
            source_key = source_variable.casefold()
            source_table_id = variables.get(source_key)
            if source_key == target_key or source_table_id not in table_metadata:
                valid = False
                break
            source_field = source_ref.group("field").strip()
            if source_field.startswith('"') and source_field.endswith('"'):
                source_field = source_field[1:-1].replace('""', '"')
            target_fields = _metadata_fields(table_metadata[target_table_id])
            source_fields = _metadata_fields(table_metadata[source_table_id])
            if target_field.casefold() not in target_fields or source_field.casefold() not in source_fields:
                valid = False
                break
            links.append({
                "target_variable": target,
                "target_table_id": target_table_id,
                "target_field": target_fields[target_field.casefold()],
                "source_variable": source_variable,
                "source_table_id": source_table_id,
                "source_field": source_fields[source_field.casefold()],
                "filter_operation": "GET",
                "filter_line": block[:match.start()].count("\n") + 1,
                "status": "explicit_primary_key_argument",
                "evidence": "GET_argument_order_matches_table_primary_key",
                "runtime_evaluated": False,
            })
        if valid and len(links) == len(key_fields):
            source_links.setdefault(target_key, []).extend(links)

    for lookup in filter_flow.get("lookups", []):
        key = str(lookup.get("record_variable", "")).casefold()
        prior = int(lookup.get("line", 0))
        links = [
            item for item in source_links.get(key, [])
            if int(item.get("filter_line", 0)) <= prior
        ]
        if links:
            existing = lookup.setdefault("field_to_field_lineage", [])
            signatures = {
                (
                    str(item.get("target_field", "")).casefold(),
                    str(item.get("source_variable", "")).casefold(),
                    str(item.get("source_field", "")).casefold(),
                )
                for item in existing
            }
            for item in links:
                signature = (
                    item["target_field"].casefold(),
                    item["source_variable"].casefold(),
                    item["source_field"].casefold(),
                )
                if signature not in signatures:
                    existing.append(item)
                    signatures.add(signature)
            lookup["lookup_lineage_status"] = "explicit_source_fields_found"

    discovered: dict[str, dict[str, Any]] = {}

    def walk(value: Any) -> None:
        if isinstance(value, list):
            for child in value:
                walk(child)
        elif isinstance(value, dict):
            for key in ("condition_resolution", "expression_resolution"):
                resolution = value.get(key)
                if isinstance(resolution, dict):
                    for field in resolution.get("field_references", []):
                        if field.get("resolution") != "resolved":
                            continue
                        variable = str(field.get("variable", "")).strip()
                        name = str(field.get("field", "")).strip()
                        table_id = field.get("table_id")
                        if not variable or not name or table_id not in table_metadata:
                            continue
                        entry = discovered.setdefault(variable.casefold(), {
                            "variable": variable,
                            "table_id": int(table_id),
                            "table_name": table_metadata[int(table_id)]["table_name"],
                            "fields": [],
                        })
                        if entry["table_id"] != int(table_id):
                            continue
                        if name.casefold() not in {item.casefold() for item in entry["fields"]}:
                            entry["fields"].append(name)
            for child in value.values():
                if isinstance(child, (dict, list)):
                    walk(child)

    walk(tree["nodes"])

    # Add source fields as soon as the source-level filter proves the
    # Record.Field dependency. Do not require a successfully annotated lookup
    # node: a FINDFIRST used as an IF predicate may be represented differently
    # by the control-flow parser, while the SETRANGE itself remains explicit.
    lookups_by_target: dict[str, list[dict[str, Any]]] = {}
    for lookup in filter_flow.get("lookups", []):
        lookups_by_target.setdefault(
            str(lookup.get("record_variable", "")).casefold(), []
        ).append(lookup)

    for target_key, links in source_links.items():
        target_info = discovered.get(target_key)
        target_lookups = lookups_by_target.get(target_key, [])
        if target_info is not None:
            annotated = [
                lookup for lookup in target_lookups
                if lookup.get("field_to_field_lineage")
            ]
            if annotated:
                target_info.setdefault("lookup_paths", []).extend(annotated)
            else:
                # Keep the explicit source filter as a lookup-path record even
                # when CFG parsing did not emit a corresponding lookup node.
                # This is static evidence only; no lookup success is implied.
                target_info.setdefault("lookup_paths", []).append({
                    "record_variable": links[0]["target_variable"],
                    "target_table_id": links[0]["target_table_id"],
                    "field_to_field_lineage": links,
                    "lookup_lineage_status": "explicit_source_fields_found",
                    "status": "source_filter_without_resolved_lookup_node",
                    "runtime_evaluated": False,
                })
        for lineage in links:
            variable = str(lineage.get("source_variable", "")).strip()
            field_name = str(lineage.get("source_field", "")).strip()
            table_id = lineage.get("source_table_id")
            if not variable or not field_name or table_id not in table_metadata:
                continue
            entry = discovered.setdefault(variable.casefold(), {
                "variable": variable,
                "table_id": int(table_id),
                "table_name": table_metadata[int(table_id)]["table_name"],
                "fields": [],
            })
            if entry["table_id"] != int(table_id):
                continue
            if field_name.casefold() not in {item.casefold() for item in entry["fields"]}:
                entry["fields"].append(field_name)

    return {item["variable"]: item for item in discovered.values()}


def discover_source_table_fields(source_text: str, source_file: str,
                                 table_metadata: dict[str, Any]) -> list[str]:
    """Backward-compatible discovery of unqualified current-record fields."""
    table_id = parse_source_table_id(source_text)
    if table_id is None or table_id != table_metadata.get("table_id"):
        raise ValueError("SourceTable and supplied Table metadata do not match")
    discovered = discover_condition_record_fields(
        source_text, source_file, {table_id: table_metadata}
    )
    rec = next((value for key, value in discovered.items()
                if key.casefold() == "rec"), None)
    return list(rec["fields"]) if rec else []


def parse_record_sql_table_arguments(items: list[str]) -> dict[str, str]:
    """Parse repeatable Variable=physical-table mappings."""
    result: dict[str, str] = {}
    for item in items:
        if "=" not in item:
            raise ValueError(f"Invalid --record-sql-table {item!r}; expected VARIABLE=SQL_TABLE")
        variable, table = item.split("=", 1)
        variable, table = variable.strip(), table.strip()
        if not variable or not table:
            raise ValueError(f"Invalid --record-sql-table {item!r}; variable and table are required")
        key = variable.casefold()
        if key in result:
            raise ValueError(f"Duplicate --record-sql-table variable: {variable}")
        result[key] = table
    return result


def parse_record_where_arguments(items: list[str]) -> dict[str, dict[str, str]]:
    """Parse repeatable Variable.Field=VALUE filters for explicit Record variables."""
    result: dict[str, dict[str, str]] = {}
    for item in items:
        if "=" not in item:
            raise ValueError(f"Invalid --record-where {item!r}; expected VARIABLE.FIELD=VALUE")
        scoped_field, value = item.split("=", 1)
        if "." not in scoped_field:
            raise ValueError(f"Invalid --record-where {item!r}; expected VARIABLE.FIELD=VALUE")
        variable, field = scoped_field.split(".", 1)
        variable, field = variable.strip(), field.strip()
        if not variable or not field:
            raise ValueError(f"Invalid --record-where {item!r}; variable and field are required")
        bucket = result.setdefault(variable.casefold(), {})
        if field.casefold() in {name.casefold() for name in bucket}:
            raise ValueError(f"Duplicate --record-where field: {scoped_field}")
        bucket[field] = value
    return result

    )
    for match in get_call.finditer(block):
        target = match.group("target")
        target_key = target.casefold()
        target_table_id = variables.get(target_key)
        if target_table_id not in table_metadata:
            continue
        keys = table_metadata[target_table_id].get("keys", [])
        primary = next((key for key in keys if key.get("name", "").casefold() == "primary key"), None)
        if primary is None and keys:
            primary = keys[0]
        if not primary:
            continue
        key_fields = primary.get("fields", [])
        arguments = [part.strip() for part in match.group("args").split(",")]
        if not key_fields or len(arguments) != len(key_fields):
            continue
        links = []
        valid = True
        for target_field, argument in zip(key_fields, arguments):
            source_ref = field_ref_pattern.fullmatch(argument)
            if not source_ref:
                valid = False
                break
            source_variable = source_ref.group("variable")
            source_key = source_variable.casefold()
            source_table_id = variables.get(source_key)
            if source_key == target_key or source_table_id not in table_metadata:
                valid = False
                break
            source_field = source_ref.group("field").strip()
            if source_field.startswith('"') and source_field.endswith('"'):
                source_field = source_field[1:-1].replace('""', '"')
            target_fields = _metadata_fields(table_metadata[target_table_id])
            source_fields = _metadata_fields(table_metadata[source_table_id])
            if (target_field.casefold() not in target_fields or
                    source_field.casefold() not in source_fields):
                valid = False
                break
            links.append({
                "target_variable": target,
                "target_table_id": target_table_id,
                "target_field": target_fields[target_field.casefold()],
                "source_variable": source_variable,
                "source_table_id": source_table_id,
                "source_field": source_fields[source_field.casefold()],
                "filter_operation": "GET",
                "filter_line": block[:match.start()].count("\\n") + 1,
                "status": "explicit_primary_key_argument",
                "evidence": "GET_argument_order_matches_table_primary_key",
                "runtime_evaluated": False,
            })
        if valid and len(links) == len(key_fields):
            source_links.setdefault(target_key, []).extend(links)

    for lookup in filter_flow.get("lookups", []):
        key = str(lookup.get("record_variable", "")).casefold()
        prior = int(lookup.get("line", 0))
        links = [item for item in source_links.get(key, [])
                 if int(item.get("filter_line", 0)) <= prior]
        if links:
            existing = lookup.setdefault("field_to_field_lineage", [])
            signatures = {
                (str(item.get("target_field", "")).casefold(),
                 str(item.get("source_variable", "")).casefold(),
                 str(item.get("source_field", "")).casefold())
                for item in existing
            }
            for item in links:
                signature = (item["target_field"].casefold(),
                             item["source_variable"].casefold(),
                             item["source_field"].casefold())
                if signature not in signatures:
                    existing.append(item)
                    signatures.add(signature)
            lookup["lookup_lineage_status"] = "explicit_source_fields_found"

    discovered: dict[str, dict[str, Any]] = {}

    def walk(value: Any) -> None:
        if isinstance(value, list):
            for child in value:
                walk(child)
        elif isinstance(value, dict):
            for key in ("condition_resolution", "expression_resolution"):
                resolution = value.get(key)
                if isinstance(resolution, dict):
                    for field in resolution.get("field_references", []):
                        if field.get("resolution") != "resolved":
                            continue
                        variable = str(field.get("variable", "")).strip()
                        name = str(field.get("field", "")).strip()
                        table_id = field.get("table_id")
                        if not variable or not name or table_id not in table_metadata:
                            continue
                        entry = discovered.setdefault(variable.casefold(), {
                            "variable": variable,
                            "table_id": int(table_id),
                            "table_name": table_metadata[int(table_id)]["table_name"],
                            "fields": [],
                        })
                        if entry["table_id"] != int(table_id):
                            continue
                        if name.casefold() not in {item.casefold() for item in entry["fields"]}:
                            entry["fields"].append(name)
            for child in value.values():
                if isinstance(child, (dict, list)):
                    walk(child)

    walk(tree["nodes"])

    # Add source fields as soon as the source-level filter proves the
    # Record.Field dependency. Do not require a successfully annotated lookup
    # node: a FINDFIRST used as an IF predicate may be represented differently
    # by the control-flow parser, while the SETRANGE itself remains explicit.
    lookups_by_target: dict[str, list[dict[str, Any]]] = {}
    for lookup in filter_flow.get("lookups", []):
        lookups_by_target.setdefault(
            str(lookup.get("record_variable", "")).casefold(), []
        ).append(lookup)

    for target_key, links in source_links.items():
        target_info = discovered.get(target_key)
        target_lookups = lookups_by_target.get(target_key, [])
        if target_info is not None:
            annotated = [
                lookup for lookup in target_lookups
                if lookup.get("field_to_field_lineage")
            ]
            if annotated:
                target_info.setdefault("lookup_paths", []).extend(annotated)
            else:
                # Keep the explicit source filter as a lookup-path record even
                # when CFG parsing did not emit a corresponding lookup node.
                # This is static evidence only; no lookup success is implied.
                target_info.setdefault("lookup_paths", []).append({
                    "record_variable": links[0]["target_variable"],
                    "target_table_id": links[0]["target_table_id"],
                    "field_to_field_lineage": links,
                    "lookup_lineage_status": "explicit_source_fields_found",
                    "status": "source_filter_without_resolved_lookup_node",
                    "runtime_evaluated": False,
                })
        for lineage in links:
            variable = str(lineage.get("source_variable", "")).strip()
            field_name = str(lineage.get("source_field", "")).strip()
            table_id = lineage.get("source_table_id")
            if not variable or not field_name or table_id not in table_metadata:
                continue
            entry = discovered.setdefault(variable.casefold(), {
                "variable": variable,
                "table_id": int(table_id),
                "table_name": table_metadata[int(table_id)]["table_name"],
                "fields": [],
            })
            if entry["table_id"] != int(table_id):
                continue
            if field_name.casefold() not in {item.casefold() for item in entry["fields"]}:
                entry["fields"].append(field_name)

    return {item["variable"]: item for item in discovered.values()}


def discover_source_table_fields(source_text: str, source_file: str,
                                 table_metadata: dict[str, Any]) -> list[str]:
    """Backward-compatible discovery of unqualified current-record fields."""
    table_id = parse_source_table_id(source_text)
    if table_id is None or table_id != table_metadata.get("table_id"):
        raise ValueError("SourceTable and supplied Table metadata do not match")
    discovered = discover_condition_record_fields(
        source_text, source_file, {table_id: table_metadata}
    )
    rec = next((value for key, value in discovered.items()
                if key.casefold() == "rec"), None)
    return list(rec["fields"]) if rec else []


def parse_record_sql_table_arguments(items: list[str]) -> dict[str, str]:
    """Parse repeatable Variable=physical-table mappings."""
    result: dict[str, str] = {}
    for item in items:
        if "=" not in item:
            raise ValueError(f"Invalid --record-sql-table {item!r}; expected VARIABLE=SQL_TABLE")
        variable, table = item.split("=", 1)
        variable, table = variable.strip(), table.strip()
        if not variable or not table:
            raise ValueError(f"Invalid --record-sql-table {item!r}; variable and table are required")
        key = variable.casefold()
        if key in result:
            raise ValueError(f"Duplicate --record-sql-table variable: {variable}")
        result[key] = table
    return result


def parse_record_where_arguments(items: list[str]) -> dict[str, dict[str, str]]:
    """Parse repeatable Variable.Field=VALUE filters for explicit Record variables."""
    result: dict[str, dict[str, str]] = {}
    for item in items:
        if "=" not in item:
            raise ValueError(f"Invalid --record-where {item!r}; expected VARIABLE.FIELD=VALUE")
        scoped_field, value = item.split("=", 1)
        if "." not in scoped_field:
            raise ValueError(f"Invalid --record-where {item!r}; expected VARIABLE.FIELD=VALUE")
        variable, field = scoped_field.split(".", 1)
        variable, field = variable.strip(), field.strip()
        if not variable or not field:
            raise ValueError(f"Invalid --record-where {item!r}; variable and field are required")
        bucket = result.setdefault(variable.casefold(), {})
        if field.casefold() in {name.casefold() for name in bucket}:
            raise ValueError(f"Duplicate --record-where field: {scoped_field}")
        bucket[field] = value
    return result
