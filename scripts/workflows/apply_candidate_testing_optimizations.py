"""Apply experimental candidate-only runtime changes after fingerprint checks."""
from pathlib import Path
import re

root = Path("src/nav_ai/analysis")

def replace_once(text, old, new):
    if text.count(old) != 1:
        raise RuntimeError(f"Unexpected patch anchor: {old[:100]}")
    return text.replace(old, new, 1)

def patch(name, transform):
    path = root / name
    text = transform(path.read_text())
    compile(text, str(path), "exec")
    path.write_text(text)

def json_writers(text):
    text = replace_once(text, "import json\n", "import json\nimport orjson\n")
    # Keep stdlib semantics for unsupported native values; no changes to digest writers.
    helper = """
def _candidate_json_bytes(value, *, default=None, newline=True):
    try:
        return orjson.dumps(value, default=default, option=orjson.OPT_NON_STR_KEYS | (orjson.OPT_APPEND_NEWLINE if newline else 0))
    except (TypeError, OverflowError):
        return (json.dumps(value, ensure_ascii=False, separators=(",", ":"), default=default) + ("\\n" if newline else "")).encode("utf-8")

"""
    # Insert after imports, immediately before first top-level function.
    pos = re.search(r"(?m)^def ", text).start()
    text = text[:pos] + helper + text[pos:]
    pattern = r'\.write_text\(\s*json\.dumps\(([^\n]+?), ensure_ascii=False, indent=2(, default=str)?\)\s*(\+ "\\n")?\s*,\s*encoding="utf-8"\s*,?\s*\)'
    def convert(match):
        value, default, newline = match.groups()
        return ".write_bytes(_candidate_json_bytes(" + value + (", default=str" if default else "") + ("" if newline else ", newline=False") + "))"
    text, count = re.subn(pattern, convert, text)
    if not count:
        raise RuntimeError("No JSON writers patched")
    print("JSON writers patched:", count)
    return text

def inventory(text):
    text = json_writers(text)
    return replace_once(text, 'candidate_checkpoint = json.loads(\n                        checkpoint_path.read_text(encoding="utf-8")\n                    )', 'candidate_checkpoint = orjson.loads(checkpoint_path.read_bytes())')

def discovery(text):
    # Condition results are complete at this point. Share the fresh result with
    # the checkpoint until serialization, but retain isolation from prior input.
    text = replace_once(text, 'condition_cache[node] = {"key": condition_key, "result": deepcopy(item["condition_analysis"])}', 'condition_cache[node] = {"key": condition_key, "result": item["condition_analysis"]}')
    # Avoid hashing the same immutable source text/path repeatedly.
    text = replace_once(text, '    local_cache = {}\n', '    local_cache = {}\n    source_parse_keys = {}\n')
    old = '''        key = hashlib.sha256(json.dumps(
            [checkpoint_identity, kind, inputs], ensure_ascii=False, default=str
        ).encode("utf-8")).hexdigest()'''
    new = '''        immutable_key = tuple(inputs) if kind == "source_parse" and all(type(v) is str for v in inputs) else None
        key = source_parse_keys.get(immutable_key) if immutable_key is not None else None
        if key is None:
            key = hashlib.sha256(json.dumps(
                [checkpoint_identity, kind, inputs], ensure_ascii=False, default=str
            ).encode("utf-8")).hexdigest()
            if immutable_key is not None:
                source_parse_keys[immutable_key] = key'''
    text = replace_once(text, old, new)
    # Measure the previously uninstrumented phase without cProfile overhead.
    text = replace_once(text, '    prior_conditions = (checkpoint or {}).get("condition_cache", {}) if cache_version_valid else {}', '    condition_phase_started = time.monotonic()\n    prior_conditions = (checkpoint or {}).get("condition_cache", {}) if cache_version_valid else {}')
    text = replace_once(text, '    traversal_checkpoint["analysis_cache_version"] = 2', '    trace_log(f"PHASE COMPLETE: condition analysis; elapsed={time.monotonic()-condition_phase_started:.2f}s")\n    checkpoint_phase_started = time.monotonic()\n    traversal_checkpoint["analysis_cache_version"] = 2')
    text = replace_once(text, '    business_flow: list[dict[str, Any]] = []', '    trace_log(f"PHASE COMPLETE: checkpoint cache validation; elapsed={time.monotonic()-checkpoint_phase_started:.2f}s")\n    business_flow: list[dict[str, Any]] = []')
    # Source descriptors and table metadata are read-only during these callbacks.
    # Cache their encoded bytes by identity, retaining the object to prevent id reuse.
    text = replace_once(text, '    source_parse_keys = {}\n', '''    source_parse_keys = {}
    memo_fragments = {}
    def memo_fragment(value):
        identity = id(value)
        if identity not in memo_fragments:
            memo_fragments[identity] = (value, json.dumps(value, ensure_ascii=False, default=str).encode("utf-8"))
        return memo_fragments[identity][1]
''')
    old = '''            key = hashlib.sha256(json.dumps(
                [checkpoint_identity, kind, inputs], ensure_ascii=False, default=str
            ).encode("utf-8")).hexdigest()'''
    new = '''            if kind in ("direct_binding", "var_local", "filter_local"):
                stable_indices = {"direct_binding": (0, 1), "var_local": (0,), "filter_local": (2,)}[kind]
                digest = hashlib.sha256()
                digest.update(json.dumps([checkpoint_identity, kind], ensure_ascii=False, default=str).encode("utf-8")[:-1])
                digest.update(b", [")
                for index, value in enumerate(inputs):
                    if index:
                        digest.update(b", ")
                    digest.update(memo_fragment(value) if index in stable_indices else json.dumps(value, ensure_ascii=False, default=str).encode("utf-8"))
                digest.update(b"]]")
                key = digest.hexdigest()
            else:
                key = hashlib.sha256(json.dumps(
                    [checkpoint_identity, kind, inputs], ensure_ascii=False, default=str
                ).encode("utf-8")).hexdigest()'''
    text = replace_once(text, old, new)
    text = replace_once(text, '    filter_interprocedural_analysis = analyze_trace_filter_edges(', '    filter_phase_started = time.monotonic()\n    filter_interprocedural_analysis = analyze_trace_filter_edges(')
    text = replace_once(text, '    filter_effects_by_procedure: dict[str, dict[int, list[dict[str, Any]]]] = {}', '    trace_log(f"PHASE COMPLETE: interprocedural record filters; elapsed={time.monotonic()-filter_phase_started:.2f}s")\n    filter_effects_by_procedure: dict[str, dict[int, list[dict[str, Any]]]] = {}')
    # Reuse exact stdlib JSON fragments for stable object and table context.
    # The resulting SHA256 input is byte-identical to the original list encoding.
    text = replace_once(text, '    condition_cache = {}\n', '''    condition_cache = {}
    condition_source_fragments = {}
    def condition_fragment(value):
        return json.dumps(value, ensure_ascii=False, default=str).encode("utf-8")
    condition_table_fragment = condition_fragment(tables)
    condition_status_fragment = condition_fragment(table_source_status)
    condition_identity_fragment = condition_fragment(checkpoint_identity)
''')
    old = '''            condition_key = hashlib.sha256(json.dumps(
                [checkpoint_identity, node, source, tables, table_source_status,
                 call_effects_by_procedure.get(node, {}),
                 filter_effects_by_procedure.get(node, {})],
                ensure_ascii=False, default=str,
            ).encode("utf-8")).hexdigest()'''
    new = '''            if key not in condition_source_fragments:
                condition_source_fragments[key] = condition_fragment(source)
            digest = hashlib.sha256()
            digest.update(b"[")
            for index, fragment in enumerate((
                condition_identity_fragment, condition_fragment(node),
                condition_source_fragments[key], condition_table_fragment,
                condition_status_fragment, condition_fragment(call_effects_by_procedure.get(node, {})),
                condition_fragment(filter_effects_by_procedure.get(node, {})),
            )):
                if index:
                    digest.update(b", ")
                digest.update(fragment)
            digest.update(b"]")
            condition_key = digest.hexdigest()'''
    text = replace_once(text, old, new)
    # Reuse parsed source from the earlier table dependency discovery pass.
    text = replace_once(text, '''                    parsed_object_cache[key] = parse_nav_text(
                        source["raw_block"], source["source_path"]
                    )''', '''                    compute = lambda: parse_nav_text(source["raw_block"], source["source_path"])
                    parsed_object_cache[key] = memoize_local("source_parse", [source["raw_block"], source["source_path"]], compute) if checkpoint_identity else compute()''')
    # Reuse immutable per-object procedure metadata across all condition tasks.
    # The parallel testing patch serializes initial parse-cache insertion using
    # parsed_lock; each parsed tree then remains read-only.
    text = replace_once(text, '    parsed_object_cache: dict[str, dict[str, Any]] = {}', '''    parsed_object_cache: dict[str, dict[str, Any]] = {}
    condition_procedure_indices = {}
    condition_global_variable_sources = {}
    condition_default_table_ids = {}''')
    text = replace_once(text, '''                proc_matches = [
                    proc for proc in parsed_object["procedures"]
                    if proc["name"].casefold() == row["name"].casefold()
                ]''', '''                with parsed_lock:
                    if key not in condition_procedure_indices:
                        lookup = {}
                        for proc in parsed_object["procedures"]:
                            lookup.setdefault(proc["name"].casefold(), []).append(proc)
                        condition_procedure_indices[key] = lookup
                        condition_global_variable_sources[key] = "\\n".join(
                            variable["raw"] for variable in parsed_object["variables"]
                        )
                        condition_default_table_ids[key] = parse_source_table_id(source["raw_block"])
                    proc_matches = condition_procedure_indices[key].get(row["name"].casefold(), [])''')
    text = replace_once(text, '''                variable_source = "\\n".join(
                    variable["raw"] for variable in parsed_object["variables"]
                ) + "\\n" + selected_proc["raw"]''', '''                variable_source = condition_global_variable_sources[key] + "\\n" + selected_proc["raw"]''')
    text = replace_once(text, '                default_table_id = parse_source_table_id(source["raw_block"])', '                default_table_id = condition_default_table_ids[key]')
    # Batch procedure metadata lookup instead of one SQLite query per node.
    text = replace_once(text, '''    for node, depth in sorted(depth_by_node.items(), key=lambda item: (item[1], item[0].casefold())):
        row = graph.execute(
            "SELECT node,object_node,name,line,is_local,origin FROM procedures WHERE node=?",
            (node,),
        ).fetchone()''', '''    procedure_rows = {}
    node_ids = list(depth_by_node)
    for start in range(0, len(node_ids), 500):
        batch = node_ids[start:start + 500]
        placeholders = ",".join("?" for _ in batch)
        procedure_rows.update((row["node"], row) for row in graph.execute(
            f"SELECT node,object_node,name,line,is_local,origin FROM procedures WHERE node IN ({placeholders})", batch
        ))
    for node, depth in sorted(depth_by_node.items(), key=lambda item: (item[1], item[0].casefold())):
        row = procedure_rows.get(node)''')
    # Validate shared subtrees once, retaining references for identity safety.
    text = replace_once(text, '    traversal_checkpoint["analysis_cache_version"] = 2', '''    safe_cache = {}
    def cached_json_safe(value):
        identity = id(value)
        if identity not in safe_cache:
            safe_cache[identity] = (value, _json_cache_safe(value))
        return safe_cache[identity][1]
    traversal_checkpoint["analysis_cache_version"] = 2''')
    text = text.replace('if _json_cache_safe(v)}', 'if cached_json_safe(v)}')
    return text

def filters(text):
    # Cache pure mapping for each edge and unchanged callee summary across rounds.
    text = replace_once(text, '    def map_summary(edge:', '    def compute_map_summary(edge:')
    text = replace_once(text, '    propagated_hops = 0', '''    mapped_cache = {}
    def map_summary(edge, summary):
        key = (id(edge), id(summary))
        if key not in mapped_cache:
            mapped_cache[key] = (edge, summary, compute_map_summary(edge, summary))
        # Consumers may mutate propagated effects; keep the cached mapping isolated.
        return deepcopy(mapped_cache[key][2])

    propagated_hops = 0''')
    return text

def var_mutations(text):
    # VAR seed/compose repeatedly selects a procedure from the same immutable
    # parsed NAV object. Accept a prebuilt lookup while preserving duplicate
    # procedure detection and the original fallback for other callers.
    return replace_once(text, '''    matches = [p for p in parsed.get("procedures", [])
               if p["name"].casefold() == procedure_name.casefold()]''', '''    index = parsed.get("_candidate_procedure_index")
    matches = (index.get(procedure_name.casefold(), [])
               if index is not None else
               [p for p in parsed.get("procedures", [])
                if p["name"].casefold() == procedure_name.casefold()])''')


patch("trace_filters.py", filters)
patch("business_docs.py", json_writers)
patch("business_inventory.py", inventory)
patch("source_discovery.py", discovery)
patch("var_mutation.py", var_mutations)
