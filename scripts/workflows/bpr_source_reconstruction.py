"""Source-line anchored C/AL static reconstruction with bounded cross-object calls."""
import re
import zipfile
from collections import deque
PROC = re.compile(r'^\s*(?:LOCAL\s+)?PROCEDURE\s+(?:"([^"]+)"|([A-Za-z_][\w]*))(?:@\d+)?\s*\(',re.I)
ONRUN_TRIGGER = re.compile(r'^\s*OnRun\s*=\s*(?:VAR\b|BEGIN\b|$)',re.I)
OBJECT = re.compile(r'^OBJECT\s+(Table|Page|Codeunit|Report|XMLport)\s+(\d+)\b',re.I)
CALL = re.compile(r'\bCODEUNIT\s*\.\s*RUN(?:MODAL)?\s*\(\s*(?:(\d+)\b|CODEUNIT\s*::\s*("(?:[^"]|"")*"|[A-Za-z_][\w]*))\s*(?=[,;)])',re.I)
EFFECT = re.compile(r'\b(INSERT|INSERTTRUE|MODIFY|MODIFYALL|DELETE|DELETEALL|COMMIT|ERROR|TESTFIELD|VALIDATE|TRANSFERFIELDS|LOCKTABLE|CALCFIELDS|FINDSET|FIND|NEXT|SETRANGE|SETFILTER)\s*\(',re.I)
BRANCH = re.compile(r'\b(IF\b.*\bTHEN\b|CASE\b.*\bOF\b|ELSE\b|REPEAT\b|UNTIL\b|WHILE\b.*\bDO\b)',re.I)
ASSIGN = re.compile(r'(?<![<>=])\b(?:Status|Document Type|Posting Date|Quantity|Qty\. to Ship|Qty\. to Invoice)\b\s*:=',re.I)
VARIABLE_RUN = re.compile(r'\b([A-Za-z_][\w]*)\s*\.\s*RUN(?:MODAL)?\s*\(',re.I)
VARIABLE_DECL = re.compile(r'^\s*([A-Za-z_][\w]*)@\d+\s*:\s*Codeunit\s+(\d+)\s*;',re.I)
LOCALCALL = re.compile(r'(?<![\w.])([A-Za-z_][\w]*)\s*\(')
IGNORE = {"IF","ERROR","TESTFIELD","VALIDATE","INSERT","MODIFY","DELETE","COMMIT","FIND","FINDSET","SETRANGE","SETFILTER","NEXT","COPY","STRSUBSTNO","FORMAT","EVALUATE","EXIT","ROUND","ABS","CALCDATE","MESSAGE","CONFIRM","CODEUNIT"}
SEMANTIC_RULES = {
    "validation": r"\b(?:TESTFIELD|ERROR|FIELDERROR|CONFIRM)\s*\(",
    "transaction_boundary": r"\bCOMMIT\s*(?:\(|;)",
    "record_insert": r"\bINSERT(?:TRUE)?\s*\(",
    "record_update": r"\b(?:MODIFY|MODIFYALL|VALIDATE)\s*\(",
    "record_delete": r"\b(?:DELETE|DELETEALL)\s*\(",
    "state_transition": r"\b(?:Status|Document Type|Posting Date|Quantity)\b\s*:=",
    "conditional_branch": r"\b(?:IF\b.*\bTHEN\b|CASE\b.*\bOF\b|ELSE\b)",
    "ledger_reference": r"\b(?:G/L Entry|Item Ledger Entry|Value Entry|Cust\. Ledger Entry|Vendor Ledger Entry|VAT Entry)\b",
}
SEMANTIC_PATTERNS = {name: re.compile(pattern,re.I) for name,pattern in SEMANTIC_RULES.items()}
RECORD_DECL = re.compile(r'^\s*(?:"([^"]+)"|([A-Za-z_][\w]*))@\d+\s*:\s*Record\s+(\d+)\s*;',re.I)
RECORD_EFFECT = re.compile(r'(?:"([^"]+)"|([A-Za-z_][\w]*))\s*\.\s*(INSERT|MODIFY|MODIFYALL|DELETE|DELETEALL|VALIDATE|TESTFIELD)\s*\(',re.I)
def record_operations(line, declarations, implicit_table=None):
    """Resolve only explicit typed record receivers; never infer implicit Rec table."""
    found=[]
    for match in RECORD_EFFECT.finditer(line):
        variable=match.group(1) or match.group(2)
        table_id=declarations.get(variable.lower())
        if variable.lower()=="rec" and implicit_table:table_id=implicit_table
        found.append({"variable":variable,"operation":match.group(3).upper(),
                      "table":("Table "+table_id) if table_id else None,
                      "resolution":("implicit_table_rec" if variable.lower()=="rec" and implicit_table else "typed_record") if table_id else "unresolved_record_receiver"})
    return found
def conditional_structure(lines, start, end):
    """Summarize IF/CASE AST from the existing NAV analyzer, never claim runtime reachability."""
    import sys
    from pathlib import Path
    src_dir = Path(__file__).resolve().parents[2] / "src"
    if str(src_dir) not in sys.path:
        sys.path.insert(0, str(src_dir))
    from nav_ai.analysis.control_flow import analyze_control_flow
    # C/AL procedure declarations and VAR blocks are not executable statements.
    begin = next((i for i in range(start,end) if re.match(r"^\s*BEGIN\b",lines[i],re.I)),None)
    if begin is None:
        return {"if_count":0,"case_count":0,"diagnostics":["procedure_body_not_found"],"structure":"unavailable"}
    source="\n".join(lines[begin:end])
    result=analyze_control_flow(source,line_offset=begin)
    counts={"if":0,"case":0}
    branch_spans=[]
    def record_branch(body, predicate, branch_kind, decision_line):
        if not isinstance(body,dict):return
        first,last=body.get("line_start"),body.get("line_end")
        if isinstance(first,int) and isinstance(last,int):
            branch_spans.append({"decision_line":decision_line,"branch":branch_kind,
                                 "predicate":predicate[:300],"line_start":first,"line_end":last})
    def walk(value):
        if isinstance(value,dict):
            if value.get("type") in counts:counts[value["type"]]+=1
            if value.get("type")=="if":
                record_branch(value.get("true_branch"),value.get("condition",""),"if_true",value.get("line_start"))
                record_branch(value.get("false_branch"),value.get("condition",""),"if_false",value.get("line_start"))
            elif value.get("type")=="case":
                for arm in value.get("arms",[]):
                    record_branch(arm.get("body"),str(value.get("expression") or "")+" = "+(str(arm.get("labels")) if arm.get("labels") is not None else "<unknown labels>"),"case_arm",value.get("line_start"))
                record_branch(value.get("default"),value.get("expression",""),"case_else",value.get("line_start"))
            for item in value.values():walk(item)
        elif isinstance(value,list):
            for item in value:walk(item)
    walk(result["nodes"])
    return {"if_count":counts["if"],"case_count":counts["case"],
            "diagnostics":result["diagnostics"],"branch_spans":branch_spans,"structure":"static_ast"}
def extract(archive, object_ids, max_nodes=250, max_lines=1200):
    with zipfile.ZipFile(archive) as z:
        entries={n.lower():n for n in z.namelist()}
        parsed={}
        symbolic_codeunits=None
        def resolve_codeunit(symbol):
            nonlocal symbolic_codeunits
            if symbolic_codeunits is None:
                symbolic_codeunits={}
                for name in entries.values():
                    if not re.fullmatch(r"codeunit/Codeunit\d+\.txt",name,re.I):
                        continue
                    with z.open(name) as source:
                        header=source.readline().decode("utf-8-sig",errors="replace").strip()
                    match=re.fullmatch(r"OBJECT\s+Codeunit\s+(\d+)\s+(.+)",header,re.I)
                    if match:
                        symbolic_codeunits.setdefault(match.group(2).casefold(),set()).add("Codeunit "+match.group(1))
            name=symbol.strip()
            if name.startswith('"') and name.endswith('"'):
                name=name[1:-1].replace('""','"')
            targets=symbolic_codeunits.get(name.casefold(),set())
            return next(iter(targets)) if len(targets)==1 else None
        def load(oid):
            if oid in parsed:return parsed[oid]
            kind,number=oid.split()
            name=kind.lower()+"/"+kind+number+".txt"
            actual=entries.get(name.lower())
            if not actual:
                parsed[oid]=None;return None
            lines=z.read(actual).decode("utf-8-sig",errors="replace").splitlines()
            if not lines or not OBJECT.match(lines[0]):
                parsed[oid]=None;return None
            procedures={}
            variable_codeunits={}
            starts=[]
            for i,line in enumerate(lines):
                m=PROC.search(line)
                if m:starts.append((i,(m.group(1) or m.group(2))))
                elif oid.startswith("Codeunit ") and ONRUN_TRIGGER.match(line):starts.append((i,"OnRun"))
            global_end=starts[0][0] if starts else len(lines)
            variable_records={}
            global_declarations=lines[:global_end]
            # Codeunit export places OnRun in PROPERTIES before CODE global VAR.
            if oid.startswith("Codeunit "):
                code_start=next((i for i,line in enumerate(lines) if re.fullmatch(r"\s{2}CODE\s*",line,re.I)),None)
                if code_start is not None:
                    first_proc=next((i for i in range(code_start+1,len(lines)) if PROC.search(lines[i])),len(lines))
                    global_declarations=lines[code_start+1:first_proc]
            for declaration in global_declarations:
                match=VARIABLE_DECL.match(declaration)
                if match:variable_codeunits[match.group(1).lower()]=match.group(2)
                record_match=RECORD_DECL.match(declaration)
                if record_match:variable_records[(record_match.group(1) or record_match.group(2)).lower()]=record_match.group(3)
            procedures={}
            for index,(start,proc) in enumerate(starts):
                end=starts[index+1][0] if index+1<len(starts) else len(lines)
                body_start=next((i for i in range(start,end) if re.match(r"^\\s*BEGIN\\b",lines[i],re.I)),end)
                local_records={}
                local_codeunits={}
                for declaration in lines[start:body_start]:
                    codeunit_match=VARIABLE_DECL.match(declaration)
                    if codeunit_match:local_codeunits[codeunit_match.group(1).lower()]=codeunit_match.group(2)
                    match=RECORD_DECL.match(declaration)
                    if match:local_records[(match.group(1) or match.group(2)).lower()]=match.group(3)
                procedures[proc.lower()]={"name":proc,"start":start,"end":end,"local_records":local_records,"local_codeunits":local_codeunits}
            parsed[oid]={"path":actual,"lines":lines,"procedures":procedures,"variable_codeunits":variable_codeunits,"variable_records":variable_records}
            return parsed[oid]
        queue=deque((oid,None,0) for oid in object_ids)
        seen=set();nodes=[];edges=[];missing=[];truncated=False
        while queue:
            oid,proc,depth=queue.popleft()
            key=(oid,proc.lower() if proc else None)
            if key in seen:continue
            if len(seen)>=max_nodes:
                truncated=True;break
            seen.add(key)
            obj=load(oid)
            if obj is None:
                missing.append({"object":oid,"procedure":proc,"reason":"source_not_found"});continue
            if proc:
                selected=obj["procedures"].get(proc.lower())
                if selected is None:
                    missing.append({"object":oid,"procedure":proc,"reason":"procedure_not_found"});continue
                ranges=[(selected["start"],selected["end"],selected["name"])]
            else:
                ranges=[(0,min(obj["procedures"][next(iter(obj["procedures"]))]["start"] if obj["procedures"] else len(obj["lines"]),max_lines),"object_scope")]
                # Object entrypoints are included as bounded procedure scopes.
                for info in obj["procedures"].values():
                    queue.append((oid,info["name"],depth+1))
            declarations=dict(obj["variable_records"])
            codeunit_declarations=dict(obj["variable_codeunits"])
            if proc:
                declarations.update(selected["local_records"])
                codeunit_declarations.update(selected["local_codeunits"])
            implicit_table=oid.split()[1] if oid.startswith("Table ") else None
            statements=[]
            for start,end,scope in ranges:
                scan_lines=obj["lines"][start:end]
                if proc:
                    # Only executable procedure scopes: export braces outside these scopes are structural.
                    from nav_ai.analysis.semantic_diff import strip_cal_comments
                    scan_lines=strip_cal_comments("\n".join(scan_lines)).split("\n")
                for i in range(start,min(end,start+max_lines)):
                    line=scan_lines[i-start].strip()
                    if not line or line.startswith("//"):continue
                    kinds=[]
                    if EFFECT.search(line) or re.search(r"\bCOMMIT\s*;",line,re.I):kinds.append("data_or_transaction")
                    if BRANCH.search(line):kinds.append("branch")
                    if ASSIGN.search(line):kinds.append("state_assignment")
                    if CALL.search(line):kinds.append("codeunit_dispatch")
                    if kinds:
                        statements.append({"line":i+1,"scope":scope,"kinds":kinds,"semantic":[name for name,pattern in SEMANTIC_PATTERNS.items() if pattern.search(line)],"record_operations":record_operations(line,declarations,implicit_table),"text":obj["lines"][i].strip()[:400]})
                    for m in CALL.finditer(line):
                        if m.group(1):
                            target="Codeunit "+m.group(1)
                            edges.append({"from":oid,"from_procedure":scope,"line":i+1,"to":target,"resolution":"numeric"})
                            if depth<3:queue.append((target,None,depth+1))
                        else:
                            symbol=m.group(2).strip()
                            target=resolve_codeunit(symbol)
                            edges.append({"from":oid,"from_procedure":scope,"line":i+1,"to":target or symbol,"resolution":"symbolic_resolved" if target else "symbolic_unresolved"})
                            if target and depth<3:queue.append((target,None,depth+1))
                    for m in VARIABLE_RUN.finditer(line):
                        var=m.group(1)
                        target_id=codeunit_declarations.get(var.lower())
                        if target_id:
                            target="Codeunit "+target_id
                            edges.append({"from":oid,"from_procedure":scope,"line":i+1,"to":target,"resolution":"typed_variable"})
                            if depth<3:queue.append((target,None,depth+1))
                    if depth<8:
                        # Quoted identifiers and string literals are not bare local calls.
                        local_line=re.sub(r""" "(?:[^"]|"")*" | '(?:[^']|'')*' """,lambda m:" "*len(m.group()),line,flags=re.X)
                        for m in LOCALCALL.finditer(local_line):
                            name=m.group(1)
                            if name.upper() not in IGNORE and name.lower() in obj["procedures"] and (not proc or name.lower()!=proc.lower()):
                                edges.append({"from":oid,"from_procedure":scope,"line":i+1,"to":oid+"."+name,"resolution":"local"})
                                queue.append((oid,name,depth+1))
            # Adjacent source observations are ordered by line, never inferred as CFG edges.
            # Scope-local only: do not imply that a branch or procedure call was executed.
            for earlier,later in zip(statements,statements[1:]):
                if earlier["scope"]!=later["scope"]:continue
                edges.append({"from":oid,"from_procedure":scope,"line":earlier["line"],
                              "to":oid+":"+str(later["line"]),"resolution":"source_order_only"})
            control_flow=conditional_structure(obj["lines"],ranges[0][0],ranges[0][1]) if proc else None
            if control_flow and control_flow.get("branch_spans"):
                for statement in statements:
                    candidates=[span for span in control_flow["branch_spans"]
                                if span["line_start"]<=statement["line"]<=span["line_end"]]
                    if candidates:
                        statement["branch_context"]=min(candidates,key=lambda span:span["line_end"]-span["line_start"])
            # A callsite is associated with a branch only when a single enclosing
            # source span applies. Multiple spans on one line are ambiguous.
            if control_flow:
                for edge in edges:
                    if edge["from"]!=oid or edge["from_procedure"]!=scope or edge["resolution"]=="source_order_only":
                        continue
                    spans=[span for span in control_flow.get("branch_spans",[])
                           if span["line_start"]<=edge["line"]<=span["line_end"]]
                    if not spans:
                        edge["path_context_status"]="no_enclosing_branch_identified"
                    else:
                        smallest=min(s["line_end"]-s["line_start"] for s in spans)
                        narrow=[s for s in spans if s["line_end"]-s["line_start"]==smallest]
                        # Retain the entire nesting chain, not only the innermost IF.
                        # Equal-width spans or a call on the decision line are ambiguous.
                        ordered=sorted(spans,key=lambda s:(s["line_end"]-s["line_start"]),reverse=True)
                        if len(narrow)==1 and all(edge["line"]!=s["decision_line"] for s in ordered):
                            edge["path_context_status"]="static_branch_containment"
                            edge["branch_context"]=narrow[0]
                            edge["branch_context_chain"]=ordered
                        else:
                            edge["path_context_status"]="ambiguous_same_line_or_overlapping_branches"
            nodes.append({"object":oid,"procedure":proc,"source":obj["path"],"statements":statements,"control_flow":control_flow,"source_line_count":len(obj["lines"])})
        # Cross-procedure provenance is a static callsite-to-callee link only.
        # It never implies that the callee ran or that its effects committed.
        procedure_effects={}
        for node in nodes:
            if node["procedure"]:
                operations=[{"line":s["line"],"table":op["table"],"operation":op["operation"],
                             "resolution":op["resolution"]}
                            for s in node["statements"] for op in s["record_operations"]]
                procedure_effects[(node["object"],node["procedure"].lower())]=operations
        object_effects={}
        for (object_id,procedure_name),effects in procedure_effects.items():
            object_effects.setdefault(object_id,[]).extend(
                [{"procedure":procedure_name,**effect} for effect in effects])
        # Bounded local-call reachability from Codeunit.OnRun; source graph only.
        # A missing visited procedure is incomplete evidence, not an empty effect.
        local_graph={}
        for call in edges:
            if call["resolution"]=="local" and call["from_procedure"]!="object_scope":
                local_graph.setdefault((call["from"],call["from_procedure"].lower()),set()).add(
                    (call["to"].rsplit(".",1)[0],call["to"].rsplit(".",1)[-1].lower()))
        def onrun_local_evidence(object_id, depth_cap=8):
            start=(object_id,"onrun")
            visited=set(); frontier=[(start,0)]; gaps=[]
            while frontier:
                key,depth=frontier.pop()
                if key in visited:continue
                if key not in procedure_effects:
                    gaps.append({"procedure":key[1],"reason":"procedure_source_not_visited"})
                    continue
                visited.add(key)
                children=local_graph.get(key,set())
                if depth>=depth_cap and children:
                    gaps.append({"procedure":key[1],"reason":"local_depth_cap_reached"})
                    continue
                for child in sorted(children):
                    if child not in visited:frontier.append((child,depth+1))
            effects=[{"procedure":key[1],**effect} for key in sorted(visited)
                     for effect in procedure_effects[key]]
            unresolved=sum(1 for effect in effects if effect["table"] is None)
            if unresolved:
                gaps.append({"procedure":"<multiple>","reason":"unresolved_record_receiver",
                             "count":unresolved})
            # Global node truncation is not proof that this entrypoint's
            # reachable subgraph was truncated. Report scoped gaps only.
            return effects,("incomplete" if gaps else "bounded_static_local_graph"),gaps
        for edge in edges:
            if edge["resolution"] not in ("numeric","typed_variable","symbolic_resolved"):continue
            target=parsed.get(edge["to"])
            entrypoint=target and target["procedures"].get("onrun")
            edge["target_entrypoint"]=("OnRun" if entrypoint else None)
            edge["target_entrypoint_status"]=("source_procedure_found" if entrypoint else "not_found_or_unverified")
            edge["entrypoint_record_effects"]=(procedure_effects.get((edge["to"],"onrun"),[]) if entrypoint else [])
            edge["entrypoint_effect_provenance"]="static_onrun_procedure_only_not_transitive_or_executed"
            reachable,status,gaps=onrun_local_evidence(edge["to"]) if entrypoint else ([],"entrypoint_not_verified",[])
            edge["onrun_local_reachable_effects"]=reachable
            edge["onrun_local_reachability_status"]=status
            edge["onrun_local_reachability_gaps"]=gaps
            edge["onrun_local_reachability_provenance"]="static_bounded_local_calls_not_runtime_execution"
            edge["target_record_effects"]=object_effects.get(edge["to"],[])
            edge["effect_provenance"]="static_target_object_inventory_only"
        for edge in edges:
            if edge["resolution"]!="local":continue
            target=edge["to"].rsplit(".",1)
            if len(target)!=2:continue
            edge["callee_record_effects"]=procedure_effects.get((target[0],target[1].lower()),[])
            edge["effect_provenance"]="static_callee_source_only"
        # Correlate the caller's static guards with the callee's source effects.
        # Do not infer that any guarded call was executed or committed.
        for edge in edges:
            effects=(edge.get("callee_record_effects") if edge["resolution"]=="local"
                     else edge.get("target_record_effects") if edge["resolution"] in ("numeric","typed_variable","symbolic_resolved")
                     else None)
            if effects is None:continue
            edge["guarded_record_effects"]=[
                {"table":effect["table"],"operation":effect["operation"],
                 "source_line":effect["line"],
                 "target_procedure":effect.get("procedure") if edge["resolution"]!="local" else edge["to"].rsplit(".",1)[-1],
                 "guard_chain":edge.get("branch_context_chain",[]),
                 "guard_status":edge.get("path_context_status","unavailable"),
                 "provenance":("static_callee_source_effect_not_execution" if edge["resolution"]=="local"
                               else "static_target_object_inventory_not_entrypoint_or_execution")}
                for effect in effects if effect.get("table")]
        total_procedures=sum(len(item["procedures"]) for item in parsed.values() if item)
        visited_procedures=sum(1 for item in nodes if item["procedure"] is not None)
        pending=[{"object":oid,"procedure":proc} for oid,proc,_ in queue if (oid,proc.lower() if proc else None) not in seen]
        source_lines_checked=0
        invalid_evidence=[]
        for node in nodes:
            obj=parsed[node["object"]]
            for statement in node["statements"]:
                source_lines_checked+=1
                index=statement["line"]-1
                if index<0 or index>=len(obj["lines"]) or obj["lines"][index].strip()[:400]!=statement["text"]:
                    invalid_evidence.append({"object":node["object"],"line":statement["line"]})
        if invalid_evidence:
            raise ValueError("Source-line evidence mismatch: "+str(invalid_evidence[:5]))
        return {"nodes":nodes,"edges":edges,"unresolved":missing,"truncated":truncated,"visited":len(seen),"discovered_procedures":total_procedures,"visited_procedures":visited_procedures,"pending_count":len(pending),"pending_preview":pending[:30],"source_lines_checked":source_lines_checked,"invalid_evidence_count":len(invalid_evidence)}
def markdown(evidence):
    out=["## Source-level reconstruction","Every statement below is anchored to the original C/AL export. Reachability is static, not runtime execution.",""]
    for node in evidence["nodes"]:
        out+=["### "+node["object"]+(" / "+node["procedure"] if node["procedure"] else " / object scope"),"Source: "+node["source"]]
        for s in node["statements"]:
            out.append("- "+node["source"]+":"+str(s["line"])+" ["+", ".join(s["kinds"])+"] `"+s["text"].replace("`","'")+"`")
        out.append("")
    out+=["## Conditional structure (static AST, not runtime reachability)"]
    for node in evidence["nodes"]:
        cfg=node.get("control_flow")
        if cfg and (cfg["if_count"] or cfg["case_count"] or cfg["diagnostics"]):
            out.append("- "+node["object"]+" / "+str(node["procedure"])+": IF="+str(cfg["if_count"])+", CASE="+str(cfg["case_count"])+", diagnostics="+str(cfg["diagnostics"][:3]))
    out.append("")
    out+=["## Guarded ledger/record effects (static provenance, not execution)"]
    for edge in evidence["edges"]:
        for effect in edge.get("guarded_record_effects",[]):
            guards=" AND ".join("("+s["branch"]+": "+s["predicate"]+")" for s in effect["guard_chain"])
            out.append("- "+edge["from"]+":"+str(edge["line"])+" -> "+edge["to"]+
                       " -> "+effect["table"]+"."+effect["operation"]+
                       " [guards: "+(guards or effect["guard_status"])+"]"+
                       " (target source line "+str(effect["source_line"])+", "+effect["provenance"]+")")
    out.append("")
    out+=["## Callsite path conditions (static branch containment only)"]
    for edge in evidence["edges"]:
        if edge.get("branch_context"):
            branch=edge["branch_context"]
            chain=edge.get("branch_context_chain",[branch])
            predicates=" AND ".join("("+s["branch"]+": "+s["predicate"]+")" for s in chain)
            out.append("- "+edge["from"]+":"+str(edge["line"])+" -> "+edge["to"]+
                       " ["+predicates+"] (static containment, satisfiability unknown)")
        elif edge.get("path_context_status")=="ambiguous_same_line_or_overlapping_branches":
            out.append("- "+edge["from"]+":"+str(edge["line"])+" -> "+edge["to"]+
                       " [ambiguous branch association]")
    out.append("")
    out+=["## Cross-object OnRun entrypoint source (static, not transitive reachability)"]
    for edge in evidence["edges"]:
        if edge["resolution"] not in ("numeric","typed_variable","symbolic_resolved"):continue
        out.append("- "+edge["from"]+":"+str(edge["line"])+" -> "+edge["to"]+
                   " [OnRun: "+edge.get("target_entrypoint_status","unverified")+"]")
        for effect in edge.get("entrypoint_record_effects",[]):
            out.append("  - "+str(effect["table"])+"."+effect["operation"]+
                       " @"+str(effect["line"])+" (OnRun source only; not execution)")
    out.append("")
    out+=["## OnRun bounded local-call effects (static reachability only)"]
    for edge in evidence["edges"]:
        if edge["resolution"] not in ("numeric","typed_variable","symbolic_resolved"):continue
        out.append("- "+edge["from"]+":"+str(edge["line"])+" -> "+edge["to"]+
                   " [coverage: "+edge.get("onrun_local_reachability_status","unavailable")+
                   ", gaps: "+str(edge.get("onrun_local_reachability_gaps",[]))+"]")
        for effect in edge.get("onrun_local_reachable_effects",[]):
            if effect["table"] is None:continue
            out.append("  - "+effect["procedure"]+" -> "+str(effect["table"])+"."+
                       effect["operation"]+" @"+str(effect["line"])+
                       " (bounded local-call graph, not runtime execution)")
    out.append("")
    out+=["## Cross-object dispatch to target record inventory (not proven execution)"]
    for edge in evidence["edges"]:
        if edge["resolution"] not in ("numeric","typed_variable","symbolic_resolved"):continue
        for effect in edge.get("target_record_effects",[]):
            if not effect["table"]:continue
            out.append("- "+edge["from"]+":"+str(edge["line"])+" -> "+edge["to"]+
                       "."+effect["procedure"]+" -> "+effect["table"]+"."+effect["operation"]+
                       " (target line "+str(effect["line"])+", inventory only)")
    out.append("")
    out+=["## Local callsite to callee record effects (static evidence only)"]
    for edge in evidence["edges"]:
        if edge["resolution"]!="local" or not edge.get("callee_record_effects"):continue
        for effect in edge["callee_record_effects"]:
            out.append("- "+edge["from"]+":"+str(edge["line"])+" -> "+edge["to"]+
                       " -> "+str(effect["table"])+"."+effect["operation"]+
                       " (callee line "+str(effect["line"])+", not executed-path proof)")
    out.append("")
    out+=["## Typed record operations (explicit receivers only)"]
    for node in evidence["nodes"]:
        for statement in node["statements"]:
            for operation in statement.get("record_operations",[]):
                out.append("- "+node["source"]+":"+str(statement["line"])+" "+operation["variable"]+"."+operation["operation"]+" => "+str(operation["table"])+" ("+operation["resolution"]+")")
    out.append("")
    out+=["## Branch-associated source effects (static containment, not executed paths)"]
    for node in evidence["nodes"]:
        if not node["procedure"]:continue
        for statement in node["statements"]:
            context=statement.get("branch_context")
            if not context or not any(x in statement["semantic"] for x in ("validation","record_insert","record_update","record_delete","transaction_boundary","state_transition")):continue
            out.append("- "+node["source"]+":"+str(statement["line"])+" ["+context["branch"]+" @"+str(context["decision_line"])+"] "+context["predicate"][:100]+" => "+statement["text"][:140])
    out.append("")
    out+=["## Procedure-local source order (not runtime execution order)"]
    for node in evidence["nodes"]:
        if not node["procedure"]:continue
        events=[s for s in node["statements"] if s["semantic"]]
        if not events:continue
        out.append("### "+node["object"]+" / "+node["procedure"])
        out.append("Source: "+node["source"])
        for event in events:
            out.append("- L"+str(event["line"])+" ["+", ".join(event["semantic"])+"] "+event["text"][:200])
        out.append("")
    out+=["## Semantic evidence summary (static observations, not execution order)"]
    categories={}
    for node in evidence["nodes"]:
        for statement in node["statements"]:
            for category in statement["semantic"]:
                categories.setdefault(category,[]).append((node["source"],statement["line"],statement["text"]))
    for category in sorted(categories):
        observations=categories[category]
        out.append("### "+category.replace("_"," ").title()+" ("+str(len(observations))+")")
        for path,line,statement in observations[:25]:
            out.append("- "+path+":"+str(line)+" "+statement[:200])
        if len(observations)>25:out.append("- Further observations appear in source-level reconstruction above.")
    out.append("")
    out+=["## Cross-object and local dispatch edges"]
    for edge in evidence["edges"]:
        if edge["resolution"]=="source_order_only":continue
        out.append("- "+edge["from"]+":"+str(edge["line"])+" → "+edge["to"]+" ("+edge["resolution"]+")")
    source_order_count=sum(1 for edge in evidence["edges"] if edge["resolution"]=="source_order_only")
    out+=["","## Source-order evidence links","- Adjacent source observations (not CFG or runtime reachability): "+str(source_order_count),"","## Source traversal limitations","- Traversal truncated: "+str(evidence["truncated"]).lower(),"- Unresolved targets: "+str(len(evidence["unresolved"])),"- Discovered procedures in loaded objects: "+str(evidence["discovered_procedures"]),"- Visited procedures: "+str(evidence["visited_procedures"]),"- Pending nodes at cap: "+str(evidence["pending_count"]),"- Source statements line-verified: "+str(evidence["source_lines_checked"]),"- Invalid source evidence: "+str(evidence["invalid_evidence_count"]),"- Variable-typed and event-based dispatch may not resolve statically.",""]
    return out
