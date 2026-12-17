//! Diagnostic CALL/VAR and filter-edge projection from immutable Rust source and
//! memoization evidence. This is NOT the full Python interprocedural contract.
use serde_json::{json, Value};
use std::collections::{BTreeMap, BTreeSet};


/// Canonical cached value identity is explicit: callee is the full NAV node
/// and every nonempty call-site records the caller object. Cache hashes cannot
/// be reconstructed without raw_block; never guess a hash from source_public.
fn bound_from_saved(cache:&serde_json::Map<String,Value>,
    src:&str,dst:&str)->Result<Option<Value>,String>{
    let caller=src.split_once('.').map(|(obj,_)|obj).unwrap_or(src);
    let mut exact=Vec::new();
    let mut empty=Vec::new();
    for value in cache.values(){
        if value["callee"].as_str()!=Some(dst){continue;}
        let Some(sites)=value["call_sites"].as_array() else{continue};
        if sites.is_empty(){
            empty.push(value);
        }else if sites.iter().all(|site|site["caller_object"].as_str()==Some(caller)){
            exact.push(value);
        }
    }
    if !exact.is_empty(){
        let first=exact[0];
        if exact.iter().any(|value|*value!=first){
            return Err(format!("Ambiguous cached caller binding: {src} -> {dst}"));
        }
        return Ok(Some(first.clone()));
    }
    // Empty call_sites carry no caller-specific result. They are reusable
    // ONLY if every saved value for this exact callee is identical; there is
    // then no data-dependent caller attribution to guess.
    if let Some(first)=empty.first() {
        if empty.iter().any(|value|*value!=*first) {
            return Err(format!("Ambiguous empty cached binding: {src} -> {dst}"));
        }
        return Ok(Some((*first).clone()));
    }
    Ok(None)
}
fn saved_var_summaries(cache:&serde_json::Map<String,Value>)
    ->Result<BTreeMap<String,Value>,String>{
    let mut out=BTreeMap::new();
    for value in cache.values(){
        let node=value["callee"].as_str().ok_or("Saved VAR seed callee missing")?;
        if let Some(old)=out.insert(node.to_string(),value.clone()){
            if old!=*value{return Err(format!("Ambiguous VAR seed {node}"));}
        }
    }
    Ok(out)
}
fn saved_parsed_sources(cache:&serde_json::Map<String,Value>)
    ->Result<BTreeMap<String,Value>,String>{
    let mut out=BTreeMap::new();
    for parsed in cache.values(){
        let kind=parsed["object"]["type"].as_str().ok_or("Parsed object type missing")?;
        let id=parsed["object"]["id"].as_u64().ok_or("Parsed object id missing")?;
        let key=format!("{kind} {id}");
        if let Some(old)=out.insert(key.clone(),parsed.clone()){
            if old!=*parsed{return Err(format!("Conflicting parsed source {key}"));}
        }
    }
    Ok(out)
}

pub fn project_saved_edges(object: &Value, phase: &Value) -> Result<Value, String> {
    if object["start"] != "Codeunit 80" || phase["candidate"] != "Codeunit 80"
        || phase["canonical_equivalent"] != false {
        return Err("Pinned Codeunit 80 provenance required".into());
    }
    let rows = object["procedures"].as_array().ok_or("Missing verified procedures")?;
    if rows.len() != 998 { return Err("Expected 998 source procedures".into()); }
    let edges = object["call_edges"].as_array().ok_or("Missing native graph edges")?;
    if edges.len() != 1628 { return Err("Expected pinned 1628 CALL edges".into()); }
    let evidence = phase["procedures"].as_object().ok_or("Missing Rust source phase")?;
    let procedures = evidence["procedures"].as_array().ok_or("Missing source evidence rows")?;
    if procedures.len() != 998 { return Err("Source phase coverage differs".into()); }
    let cache = evidence["direct_binding_cache_evidence"].as_object()
        .ok_or("Missing native direct_binding cache")?;
    let var_cache = evidence["var_local_cache_evidence"].as_object()
        .ok_or("Missing native var_local cache")?;
    let call_maps = phase["call_maps"].as_object().ok_or("Missing saved CALL effects")?;
    let filter_maps = phase["filter_maps"].as_object().ok_or("Missing saved filter effects")?;
    let identity = phase["semantic_fingerprint"].as_str()
        .ok_or("Missing pinned semantic fingerprint")?;
    let descriptors: BTreeMap<&str, (&Value, &str)> = procedures.iter().filter_map(|row| {
        let node=row["node"].as_str()?;
        let public=row.get("source_public")?.as_object()?;
        if public.get("status")?.as_str()? != "resolved" { return None; }
        Some((node, (row.get("source_public")?, row["procedure"].as_str()?)))
    }).collect();
    let known: BTreeSet<&str> = rows.iter()
        .filter_map(|r|r["node"].as_str()).collect();
    let mut projected=Vec::with_capacity(edges.len());
    let mut bindings=0usize;
    let mut local_var_summaries=BTreeMap::new();
    let cached_summaries=saved_var_summaries(var_cache)?;
    for (node,(source,proc_name)) in &descriptors {
        let _=(source,proc_name);
        if let Some(value)=cached_summaries.get(*node) {
            local_var_summaries.insert(*node,value.clone());
        }
    }
    for edge in edges {
        let src=edge["src"].as_str().ok_or("Graph source absent")?;
        let dst=edge["dst"].as_str().ok_or("Graph destination absent")?;
        if !known.contains(src) && src!="Codeunit 80" {
            return Err(format!("Unrecognized graph source {src}"));
        }
        let mut status="object_entrypoint";
        let mut binding=Value::Null;
        if src.contains('.') && dst.contains('.') {
            status="source_unavailable";
            if let (Some((caller,_)),Some((callee,proc_name)))=
                (descriptors.get(src),descriptors.get(dst)) {
                let _=(caller,callee,proc_name,identity);
                if let Some(value)=bound_from_saved(cache,src,dst)? {
                    status=if value["call_sites"].as_array().is_some_and(|s|!s.is_empty()){
                        "analyzed"
                    }else{"no_matching_direct_call"};
                    binding=value.clone();
                    bindings+=1;
                }
            }
        }
        projected.push(json!({
            "src":edge["src"],"dst":edge["dst"],
            "src_depth":edge["src_depth"],"dst_depth":edge["dst_depth"],
            "tree_edge":edge["tree_edge"],
            "status":status,"call_binding":binding,
            "runtime_evaluated":false
        }));
    }
    Ok(json!({
        "schema_version":1,"candidate":"Codeunit 80",
        "canonical_equivalent":false,"complete_hardened_analysis":false,
        "scope":"native_direct_binding_cache_projection_not_full_interprocedural_contract",
        "edge_count":projected.len(),
        "resolved_binding_edges":bindings,
        "local_var_summary_count":local_var_summaries.len(),
        "native_call_effect_procedures":call_maps.len(),
        "native_filter_effect_procedures":filter_maps.len(),
        "edges":projected,
        "local_var_summaries":local_var_summaries
    }))
}


/// Reconstruct bounded CALL/VAR reports using only previously computed Rust
/// parsed-source, direct-binding and local-VAR cache values. The graph and
/// procedure inputs are immutable. Output remains an unaccepted diagnostic.
pub fn compose_cached_call_report(object:&Value,phase:&Value)->Result<Value,String>{
    use serde_json::Map;
    let rows=phase["procedures"]["procedures"].as_array()
        .ok_or("Saved source-procedure evidence missing")?;
    let direct=phase["procedures"]["direct_binding_cache_evidence"].as_object()
        .ok_or("Saved direct binding cache missing")?;
    let var=phase["procedures"]["var_local_cache_evidence"].as_object()
        .ok_or("Saved var_local cache missing")?;
    let source=phase["procedures"]["source_parse_cache_evidence"].as_object()
        .ok_or("Saved source_parse cache missing")?;
    let identity=phase["semantic_fingerprint"].as_str()
        .ok_or("Saved identity missing")?;
    let node_rows:BTreeMap<String,&Value>=rows.iter().filter_map(|r|
        Some((r["node"].as_str()?.to_string(),r))).collect();
    let mut summaries=saved_var_summaries(var)?;
    let by_object=saved_parsed_sources(source)?;
    let mut parsed=BTreeMap::<String,&Value>::new();
    for row in rows {
        let (Some(node),Some(obj))=(row["node"].as_str(),row["object_node"].as_str())
            else{continue};
        if row["source_public"]["status"]!="resolved"{continue;}
        if let Some(value)=by_object.get(obj){parsed.insert(node.into(),value);}
    }
    let input_edges=object["call_edges"].as_array().ok_or("Native graph missing")?;
    if input_edges.len()!=1628{return Err("Pinned CALL graph coverage changed".into());}
    let mut initial=Vec::new();
    for edge in input_edges{
        let src=edge["src"].as_str().ok_or("Missing graph caller")?;
        let dst=edge["dst"].as_str().ok_or("Missing graph callee")?;
        let mut item=edge.clone();
        if !src.contains('.') || !dst.contains('.') {
            item["status"]=json!("object_entrypoint");
            item["reason"]=json!("object_level_graph_node_is_not_a_procedure_callsite");
            item["runtime_evaluated"]=json!(false);
            initial.push((item,None::<Value>));
            continue;
        }
        let (caller_object,caller_proc)=src.split_once('.')
            .ok_or(format!("Invalid procedure node {src}"))?;
        let (callee_object,callee_proc)=dst.split_once('.')
            .ok_or(format!("Invalid procedure node {dst}"))?;
        item["caller_object"]=json!(caller_object);
        item["caller_procedure"]=json!(caller_proc);
        item["callee_object"]=json!(callee_object);
        item["callee_procedure"]=json!(callee_proc);
        let caller=node_rows.get(src).ok_or(format!("Unknown caller {src}"))?;
        let callee=node_rows.get(dst).ok_or(format!("Unknown callee {dst}"))?;
        item["caller_object_line_offset"]=json!(
            caller["object_line_offset"].as_u64().unwrap_or(0));
        let available=caller["source_public"]["status"]=="resolved" &&
            callee["source_public"]["status"]=="resolved";
        if !available{
            item["status"]=json!("source_unavailable");
            item["caller_source_status"]=caller["source_public"]["status"].clone();
            item["callee_source_status"]=callee["source_public"]["status"].clone();
            initial.push((item,None));
            continue;
        }
        let _=(caller,callee,callee_proc,identity);
        if let Some(binding)=bound_from_saved(direct,src,dst)?{
            item["status"]=json!(if binding["call_sites"].as_array()
                .is_some_and(|s|!s.is_empty()){"analyzed"}else{"no_matching_direct_call"});
            initial.push((item,Some(binding)));
        }else{
            item["status"]=json!("analysis_unavailable");
            item["reason"]=json!("saved_binding_cannot_be_attributed_without_raw_source");
            initial.push((item,None));
        }
    }
    let mut propagated_hops=0usize;
    for _ in 0..2 {
        let mut effects=BTreeMap::<String,Map<String,Value>>::new();
        for (item,binding) in &initial{
            if item["status"]!="analyzed" && item["status"]!="no_matching_direct_call"{continue;}
            let Some(binding)=binding else{continue};
            let (Some(src),Some(dst))=(item["src"].as_str(),item["dst"].as_str())
                else{continue};
            let Some(summary)=summaries.get(dst) else{continue};
            let enriched=crate::canonical_var_local::binding_with_summary(binding,summary)?;
            let mapped=crate::canonical_var_local::map_call_effects(&enriched);
            let Some(lines)=mapped.as_object() else{continue};
            let caller=effects.entry(src.into()).or_default();
            for (line,items) in lines{
                if items.as_array().is_none(){return Err("Invalid native VAR effects".into());}
                caller.entry(line.clone()).or_insert_with(||json!([]))
                    .as_array_mut().ok_or("Invalid caller effects")?
                    .extend(items.as_array().ok_or("Invalid mapped effects")?.iter().cloned());
            }
        }
        let mut updated=BTreeMap::new();
        for (node,lines) in effects{
            let (Some(row),Some(parsed))=(node_rows.get(&node),parsed.get(&node))
                else{continue};
            let Some(name)=row["procedure"].as_str() else{continue};
            let Some(path)=row["source_path"].as_str() else{continue};
            if let Some(summary)=crate::canonical_var_local::analyze_procedure_with_effects(
                parsed,name,path,&Value::Object(lines))? {
                updated.insert(node,summary);
            }
        }
        if updated.is_empty(){break;}
        summaries.extend(updated);
        propagated_hops+=1;
    }
    let mut final_edges=Vec::with_capacity(initial.len());
    let mut unresolved=0usize;
    for (mut item,binding) in initial{
        if let Some(binding)=binding{
            if let Some(summary)=item["dst"].as_str().and_then(|dst|summaries.get(dst)){
                let enriched=crate::canonical_var_local::binding_with_summary(&binding,summary)?;
                item["call_binding"]=enriched.clone();
                item["caller_state_effect_map"]=
                    crate::canonical_var_local::map_call_effects(&enriched);
                item["callee_var_mutation_summary"]=summary.clone();
                item["status"]=json!(if enriched["call_sites"].as_array()
                    .is_some_and(|s|!s.is_empty()){"analyzed"}else{"no_matching_direct_call"});
            }else{
                item["call_binding"]=binding;
                item["status"]=json!("callee_summary_unavailable");
            }
        }
        if item["status"]!="analyzed" && item["status"]!="object_entrypoint"{unresolved+=1;}
        item["runtime_evaluated"]=json!(false);
        final_edges.push(item);
    }
    let summary_rows=summaries.iter().map(|(node,summary)|json!({
        "procedure":node,"summary":summary,"runtime_evaluated":false
    })).collect::<Vec<_>>();
    let analyzed=final_edges.iter().filter(|r|r["status"]=="analyzed").count();
    Ok(json!({
        "analysis":"bounded_interprocedural_var_effect_composition",
        "edge_count":final_edges.len(),"analyzed_edge_count":analyzed,
        "unresolved_edge_count":unresolved,"max_call_depth":2,
        "propagated_hops":propagated_hops,
        "procedure_summaries":summary_rows,
        "edges":final_edges,"runtime_evaluated":false,
        "limitations":[
            "Discovered CALL edges are bound using direct receiver.Procedure(...) syntax, qualified no-argument calls, or same-object unqualified procedure calls.",
            "Only explicit assignments to callee VAR parameters and their qualified fields are summarized.",
            "Boolean path specialization is applied only when Boolean literals are present at the call site.",
            "Composition is bounded by max_call_depth; cycles cannot cause unbounded traversal.",
            "Effects remain symbolic; expressions, database state, triggers, implicit writes and NAV execution are not evaluated.",
            "Cross-object WITH-scoped/unqualified calls, dynamic dispatch, indirect callbacks and complex actual arguments remain unresolved."
        ]
    }))
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn rejects_missing_pinned_source_evidence() {
        assert!(project_saved_edges(&json!({"start":"Codeunit 80"}),
            &json!({"candidate":"Codeunit 80","canonical_equivalent":false})).is_err());
    }
    #[test]
    fn rejects_wrong_source_identity() {
        assert!(project_saved_edges(&json!({"start":"Codeunit 79"}),
            &json!({"candidate":"Codeunit 80","canonical_equivalent":false})).is_err());
    }
}
