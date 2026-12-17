//! Compute Python filter_local cache descriptors from real source objects.
//! Table coverage remains explicitly incomplete until full graph dependencies.
use serde_json::{json,Map,Value};
use std::collections::{BTreeMap,BTreeSet};
pub struct FilterCacheEvidence{
    pub values:BTreeMap<String,Value>,
    pub analyzed_procedures:usize,
    pub missing_sources:Vec<String>,
    pub incomplete_table_context:bool,
}
pub fn analyze(report:&crate::canonical_procedures::ProcedureEvidenceReport,
    trace:&crate::canonical_index::Traversal,
    blocks:&BTreeMap<(String,u32),String>,
    origins:&crate::canonical_source::SourceIndex,
    identity:&str)->Result<FilterCacheEvidence,String>{
    let mut affected=BTreeSet::new();
    for edge in &trace.call_edges{
        if edge.src.contains('.')&&edge.dst.contains('.'){
            affected.insert(edge.src.clone());affected.insert(edge.dst.clone());
        }
    }
    let mut tables=Map::new();
    for ((kind,id),source) in blocks{
        if kind!="table"{continue;}
        let key=format!("Table {id}");
        let Some(origin)=origins.origins.get(&key) else{continue};
        if crate::hash(source.as_bytes())!=origin.raw_block_sha256{
            return Err(format!("Table source digest mismatch: {key}"));
        }
        let mut table=crate::canonical_table::parse_table_metadata(source,&origin.source_path)?;
        if let Some(fields)=table["fields"].as_object_mut(){
            for field in fields.values_mut(){
                let line=field["line"].as_u64().ok_or("Missing Table field line")?;
                field["line"]=json!(line+origin.object_line_offset as u64);
            }
        }
        tables.insert(id.to_string(),table);
    }
    let table_json=Value::Object(tables);
    let mut values=BTreeMap::new();
    let mut source_cache=BTreeMap::<(String,u32),Value>::new();
    let mut missing=Vec::new();
    let mut analyzed=0usize;
    for row in &report.procedures{
        if !affected.contains(&row.node){continue;}
        let Some((object,procedure))=row.node.split_once('.') else{continue};
        let Some((kind,id))=object.rsplit_once(' ') else{continue};
        let id=id.parse::<u32>().map_err(|e|e.to_string())?;
        let key=(kind.to_lowercase(),id);
        let (Some(raw),Some(path))=(blocks.get(&key),row.source_path.as_deref()) else{
            missing.push(row.node.clone());continue;
        };
        if !source_cache.contains_key(&key){
            source_cache.insert(key.clone(),crate::canonical_parser::parse_nav_text(raw,path)?);
        }
        let parsed=source_cache.get(&key).ok_or("Source parser cache missing")?;
        let Some(procedure_data)=parsed["procedures"].as_array()
            .into_iter().flatten()
            .find(|p|p["name"].as_str().is_some_and(|s|s.eq_ignore_ascii_case(procedure))) else{
            missing.push(row.node.clone());continue;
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
        incomplete_table_context:true,
    })
}
