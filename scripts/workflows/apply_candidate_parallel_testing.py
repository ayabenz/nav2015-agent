"""Testing-only bounded parallelism for independent NAV procedure analyses.

Ordered executor.map preserves published procedure and edge ordering. Shared source
descriptors are immutable; SQLite lookup is completed on the caller thread.
No large process pools or per-procedure threads are created.
"""
from pathlib import Path
import re
import textwrap

root=Path("src/nav_ai/analysis")
def once(text,old,new):
    if text.count(old)!=1:
        raise RuntimeError(f"Parallel patch anchor count={text.count(old)}: {old[:120]!r}")
    return text.replace(old,new,1)
def segment(text,begin,end,replacement):
    assert text.count(begin)==1,(begin,text.count(begin))
    start=text.index(begin)
    stop=text.index(end,start)
    return text[:start]+replacement+text[stop:]
def patch(name,fn):
    path=root/name
    text=fn(path.read_text())
    try:
        compile(text,str(path),"exec")
    except SyntaxError as exc:
        lines=text.splitlines()
        for index in range(max(0,exc.lineno-13),min(len(lines),exc.lineno+12)):
            print(f"PATCH DEBUG {name}:{index+1}: {lines[index]}",flush=True)
        raise
    path.write_text(text)

def filters(text):
    text=once(text,'    summaries: dict[str, dict[str, Any]] = {}\n    for node, context in contexts.items():\n','''    from concurrent.futures import ThreadPoolExecutor
    summaries: dict[str, dict[str, Any]] = {}
    def local_filter(entry):
        node, context = entry
        if not context.get("tree"):
            return node, None
        compute = lambda: analyze_record_filter_paths(
            context["tree"]["nodes"], context["variables"], tables,
            context["source"]["source_path"],
        )
        summary = memoize(
            "filter_local", [context["tree"], context["variables"], tables,
                             context["source"]["source_path"]], compute
        ) if memoize else compute()
        from .record_lookup_lineage import annotate_record_lookup_lineage
        annotate_record_lookup_lineage(summary, context["variables"])
        return node, summary

    with ThreadPoolExecutor(max_workers=2) as workers:
        for node, summary in workers.map(local_filter, list(contexts.items())):
            if summary is not None:
                summaries[node] = summary

    # ORIGINAL_SERIAL_FILTER_LOOP_REMOVED
''')
    text=segment(text,'    # ORIGINAL_SERIAL_FILTER_LOOP_REMOVED\n','    def compute_map_summary(', '')
    begin='''        for node, call_effects in effects_by_caller.items():
            context = contexts.get(node, {})
            if not context.get("tree"):
                continue
            updated[node] = analyze_record_filter_paths(
                context["tree"]["nodes"], context["variables"], tables,
                context["source"]["source_path"], call_effects=call_effects,
            )
            from .record_lookup_lineage import annotate_record_lookup_lineage
            annotate_record_lookup_lineage(updated[node], context["variables"])
'''
    new='''        def propagated_filter(entry):
            node, call_effects = entry
            context = contexts.get(node, {})
            if not context.get("tree"):
                return node, None
            summary = analyze_record_filter_paths(
                context["tree"]["nodes"], context["variables"], tables,
                context["source"]["source_path"], call_effects=call_effects,
            )
            from .record_lookup_lineage import annotate_record_lookup_lineage
            annotate_record_lookup_lineage(summary, context["variables"])
            return node, summary
        with ThreadPoolExecutor(max_workers=2) as workers:
            for node, summary in workers.map(propagated_filter, list(effects_by_caller.items())):
                if summary is not None:
                    updated[node] = summary
'''
    text=once(text,begin,new)
    return text

def interprocedural(text):
    text=once(text,'from copy import deepcopy\n','from copy import deepcopy\nfrom concurrent.futures import ThreadPoolExecutor\nfrom threading import local\n')
    # Build the procedure-name index exactly once per parsed source. VAR
    # summaries reuse it across seed and composition rounds, retaining all
    # duplicate-name candidates for the existing strict uniqueness check.
    text=once(text, '''            parsed_source_cache[key] = _object(source['raw_block'], source['source_path'])''', '''            parsed_source_cache[key] = _object(source['raw_block'], source['source_path'])
            parsed = parsed_source_cache[key][0]
            lookup = {}
            for procedure in parsed.get("procedures", []):
                lookup.setdefault(procedure["name"].casefold(), []).append(procedure)
            parsed["_candidate_procedure_index"] = lookup''')

    begin='    for edge_index, edge in enumerate(edges, 1):\n'
    end='    report(f"INTERPROC CALL EDGE BINDING COMPLETE:'
    assert text.count(begin)==1 and text.count(end)==1
    body=text[text.index(begin)+len(begin):text.index(end,text.index(begin))]
    body=body.replace('                edge_info.append(item)\n','')
    body=body.replace('        edge_info.append(item)\n','')
    body=body.replace('                continue\n','                return item\n',1)
    body=body.replace('_parsed_cache=parsed_source_cache,\n                    _calls_cache=parsed_call_cache,','_parsed_cache=worker_parsed,\n                    _calls_cache=worker_calls,')
    body=body.replace('        report(\n            f"INTERPROC CALL EDGE COMPLETE:', '        report(\n            f"INTERPROC CALL EDGE COMPLETE:')
    # Keep the per-worker parser/call caches private. Pre-resolve graph nodes on
    # the caller thread to avoid racing the source and node-info dictionaries.
    prefix='''    for edge in edges:
        if "." not in edge["src"] or "." not in edge["dst"]:
            continue
        for endpoint in (edge["src"], edge["dst"]):
            if "." in endpoint:
                try:
                    source_for(endpoint)
                except (ValueError, KeyError, OSError):
                    pass
    worker_state = local()
    def analyze_edge(entry):
        edge_index, edge = entry
        if not hasattr(worker_state, "parsed"):
            worker_state.parsed = {}
            worker_state.calls = {}
        worker_parsed, worker_calls = worker_state.parsed, worker_state.calls
'''
    replacement=prefix+body+'''        return item

    with ThreadPoolExecutor(max_workers=2) as workers:
        edge_info = list(workers.map(analyze_edge, enumerate(edges, 1)))

'''
    text=segment(text,begin,end,replacement)
    # Seed VAR summaries independently, retaining deterministic ordered merge.
    start='    summaries: dict[str, dict[str, Any]] = {}\n    for seed_index, (node, info) in enumerate(node_info.items(), 1):\n'
    end='    def binding_with_summary('
    old=text[text.index(start):text.index(end,text.index(start))]
    newer='''    summaries: dict[str, dict[str, Any]] = {}
    for info in node_info.values():
        if info["source"].get("status") == "resolved":
            parsed_for(info["source"])
    def local_var(entry):
        seed_index, (node, info) = entry
        source = info["source"]
        report(f"INTERPROC VAR SUMMARY START: {seed_index}/{len(node_info)}; {node}")
        if source.get("status") != "resolved":
            return node, None
        try:
            compute = lambda: analyze_var_parameter_mutations(
                source["raw_block"], info["procedure"], source["source_path"],
                _parsed=parsed_for(source),
            )
            result = memoize("var_local", [source, info["procedure"]], compute) if memoize else compute()
        except (ValueError, KeyError, OSError) as exc:
            report(f"INTERPROC VAR SUMMARY UNAVAILABLE: {node}; {type(exc).__name__}: {exc}")
            return node, None
        report(f"INTERPROC VAR SUMMARY COMPLETE: {node}; elapsed={time.monotonic()-analysis_started:.1f}s")
        return node, result
    with ThreadPoolExecutor(max_workers=2) as workers:
        for node, result in workers.map(local_var, enumerate(node_info.items(), 1)):
            if result is not None:
                summaries[node] = result

'''
    text=once(text,old,newer)
    begin='''        for node, call_effects in effects_by_caller.items():
            info = node_info.get(node)
            if not info:
                continue
            source = info["source"]
            try:
                updated[node] = analyze_var_parameter_mutations(
                    source["raw_block"], info["procedure"], source["source_path"],
                    call_effects=call_effects, _parsed=parsed_for(source),
                )
            except (ValueError, KeyError, OSError):
                continue
'''
    new='''        def compose_var(entry):
            node, call_effects = entry
            info = node_info.get(node)
            if not info:
                return node, None
            source = info["source"]
            try:
                result = analyze_var_parameter_mutations(
                    source["raw_block"], info["procedure"], source["source_path"],
                    call_effects=call_effects, _parsed=parsed_for(source),
                )
                return node, result
            except (ValueError, KeyError, OSError):
                return node, None
        with ThreadPoolExecutor(max_workers=2) as workers:
            for node, result in workers.map(compose_var, list(effects_by_caller.items())):
                if result is not None:
                    updated[node] = result
'''
    text=once(text,begin,new)
    return text

def discovery(text):
    text=once(text,'import time\n','import time\nfrom concurrent.futures import ThreadPoolExecutor\nfrom threading import Lock\n')
    text=once(text,'    def memoize_local(kind, inputs, compute):','    memo_locks = {}\n    memo_locks_guard = Lock()\n    def memoize_local(kind, inputs, compute):')
    lock_start='        if key in local_cache:\n'
    lock_end='\n\n    wanted_objects:'
    assert text.count(lock_start)==1 and text.count(lock_end)==1
    start=text.index(lock_start)
    end=text.index(lock_end,start)
    original=text[start:end]
    text=text[:start]+'''        with memo_locks_guard:
            key_lock = memo_locks.setdefault(key, Lock())
        with key_lock:
'''+textwrap.indent(original,'    ')+text[end:]

    begin='        condition_key = None\n'
    end='        procedures.append(item)\n'
    assert text.count(begin)==1 and text.count(end)==1
    body=text[text.index(begin):text.index(end,text.index(begin))]
    # Remove longer-indented lines first. Otherwise substring replacement
    # leaves four leading spaces and misindents the following except clause.
    body=body.replace('                condition_analysis_count += 1\n','')
    body=body.replace('            condition_analysis_count += 1\n','')
    body=body.replace('            condition_cache_hits += 1\n','')
    body=body.replace('        if condition_key and item.get("condition_analysis", {}).get("status") == "analyzed":\n            condition_cache[node] = {"key": condition_key, "result": item["condition_analysis"]}\n','')
    # Keep parsed-object cache protected while parsing; all other per-procedure
    # mutations stay local to an individual item.
    old='''                if key not in parsed_object_cache:
                    compute = lambda: parse_nav_text(source["raw_block"], source["source_path"])
                    parsed_object_cache[key] = memoize_local("source_parse", [source["raw_block"], source["source_path"]], compute) if checkpoint_identity else compute()
                parsed_object = parsed_object_cache[key]'''
    new='''                with parsed_lock:
                    if key not in parsed_object_cache:
                        compute = lambda: parse_nav_text(source["raw_block"], source["source_path"])
                        parsed_object_cache[key] = memoize_local("source_parse", [source["raw_block"], source["source_path"]], compute) if checkpoint_identity else compute()
                    parsed_object = parsed_object_cache[key]'''
    if old not in body:raise RuntimeError("parsed cache anchor not found")
    body=body.replace(old,new)
    prefix='''        condition_tasks.append((item, row, source, proc_info, key, object_type, object_id, node))
'''
    text=segment(text,begin,end,prefix)
    text=once(text,'        procedures.append(item)\n','')
    text=once(text,'    parsed_object_cache: dict[str, dict[str, Any]] = {}\n','''    parsed_object_cache: dict[str, dict[str, Any]] = {}
    parsed_lock = Lock()
    condition_tasks = []
''')
    # Stop the former loop before sequential cache/report processing.
    marker='    trace_log(f"PHASE COMPLETE: condition analysis;'
    text=once(text,marker,'''    def analyze_condition_task(task):
        item, row, source, proc_info, key, object_type, object_id, node = task
'''+body+'''        return item, condition_key, cached_condition is not None

    # Bounded threads share immutable source text but never the mutable analysis
    # tree. map() merges in the original BFS order for artifact determinism.
    with ThreadPoolExecutor(max_workers=2) as workers:
        for item, condition_key, cache_hit in workers.map(analyze_condition_task, condition_tasks):
            if cache_hit:
                condition_cache_hits += 1
            if item.get("condition_analysis", {}).get("status") == "analyzed":
                condition_analysis_count += 1
                if condition_key:
                    condition_cache[item["node"]] = {"key": condition_key, "result": item["condition_analysis"]}
            procedures.append(item)
    trace_log(f"CONDITION TASKS: {len(condition_tasks)}; worker_threads=2")
'''+marker)
    return text

patch("trace_filters.py",filters)
patch("trace_interprocedural.py",interprocedural)
patch("source_discovery.py",discovery)
