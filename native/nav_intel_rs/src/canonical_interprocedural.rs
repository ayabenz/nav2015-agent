//! Diagnostic CALL/VAR and filter-edge projection from immutable Rust source and
//! memoization evidence. This is NOT the full Python interprocedural contract.
use serde_json::{json, Value};
use std::collections::{BTreeMap, BTreeSet};

pub fn project_saved_edges(object: &Value, phase: &Value) -> Result<Value, String> {
    if object["start"] != "Codeunit 80" || phase["candidate"] != "Codeunit 80"
        || phase["canonical_equivalent"] != false {
        return Err("Pinned Codeunit 80 provenance required".into());
    }
    let rows = object["procedures"].as_array().ok_or("Missing verified procedures")?;
    if rows.len() != 998 { return Err("Expected 998 source procedures".into()); }
    let edges = object["call_edges"].as_array().ok_or("Missing native graph edges")?;
    if edges.len() != 1628 { return Err("Expected pinned 1628 CALL edges".into()); }
    let evidence = phase["procedures"].as_object().ok_or("Missing Rust source phase")?;
    let procedures = evidence["procedures"].as_array().ok_or("Missing source evidence rows")?;
    if procedures.len() != 998 { return Err("Source phase coverage differs".into()); }
    let cache = evidence["direct_binding_cache_evidence"].as_object()
        .ok_or("Missing native direct_binding cache")?;
    let var_cache = evidence["var_local_cache_evidence"].as_object()
        .ok_or("Missing native var_local cache")?;
    let call_maps = phase["call_maps"].as_object().ok_or("Missing saved CALL effects")?;
    let filter_maps = phase["filter_maps"].as_object().ok_or("Missing saved filter effects")?;
    let identity = phase["semantic_fingerprint"].as_str()
        .ok_or("Missing pinned semantic fingerprint")?;
    let descriptors: BTreeMap<&str, (&Value, &str)> = procedures.iter().filter_map(|row| {
        let node=row["node"].as_str()?;
        let public=row.get("source_public")?.as_object()?;
        if public.get("status")?.as_str()? != "resolved" { return None; }
        Some((node, (row.get("source_public")?, row["procedure"].as_str()?)))
    }).collect();
    let known: BTreeSet<&str> = rows.iter()
        .filter_map(|r|r["node"].as_str()).collect();
    let mut projected=Vec::with_capacity(edges.len());
    let mut bindings=0usize;
    let mut local_var_summaries=BTreeMap::new();
    for (node,(source,proc_name)) in &descriptors {
        let key=crate::canonical_cache::local_cache_key(identity,"var_local",
            &json!([source,proc_name]))?;
        if let Some(value)=var_cache.get(&key) {
            local_var_summaries.insert(*node,value.clone());
        }
    }
    for edge in edges {
        let src=edge["src"].as_str().ok_or("Graph source absent")?;
        let dst=edge["dst"].as_str().ok_or("Graph destination absent")?;
        if !known.contains(src) && src!="Codeunit 80" {
            return Err(format!("Unrecognized graph source {src}"));
        }
        let mut status="object_entrypoint";
        let mut binding=Value::Null;
        if src.contains('.') && dst.contains('.') {
            status="source_unavailable";
            if let (Some((caller,_)),Some((callee,proc_name)))=
                (descriptors.get(src),descriptors.get(dst)) {
                let key=crate::canonical_cache::local_cache_key(
                    identity,"direct_binding",&json!([caller,callee,proc_name]))?;
                if let Some(value)=cache.get(&key) {
                    status=if value["call_sites"].as_array().is_some_and(|s|!s.is_empty()){
                        "analyzed"
                    }else{"no_matching_direct_call"};
                    binding=value.clone();
                    bindings+=1;
                }
            }
        }
        projected.push(json!({
            "src":edge["src"],"dst":edge["dst"],
            "src_depth":edge["src_depth"],"dst_depth":edge["dst_depth"],
            "tree_edge":edge["tree_edge"],
            "status":status,"call_binding":binding,
            "runtime_evaluated":false
        }));
    }
    Ok(json!({
        "schema_version":1,"candidate":"Codeunit 80",
        "canonical_equivalent":false,"complete_hardened_analysis":false,
        "scope":"native_direct_binding_cache_projection_not_full_interprocedural_contract",
        "edge_count":projected.len(),
        "resolved_binding_edges":bindings,
        "local_var_summary_count":local_var_summaries.len(),
        "native_call_effect_procedures":call_maps.len(),
        "native_filter_effect_procedures":filter_maps.len(),
        "edges":projected,
        "local_var_summaries":local_var_summaries
    }))
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn rejects_missing_pinned_source_evidence() {
        assert!(project_saved_edges(&json!({"start":"Codeunit 80"}),
            &json!({"candidate":"Codeunit 80","canonical_equivalent":false})).is_err());
    }
    #[test]
    fn rejects_wrong_source_identity() {
        assert!(project_saved_edges(&json!({"start":"Codeunit 79"}),
            &json!({"candidate":"Codeunit 80","canonical_equivalent":false})).is_err());
    }
}
