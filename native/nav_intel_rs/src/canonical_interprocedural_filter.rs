//! Project saved, independently generated Rust filter evidence onto trace CALL
//! edges. Never consumes Python oracle values. Full parity is a separate gate.
use serde_json::{json,Map,Value};
use std::collections::BTreeMap;

fn lookup_lineage_descriptor()->Value{
    json!({
        "analysis":"explicit_record_filter_field_lineage",
        "runtime_evaluated":false,
        "limitations":[
            "Only direct qualified Record.Field expressions in SETRANGE and exact SETFILTER('%1', Record.Field) are linked.",
            "The source Record must have a declared Record table mapping.",
            "This identifies a source field for a later snapshot; it does not fetch rows or prove lookup success.",
            "No relationship is inferred from matching field names, TableRelation metadata, SQL schema, or runtime state.",
            "Branch paths remain static alternatives and are not evaluated."
        ]
    })
}
fn filter_summary(row:&Value)->Result<Value,String>{
    let mut summary=row["condition_analysis"]["record_filter_analysis"].clone();
    if !summary.is_object(){return Err("Accepted native filter summary absent".into());}
    summary.as_object_mut().ok_or("Filter summary object missing")?
        .remove("value_provenance");
    summary["lookup_lineage"]=lookup_lineage_descriptor();
    // The accepted final condition analysis is computed with the same
    // Rust filter effects; no filter paths are executed again.
    Ok(summary)
}
fn context<'a>(parsed:&'a Value,proc_name:&str)->Option<&'a Value>{
    parsed["procedures"].as_array()?.iter().find(|p|p["name"].as_str()
        .is_some_and(|name|name.eq_ignore_ascii_case(proc_name)))
}
fn record_id(typ:&str)->Option<&str>{
    let part=typ.strip_prefix("Record ")?;
    if part.chars().all(|c|c.is_ascii_digit()){Some(part)}else{None}
}
fn lookup_map(binding:&Value,summary:&Value,proc:&Value,path:&str)
    ->Result<Value,String>{
    let mut result=Map::new();
    let formal=proc["parameters"].as_array().ok_or("Procedure parameter list missing")?
        .iter().filter_map(|p|{
            if p["by_reference"]!=true{return None;}
            Some((p["name"].as_str()?.to_ascii_lowercase(),
                record_id(p["data_type"].as_str()?)?.to_string()))
        }).collect::<BTreeMap<_,_>>();
    for site in binding["call_sites"].as_array().into_iter().flatten(){
        let args=site["arguments"].as_array().ok_or("Binding arguments missing")?;
        let line=site["line"].as_u64().ok_or("CALL line missing")?.to_string();
        for arg in args{
            let name=arg["parameter"].as_str().unwrap_or("");
            let Some(table)=formal.get(&name.to_ascii_lowercase()) else{continue};
            let actual=arg["argument"].as_str().unwrap_or("").trim();
            if !crate::canonical_var_local::simple_name(actual) ||
                arg["argument_record_type"].as_str()!=Some(format!("Table {table}").as_str()){
                continue;
            }
            for lookup in summary["lookups"].as_array().into_iter().flatten(){
                if !lookup["record_variable"].as_str()
                    .is_some_and(|v|v.eq_ignore_ascii_case(name)){continue;}
                let mut lineage=lookup["field_to_field_lineage"]
                    .as_array().cloned().unwrap_or_default();
                for item in &mut lineage{
                    if item["target_variable"].as_str()
                        .is_some_and(|v|v.eq_ignore_ascii_case(name)){
                        item["target_variable"]=json!(actual);
                    }
                    let source_key=item["source_variable"].as_str()
                        .unwrap_or("").to_ascii_lowercase();
                    if let Some(mapped)=args.iter().find(|a|
                        a["parameter"].as_str().is_some_and(|v|v.eq_ignore_ascii_case(&source_key))
                        && a["binding_kind"]=="record_variable" && a["type_match"]==true){
                        if let Some(alias)=mapped["argument"].as_str(){
                            item["source_variable"]=json!(alias.trim().trim_matches('"'));
                        }
                    }
                }
                result.entry(line.clone()).or_insert_with(||json!([]))
                    .as_array_mut().ok_or("Invalid lookup list")?.push(json!({
                        "operation":lookup["operation"],"record_variable":actual,
                        "active_filters":lookup["active_filters"],
                        "field_to_field_lineage":lineage,
                        "path_conditions":lookup["path_conditions"],
                        "callee_parameter":name,"callee_line":lookup["line"],
                        "callee_source_file":path,
                        "call_site_line":site["line"],
                        "propagation":"bounded_interprocedural_lookup",
                        "result":"unknown_static","runtime_evaluated":false
                    }));
            }
        }
    }
    Ok(Value::Object(result))
}
pub fn compose_saved_filter_report(object:&Value,phase:&Value,
    bindings:&Value)->Result<Value,String>{
    let rows=object["procedures"].as_array().ok_or("Native procedures missing")?;
    if rows.len()!=998{return Err("Unexpected native procedure coverage".into());}
    let sources=phase["procedures"]["source_parse_cache_evidence"].as_object()
        .ok_or("Saved parsed-source cache absent")?;
    let mut parsed=BTreeMap::<String,&Value>::new();
    for item in sources.values(){
        let kind=item["object"]["type"].as_str().ok_or("Missing source object type")?;
        let id=item["object"]["id"].as_u64().ok_or("Missing source object ID")?;
        let key=format!("{kind} {id}");
        if let Some(old)=parsed.insert(key.clone(),item){
            if old!=item{return Err(format!("Source parse ambiguity {key}"));}
        }
    }
    let mut summaries=BTreeMap::<String,Value>::new();
    let mut source_paths=BTreeMap::<String,&str>::new();
    for row in rows{
        let node=row["node"].as_str().ok_or("Missing native procedure node")?;
        if row["source_public"]["status"]!="resolved"{continue;}
        let Some((object_node,procedure_name))=node.split_once('.') else{continue};
        let Some(parsed_obj)=parsed.get(object_node) else{continue};
        let Some(proc)=context(parsed_obj,procedure_name) else{continue};
        if !proc["raw"].as_str().is_some_and(|raw|
            raw.lines().any(|line|line.trim().eq_ignore_ascii_case("BEGIN"))){
            continue;
        }
        source_paths.insert(node.to_string(),
            row["source_path"].as_str().ok_or("Procedure source file missing")?);
        summaries.insert(node.to_string(),filter_summary(row)?);
    }
    if summaries.len()!=953{
        return Err(format!("Filter summary count {} differs from expected 953",summaries.len()));
    }
    let edges=bindings["edges"].as_array().ok_or("Saved CALL edge bindings absent")?;
    if edges.len()!=1628{return Err("Native CALL edge count differs".into());}
    let mut output=Vec::with_capacity(edges.len());
    let mut counts=BTreeMap::<String,usize>::new();
    for edge in edges{
        let src=edge["src"].as_str().ok_or("Missing caller node")?;
        let dst=edge["dst"].as_str().ok_or("Missing callee node")?;
        let mut entry=json!({
            "src":edge["src"],"dst":edge["dst"],
            "src_depth":edge["src_depth"],"dst_depth":edge["dst_depth"],
            "tree_edge":edge["tree_edge"],"status":edge["status"],
            "caller_filter_effect_map":{},"runtime_evaluated":false
        });
        if !src.contains('.') || !dst.contains('.'){
            entry["reason"]=json!("object_level_graph_node_is_not_a_procedure_callsite");
            output.push(entry);
            *counts.entry("object_entrypoint".into()).or_default()+=1;
            continue;
        }
        let (caller_object,caller_proc)=src.split_once('.').ok_or("Caller malformed")?;
        let (callee_object,callee_proc)=dst.split_once('.').ok_or("Callee malformed")?;
        for (key,val) in [
            ("caller_object",caller_object),("caller_procedure",caller_proc),
            ("callee_object",callee_object),("callee_procedure",callee_proc)]{
            entry[key]=json!(val);
        }
        if let Some(binding)=edge.get("call_binding").filter(|v|v.is_object()){
            entry["call_binding"]=binding.clone();
            if let (Some(summary),Some(parsed_obj),Some(path))=(
                summaries.get(dst),parsed.get(callee_object),source_paths.get(dst)){
                if let Some(proc)=context(parsed_obj,callee_proc){
                    entry["filter_summary"]=summary.clone();
                    entry["caller_filter_effect_map"]=
                        crate::canonical_filter_local::map_filter_summary(binding,proc,summary,path)?;
                    entry["caller_lookup_effect_map"]=lookup_map(binding,summary,proc,path)?;
                    let mut counts_by_parameter=Map::new();
                    for parameter in proc["parameters"].as_array().into_iter().flatten(){
                        if parameter["by_reference"]!=true ||
                            parameter["data_type"].as_str().and_then(record_id).is_none(){continue;}
                        let Some(name)=parameter["name"].as_str() else{continue};
                        let count=summary["events"].as_array().into_iter().flatten()
                            .filter(|event|event["record_variable"].as_str()
                                .is_some_and(|v|v.eq_ignore_ascii_case(name))).count();
                        counts_by_parameter.insert(name.into(),json!(count));
                    }
                    entry["parameter_filter_event_counts"]=json!(counts_by_parameter);
                }else{
                    entry["status"]=json!("callee_summary_unavailable");
                }
            }else{
                entry["status"]=json!("callee_summary_unavailable");
            }
        }
        let status=entry["status"].as_str().ok_or("Final status missing")?;
        *counts.entry(status.into()).or_default()+=1;
        output.push(entry);
    }
    let summary_rows=summaries.iter().map(|(node,summary)|json!({
        "procedure":node,"summary":summary,"runtime_evaluated":false
    })).collect::<Vec<_>>();
    let num=|key:&str|->usize{*counts.get(key).unwrap_or(&0)};
    Ok(json!({
        "analysis":"bounded_interprocedural_record_filter_effect_composition",
        "edge_count":output.len(),
        "analyzed_edge_count":num("analyzed"),
        "no_matching_direct_call_count":num("no_matching_direct_call"),
        "object_entrypoint_count":num("object_entrypoint"),
        "source_unavailable_count":num("source_unavailable")+
            num("analysis_unavailable")+num("callee_summary_unavailable"),
        "status_counts":counts,
        "max_call_depth":2,"propagated_hops":2,
        "edges":output,"procedure_summaries":summary_rows,
        "runtime_evaluated":false,
        "limitations":[
            "Only discovered CALL edges with a supported direct or same-object unqualified call-site binding and simple typed VAR Record arguments are composed.",
            "Only explicit RESET, SETRANGE, SETFILTER and field-clearing SETRANGE operations are propagated.",
            "Conditional effects require supported Boolean literal arguments at each call boundary.",
            "Composition is bounded by max_call_depth; cycles cannot cause unbounded traversal.",
            "Filter expressions and placeholders remain symbolic; no filter is executed and no row existence is inferred.",
            "Complex actual arguments, non-VAR Records, cross-object WITH scopes, RecordRef/FieldRef and implicit effects remain unresolved."
        ]
    }))
}
