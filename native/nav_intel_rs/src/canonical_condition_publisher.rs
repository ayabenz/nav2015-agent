//! Native condition_cache key serialization and checkpoint-domain publication.
//!
//! Caller supplies ordered, source-bound descriptor inputs independently
//! constructed from immutable source evidence. This module performs every
//! SHA256 key computation and emits key/result entries in Rust. It is *not*
//! a complete native NAV source-discovery or candidate publication pipeline.
use serde_json::{json, Value};
use std::collections::{BTreeMap, BTreeSet};
use std::{fs, path::Path};

const IDENTITY: &str = "e173e585fa60975a291ade70471ef998f1285b013040352ae9537ac15ed9c321";
const COMPANY: &str = "d448bdcbd167f8fbd906f1e4823d2ed7cf6ee42757f75b18be7f186f82005e86";

fn required<'a>(value:&'a Value, name:&str)->Result<&'a Value,String>{
    value.get(name).ok_or_else(||format!("Missing condition publisher field {name}"))
}
fn string<'a>(value:&'a Value, name:&str)->Result<&'a str,String>{
    required(value,name)?.as_str().ok_or_else(||format!("Invalid text field {name}"))
}
fn source_identity(input:&Value)->Result<(),String>{
    if string(input,"semantic_fingerprint")?!=IDENTITY ||
        string(input,"candidate")?!="Codeunit 80" ||
        input["canonical_equivalent"]!=false {
        return Err("Incompatible condition publisher identity or candidate".into());
    }
    if string(input,"company_source_sha256")?!=COMPANY{
        return Err("Pinned NAV company source SHA256 changed".into());
    }
    for name in ["company_source_sha256","upstream_phase_sha256","native_diagnostic_sha256"] {
        let value=string(input,name)?;
        if value.len()!=64 || !value.bytes().all(|b|b.is_ascii_hexdigit()){
            return Err(format!("Invalid immutable input fingerprint {name}"));
        }
    }
    Ok(())
}
pub fn publish(descriptor:&Value, diagnostic:&Value)->Result<Value,String>{
    source_identity(descriptor)?;
    if diagnostic["candidate"]!="Codeunit 80" ||
        diagnostic["semantic_fingerprint"]!=IDENTITY ||
        diagnostic["canonical_equivalent"]!=false ||
        diagnostic["condition_analysis"]["canonical_equivalent"]!=false {
        return Err("Native result is not compatible pinned condition evidence".into());
    }
    let entries=required(&diagnostic["condition_analysis"],"computed")?
        .as_object().ok_or("Native computed results must be object")?;
    let sources=required(descriptor,"sources")?.as_object()
        .ok_or("Raw source descriptors must be object")?;
    let tables=required(descriptor,"tables")?;
    let statuses=required(descriptor,"table_source_status")?;
    let calls=required(descriptor,"call_maps")?;
    let filters=required(descriptor,"filter_maps")?;
    let node_objects=required(descriptor,"node_objects")?.as_object()
        .ok_or("Exact node to source-object mapping missing")?;
    if entries.len()!=998 || node_objects.len()!=998 ||
        entries.keys().collect::<BTreeSet<_>>()!=node_objects.keys().collect::<BTreeSet<_>>() {
        return Err("Source-backed 998-node condition key coverage incomplete".into());
    }
    let contract=json!([sources,tables,statuses,calls,filters,node_objects]);
    let digest=crate::hash(crate::canonical_cache::python_json(&contract)?.as_bytes());
    if digest!=string(descriptor,"source_descriptor_sha256")?{
        return Err("Source descriptor contract SHA256 mismatch".into());
    }
    if !tables.is_object() || !statuses.is_array() || !calls.is_object() || !filters.is_object(){
        return Err("Invalid source-dependent Table or CALL/filter effect descriptors".into());
    }
    let empty=json!({});
    let mut published=BTreeMap::<String,Value>::new();
    for (node,result) in entries {
        if result["status"]!="analyzed" {return Err(format!("Unanalyzed condition node {node}"));}
        let object=node_objects[node].as_str()
            .ok_or_else(||format!("Missing source object reference: {node}"))?;
        let source=sources.get(object)
            .ok_or_else(||format!("Source descriptor missing for object: {object}"))?;
        if source["status"]!="resolved" ||
            !source["raw_block"].as_str().is_some_and(|raw|!raw.is_empty()){
            return Err(format!("Missing full raw NAV source provenance: {object}"));
        }
        let input=json!([
            IDENTITY,node,source,tables,statuses,
            calls.get(node).unwrap_or(&empty),
            filters.get(node).unwrap_or(&empty)
        ]);
        let key=crate::hash(crate::canonical_cache::python_json(&input)?.as_bytes());
        published.insert(node.to_string(),json!({"key":key,"result":result}));
    }
    Ok(json!({
        "schema_version":1,
        "candidate":"Codeunit 80",
        "semantic_fingerprint":IDENTITY,
        "canonical_equivalent":false,
        "full_candidate_canonical_accepted":false,
        "domain":"condition_cache",
        "native_key_generation":true,
        "descriptor_source":"independently_prepared_source_bound_descriptor",
        "source_descriptor_sha256":string(descriptor,"source_descriptor_sha256")?,
        "upstream_phase_sha256":string(descriptor,"upstream_phase_sha256")?,
        "native_diagnostic_sha256":string(descriptor,"native_diagnostic_sha256")?,
        "condition_cache":published,
    }))
}
pub fn run(input:&Path, diagnostic:&Path, output:&Path)->Result<usize,String>{
    if output.exists(){return Err("Refusing overwrite of condition checkpoint".into());}
    let input_bytes=fs::read(input).map_err(|e|e.to_string())?;
    let diagnostic_bytes=fs::read(diagnostic).map_err(|e|e.to_string())?;
    let bundle:Value=serde_json::from_slice(&input_bytes).map_err(|e|e.to_string())?;
    let report:Value=serde_json::from_slice(&diagnostic_bytes).map_err(|e|e.to_string())?;
    source_identity(&bundle)?;
    if string(&bundle,"native_diagnostic_sha256")?!=crate::hash(&diagnostic_bytes){
        return Err("Pinned Rust native condition diagnostic SHA256 mismatch".into());
    }
    let published=publish(&bundle,&report)?;
    let count=published["condition_cache"].as_object().map_or(0,|m|m.len());
    if let Some(parent)=output.parent(){fs::create_dir_all(parent).map_err(|e|e.to_string())?;}
    let bytes=serde_json::to_vec(&published).map_err(|e|e.to_string())?;
    fs::write(output,bytes).map_err(|e|e.to_string())?;
    Ok(count)
}
#[cfg(test)]
mod tests{
    use super::*;
    #[test]
    fn python_ordered_descriptor_serializer_changes_key_when_order_changes(){
        let first:Value=serde_json::from_str(r#"{"a":1,"b":2}"#).unwrap();
        let second:Value=serde_json::from_str(r#"{"b":2,"a":1}"#).unwrap();
        assert_ne!(crate::canonical_cache::python_json(&first).unwrap(),
                   crate::canonical_cache::python_json(&second).unwrap());
        let identity=json!([IDENTITY,"Codeunit 80.Post",first,{},[],{},{}]);
        assert_eq!(identity.as_array().unwrap().len(),7);
    }
    #[test]
    fn rejects_unverified_partial_candidate(){
        let descriptor=json!({"candidate":"Codeunit 80","semantic_fingerprint":IDENTITY,
            "canonical_equivalent":false,"company_source_sha256":"a".repeat(64),
            "upstream_phase_sha256":"b".repeat(64),
            "native_diagnostic_sha256":"c".repeat(64),
            "source_descriptor_sha256":"d".repeat(64),"sources":{}, "tables":{},
            "table_source_status":[],"call_maps":{},"filter_maps":{},"node_objects":{}});
        let diagnostic=json!({"candidate":"Codeunit 80","semantic_fingerprint":IDENTITY,
            "canonical_equivalent":false,"condition_analysis":{"canonical_equivalent":false,
                "computed":{}}});
        assert!(publish(&descriptor,&diagnostic).is_err());
    }
}
