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
/// Output key is exactly Python memoize("var_local", [source, procedure], compute).
pub fn cache_entry(identity:&str,source:&Value,parsed:&Value,procedure_name:&str)
    ->Result<Option<(String,Value)>,String>{
    let Some(value)=analyze_no_var_procedure(parsed,procedure_name)? else{return Ok(None)};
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
            "procedures":[{"name":"Run","parameters":[{"name":"X","by_reference":true}],
                "raw":"PROCEDURE Run(VAR X : Integer);\nBEGIN\n X:=10;\nEND;"}]});
        assert!(analyze_no_var_procedure(&parsed,"Run").unwrap().is_none());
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
