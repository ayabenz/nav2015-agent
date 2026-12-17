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


/// Replace direct binding mutation groups with the current bounded callee summary.
pub fn binding_with_summary(binding:&Value,summary:&Value)->Result<Value,String>{
    let mut enriched=binding.clone();
    let sites=enriched["call_sites"].as_array_mut().ok_or("Missing call_sites")?;
    for site in sites {
        let mut groups=Vec::new();
        for arg in site["arguments"].as_array().into_iter().flatten(){
            if arg["by_reference"]!=true{continue;}
            let name=arg["parameter"].as_str().ok_or("Missing formal parameter")?;
            if let Some(effect)=summary["var_parameters"].as_array().into_iter().flatten()
                .find(|x|x["parameter"].as_str().is_some_and(|p|p.eq_ignore_ascii_case(name))){
                groups.push(json!({"parameter":name,"caller_argument":arg["argument"],
                    "caller_argument_record_type":arg["argument_record_type"],
                    "mutation_state":effect["mutation_state"],"mutations":effect["mutations"],
                    "propagation":"symbolic_only"}));
            }
        }
        site["var_parameter_effects"]=json!(groups);
    }
    Ok(enriched)
}
/// Native effect mapping, ported from the repository's existing Rust wheel.
/// Uses insertion-ordered JSON maps for Python-compatible condition key hashing.

fn value_str<'a>(v: &'a Value, key: &str) -> &'a str {
    v.get(key).and_then(Value::as_str).unwrap_or("")
}
fn normalized(v: &str) -> String {
    v.chars().filter(|c| !c.is_whitespace()).flat_map(char::to_lowercase).collect()
}
fn predicate(condition: &str, formal: &str) -> Option<bool> {
    let c = normalized(condition);
    let f = normalized(formal);
    if [f.clone(), format!("{f}=true"), format!("{f}<>false"),
        format!("true={f}"), format!("false<>{f}")].contains(&c) { return Some(true); }
    if [format!("not{f}"), format!("{f}=false"), format!("{f}<>true"),
        format!("false={f}"), format!("true<>{f}")].contains(&c) { return Some(false); }
    None
}
pub(crate) fn simple_name(name: &str) -> bool {
    if name.starts_with('"') && name.ends_with('"') && name.len() > 2 {
        return !name[1..name.len()-1].contains('"');
    }
    let mut chars = name.chars();
    let Some(first) = chars.next() else { return false; };
    if !(first.is_ascii_alphabetic() || first == '_') { return false; }
    chars.all(|c| c.is_ascii_alphanumeric() || c == '_' || c == '@')
}
pub(crate) fn compatible(path: &[Value], bool_args: &[(String, bool)]) -> bool {
    let mut unresolved = false;
    for step in path {
        let Some(condition) = step.get("if").and_then(Value::as_str) else {
            unresolved = true; continue;
        };
        let Some(outcome) = step.get("outcome").and_then(Value::as_bool) else {
            unresolved = true; continue;
        };
        let mut matched = false;
        for (formal, actual) in bool_args {
            if let Some(positive) = predicate(condition, formal) {
                matched = true;
                if (if positive { *actual } else { !*actual }) != outcome { return false; }
            }
        }
        if !matched { unresolved = true; }
    }
    !unresolved
}

pub fn map_call_effects(binding: &Value) -> Value {
    let mut output = Map::new();
    if let Some(sites) = binding.get("call_sites").and_then(Value::as_array) {
        for site in sites {
            let line = site.get("line").and_then(Value::as_i64).unwrap_or(0);
            if line <= 0 { continue; }
            let line_key = line.to_string();
            let mut bool_args = Vec::new();
            if let Some(arguments) = site.get("arguments").and_then(Value::as_array) {
                for arg in arguments {
                    let literal = value_str(arg, "argument");
                    if value_str(arg, "type_match") == "compatible_literal"
                        && value_str(arg, "formal_type").eq_ignore_ascii_case("boolean")
                        && (literal.eq_ignore_ascii_case("true") || literal.eq_ignore_ascii_case("false")) {
                        bool_args.push((value_str(arg, "parameter").to_string(), literal.eq_ignore_ascii_case("true")));
                    }
                }
            }
            let Some(groups) = site.get("var_parameter_effects").and_then(Value::as_array) else { continue; };
            for group in groups {
                let actual = value_str(group, "caller_argument").trim();
                if !simple_name(actual) { continue; }
                let formal = value_str(group, "parameter").trim();
                let prefix = formal.to_lowercase();
                let Some(mutations) = group.get("mutations").and_then(Value::as_array) else { continue; };
                for mutation in mutations {
                    let empty = Vec::new();
                    let path = mutation.get("path").and_then(Value::as_array)
                        .filter(|p| !p.is_empty()).unwrap_or(&empty);
                    if !compatible(path, &bool_args) { continue; }
                    let target = value_str(mutation, "target").trim();
                    let lower_target = target.to_lowercase();
                    let (caller_target, mapping) = if lower_target == prefix {
                        (actual.to_string(), "var_scalar_argument")
                    } else if lower_target.starts_with(&(prefix.clone() + ".")) {
                        let Some(suffix) = target.get(formal.len()..) else { continue; };
                        (format!("{actual}{suffix}"), "var_record_field_argument")
                    } else { continue; };
                    let effect = json!({
                        "target": caller_target,
                        "expression": mutation.get("expression").cloned().unwrap_or(json!("")),
                        "callee_line": mutation.get("line").cloned().unwrap_or(Value::Null),
                        "callee_source_file": mutation.get("source_file").cloned().unwrap_or(Value::Null),
                        "callee_parameter": formal,
                        "mapping": mapping,
                        "conditional": false,
                        "path_specialization": if path.is_empty() { "unconditional" } else { "call_site_boolean_arguments" },
                        "callee_path": path,
                        "runtime_evaluated": false
                    });
                    if !output.contains_key(&line_key) { output.insert(line_key.clone(), json!([])); }
                    output.get_mut(&line_key).unwrap().as_array_mut().unwrap().push(effect);
                }
            }
        }
    }
    Value::Object(output)
}

#[cfg(test)]
mod mapped_effect_tests {
    use super::*;
    #[test]
    fn maps_only_compatible_boolean_paths(){
        let binding=json!({"call_sites":[{"line":12,"arguments":[
            {"parameter":"X","argument":"Header","by_reference":true},
            {"parameter":"DoPost","argument":"TRUE","formal_type":"Boolean","type_match":"compatible_literal"}
        ]}]});
        let summary=json!({"var_parameters":[{"parameter":"X","mutation_state":"explicit_mutations_found",
            "mutations":[
                {"target":"X.Field","expression":"1","line":9,"path":[{"if":"DoPost","outcome":true}]},
                {"target":"X.Field","expression":"2","line":10,"path":[{"if":"DoPost","outcome":false}]},
                {"target":"X.Field","expression":"3","line":11,"path":[{"if":"Unknown","outcome":true}]}
            ]}]});
        let effects=map_call_effects(&binding_with_summary(&binding,&summary).unwrap());
        assert_eq!(effects["12"].as_array().unwrap().len(),1);
        assert_eq!(effects["12"][0]["target"],"Header.Field");
        assert_eq!(effects["12"][0]["expression"],"1");
    }
}
