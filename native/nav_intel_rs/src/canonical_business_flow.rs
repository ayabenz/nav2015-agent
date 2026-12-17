//! Exact source-level branch effect classification and process inventory
//! projection from verified native condition_analysis. No Python candidate
//! values enter this stage; unknown source metadata fails closed.
use regex::Regex;
use serde_json::{json,Value,Map};
use std::collections::{BTreeMap,BTreeSet};
use std::sync::OnceLock;

fn classifiers()->&'static Vec<(&'static str,Regex)>{
    static PATTERNS:OnceLock<Vec<(&'static str,Regex)>>=OnceLock::new();
    PATTERNS.get_or_init(||[
        ("error",r"(?i)\bERROR\s*\("),
        ("message",r"(?i)\bMESSAGE\s*\("),
        ("confirmation",r"(?i)\bCONFIRM\s*\("),
        ("exit",r"(?i)\bEXIT\s*(?:\([^;]*\))?\s*;?"),
        ("commit",r"(?i)\bCOMMIT\s*;"),
        ("record_write",r"(?i)\b[A-Za-z_][A-Za-z0-9_@]*\s*\.\s*(?:INSERT|MODIFY|DELETE|RENAME|DELETEALL|MODIFYALL)\s*(?:\(|;|$)"),
        ("record_validation",r"(?i)\b[A-Za-z_][A-Za-z0-9_@]*\s*\.\s*(?:VALIDATE|TESTFIELD|FIELDERROR)\s*\("),
        ("record_filter",r"(?i)\b[A-Za-z_][A-Za-z0-9_@]*\s*\.\s*(?:SETRANGE|SETFILTER|RESET|SETCURRENTKEY)\s*(?:\(|;|$)"),
        ("record_lookup",r"(?i)\b[A-Za-z_][A-Za-z0-9_@]*\s*\.\s*(?:GET|FIND|FINDFIRST|FINDLAST|FINDSET|ISEMPTY|COUNT)\s*(?:\(|;|$)"),
        ("record_calculation",r"(?i)\b[A-Za-z_][A-Za-z0-9_@]*\s*\.\s*(?:CALCFIELDS|CALCSUMS)\s*\("),
        ("object_run",r"(?i)\b(?:CODEUNIT|REPORT|PAGE)\s*\.\s*RUN\w*\s*\("),
    ].iter().map(|(name,pattern)|(*name,Regex::new(pattern).expect("static regex"))).collect())
}
fn walk(node:&Value,path:&[String],certainty:&str,out:&mut Vec<Value>){
    if let Some(children)=node.as_array(){
        for child in children{walk(child,path,certainty,out);}
        return;
    }
    let Some(obj)=node.as_object() else{return};
    match obj.get("type").and_then(Value::as_str).unwrap_or(""){
        "statement"=>{
            let source=obj.get("source").and_then(Value::as_str).unwrap_or("");
            for (action,regex) in classifiers(){
                if regex.is_match(source){
                    out.push(json!({
                        "action":action,"source":source,
                        "line_start":obj.get("line_start").cloned().unwrap_or(Value::Null),
                        "line_end":obj.get("line_end").cloned().unwrap_or(Value::Null),
                        "branch_path":path,"certainty":certainty,"runtime_executed":false
                    }));
                }
            }
        },
        "block"=>walk(&node["children"],path,certainty,out),
        "if"=>{
            let condition=node["condition"].as_str().unwrap_or("").trim();
            let mut true_path=path.to_vec();
            true_path.push(format!("IF ({condition}) THEN"));
            walk(&node["true_branch"],&true_path,"condition_not_evaluated",out);
            if !node["false_branch"].is_null(){
                let mut false_path=path.to_vec();
                false_path.push(format!("IF ({condition}) ELSE"));
                walk(&node["false_branch"],&false_path,"condition_not_evaluated",out);
            }
        },
        "case"=>{
            let expression=node["expression"].as_str().unwrap_or("").trim();
            if let Some(arms)=node["arms"].as_array(){
                for arm in arms{
                    let labels=arm["labels"].as_str().unwrap_or("").trim();
                    let mut next=path.to_vec();
                    next.push(format!("CASE ({expression}) = {labels}"));
                    walk(&arm["body"],&next,"case_not_evaluated",out);
                }
            }
            if !node["default"].is_null(){
                let mut next=path.to_vec();
                next.push(format!("CASE ({expression}) ELSE"));
                walk(&node["default"],&next,"case_not_evaluated",out);
            }
        },
        _=>{},
    }
}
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
    let mut flow=Vec::with_capacity(rows.len());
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
        walk(&analysis["nodes"],&[],"procedure_reachable_not_runtime_proven",&mut effects);
        for effect in &effects{
            let action=effect["action"].as_str().ok_or("Effect action missing")?;
            inc(&mut effect_counts,action);
        }
        let mut source_info=Map::new();
        for key in ["source_path","source_label","object_name"]{
            source_info.insert(key.into(),source.get(key).cloned().unwrap_or(Value::Null));
        }
        flow.push(json!({
            "procedure":row["node"],"object_node":row["object_node"],
            "origin":row["origin"],"depth":row["depth"],
            "call_path":row["call_path"],
            "source_status":status,"source":source_info,
            "table_usage":row["table_usage"],"effects":effects,
            "effect_count":effects.len(),"condition_analysis_status":"analyzed",
            "runtime_executed":false
        }));
    }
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
    Ok(rows.len())
}
#[cfg(test)]
mod tests{
    use super::*;
    #[test]
    fn preserves_python_branch_order_and_nested_certainty(){
        let mut output=Vec::new();
        let tree=json!([{"type":"if","condition":"Flag","true_branch":{
            "type":"statement","source":"MESSAGE('ok');","line_start":4,"line_end":4
        },"false_branch":{"type":"block","children":[
            {"type":"statement","source":"Customer.MODIFY;","line_start":6,"line_end":6}
        ]}}]);
        walk(&tree,&[],"procedure_reachable_not_runtime_proven",&mut output);
        assert_eq!(output.len(),2);
        assert_eq!(output[0]["action"],"message");
        assert_eq!(output[0]["branch_path"],json!(["IF (Flag) THEN"]));
        assert_eq!(output[1]["action"],"record_write");
        assert_eq!(output[1]["certainty"],"condition_not_evaluated");
    }
}
