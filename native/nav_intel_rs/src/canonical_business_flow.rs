//! Exact source-level branch effect classification and process inventory
//! projection from verified native condition_analysis. No Python candidate
//! values enter this stage; unknown source metadata fails closed.
use serde_json::{json,Value,Map};
use std::collections::{BTreeMap,BTreeSet};

fn count_conditions(v:&Value,counts:&mut BTreeMap<String,u64>){
    if let Some(obj)=v.as_object(){
        if let Some(kind)=obj.get("type").and_then(Value::as_str){
            if kind=="if"||kind=="case"{*counts.entry(kind.into()).or_default()+=1;}
        }
        for value in obj.values(){
            if value.is_object()||value.is_array(){count_conditions(value,counts);}
        }
    }else if let Some(items)=v.as_array(){
        for item in items{count_conditions(item,counts);}
    }
}
fn inc(map:&mut BTreeMap<String,u64>,key:&str){
    *map.entry(key.into()).or_default()+=1;
}
pub fn populate(object:&mut Value)->Result<usize,String>{
    if object.get("business_flow").is_some()||object.get("process_summary").is_some(){
        return Err("Business flow already projected".into());
    }
    if object.get("origin_transitions").and_then(Value::as_array).is_none(){
        return Err("Actual pinned SQLite origin transitions required".into());
    }
    let rows=object["procedures"].as_array().ok_or("Verified procedures missing")?;
    if rows.len()!=998 || object["condition_analysis_count"]!=998 ||
       object["conditions_analyzed"]!=true{
        return Err("998 analyzed procedure rows required".into());
    }
    let mut origin_counts=BTreeMap::new();
    let mut status_counts=BTreeMap::new();
    let mut condition_counts=BTreeMap::from([("if".into(),0),("case".into(),0)]);
    let mut effect_counts=BTreeMap::new();
    let count=rows.len();
    let mut flow=Vec::with_capacity(count);
    for row in rows{
        let origin=row["origin"].as_str().ok_or("Missing real procedure graph origin")?;
        let source=row["source"].as_object().ok_or("Missing real procedure source")?;
        let status=source.get("status").and_then(Value::as_str)
            .ok_or("Missing procedure source resolution status")?;
        let analysis=&row["condition_analysis"];
        if analysis["status"]!="analyzed"{
            return Err("Non-analyzed Rust condition entry cannot be canonical".into());
        }
        inc(&mut origin_counts,origin);
        inc(&mut status_counts,status);
        count_conditions(&analysis["nodes"],&mut condition_counts);
        let mut effects=Vec::new();
        effects=crate::canonical_branch_effects::summarize_all(&analysis["nodes"]);
        for effect in &effects{
            let action=effect["action"].as_str().ok_or("Effect action missing")?;
            inc(&mut effect_counts,action);
        }
        let mut source_info=Map::new();
        for key in ["source_path","source_label","object_name"]{
            source_info.insert(key.into(),source.get(key).cloned().unwrap_or(Value::Null));
        }
        let effect_count=effects.len();
        flow.push(json!({
            "procedure":row["node"],"object_node":row["object_node"],
            "origin":row["origin"],"depth":row["depth"],
            "call_path":row["call_path"],
            "source_status":status,"source":source_info,
            "table_usage":row["table_usage"],"effects":effects,
            "effect_count":effect_count,"condition_analysis_status":"analyzed",
            "runtime_executed":false
        }));
    }
    // The accepted source-procedure artifact predates the Python canonical
    // order fix. Keep that immutable input intact; order the derived
    // business-flow rows using the exact canonical (depth, casefold(node)) key.
    // Do not recompute or rewrite accepted source/cache evidence.
    flow.sort_by(|a,b|{
        let da=a["depth"].as_u64().unwrap_or(u64::MAX);
        let db=b["depth"].as_u64().unwrap_or(u64::MAX);
        da.cmp(&db).then_with(||{
            a["procedure"].as_str().unwrap_or("").to_lowercase().cmp(
                &b["procedure"].as_str().unwrap_or("").to_lowercase())
        })
    });
    let mut table_nodes=BTreeSet::new();
    let mut table_usage_counts=BTreeMap::<String,i64>::new();
    let usage=object["table_usage_summary"].as_array()
        .ok_or("Exact Table aggregate missing")?;
    for row in usage{
        let table=row["table_node"].as_str().ok_or("Missing table node")?;
        table_nodes.insert(table);
        let kind=row["usage"].as_str().ok_or("Missing table usage")?;
        let count=row["count"].as_i64().ok_or("Missing table count")?;
        *table_usage_counts.entry(kind.into()).or_default()+=count;
    }
    let process=json!({
        "procedure_count":998,
        "call_edge_count":object["call_edges"].as_array().ok_or("Native CALL edges missing")?.len(),
        "origin_counts":origin_counts,
        "source_status_counts":status_counts,
        "table_count":table_nodes.len(),
        "table_usage_counts":table_usage_counts,
        "condition_node_counts":condition_counts,
        "branch_effect_counts":effect_counts,
        "business_flow_procedure_count":flow.len(),
        "origin_transition_count":object["origin_transitions"].as_array()
            .ok_or("Origin transitions missing")?.len(),
        "object_dispatch_target_count":object["object_dispatch_targets"].as_array()
            .ok_or("Object dispatch targets missing")?.len(),
        "unresolved_call_target_count":object["unresolved_call_targets"].as_array()
            .ok_or("Unresolved CALL targets missing")?.len()
    });
    object["business_flow"]=json!(flow);
    object["process_summary"]=process;
    Ok(count)
}
