"""Read-only SQL Server extraction of a single NAV Record snapshot."""
from __future__ import annotations
import os, re
from typing import Any
_IDENTIFIER = re.compile(r"^[A-Za-z_][A-Za-z0-9_ $-]*$")
def _quote_identifier(value: str) -> str:
    if not isinstance(value, str) or not _IDENTIFIER.fullmatch(value):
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
