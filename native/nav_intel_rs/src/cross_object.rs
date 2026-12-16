//! Conservative typed cross-object receiver evidence for C/AL source calls.
//! Only explicit NAV object-number declarations are eligible for graph edges.
use crate::call_sites::CallSite;
use crate::procedure_scopes::ScopedAnalysis;
use regex::Regex;
use serde::{Serialize,Deserialize};
use std::collections::{BTreeMap,BTreeSet};

#[derive(Clone,Debug,Serialize,Deserialize,PartialEq,Eq)]
pub struct ObjectTarget{
    pub object_type:String,
    pub object_id:u32,
}
#[derive(Clone,Debug,Serialize,Deserialize)]
pub struct TypedObjectCall{
    pub caller_procedure:Option<String>,
    pub receiver:String,
    pub method:String,
    pub target:ObjectTarget,
    pub arguments:Vec<String>,
    pub byte_offset:usize,
}
#[derive(Clone,Debug,Serialize,Deserialize)]
pub struct ObjectReceiverEvidence{
    pub calls:Vec<TypedObjectCall>,
    pub typed_receiver_sites:usize,
    pub untyped_receiver_sites:usize,
    pub limitations:Vec<String>,
}
fn declarations(source:&str)->Result<BTreeMap<String,ObjectTarget>,String>{
    let pattern=Regex::new(r#"(?i)(?:"([^"]+)"|([A-Za-z_][A-Za-z_0-9]*))(?:@\d+)?\s*:\s*(Codeunit|Page|Report|XMLport|Query)\s+(\d+)\b"#)
        .map_err(|e|e.to_string())?;
    let mut result=BTreeMap::new();
    for cap in pattern.captures_iter(source) {
        let name=cap.get(1).or_else(||cap.get(2)).ok_or("Missing NAV typed symbol name")?.as_str().to_ascii_lowercase();
        let kind=cap.get(3).ok_or("Missing NAV type")?.as_str().to_ascii_lowercase();
        let id=cap.get(4).ok_or("Missing NAV object ID")?.as_str().parse::<u32>().map_err(|e|e.to_string())?;
        let target=ObjectTarget{object_type:kind,object_id:id};
        match result.insert(name.clone(),target.clone()){
            Some(previous) if previous!=target=>return Err(format!("Conflicting object declaration in same scope: {name}")),
            _=>{}
        }
    }
    Ok(result)
}
pub fn analyze(source:&str,sites:&[CallSite],scoped:&ScopedAnalysis)->Result<ObjectReceiverEvidence,String>{
    let begin=Regex::new(r"(?i)\bBEGIN\b").map_err(|e|e.to_string())?;
    let vars=Regex::new(r"(?mi)^[ \t]*VAR[ \t]*$").map_err(|e|e.to_string())?;
    let prefix=&source[..scoped.procedures.first().map_or(source.len(),|p|p.start)];
    let global=vars.find_iter(prefix).last()
        .map(|v|declarations(&prefix[v.end()..])).transpose()?.unwrap_or_default();
    let mut scopes=BTreeMap::new();
    let mut unique=BTreeSet::new();
    for p in &scoped.procedures {
        let section=&source[p.start..p.end];
        let header=begin.find(section).map_or(section.len(),|m|m.start());
        let mut symbols=global.clone();
        for (name,target) in declarations(&section[..header])? {
            symbols.insert(name,target);
        }
        let key=p.procedure.to_ascii_lowercase();
        if !unique.insert(key.clone()) {
            return Err(format!("Ambiguous repeated procedure name: {}",p.procedure));
        }
        scopes.insert(key,symbols);
    }
    let mut calls=Vec::new();
    let mut unknown=0usize;
    for site in sites {
        let scope=scoped.procedures.iter().find(|p|site.byte_offset>=p.start&&site.byte_offset<p.end);
        let target=scope.and_then(|p|scopes.get(&p.procedure.to_ascii_lowercase()))
            .and_then(|symbols|symbols.get(&site.receiver.to_ascii_lowercase()));
        match target {
            Some(target)=>calls.push(TypedObjectCall{
                caller_procedure:scope.map(|p|p.procedure.clone()),
                receiver:site.receiver.clone(),method:site.method.clone(),
                target:target.clone(),arguments:site.arguments.clone(),
                byte_offset:site.byte_offset,
            }),
            None=>unknown+=1,
        }
    }
    Ok(ObjectReceiverEvidence{
        typed_receiver_sites:calls.len(),untyped_receiver_sites:unknown,calls,
        limitations:vec![
            "Only explicit numeric Codeunit/Page/Report/XMLport/Query declarations are resolved.".into(),
            "Resolved object identity does not prove the target procedure exists or VAR effects propagate.".into(),
            "Implicit dispatch, WITH, object references without numeric types and dynamic calls remain unresolved.".into(),
        ],
    })
}
#[cfg(test)]
mod tests{
    use super::*;
    use crate::call_sites::extract_call_sites;
    use crate::procedure_scopes;
    #[test]
    fn global_codeunit_and_local_shadowing_resolve_independently(){
        let source="CODE\nVAR\nInvoker : Codeunit 80;\nPROCEDURE One@1();\nBEGIN\nInvoker.Post(H);\nEND;\nPROCEDURE Two@2();\nVAR\nInvoker : Codeunit 90;\nBEGIN\nInvoker.Post(H);\nEND;";
        let sites=extract_call_sites(source).unwrap();
        let scopes=procedure_scopes::analyze(source,&sites).unwrap();
        let evidence=analyze(source,&sites,&scopes).unwrap();
        assert_eq!(evidence.calls.len(),2);
        assert_eq!(evidence.calls[0].target.object_id,80);
        assert_eq!(evidence.calls[1].target.object_id,90);
    }
    #[test]
    fn unknown_receiver_not_guessed(){
        let source="PROCEDURE Run@1();\nBEGIN\nUnknown.Post(H);\nEND;";
        let sites=extract_call_sites(source).unwrap();
        let scopes=procedure_scopes::analyze(source,&sites).unwrap();
        let evidence=analyze(source,&sites,&scopes).unwrap();
        assert_eq!(evidence.typed_receiver_sites,0);
        assert_eq!(evidence.untyped_receiver_sites,1);
    }
}
