//! Python record_filters.annotate_record_lookup_conditions parity.
//! Adds path-specific FINDFIRST lookup alternatives to IF predicates.
//! Does not simulate runtime Record operations or canonical end-to-end effects.
use regex::Regex;
use serde_json::{json, Value};

pub fn annotate(nodes:&mut Value,lookups:&Value)->Result<usize,String>{
    let entries=lookups.as_array().ok_or("Record lookup list is missing")?;
    let matcher=Regex::new(
        r"(?i)(NOT\s+)?([A-Za-z_][A-Za-z0-9_@]*)\s*\.\s*FINDFIRST"
    ).map_err(|error|error.to_string())?;
    fn walk(node:&mut Value,lookups:&[Value],matcher:&Regex,count:&mut usize){
        match node{
            Value::Array(values)=>{
                for value in values {walk(value,lookups,matcher,count);}
            },
            Value::Object(fields)=>{
                if fields.get("type").and_then(Value::as_str)==Some("if"){
                    let condition=fields.get("condition").and_then(Value::as_str)
                        .unwrap_or("").to_string();
                    if let Some(capture)=matcher.captures(&condition){
                        if let Some(variable)=capture.get(2){
                            let variable=variable.as_str();
                            let line=fields.get("condition_span")
                                .and_then(|span|span.get("line_start"));
                            let candidates=lookups.iter().filter(|item|
                                item.get("record_variable").and_then(Value::as_str)
                                    .is_some_and(|name|name.eq_ignore_ascii_case(variable)))
                                .cloned().collect::<Vec<_>>();
                            let exact=candidates.iter().filter(|item|item.get("line")==line)
                                .cloned().collect::<Vec<_>>();
                            let selected=if exact.is_empty(){candidates}else{exact};
                            if !selected.is_empty(){
                                fields.insert("record_lookup".into(),json!({
                                    "record_variable":variable,
                                    "branch_meaning":if capture.get(1).is_some(){
                                        "no_matching_record"
                                    }else{"matching_record"},
                                    "lookup_paths":selected,
                                    "runtime_evaluated":false,
                                }));
                                *count+=1;
                            }
                        }
                    }
                }
                for value in fields.values_mut(){
                    if value.is_object()||value.is_array(){
                        walk(value,lookups,matcher,count);
                    }
                }
            },
            _=>{},
        }
    }
    let mut count=0;
    walk(nodes,entries,&matcher,&mut count);
    Ok(count)
}

#[cfg(test)]
mod tests{
    use super::*;
    #[test]
    fn condition_lookup_prefers_exact_line_and_not_branch(){
        let mut nodes=json!([
            {"type":"if","condition":"NOT Sales.FINDFIRST","condition_span":{"line_start":17},
             "then":[{"type":"expr"}]},
            {"type":"if","condition":"Sales.FINDFIRST","condition_span":{"line_start":99}}
        ]);
        let lookups=json!([
            {"record_variable":"sales","line":17,"path_conditions":["a"]},
            {"record_variable":"Sales","line":20,"path_conditions":["b"]},
        ]);
        assert_eq!(annotate(&mut nodes,&lookups).unwrap(),2);
        assert_eq!(nodes[0]["record_lookup"]["branch_meaning"],"no_matching_record");
        assert_eq!(nodes[0]["record_lookup"]["lookup_paths"].as_array().unwrap().len(),1);
        assert_eq!(nodes[0]["record_lookup"]["lookup_paths"][0]["line"],17);
        assert_eq!(nodes[1]["record_lookup"]["branch_meaning"],"matching_record");
        assert_eq!(nodes[1]["record_lookup"]["lookup_paths"].as_array().unwrap().len(),2);
        assert_eq!(nodes[0]["then"][0].get("record_lookup"),None);
    }
    #[test]
    fn unmatched_condition_does_not_forge_lookup(){
        let mut nodes=json!([{"type":"if","condition":"Customer.GET(1)"}]);
        assert_eq!(annotate(&mut nodes,&json!([])).unwrap(),0);
        assert!(nodes[0].get("record_lookup").is_none());
    }
}
