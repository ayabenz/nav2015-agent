//! Compute Python filter_local cache descriptors from real source objects.
//! Table coverage remains explicitly incomplete until full graph dependencies.
use serde_json::{json,Value};
use std::collections::{BTreeMap,BTreeSet};
pub struct FilterCacheEvidence{
    pub values:BTreeMap<String,Value>,
    pub analyzed_procedures:usize,
    pub missing_sources:Vec<String>,
    pub incomplete_table_context:bool,
    pub table_context:Value,
}
pub fn analyze(report:&crate::canonical_procedures::ProcedureEvidenceReport,
    trace:&crate::canonical_index::Traversal,
    blocks:&BTreeMap<(String,u32),String>,
    origins:&crate::canonical_source::SourceIndex,
    identity:&str)->Result<FilterCacheEvidence,String>{
    let rows=report.procedures.iter().filter_map(|r|
        r.source_path.as_ref().map(|path|(r.node.clone(),path.clone())))
        .collect::<Vec<_>>();
    analyze_rows(&rows,trace,blocks,origins,identity)
}
/// Analyze a pinned graph traversal without running the expensive
/// hardened::run_native procedure semantic/lineage pipeline.
pub fn analyze_from_snapshot(
    trace:&crate::canonical_index::Traversal,
    blocks:&BTreeMap<(String,u32),String>,
    origins:&crate::canonical_source::SourceIndex,
    identity:&str,
)->Result<FilterCacheEvidence,String>{
    let mut rows=Vec::new();
    for node in trace.depths.keys(){
        let Some((object,_))=node.split_once('.') else{continue};
        let origin=origins.origins.get(object)
            .ok_or_else(||format!("Filter-local missing source provenance {object}"))?;
        rows.push((node.clone(),origin.source_path.clone()));
    }
    analyze_rows(&rows,trace,blocks,origins,identity)
}
fn analyze_rows(
    rows:&[(String,String)],
    trace:&crate::canonical_index::Traversal,
    blocks:&BTreeMap<(String,u32),String>,
    origins:&crate::canonical_source::SourceIndex,
    identity:&str,
)->Result<FilterCacheEvidence,String>{
    let mut affected=BTreeSet::new();
    for edge in &trace.call_edges{
        if edge.src.contains('.')&&edge.dst.contains('.'){
            affected.insert(edge.src.clone());affected.insert(edge.dst.clone());
        }
    }
    let reached=rows.iter().filter_map(|(node,_)|node.split_once('.')
        .map(|(object,_)|object.to_string())).collect::<BTreeSet<_>>();
    let reached_procedures=rows.iter()
        .map(|(node,_)|node.clone()).collect::<BTreeSet<_>>();
    // When a pinned global-analysis SQLite index is available, use its exact
    // table_usage edges rather than guessing them from source declarations.
    // The file is opened read-only and hashed; missing metadata stays missing.
    let graph_usage=match std::env::var_os("NAV_NATIVE_DEPGRAPH_SQLITE"){
        Some(path)=>{
            let pinned=std::env::var("NAV_NATIVE_DEPGRAPH_SHA256")
                .map_err(|_|"Pinned dependency graph SHA256 required for SQLite reuse")?;
            if pinned.len()!=64||!pinned.bytes().all(|b|b.is_ascii_hexdigit()){
                return Err("Invalid pinned dependency graph SHA256".into());
            }
            let indexed=crate::canonical_table::read_persisted_table_usage(
                &std::path::PathBuf::from(path),&reached,&reached_procedures)?;
            if !indexed.graph_sha256.eq_ignore_ascii_case(&pinned){
                return Err("Persisted table_usage graph SHA256 differs from pinned provenance".into());
            }
            Some(indexed)
        },
        None=>None,
    };
    let table_context=crate::canonical_table::reached_source_table_context_with_usage(
        blocks,origins,&reached,graph_usage.as_ref())?;
    let table_json=table_context["tables"].clone();
    let mut values=BTreeMap::new();
    let mut source_cache=BTreeMap::<(String,u32),Value>::new();
    let mut missing=Vec::new();
    let mut analyzed=0usize;
    for (node,path) in rows{
        if !affected.contains(node){continue;}
        let Some((object,procedure))=node.split_once('.') else{continue};
        let Some((kind,id))=object.rsplit_once(' ') else{continue};
        let id=id.parse::<u32>().map_err(|e|e.to_string())?;
        let key=(kind.to_lowercase(),id);
        let Some(raw)=blocks.get(&key) else{
            missing.push(node.clone());continue;
        };
        if !source_cache.contains_key(&key){
            source_cache.insert(key.clone(),crate::canonical_parser::parse_nav_text(raw,path)?);
        }
        let parsed=source_cache.get(&key).ok_or("Source parser cache missing")?;
        let Some(procedure_data)=parsed["procedures"].as_array()
            .into_iter().flatten()
            .find(|p|p["name"].as_str().is_some_and(|s|s.eq_ignore_ascii_case(procedure))) else{
            missing.push(node.clone());continue;
        };
        let lines=procedure_data["raw"].as_str().ok_or("Procedure source absent")?
            .lines().collect::<Vec<_>>();
        let Some(begin)=lines.iter().position(|s|s.trim().eq_ignore_ascii_case("BEGIN")) else{
            continue;
        };
        let source=lines[begin..].join("\n");
        let offset=procedure_data["line_start"].as_u64()
            .ok_or("Procedure start absent")? as usize+begin-1;
        let tree=crate::canonical_cfg::analyze(&source,
            parsed["object"]["type"].as_str(),
            parsed["object"]["id"].as_u64().and_then(|v|u32::try_from(v).ok()),
            parsed["object"]["name"].as_str(),
            procedure_data["name"].as_str(),path,offset)?;
        let variables=parsed["variables"].as_array().into_iter().flatten()
            .filter_map(|v|v["raw"].as_str()).collect::<Vec<_>>().join("\n")
            +"\n"+procedure_data["raw"].as_str().unwrap_or("");
        let vars=crate::canonical_table::parse_record_variables(&variables)?;
        let descriptor=json!([tree,vars,table_json,path]);
        let hash=crate::canonical_cache::local_cache_key(identity,"filter_local",&descriptor)?;
        let result=crate::canonical_filter::analyze(&tree["nodes"],&vars,&table_json,path,
            &json!({}),128)?;
        match values.insert(hash.clone(),result.clone()){
            Some(old) if old!=result=>
                return Err(format!("Non-deterministic filter_local cache descriptor {hash}")),
            _=>{},
        }
        analyzed+=1;
    }
    Ok(FilterCacheEvidence{
        values,analyzed_procedures:analyzed,missing_sources:missing,
        incomplete_table_context:table_context["table_dependency_coverage_complete"]!=true,
        table_context,
    })
}

/// Map only compatible explicit VAR Record filter operations, as Python
/// trace_filters.map_summary does; lookups are a separate evidence domain.
pub fn map_filter_summary(binding:&Value,procedure:&Value,summary:&Value,path:&str)
    ->Result<Value,String>{
    let record=regex::Regex::new(r"(?i)Record\s+(\d+)").map_err(|e|e.to_string())?;
    let mut formals=BTreeMap::new();
    for p in procedure["parameters"].as_array().into_iter().flatten(){
        if p["by_reference"]!=true{continue;}
        if let Some(c)=record.captures(p["data_type"].as_str().unwrap_or("")){
            formals.insert(p["name"].as_str().unwrap_or("").to_lowercase(),
                format!("Table {}",&c[1]));
        }
    }
    let mut mapped=serde_json::Map::new();
    for site in binding["call_sites"].as_array().into_iter().flatten(){
        let mut booleans=Vec::new();
        for a in site["arguments"].as_array().into_iter().flatten(){
            let value=a["argument"].as_str().unwrap_or("");
            if a["type_match"]=="compatible_literal"&&
                a["formal_type"].as_str().is_some_and(|s|s.eq_ignore_ascii_case("boolean"))&&
                (value.eq_ignore_ascii_case("true")||value.eq_ignore_ascii_case("false")){
                booleans.push((a["parameter"].as_str().unwrap_or("").to_string(),
                    value.eq_ignore_ascii_case("true")));
            }
        }
        for arg in site["arguments"].as_array().into_iter().flatten(){
            let formal=arg["parameter"].as_str().unwrap_or("");
            let key=formal.to_lowercase();
            let Some(table)=formals.get(&key) else{continue};
            let actual=arg["argument"].as_str().unwrap_or("").trim();
            if arg["by_reference"]!=true||arg["argument_record_type"].as_str()!=Some(table.as_str())||
                !crate::canonical_var_local::simple_name(actual){continue;}
            for event in summary["events"].as_array().into_iter().flatten(){
                if !event["record_variable"].as_str().is_some_and(|x|x.eq_ignore_ascii_case(formal)){continue;}
                let empty=Vec::new();
                let event_path=event["path"].as_array().unwrap_or(&empty);
                if !crate::canonical_var_local::compatible(event_path,&booleans){continue;}
                let operation=event["operation"].as_str().unwrap_or("");
                if !matches!(operation,"RESET"|"SETRANGE"|"SETFILTER"|"SETRANGE_CLEAR"){continue;}
                let line=site["line"].as_u64().ok_or("Invalid filter call site line")?.to_string();
                mapped.entry(line).or_insert_with(||json!([])).as_array_mut()
                    .ok_or("Invalid mapped filter list")?.push(json!({
                        "operation":operation,"record_variable":actual,"field":event["field"],
                        "arguments":event.get("arguments").cloned().unwrap_or(json!([])),
                        "callee_line":event["line"],"callee_source_file":path,
                        "callee_parameter":formal,"path":event_path,
                        "path_specialization":if event_path.is_empty(){"unconditional"}else{"call_site_boolean_arguments"},
                        "propagation":"bounded_interprocedural","runtime_evaluated":false
                    }));
            }
        }
    }
    Ok(Value::Object(mapped))
}
#[cfg(test)]
mod composition_tests{
    use super::*;
    #[test]
    fn record_filter_mapping_requires_matching_record_and_compatible_path(){
        let binding=json!({"call_sites":[{"line":20,"arguments":[
            {"parameter":"R","argument":"Header","by_reference":true,"argument_record_type":"Table 36"},
            {"parameter":"B","argument":"TRUE","formal_type":"Boolean","type_match":"compatible_literal"}
        ]}]});
        let procedure=json!({"parameters":[{"name":"R","data_type":"Record 36","by_reference":true}]});
        let summary=json!({"events":[
            {"record_variable":"R","operation":"SETRANGE","field":"No.","arguments":["X"],"line":8,
             "path":[{"if":"B","outcome":true}]},
            {"record_variable":"R","operation":"RESET","line":9,"path":[{"if":"B","outcome":false}]}
        ]});
        let result=map_filter_summary(&binding,&procedure,&summary,"source.txt").unwrap();
        assert_eq!(result["20"].as_array().unwrap().len(),1);
        assert_eq!(result["20"][0]["record_variable"],"Header");
        assert_eq!(result["20"][0]["operation"],"SETRANGE");
    }
}
