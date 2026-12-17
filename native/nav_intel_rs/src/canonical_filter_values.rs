//! Rust translation of Python filter_value_resolution.enrich_record_filter_values.
//! Static symbolic provenance only; no NAV database evaluation.
use regex::Regex;
use serde_json::{json, Value};
use std::collections::BTreeSet;
use std::sync::OnceLock;

fn string(value:&Value)->String {
    value.as_str().map(str::to_string).unwrap_or_else(||value.to_string())
}
fn path_compatible(assignment:&Value,target:&Value)->bool{
    let (Some(a),Some(b))=(assignment.as_array(),target.as_array()) else{return false};
    a.len()<=b.len()&&a.iter().zip(b).all(|(x,y)|x==y)
}
fn literal(expr:&str)->bool{
    let quoted=expr.starts_with('\'')&&expr.ends_with('\'')&&
        expr.len()>=2&&!expr.as_bytes()[expr.len()-2].eq(&b'\'');
    let builtin=["TRUE","FALSE","NULL"].iter().any(|v|expr.eq_ignore_ascii_case(v));
    static NUMBER_RE:OnceLock<Regex>=OnceLock::new();
    let number=NUMBER_RE.get_or_init(||Regex::new(r"^-?\d+(?:\.\d+)?$").unwrap())
        .is_match(expr);
    quoted||builtin||number
}
fn identifier(expr:&str)->bool{
    static IDENTIFIER_RE:OnceLock<Regex>=OnceLock::new();
    IDENTIFIER_RE.get_or_init(||Regex::new(r"^[A-Za-z_][A-Za-z0-9_@]*$").unwrap())
        .is_match(expr)
}
fn resolve(expr:&str,events:&[Value],line:i64,path:&Value,seen:&BTreeSet<String>)->Value{
    let raw=expr.trim();
    if literal(raw){return json!({"status":"literal","expression":raw,
        "resolved_value":raw,"evaluated":false});}
    if !identifier(raw){return json!({"status":"symbolic_expression","expression":raw,
        "evaluated":false});}
    let key=raw.to_lowercase();
    if seen.contains(&key){return json!({"status":"cycle","variable":raw,"evaluated":false});}
    let mut selected:Option<&Value>=None;
    let mut best_line=i64::MIN;
    for event in events {
        let event_line=event["line"].as_i64().unwrap_or(0);
        let kind=event["kind"].as_str().unwrap_or("");
        if event["target_key"].as_str()!=Some(&key)||event_line>line||
            !["explicit_assignment","interprocedural_var_mutation"].contains(&kind)||
            !path_compatible(event.get("path").unwrap_or(&Value::Null),path) &&
            !(event.get("path").is_none()&&path_compatible(&json!([]),path)){
            continue;
        }
        if event_line>best_line{best_line=event_line;selected=Some(event);}
    }
    let Some(selected)=selected else{
        return json!({"status":"unresolved_variable","variable":raw,"evaluated":false});
    };
    let mut next=seen.clone();next.insert(key);
    let expression=selected.get("expression").map(string).unwrap_or_default();
    let upstream=resolve(&expression,events,
        selected["line"].as_i64().unwrap_or(line),
        selected.get("path").unwrap_or(&json!([])),&next);
    let status=match upstream["status"].as_str().unwrap_or(""){
        "literal"|"resolved_symbolically"=>"resolved_symbolically",
        _=>"partially_resolved",
    };
    json!({
        "status":status,"variable":raw,
        "assignment":{
            "expression":selected.get("expression"),
            "line":selected.get("line"),
            "source_file":selected.get("source_file"),
            "kind":selected.get("kind"),
        },
        "upstream":upstream,"evaluated":false,
    })
}
fn option_identifier(text:&str)->String{
    text.trim().trim_matches('"').replace("\"\"","\"")
}
fn resolve_argument(
    expression:&str,field_resolution:&Value,events:&[Value],
    line:i64,path:&Value,option_re:&Regex,
)->Value{
    if let Some(matched)=option_re.captures(expression.trim()){
        if field_resolution["resolution"]=="resolved"{
            let field=option_identifier(matched.name("field").map(|m|m.as_str()).unwrap_or(""));
            let qualifier=option_identifier(matched.name("qualifier").map(|m|m.as_str()).unwrap_or(""));
            let option=option_identifier(matched.name("option").map(|m|m.as_str()).unwrap_or(""));
            let expected=field_resolution["field"].as_str().unwrap_or("");
            if field.eq_ignore_ascii_case(expected)||qualifier.eq_ignore_ascii_case(expected){
                let allowed=field_resolution["option_values"].as_array().cloned().unwrap_or_default();
                let found=allowed.iter().find(|value|
                    value.as_str().is_some_and(|v|v.eq_ignore_ascii_case(&option)));
                return json!({
                    "status":if found.is_some(){"resolved_option"}else{"unverified_option"},
                    "kind":"option_member","field":field_resolution.get("field"),
                    "option":option,"resolved_value":found,
                    "allowed_values":allowed,"evaluated":false
                });
            }
        }
    }
    resolve(expression,events,line,path,&BTreeSet::new())
}
fn template(expression:&str,arguments:&[String],resolutions:&[Value])->Value{
    let re=Regex::new(r"%([1-9]\d*)").unwrap();
    let indices=re.captures_iter(expression).filter_map(|m|
        m.get(1).and_then(|v|v.as_str().parse::<usize>().ok()))
        .collect::<BTreeSet<_>>();
    let mut bindings=Vec::new();
    for idx in indices{
        if idx>=arguments.len(){
            bindings.push(json!({"placeholder":format!("%{idx}"),"status":"missing_argument"}));
        }else{
            bindings.push(json!({"placeholder":format!("%{idx}"),
                "argument":arguments[idx],
                "argument_resolution":resolutions.get(idx),
                "status":"bound"}));
        }
    }
    let complete=bindings.iter().all(|row|row["status"]=="bound");
    json!({"template":expression,"placeholder_bindings":bindings,
        "status":if complete{"resolved_symbolically"}else{"incomplete"},
        "evaluated":false,
        "meaning":"C/AL SETFILTER placeholders are linked to arguments; NAV filter syntax is not executed"})
}
fn add_provenance(item:&mut Value,events:&[Value],line:i64,path:&Value,
    option_re:&Regex)->Result<(),String>{
    let operation=item["operation"].as_str().unwrap_or("").to_string();
    if !["SETRANGE","SETFILTER"].contains(&operation.as_str()){return Ok(());}
    let arguments=item["arguments"].as_array().cloned().unwrap_or_default()
        .iter().map(string).collect::<Vec<_>>();
    let fields=item.get("field_resolution").cloned().unwrap_or(Value::Null);
    let resolved=arguments.iter().map(|arg|
        resolve_argument(arg,&fields,events,line,path,option_re)).collect::<Vec<_>>();
    item["argument_value_resolution"]=json!(resolved);
    if operation=="SETFILTER"&&!arguments.is_empty(){
        item["setfilter_interpretation"]=template(&arguments[0],&arguments,&resolved);
    }
    Ok(())
}
pub fn enrich(filters:&mut Value,assignments:&Value)->Result<(),String>{
    let events=assignments.get("events").and_then(Value::as_array)
        .ok_or("Assignment analysis events unavailable")?;
    let option_re=Regex::new(
        r#"(?i)^(?:(?P<var>[A-Za-z_][A-Za-z0-9_@]*)\s*\.\s*)?(?P<field>"(?:[^"]|"")*"|[A-Za-z_][A-Za-z0-9_ ]*)\s*::\s*(?:(?P<qualifier>"(?:[^"]|"")*"|[A-Za-z_][A-Za-z0-9_ ]*)\s*::\s*)?(?P<option>"(?:[^"]|"")*"|[A-Za-z_][A-Za-z0-9_ ]*)$"#
    ).map_err(|e|e.to_string())?;
    if let Some(rows)=filters.get_mut("events").and_then(Value::as_array_mut){
        for row in rows{
            let line=row["line"].as_i64().unwrap_or(0);
            let path=row.get("path").cloned().unwrap_or(json!([]));
            add_provenance(row,events,line,&path,&option_re)?;
        }
    }
    if let Some(lookups)=filters.get_mut("lookups").and_then(Value::as_array_mut){
        for lookup in lookups{
            let parent_line=lookup["line"].as_i64().unwrap_or(0);
            let path=lookup.get("path_conditions").cloned().unwrap_or(json!([]));
            if let Some(active)=lookup.get_mut("active_filters").and_then(Value::as_array_mut){
                for item in active{
                    if item.get("argument_value_resolution").is_some(){continue;}
                    let line=item["line"].as_i64().unwrap_or(parent_line);
                    add_provenance(item,events,line,&path,&option_re)?;
                }
            }
        }
    }
    filters["value_provenance"]=json!({
        "analysis":"path_sensitive_symbolic_assignment_resolution",
        "runtime_evaluated":false,
        "limitations":[
            "Only explicit assignment events from the assignment-flow analyzer are considered.",
            "Only simple identifier aliases and literals are resolved; other expressions remain symbolic.",
            "Assignments must precede the filter operation and have a compatible static branch path.",
            "Procedure side effects, database values, triggers, WITH scope and implicit conversions are not evaluated."
        ]
    });
    Ok(())
}

#[cfg(test)]
mod tests{
    use super::*;
    #[test]
    fn symbolic_filter_provenance_follows_assignment_and_path(){
        let mut filters=json!({"events":[{"operation":"SETRANGE","arguments":["CustomerNo"],
            "line":20,"path":[]}],"lookups":[]});
        let assignments=json!({"events":[{"kind":"explicit_assignment","target_key":"customerno",
            "expression":"'C100'","line":10,"path":[],"source_file":"demo.txt"}]});
        enrich(&mut filters,&assignments).unwrap();
        assert_eq!(filters["events"][0]["argument_value_resolution"][0]["status"],
            "resolved_symbolically");
        assert_eq!(filters["events"][0]["argument_value_resolution"][0]["upstream"]["resolved_value"],"'C100'");
        assert_eq!(filters["value_provenance"]["runtime_evaluated"],false);
    }
    #[test]
    fn setfilter_placeholder_reports_missing_argument(){
        let mut filters=json!({"events":[{"operation":"SETFILTER",
            "arguments":["%1&%2","42"],"line":4,"path":[]}],"lookups":[]});
        enrich(&mut filters,&json!({"events":[]})).unwrap();
        assert_eq!(filters["events"][0]["setfilter_interpretation"]["status"],"incomplete");
        assert_eq!(filters["events"][0]["setfilter_interpretation"]["placeholder_bindings"][1]["status"],"missing_argument");
    }
}
