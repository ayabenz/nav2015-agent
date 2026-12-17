//! Source-backed condition analysis for Rust canonical migration.
//!
//! The native CFG, Record filters and assignment flow run on the exact resolved
//! source procedure. Interprocedural effects, lookup annotation, and semantic
//! enrichment are not yet Python-equivalent, so this is diagnostic evidence,
//! NEVER a checkpoint condition_cache or an acceptance claim.
use serde::{Deserialize,Serialize};
use serde_json::{json,Value};
use std::collections::{BTreeMap,BTreeSet};

#[derive(Debug,Serialize,Deserialize)]
pub struct ConditionEvidenceReport {
    pub candidate:String,
    pub canonical_equivalent:bool,
    pub computed_procedures:usize,
    pub incomplete_procedures:usize,
    pub table_context_complete:bool,
    pub computed:BTreeMap<String,Value>,
    pub business_flow_effects:BTreeMap<String,Vec<Value>>,
    pub branch_effect_counts:BTreeMap<String,usize>,
    pub unavailable:BTreeMap<String,String>,
    pub unsupported_domains:Vec<String>,
}

#[derive(Debug,Serialize,Deserialize,Clone)]
struct CachedNode {
    input_sha256:String,
    result_sha256:String,
    result:Value,
}
#[derive(Debug,Serialize,Deserialize)]
struct NodeCache {
    schema_version:u32,
    candidate:String,
    semantic_fingerprint:String,
    engine_fingerprint:String,
    canonical_equivalent:bool,
    entries:BTreeMap<String,CachedNode>,
}
const NODE_SEMANTIC:&str="e173e585fa60975a291ade70471ef998f1285b013040352ae9537ac15ed9c321";

fn value_sha(value:&Value)->Result<String,String>{
    Ok(crate::hash(&serde_json::to_vec(value).map_err(|e|e.to_string())?))
}
fn prior_node_cache(engine:&str)->Result<BTreeMap<String,CachedNode>,String>{
    let Some(path)=std::env::var_os("NAV_CONDITION_NODE_PREVIOUS") else{
        return Ok(BTreeMap::new());
    };
    let bytes=std::fs::read(&path).map_err(|e|e.to_string())?;
    let cache:NodeCache=serde_json::from_slice(&bytes).map_err(|e|e.to_string())?;
    if cache.schema_version!=1 || cache.candidate!="Codeunit 80" ||
        cache.semantic_fingerprint!=NODE_SEMANTIC ||
        cache.engine_fingerprint!=engine || cache.canonical_equivalent {
        return Err("Incompatible node cache engine, candidate or semantic identity".into());
    }
    for (node,item) in &cache.entries{
        if item.result.get("status").and_then(Value::as_str)!=Some("analyzed") ||
            value_sha(&item.result)?!=item.result_sha256 ||
            item.input_sha256.len()!=64 || !item.input_sha256.bytes().all(|c|c.is_ascii_hexdigit()){
            return Err(format!("Corrupt or incomplete cached condition node: {node}"));
        }
    }
    Ok(cache.entries)
}

fn effect_count(effects:&Value)->usize{
    effects.as_object().into_iter().flat_map(|m|m.values())
        .filter_map(Value::as_array).map(Vec::len).sum()
}
/// Analyze every resolved reached procedure; cache parsed NAV objects per
/// object identity to avoid O(procedures * source size) reparsing.
pub fn analyze(
    report:&crate::canonical_procedures::ProcedureEvidenceReport,
    blocks:&BTreeMap<(String,u32),String>,
    context:&Value,
)->Result<ConditionEvidenceReport,String>{
    analyze_with_effects(report,blocks,context,&BTreeMap::new(),&BTreeMap::new())
}
/// Effects are keyed by procedure and absolute export line, as in Python.
/// The result remains diagnostic until all semantic domains pass parity.
pub fn analyze_with_effects(
    report:&crate::canonical_procedures::ProcedureEvidenceReport,
    blocks:&BTreeMap<(String,u32),String>,
    context:&Value,
    call_maps:&BTreeMap<String,Value>,
    filter_maps:&BTreeMap<String,Value>,
)->Result<ConditionEvidenceReport,String>{
    let tables=context.get("tables").ok_or("Table context lacks tables")?;
    let table_source_status=context.get("table_source_status")
        .ok_or("Table context lacks source status")?;
    let table_ids=tables.as_object().ok_or("Invalid table context")?
        .keys().filter_map(|id|id.parse::<u32>().ok()).collect::<BTreeSet<_>>();
    let mut parsed=BTreeMap::<(String,u32),Value>::new();
    let mut computed=BTreeMap::new();
    let mut business_flow_effects=BTreeMap::new();
    let mut branch_effect_counts=BTreeMap::<String,usize>::new();
    let mut unavailable=BTreeMap::new();
    let source_table=regex::Regex::new(r"(?i)\bSourceTable\s*=\s*Table\s*(\d+)")
        .map_err(|e|e.to_string())?;
    let engine=std::env::var("NAV_CONDITION_NODE_ENGINE_FINGERPRINT").ok();
    let previous=if let Some(ref signature)=engine{
        prior_node_cache(signature)?
    }else{BTreeMap::new()};
    let mut node_cache=BTreeMap::<String,CachedNode>::new();
    let mut node_hits=0usize;
    let context_digest=value_sha(context)?;
    let mut raw_object_digests=BTreeMap::<(String,u32),String>::new();
    for row in &report.procedures{
        let Some((object,procedure))=row.node.split_once('.') else{continue};
        let Some((kind,id))=object.rsplit_once(' ') else{continue};
        let id=id.parse::<u32>().map_err(|e|e.to_string())?;
        let key=(kind.to_ascii_lowercase(),id);
        let (Some(raw),Some(path),Some(offset))=(blocks.get(&key),
            row.source_path.as_deref(),row.object_line_offset) else {
            unavailable.insert(row.node.clone(),"source_provenance_unresolved".into());
            continue;
        };
        let empty=json!({});
        let call_effects=call_maps.get(&row.node).unwrap_or(&empty);
        let filter_effects=filter_maps.get(&row.node).unwrap_or(&empty);
        // The input key covers the full containing object, exact resolved
        // procedure identity, global Table metadata, and transitive effects.
        // Any changed input is recomputed independently of other nodes.
        let node_input=if let Some(ref signature)=engine{
            let object_digest=if let Some(existing)=raw_object_digests.get(&key){
                existing.clone()
            }else{
                let result=crate::hash(raw.as_bytes());
                raw_object_digests.insert(key.clone(),result.clone());
                result
            };
            Some(value_sha(&json!([
                1,signature,row,object_digest,path,offset,context_digest,
                call_effects,filter_effects,128
            ]))?)
        }else{None};
        if let (Some(input),Some(_signature))=(node_input.as_ref(),engine.as_ref()){
            if let Some(cached)=previous.get(&row.node).filter(|item|&item.input_sha256==input){
                let result=cached.result.clone();
                let effects=crate::canonical_branch_effects::summarize_all(&result["nodes"]);
                for (action,count) in crate::canonical_branch_effects::action_counts(&effects){
                    *branch_effect_counts.entry(action).or_insert(0)+=count;
                }
                business_flow_effects.insert(row.node.clone(),effects);
                computed.insert(row.node.clone(),result);
                node_cache.insert(row.node.clone(),cached.clone());
                node_hits+=1;
                continue;
            }
         }
        if !parsed.contains_key(&key){
            parsed.insert(key.clone(),crate::canonical_parser::parse_nav_text(raw,path)?);
        }
        let source=parsed.get(&key).ok_or("Parsed NAV source missing")?;
        let found=source["procedures"].as_array().into_iter().flatten()
            .filter(|p|p["name"].as_str().is_some_and(|n|n.eq_ignore_ascii_case(procedure)))
            .collect::<Vec<_>>();
        if found.len()!=1 {
            unavailable.insert(row.node.clone(),"procedure_not_uniquely_resolved".into());
            continue;
        }
        let procedure_data=found[0];
        let raw_procedure=procedure_data["raw"].as_str()
            .ok_or("Resolved procedure missing source")?;
        let lines=raw_procedure.lines().collect::<Vec<_>>();
        let Some(begin)=lines.iter().position(|l|l.trim().eq_ignore_ascii_case("BEGIN")) else{
            unavailable.insert(row.node.clone(),"procedure_without_begin".into());
            continue;
        };
        let code=lines[begin..].join("\n");
        let start=procedure_data["line_start"].as_u64()
            .ok_or("Procedure source line unavailable")? as usize;
        let mut tree=match crate::canonical_cfg::analyze(
            &code,source["object"]["type"].as_str(),
            source["object"]["id"].as_u64().and_then(|v|u32::try_from(v).ok()),
            source["object"]["name"].as_str(),procedure_data["name"].as_str(),
            path,offset+start+begin-1,
        ){
            Ok(tree)=>tree,
            Err(error)=>{unavailable.insert(row.node.clone(),error);continue;},
        };
        let mut variable_source=source["variables"].as_array().into_iter().flatten()
            .filter_map(|v|v["raw"].as_str()).collect::<Vec<_>>().join("\n");
        variable_source.push('\n');
        variable_source.push_str(raw_procedure);
        let mut variables=crate::canonical_table::parse_record_variables(&variable_source)?;
        let default_id=source_table.captures(raw).and_then(|cap|
            cap.get(1).and_then(|value|value.as_str().parse::<u32>().ok()));
        if let Some(table_id)=default_id{
            if let Some(object)=variables.as_object_mut(){
                object.entry("rec".to_string()).or_insert(json!(table_id));
            }
        }
        if !table_ids.is_empty(){
            if let Err(error)=crate::canonical_semantic::enrich_control_flow(
                &mut tree["nodes"],&variables,tables,default_id){
                unavailable.insert(row.node.clone(),error);
                continue;
            }
        }
        let mut filters=match crate::canonical_filter::analyze(
            &tree["nodes"],&variables,tables,path,filter_effects,128
        ){
            Ok(value)=>value,
            Err(error)=>{unavailable.insert(row.node.clone(),error);continue;},
        };
        // Match Python source_discovery: record lookup enrichment occurs
        // after path-sensitive filter tracing and before assignment analysis.
        if let Err(error)=crate::canonical_record_lookup::annotate(
            &mut tree["nodes"],&filters["lookups"]){
            unavailable.insert(row.node.clone(),error);
            continue;
        }
        let mut assignments=match crate::canonical_assignment::analyze(
            &mut tree["nodes"],path,call_effects,128
        ){
            Ok(value)=>value,
            Err(error)=>{unavailable.insert(row.node.clone(),error);continue;},
        };
        // Python executes value enrichment after assignment-flow analysis.
        // This is source-only symbolic provenance, not a runtime Record read.
        if let Err(error)=crate::canonical_filter_values::enrich(&mut filters,&assignments){
            unavailable.insert(row.node.clone(),error);
            continue;
        }
        // Python retains references from the lookup annotation into the
        // filter results. Rust serde_json values are cloned, so enrich()
        // updates filters.lookups but leaves lookup_paths within CFG nodes
        // stale unless the annotation is refreshed after enrichment.
        if let Err(error)=crate::canonical_record_lookup::annotate(
            &mut tree["nodes"],&filters["lookups"]){
            unavailable.insert(row.node.clone(),error);
            continue;
        }
        if !table_ids.is_empty(){
            if let Err(error)=crate::canonical_semantic::enrich_assignments(
                &mut assignments,&mut tree["nodes"],&variables,tables){
                unavailable.insert(row.node.clone(),error);
                continue;
            }
        }
        let needed=variables.as_object().into_iter().flat_map(|m|m.values())
            .filter_map(Value::as_u64).filter_map(|id|u32::try_from(id).ok())
            .chain(default_id).collect::<BTreeSet<_>>();
        let missing=needed.difference(&table_ids).copied().collect::<Vec<_>>();
        let branch_effects=crate::canonical_branch_effects::summarize_all(&tree["nodes"]);
        for (action,count) in crate::canonical_branch_effects::action_counts(&branch_effects){
            *branch_effect_counts.entry(action).or_insert(0)+=count;
        }
        business_flow_effects.insert(row.node.clone(),branch_effects);
        // Match Python condition_cache.result shape exactly. Keep incomplete
        // parity exclusively in the outer evidence report; never inject
        // diagnostic-only fields into a candidate canonical value.
        let result=json!({
            "status":"analyzed",
            "nodes":tree["nodes"],
            "assignment_flow_analysis":assignments,
            "record_filter_analysis":filters,
            "interprocedural_call_effect_count":effect_count(call_effects),
            "interprocedural_filter_effect_count":effect_count(filter_effects),
            "semantic_resolution":{
                "enabled":!table_ids.is_empty(),
                "record_variables":variables,
                "default_source_table_id":default_id,
                "table_ids_loaded":table_ids.iter().copied().collect::<Vec<_>>(),
                "missing_table_ids_for_procedure":missing,
                "table_source_status":table_source_status,
                "runtime_evaluated":false,
            },
            "runtime_evaluated":false,
        });
        if let (Some(input),Some(_))=(node_input,engine.as_ref()){
            node_cache.insert(row.node.clone(),CachedNode{
                input_sha256:input,
                result_sha256:value_sha(&result)?,
                result:result.clone(),
            });
        }
        computed.insert(row.node.clone(),result);
    }
    eprintln!("NAV_CONDITION_NODE_CACHE hits={} recomputed={} total={}",
        node_hits,computed.len().saturating_sub(node_hits),computed.len());
    if let (Some(signature),Some(path))=(engine,
        std::env::var_os("NAV_CONDITION_NODE_OUTPUT")){
        let out=std::path::PathBuf::from(path);
        if out.exists(){return Err("Refusing to overwrite node cache".into());}
        if node_cache.len()!=computed.len(){return Err("Incomplete node cache output".into());}
        if let Some(parent)=out.parent(){
            std::fs::create_dir_all(parent).map_err(|e|e.to_string())?;
        }
        let payload=NodeCache{
            schema_version:1,candidate:"Codeunit 80".into(),
            semantic_fingerprint:NODE_SEMANTIC.into(),engine_fingerprint:signature,
            canonical_equivalent:false,entries:node_cache,
        };
        std::fs::write(out,serde_json::to_vec(&payload).map_err(|e|e.to_string())?)
            .map_err(|e|e.to_string())?;
    }
    Ok(ConditionEvidenceReport {
        candidate:report.candidate.clone(),
        canonical_equivalent:false,
        computed_procedures:computed.len(),
        incomplete_procedures:unavailable.len(),
        table_context_complete:!report.filter_local_incomplete_table_context,
        computed,business_flow_effects,branch_effect_counts,unavailable,
        unsupported_domains:vec![
            "independent full interprocedural CALL/filter effect parity".into(),
            "Record lookup lineage and semantic Record value enrichment".into(),
            "semantic condition explanation and assignment Table parity".into(),
            "Python global dependency graph Table metadata coverage".into(),
        ],
    })
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn lookup_snapshot_is_refreshed_after_argument_value_enrichment(){
        let mut nodes=json!([{"type":"if","condition":"Sales.FINDFIRST",
            "condition_span":{"line_start":20}}]);
        let mut filters=json!({"events":[],"lookups":[{
            "record_variable":"Sales","line":20,"path_conditions":[],
            "active_filters":[{"operation":"SETRANGE","arguments":["CustomerNo"],
                "line":12,"field_resolution":{"resolution":"unresolved"}}]
        }]});
        crate::canonical_record_lookup::annotate(&mut nodes,&filters["lookups"]).unwrap();
        assert!(nodes[0]["record_lookup"]["lookup_paths"][0]["active_filters"][0]
            .get("argument_value_resolution").is_none());
        let assignments=json!({"events":[]});
        crate::canonical_filter_values::enrich(&mut filters,&assignments).unwrap();
        crate::canonical_record_lookup::annotate(&mut nodes,&filters["lookups"]).unwrap();
        assert_eq!(nodes[0]["record_lookup"]["lookup_paths"][0]["active_filters"][0]
            ["argument_value_resolution"][0]["status"],"unresolved_variable");
    }
    #[test]
    fn node_cache_digest_rejects_stale_value(){
        let value=json!({"status":"analyzed","nodes":[]});
        let stored=value_sha(&value).unwrap();
        assert_eq!(stored,value_sha(&value).unwrap());
        let mut modified=value.clone();
        modified["nodes"]=json!([{"type":"if"}]);
        assert_ne!(stored,value_sha(&modified).unwrap());
    }
    #[test]
    fn no_procedures_never_generates_fake_condition_cache(){
        let report=crate::canonical_procedures::ProcedureEvidenceReport{
            schema_version:1,candidate:"Codeunit 80".into(),canonical_equivalent:false,
            procedures:vec![],resolved_count:0,missing_source_count:0,analysis_error_count:0,
            provenance_resolved_count:0,provenance_unresolved_objects:vec![],
            source_parse_cache_evidence:BTreeMap::new(),
            var_local_cache_evidence:BTreeMap::new(),var_local_unsupported_var_formals:0,
            direct_binding_cache_evidence:BTreeMap::new(),direct_binding_unresolved_count:0,
            filter_local_cache_evidence:BTreeMap::new(),filter_local_incomplete_table_context:true,
            filter_local_missing_sources:vec![],table_context_evidence:None,
        };
        let result=analyze(&report,&BTreeMap::new(),
            &json!({"tables":{},"table_source_status":[]})).unwrap();
        assert!(result.computed.is_empty());
        assert!(!result.canonical_equivalent);
        assert!(!result.table_context_complete);
    }
}
