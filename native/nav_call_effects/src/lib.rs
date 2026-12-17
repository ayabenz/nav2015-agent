use pyo3::prelude::*;
use serde_json::{json, Map, Value};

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
fn simple_name(name: &str) -> bool {
    if name.starts_with('"') && name.ends_with('"') && name.len() >= 2 {
        return !name[1..name.len()-1].contains('"');
    }
    let mut chars = name.chars();
    let Some(first) = chars.next() else { return false; };
    if !(first.is_ascii_alphabetic() || first == '_') { return false; }
    chars.all(|c| c.is_ascii_alphanumeric() || c == '_' || c == '@')
}
fn compatible(path: &[Value], bool_args: &[(String, bool)]) -> bool {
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

#[pyfunction]
fn map_call_effects(payload: &str) -> PyResult<String> {
    let binding: Value = serde_json::from_str(payload)
        .map_err(|e| pyo3::exceptions::PyValueError::new_err(e.to_string()))?;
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
    serde_json::to_string(&Value::Object(output))
        .map_err(|e| pyo3::exceptions::PyValueError::new_err(e.to_string()))
}
#[pymodule]
fn _nav_call_effects(m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_function(wrap_pyfunction!(map_call_effects, m)?)?;
    Ok(())
}
