//! Exact Python trace_interprocedural.var_local cache for procedures without
//! VAR formals. Procedures with VAR formals are explicitly unimplemented until
//! Python's CFG + assignment_flow semantics are fully ported; NEVER emit a
//! synthetic empty mutation list for such procedures.
use serde_json::{json,Map,Value};

/// Python source_discovery._resolve_source returns
/// {"status":"resolved", **catalog_item}. The insertion order matters for
/// Python's json.dumps SHA256 cache descriptor.
pub fn resolved_source_descriptor(source_public:&Value,raw_block:&str)->Result<Value,String>{
    let get=|name:&str|source_public.get(name).cloned()
        .ok_or_else(||format!("Missing source provenance {name}"));
    if source_public.get("status").and_then(Value::as_str)!=Some("resolved"){
        return Err("Only resolved source can be a var_local descriptor".into());
    }
    let mut map=Map::new();
    map.insert("status".into(),json!("resolved"));
    for key in ["source_path","source_label","object_name","object_line_offset"]{
        map.insert(key.into(),get(key)?);
    }
    map.insert("raw_block".into(),json!(raw_block));
    map.insert("procedures".into(),get("procedures")?);
    Ok(Value::Object(map))
}
pub fn analyze_no_var_procedure(parsed:&Value,procedure_name:&str)->Result<Option<Value>,String>{
    let procedures=parsed.get("procedures").and_then(Value::as_array)
        .ok_or("Parsed source procedures missing")?;
    let found=procedures.iter().filter(|entry|entry["name"].as_str()
        .is_some_and(|name|name.eq_ignore_ascii_case(procedure_name)))
        .collect::<Vec<_>>();
    if found.len()!=1{return Err(format!("Ambiguous/missing procedure {procedure_name}"));}
    let procedure=found[0];
    let parameters=procedure["parameters"].as_array().ok_or("Missing formal parameters")?;
    if parameters.iter().any(|p|p["by_reference"]==true){return Ok(None);}
    let raw=procedure["raw"].as_str().ok_or("Missing procedure body")?;
    if !raw.lines().any(|line|line.trim().eq_ignore_ascii_case("BEGIN")){
        // Python var_mutation.py raises ValueError before producing any cache.
        return Ok(None);
    }
    let object=&parsed["object"];
    let kind=object["type"].as_str().ok_or("Missing object kind")?;
    let id=object["id"].as_u64().ok_or("Missing object ID")?;
    let formal=procedure["name"].as_str().ok_or("Missing formal name")?;
    Ok(Some(json!({
        "analysis":"static_var_parameter_mutation_summary",
        "callee":format!("{kind} {id}.{formal}"),
        "var_parameters":[],
        "runtime_evaluated":false,
        "limitations":[
            "Explicit := assignments and caller-supplied mapped call effects to a VAR parameter or its qualified fields are summarized.",
            "Nested procedure calls are included only when the caller supplies a validated call_effects map; triggers, database writes and implicit side effects are not propagated.",
            "No expression is evaluated; assigned values remain symbolic.",
            "No mutation found means no supported explicit assignment was detected, not proof of immutability."
        ]
    })))
}
/// When VAR formals are present, reproduce Python var_mutation.py:
/// parse only the procedure BEGIN body, run path-sensitive assignment_flow,
/// and retain explicit assignments to each formal or its Record fields.
/// Nested mapped CALL effects are absent here, exactly as the Python seed
/// analyze_trace_call_edges passes call_effects=None.
pub fn analyze_full_procedure(parsed:&Value,procedure_name:&str,
    source_file:&str)->Result<Option<Value>,String>{
    analyze_procedure_with_effects(parsed,procedure_name,source_file,&json!({}))
}
/// Recompute a VAR summary with caller-relative mapped effects, as in each Python composition round.
pub fn analyze_procedure_with_effects(parsed:&Value,procedure_name:&str,
    source_file:&str,call_effects:&Value)->Result<Option<Value>,String>{
    let procedures=parsed["procedures"].as_array().ok_or("Missing procedures")?;
    let matches=procedures.iter().filter(|p|p["name"].as_str()
        .is_some_and(|n|n.eq_ignore_ascii_case(procedure_name)))
        .collect::<Vec<_>>();
    if matches.len()!=1{return Err("Missing/ambiguous VAR mutation procedure".into());}
    let procedure=matches[0];
    let parameters=procedure["parameters"].as_array().ok_or("Missing procedure parameters")?;
    let formals=parameters.iter().filter(|p|p["by_reference"]==true).collect::<Vec<_>>();
    if formals.is_empty(){return analyze_no_var_procedure(parsed,procedure_name);}
    let raw=procedure["raw"].as_str().ok_or("Procedure has no raw source")?;
    let lines=raw.lines().collect::<Vec<_>>();
    let Some(begin)=lines.iter().position(|line|line.trim().eq_ignore_ascii_case("BEGIN"))
        else{return Ok(None)};
    let body=lines[begin..].join("\n");
    let offset=procedure["line_start"].as_u64()
        .ok_or("Missing procedure line start")? as usize +begin-1;
    let mut tree=crate::canonical_cfg::analyze(
        &body,None,None,None,None,source_file,offset)?;
    let flow=crate::canonical_assignment::analyze(
        &mut tree["nodes"],source_file,call_effects,128)?;
    let events=flow["events"].as_array().ok_or("Assignment events missing")?;
    let mut summaries=Vec::new();
    for formal in formals{
        let name=formal["name"].as_str().ok_or("Formal parameter name missing")?;
        let normalized=name.chars().filter(|c|!c.is_whitespace())
            .collect::<String>().to_lowercase();
        let mut effects=Vec::new();
        for event in events{
            let kind=event["kind"].as_str().unwrap_or("");
            if kind!="explicit_assignment"&&kind!="interprocedural_var_mutation"{continue;}
            let target_key=event["target_key"].as_str().unwrap_or("");
            let field=target_key.starts_with(&format!("{normalized}."));
            if target_key!=normalized&&!field{continue;}
            let interprocedural=event["interprocedural"].as_bool().unwrap_or(false);
            let effect_kind=if interprocedural&&target_key==normalized{
                "interprocedural_var_parameter_mutation"
            }else if interprocedural{
                "interprocedural_record_field_mutation"
            }else if target_key==normalized{
                "explicit_var_parameter_assignment"
            }else{
                "explicit_record_field_mutation"
            };
            effects.push(json!({
                "target":event["target"],
                "expression":event["expression"],
                "line":event["line"],
                "path":event.get("path").cloned().unwrap_or(json!([])),
                "source_file":event.get("source_file").cloned(),
                "evaluated":false,
                "effect_kind":effect_kind,
                "interprocedural":interprocedural,
                "callee_line":event.get("callee_line").cloned(),
                "callee_parameter":event.get("callee_parameter").cloned(),
                "mapping":event.get("mapping").cloned()
            }));
        }
        let state=if effects.is_empty(){
            "no_explicit_mutation_found"
        }else{"explicit_mutations_found"};
        summaries.push(json!({
            "parameter":name,"formal_type":formal["data_type"],
            "mutations":effects,"mutation_state":state
        }));
    }
    Ok(Some(json!({
        "analysis":"static_var_parameter_mutation_summary",
        "callee":format!("{} {}.{}",parsed["object"]["type"].as_str()
            .ok_or("Missing NAV object type")?,
            parsed["object"]["id"].as_u64().ok_or("Missing NAV ID")?,
            procedure["name"].as_str().ok_or("Missing procedure name")?),
        "var_parameters":summaries,
        "runtime_evaluated":false,
        "limitations":[
            "Explicit := assignments and caller-supplied mapped call effects to a VAR parameter or its qualified fields are summarized.",
            "Nested procedure calls are included only when the caller supplies a validated call_effects map; triggers, database writes and implicit side effects are not propagated.",
            "No expression is evaluated; assigned values remain symbolic.",
            "No mutation found means no supported explicit assignment was detected, not proof of immutability."
        ]
    })))
}
/// Output key is exactly Python memoize("var_local", [source, procedure], compute).
pub fn cache_entry(identity:&str,source:&Value,parsed:&Value,procedure_name:&str)
    ->Result<Option<(String,Value)>,String>{
    let Some(value)=analyze_full_procedure(parsed,procedure_name,
        source["source_path"].as_str().ok_or("Missing source_file")?)? else{return Ok(None)};
    let inputs=json!([source,procedure_name]);
    let key=crate::canonical_cache::local_cache_key(identity,"var_local",&inputs)?;
    Ok(Some((key,value)))
}
#[cfg(test)]
mod tests{
    use super::*;
    #[test]
    fn no_var_procedure_python_exact_shape(){
        let parsed=json!({"object":{"type":"Codeunit","id":80},
            "procedures":[{"name":"Run","parameters":[],
                "raw":"PROCEDURE Run@1();\nBEGIN\n  EXIT;\nEND;"}]});
        let result=analyze_no_var_procedure(&parsed,"Run").unwrap().unwrap();
        assert_eq!(result["analysis"],"static_var_parameter_mutation_summary");
        assert_eq!(result["callee"],"Codeunit 80.Run");
        assert_eq!(result["var_parameters"],json!([]));
        assert_eq!(result["limitations"].as_array().unwrap().len(),4);
    }
    #[test]
    fn cannot_claim_var_effect_without_assignment_flow(){
        let parsed=json!({"object":{"type":"Codeunit","id":80},
            "procedures":[{"name":"Run","line_start":1,"parameters":[{"name":"X","by_reference":true}],
                "raw":"PROCEDURE Run(VAR X : Integer);\nBEGIN\n X:=10;\nEND;"}]});
        assert!(analyze_no_var_procedure(&parsed,"Run").unwrap().is_none());
        let summary=analyze_full_procedure(&parsed,"Run","codeunit80.txt")
            .unwrap().unwrap();
        assert_eq!(summary["var_parameters"][0]["mutation_state"],
            "explicit_mutations_found");
        assert_eq!(summary["var_parameters"][0]["mutations"][0]["expression"],"10");
    }
    #[test]
    fn source_descriptor_has_python_field_order(){
        let source=json!({"status":"resolved","source_path":"file.txt",
            "source_label":"file.txt","object_name":"Test",
            "object_line_offset":0,"procedures":{}});
        let descriptor=resolved_source_descriptor(&source,"OBJECT Codeunit 80 Test").unwrap();
        let text=crate::canonical_cache::python_json(&descriptor).unwrap();
        assert!(text.starts_with("{\"status\": \"resolved\", \"source_path\": \"file.txt\""));
        assert!(text.contains("\"raw_block\": \"OBJECT Codeunit 80 Test\", \"procedures\""));
    }
}
