//! Fail-closed cache contract for Python Hardened candidate checkpoints.
//! Values are admitted only when their provenance, keys, and analyzed status
//! are demonstrated by an upstream analysis. Empty placeholders are forbidden.
use serde_json::{json, Value};
use std::collections::BTreeMap;

/// Match Python json.dumps(..., ensure_ascii=False, default=str) for the
/// supported JSON-compatible inputs. Python's default separators include spaces
/// after commas and colons; serde_json::to_string does not.
pub fn python_json(value: &Value) -> Result<String, String> {
    match value {
        Value::Null => Ok("null".into()),
        Value::Bool(b) => Ok(if *b {"true"} else {"false"}.into()),
        Value::Number(n) => Ok(n.to_string()),
        Value::String(s) => serde_json::to_string(s).map_err(|e|e.to_string()),
        Value::Array(items) => Ok(format!("[{}]",items.iter().map(python_json)
            .collect::<Result<Vec<_>,_>>()?.join(", "))),
        Value::Object(items) => Ok(format!("{{{}}}",items.iter()
            .map(|(k,v)|Ok(format!("{}: {}",python_json(&Value::String(k.clone()))?,python_json(v)?)))
            .collect::<Result<Vec<_>,String>>()?.join(", "))),
    }
}
fn identity_ok(identity:&str)->bool{
    identity.len()==64&&identity.bytes().all(|x|x.is_ascii_hexdigit())
}
/// Python source_discovery.memoize_local uses SHA256(json.dumps(
/// [checkpoint_identity, kind, inputs], ensure_ascii=False, default=str)).
pub fn local_cache_key(identity:&str,kind:&str,inputs:&Value)->Result<String,String>{
    if !identity_ok(identity){return Err("Unpinned cache identity".into());}
    if kind.is_empty(){return Err("Empty cache kind".into());}
    Ok(crate::hash(python_json(&json!([identity,kind,inputs]))?.as_bytes()))
}
/// Checkpoint source_discovery.py requires only genuinely analyzed condition
/// results. The source and interprocedural effects belong in descriptor, not
/// independently fabricated by the cache writer.
pub fn condition_cache_key(identity:&str,node:&str,source:&Value,
    tables:&Value,table_source_status:&Value,call_effects:&Value,
    filter_effects:&Value)->Result<String,String>{
    if !identity_ok(identity)||node.is_empty(){return Err("Missing pinned condition identity/node".into());}
    let descriptor=json!([identity,node,source,tables,table_source_status,call_effects,filter_effects]);
    Ok(crate::hash(python_json(&descriptor)?.as_bytes()))
}
#[derive(Debug,Default)]
pub struct VerifiedCaches {
    identity:String,
    local:BTreeMap<String,Value>,
    conditions:BTreeMap<String,Value>,
}
impl VerifiedCaches {
    pub fn new(identity:&str)->Result<Self,String>{
        if !identity_ok(identity){return Err("Unpinned cache identity".into());}
        Ok(Self{identity:identity.into(),..Self::default()})
    }
    /// Cache an actual 0.3.1 parsed source object using Python's exact
    /// memoization descriptor: [checkpoint_identity, "source_parse",
    /// [raw_block, source_path]]. The caller MUST supply the real source
    /// catalog path; guessed ZIP member labels are not acceptable.
    pub fn insert_source_parse(&mut self,raw_block:&str,source_path:&str)->Result<(),String>{
        if source_path.is_empty() || source_path=="<unverified>" {
            return Err("Source path provenance required for canonical parse cache".into());
        }
        let result=crate::canonical_parser::parse_nav_text(raw_block,source_path)?;
        self.insert_local("source_parse",&json!([raw_block,source_path]),&result)
    }
    pub fn insert_local(&mut self,kind:&str,inputs:&Value,computed:&Value)->Result<(),String>{
        let key=local_cache_key(&self.identity,kind,inputs)?;
        if !computed.is_object()&&!computed.is_array(){
            return Err("Local analysis cache requires structured computation result".into());
        }
        if self.local.insert(key,computed.clone()).is_some(){
            return Err("Duplicate local cache computation".into());
        }
        Ok(())
    }
    pub fn insert_analyzed_condition(&mut self,node:&str,source:&Value,
        tables:&Value,table_source_status:&Value,call_effects:&Value,
        filter_effects:&Value,result:&Value)->Result<(),String>{
        if result.get("status").and_then(Value::as_str)!=Some("analyzed"){
            return Err("Condition result must be analyzed, not unknown or placeholder".into());
        }
        let key=condition_cache_key(&self.identity,node,source,tables,table_source_status,
            call_effects,filter_effects)?;
        if self.conditions.insert(node.into(),json!({"key":key,"result":result})).is_some(){
            return Err("Duplicate condition procedure".into());
        }
        Ok(())
    }
    pub fn write_to_checkpoint(&self,checkpoint:&mut Value)->Result<(),String>{
        if checkpoint.get("identity").and_then(Value::as_str)!=Some(self.identity.as_str()){
            return Err("Checkpoint identity differs from cache identity".into());
        }
        if checkpoint.get("analysis_cache_version").and_then(Value::as_u64)!=Some(2){
            return Err("Unsupported checkpoint analysis cache version".into());
        }
        checkpoint["local_analysis_cache"]=json!(self.local);
        checkpoint["condition_cache"]=json!(self.conditions);
        Ok(())
    }
    /// Export genuine computation receipts to the diagnostic sidecar only.
    /// A partial collection must not be inserted into the canonical checkpoint.
    pub fn source_parse_evidence(&self)->BTreeMap<String,Value>{self.local.clone()}
    pub fn local_count(&self)->usize{self.local.len()}
    pub fn condition_count(&self)->usize{self.conditions.len()}
}
/// Materialize actual memoized local analysis values from independently
/// calculated Rust evidence, preserving all content-addressed keys. This
/// proves structural consistency only; full Python key/value coverage still
/// requires independent artifact comparison before checkpoint publication.
pub fn merge_local_evidence(
    source_parse:&BTreeMap<String,Value>,
    var_local:&BTreeMap<String,Value>,
    direct_binding:&BTreeMap<String,Value>,
    filter_local:Option<&BTreeMap<String,Value>>,
)->Result<BTreeMap<String,Value>,String>{
    let mut result=BTreeMap::new();
    for (kind,values) in [
        ("source_parse",Some(source_parse)),
        ("var_local",Some(var_local)),
        ("direct_binding",Some(direct_binding)),
        ("filter_local",filter_local),
    ]{
        if let Some(values)=values {
            for (key,value) in values {
                if key.len()!=64||!key.bytes().all(|b|b.is_ascii_hexdigit()){
                    return Err(format!("Invalid {kind} cache SHA256 key {key}"));
                }
                if !value.is_object()&&!value.is_array(){
                    return Err(format!("{kind} cache value must be structured"));
                }
                match result.insert(key.clone(),value.clone()){
                    Some(old) if old!=*value=>
                        return Err(format!("Conflicting computed cache value for {key}")),
                    _=>{},
                }
            }
        }
    }
    Ok(result)
}
/// A verified-by-construction Rust memoization receipt for one cache domain.
/// It is deliberately NOT the full canonical traversal checkpoint: other
/// local cache domains and all condition_cache entries remain unavailable.
pub fn partial_filter_local_checkpoint(
    identity:&str,
    candidate:&str,
    filter_local:&BTreeMap<String,Value>,
    depgraph_sha256:&str,
)->Result<Value,String>{
    if !identity_ok(identity)||!identity_ok(depgraph_sha256){
        return Err("Partial cache requires pinned 64-hex semantic and graph hashes".into());
    }
    if candidate!="Codeunit 80"{
        return Err("Partial filter cache currently accepts only pinned Codeunit 80".into());
    }
    if filter_local.len()!=953{
        return Err(format!("Expected 953 independently computed filter_local entries, got {}",filter_local.len()));
    }
    let merged=merge_local_evidence(
        &BTreeMap::new(),&BTreeMap::new(),&BTreeMap::new(),Some(filter_local))?;
    if merged.len()!=953{
        return Err("filter_local merge lost cache entries".into());
    }
    Ok(json!({
        "schema_version":1,
        "analysis_cache_version":2,
        "start":candidate,
        "identity":identity,
        "depgraph_sha256":depgraph_sha256,
        "canonical_equivalent":false,
        "complete_local_analysis_cache":false,
        "condition_cache_complete":false,
        "cache_domains":{
            "source_parse":{"status":"not_materialized","entry_count":0},
            "var_local":{"status":"not_materialized","entry_count":0},
            "direct_binding":{"status":"not_materialized","entry_count":0},
            "filter_local":{"status":"computed_pending_independent_python_parity","entry_count":953}
        },
        "local_analysis_cache":merged
    }))
}
#[cfg(test)]
mod tests{
    use super::*;
    #[test]
    fn partial_filter_checkpoint_preserves_all_keys_and_rejects_incomplete_cache(){
        let identity="a".repeat(64);
        let graph="b".repeat(64);
        let values=(0..953).map(|i|(format!("{i:064x}"),json!({"events":[i]})))
            .collect::<BTreeMap<_,_>>();
        let checkpoint=partial_filter_local_checkpoint(
            &identity,"Codeunit 80",&values,&graph).unwrap();
        assert_eq!(checkpoint["local_analysis_cache"].as_object().unwrap().len(),953);
        assert_eq!(checkpoint["local_analysis_cache"]["0"],Value::Null);
        let cache=checkpoint["local_analysis_cache"].as_object().unwrap();
        assert_eq!(cache.get(&format!("{:064x}",100)).unwrap()["events"][0],100);
        assert_eq!(checkpoint["complete_local_analysis_cache"],false);
        assert_eq!(checkpoint["canonical_equivalent"],false);
        assert!(checkpoint.get("condition_cache").is_none());
        let incomplete=values.iter().take(952).map(|(k,v)|(k.clone(),v.clone()))
            .collect::<BTreeMap<_,_>>();
        assert!(partial_filter_local_checkpoint(
            &identity,"Codeunit 80",&incomplete,&graph).is_err());
        assert!(partial_filter_local_checkpoint(
            &identity,"Codeunit 81",&values,&graph).is_err());
        assert!(partial_filter_local_checkpoint(
            &identity,"Codeunit 80",&values,"not-a-hash").is_err());
    }
    #[test]
    fn local_cache_merger_preserves_full_values_and_rejects_collisions(){
        let key="a".repeat(64);
        let second="b".repeat(64);
        let source=BTreeMap::from([(key.clone(),json!({"object":{"id":80}}))]);
        let direct=BTreeMap::from([(second.clone(),json!({"call_sites":[]}))]);
        let merged=merge_local_evidence(&source,&BTreeMap::new(),&direct,None).unwrap();
        assert_eq!(merged.len(),2);
        assert_eq!(merged[&key],source[&key]);
        assert!(merge_local_evidence(&source,&BTreeMap::new(),
            &BTreeMap::from([(key,json!({"call_sites":[1]}))]),None).is_err());
    }

    #[test]
    fn python_compatible_json_separators(){
        assert_eq!(python_json(&json!(["x",{"a":1,"b":[true,null]}])).unwrap(),
            "[\"x\", {\"a\": 1, \"b\": [true, null]}]");
    }
    #[test]
    fn refuses_unproven_cache_and_mismatched_identity(){
        let id="a".repeat(64);
        let mut cache=VerifiedCaches::new(&id).unwrap();
        assert!(cache.insert_analyzed_condition("Codeunit 80.Run",&json!({}),&json!({}),
            &json!([]),&json!({}),&json!({}),&json!({"status":"unknown"})).is_err());
        cache.insert_analyzed_condition("Codeunit 80.Run",&json!({"source":"sha"}),
            &json!({}),&json!([]),&json!({}),&json!({}),
            &json!({"status":"analyzed","nodes":[]})).unwrap();
        assert_eq!(cache.condition_count(),1);
        let mut cp=json!({"identity":"b".repeat(64),"analysis_cache_version":2});
        assert!(cache.write_to_checkpoint(&mut cp).is_err());
        cp["identity"]=json!(id);
        cache.write_to_checkpoint(&mut cp).unwrap();
        assert_eq!(cp["condition_cache"]["Codeunit 80.Run"]["result"]["status"],"analyzed");
        assert_eq!(cp["local_analysis_cache"],json!({}));
    }
    #[test]
    fn parsed_local_cache_uses_source_backed_parser_not_placeholder(){
        let mut cache=VerifiedCaches::new(&"a".repeat(64)).unwrap();
        let source="OBJECT Codeunit 80 A\n  CODE\n  {\n    PROCEDURE Run@1();\n    BEGIN\n    END;\n  }";
        assert!(cache.insert_source_parse(source,"<unverified>").is_err());
        cache.insert_source_parse(source,"datascrip.zip!Codeunit80.txt").unwrap();
        assert_eq!(cache.local_count(),1);
        let key=local_cache_key(&"a".repeat(64),"source_parse",
            &json!([source,"datascrip.zip!Codeunit80.txt"])).unwrap();
        let mut checkpoint=json!({"identity":"a".repeat(64),"analysis_cache_version":2});
        cache.write_to_checkpoint(&mut checkpoint).unwrap();
        assert_eq!(checkpoint["local_analysis_cache"][key]["object"]["id"],80);
    }
    #[test]
    fn python_source_parse_cache_key_matches_cpython_reference(){
        // Python 3.11 json.dumps(..., ensure_ascii=False, default=str).
        let identity="a".repeat(64);
        let inputs=json!(["OBJECT Codeunit 80 A","x.txt"]);
        assert_eq!(local_cache_key(&identity,"source_parse",&inputs).unwrap(),
            "ad049bf9797fb2ff196bb3045ec53158ef2bd4b35d236509d3819b584caa71eb");
    }
    #[test]
    fn python_condition_cache_key_matches_cpython_reference(){
        let identity="a".repeat(64);
        let mut source=serde_json::Map::new();
        source.insert("source_path".into(),json!("A"));
        source.insert("status".into(),json!("resolved"));
        let mut tables=serde_json::Map::new();
        tables.insert("18".into(),json!({"name":"C"}));
        assert_eq!(condition_cache_key(&identity,"Codeunit 80.Run",
            &Value::Object(source),&Value::Object(tables),&json!([]),&json!({}),&json!({})).unwrap(),
            "2e6cdb2396be093253f50d30a31c4af567b43f5dd18ecbaf298771c78cff17de");
    }
    #[test]
    fn python_json_preserves_descriptor_insertion_order(){
        let mut value=serde_json::Map::new();
        value.insert("source_path".into(),json!("A"));
        value.insert("status".into(),json!("resolved"));
        assert_eq!(python_json(&Value::Object(value)).unwrap(),
            "{\"source_path\": \"A\", \"status\": \"resolved\"}");
    }
    #[test]
    fn local_cache_is_content_addressed(){
        let id="c".repeat(64);
        let a=local_cache_key(&id,"source_parse",&json!({"node":"Codeunit 80"})).unwrap();
        let b=local_cache_key(&id,"source_parse",&json!({"node":"Codeunit 81"})).unwrap();
        assert_ne!(a,b);
        let mut cache=VerifiedCaches::new(&id).unwrap();
        cache.insert_local("source_parse",&json!({"node":"Codeunit 80"}),
            &json!({"status":"resolved"})).unwrap();
        assert_eq!(cache.local_count(),1);
        assert!(cache.insert_local("source_parse",&json!({"node":"Codeunit 80"}),
            &json!({"status":"resolved"})).is_err());
    }
}
