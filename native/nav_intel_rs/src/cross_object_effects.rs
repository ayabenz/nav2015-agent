//! Typed cross-object CALL parameter binding and conservative direct VAR effects.
//! Only direct syntax is evidence; missing effects do not mean the callee is pure.
use crate::bindings::{procedure_signatures,ProcedureSignature};
use crate::call_effects::{bind_call,validated_var_edges};
use crate::call_recovery;
use crate::cross_object::{ObjectReceiverEvidence,ObjectTarget};
use crate::procedure_scopes::ScopedAnalysis;
use serde::{Serialize,Deserialize};
use std::collections::{BTreeMap,BTreeSet};
#[derive(Clone,Debug,Serialize,Deserialize)]
pub struct CrossObjectVarEffect{
    pub caller_procedure:Option<String>,
    pub receiver:String,
    pub callee_object:ObjectTarget,
    pub callee_procedure:String,
    pub byte_offset:usize,
    pub bindings:Vec<(String,String)>,
    pub possibly_mutated_actuals:Vec<String>,
    pub intraobject_propagated_actuals:Vec<String>,
    pub cross_object_propagated_actuals:Vec<String>,
    pub status:String,
    pub reason:Option<String>,
    pub unresolved_category:Option<String>,
}
#[derive(Clone,Debug,Serialize,Deserialize)]
pub struct CrossObjectEffectsEvidence{
    pub calls:Vec<CrossObjectVarEffect>,
    pub verified_parameter_bindings:usize,
    pub directly_observed_var_effects:usize,
    pub intraobject_propagated_var_effects:usize,
    pub cross_object_propagated_var_effects:usize,
    pub unresolved_calls:usize,
    pub unresolved_by_category:BTreeMap<String,usize>,
    pub missing_procedure_by_target:BTreeMap<String,usize>,
    pub limitations:Vec<String>,
}
#[derive(Clone)]
struct TargetSummary{
    signatures:Vec<ProcedureSignature>,
    direct:BTreeMap<String,BTreeSet<String>>,
    intraobject_transitive:Option<BTreeMap<String,BTreeSet<String>>>,
    local_calls:Vec<crate::semantic_lineage::VarCallEvidence>,
    external_calls:Vec<crate::cross_object::TypedObjectCall>,
    scoped:ScopedAnalysis,
}
#[derive(Default)]
pub struct TargetEffectsCache{
    targets:BTreeMap<(String,u32),Result<TargetSummary,String>>,
    /// Cache only complete acyclic results: an active-stack shortcut is context-dependent.
    acyclic_mutations:BTreeMap<(String,u32,String),BTreeSet<String>>,
}
/// Conservative typed symbols for a caller procedure: explicit NAV formals and
/// local VAR declarations. A local declaration shadows a same-named formal.
/// Unknown/unsupported declarations do not get an invented type.
fn caller_types(source:&str,procedure:&str,scope:&crate::procedure_scopes::ProcedureSymbols)
    ->Result<BTreeMap<String,String>,String>
{
    let mut types=scope.records.iter().map(|(k,v)|
        (k.clone(),format!("Record {v}"))).collect::<BTreeMap<_,_>>();
    let section=source.get(scope.start..scope.end).ok_or("Caller source scope invalid")?;
    let signatures=procedure_signatures(section)?;
    if let Some(sig)=signatures.iter().find(|s|s.name.eq_ignore_ascii_case(procedure)){
        for formal in &sig.parameters{
            types.insert(formal.name.to_ascii_lowercase(),formal.type_name.clone());
        }
    }
    let begin=regex::Regex::new(r"(?i)\bBEGIN\b").map_err(|e|e.to_string())?;
    let header=&section[..begin.find(section).map_or(section.len(),|m|m.start())];
    let declarations=regex::Regex::new(
        r#"(?mi)^[ \t]*(?:"([^"]+)"|([A-Za-z_][A-Za-z_0-9]*))(?:@\d+)?[ \t]*:[ \t]*(?:TEMPORARY[ \t]+)?(Record[ \t]+\d+|Codeunit[ \t]+\d+|Page[ \t]+\d+|Report[ \t]+\d+|Integer|BigInteger|Decimal|Boolean|Date|Time|DateTime|Text\[\d+\]|Code\[\d+\])[ \t]*;"#
    ).map_err(|e|e.to_string())?;
    for cap in declarations.captures_iter(header){
        let name=cap.get(1).or_else(||cap.get(2)).ok_or("Missing typed declaration name")?.as_str();
        let type_name=cap.get(3).ok_or("Missing typed declaration type")?.as_str();
        types.insert(name.to_ascii_lowercase(),type_name.to_string());
    }
    Ok(types)
}
/// Mask C/AL literals and comments without shifting byte offsets. Assignment
/// evidence must come from executable source, not captions or quoted strings.
pub(crate) fn mask_non_code(source:&str)->String{
    let input=source.as_bytes();
    let mut output=input.to_vec();
    let mut i=0usize;
    let mut state=0u8; // 0=code, 1=string, 2=quoted identifier, 3=line, 4={ }, 5=(* *)
    while i<input.len(){
        let c=input[i];
        let next=input.get(i+1).copied();
        let mut width=1usize;
        match state{
            0=>{
                if c==b'\'' {state=1;}
                else if c==b'"' {state=2;}
                else if c==b'/'&&next==Some(b'/'){state=3;width=2;}
                else if c==b'{' {state=4;}
                else if c==b'('&&next==Some(b'*'){state=5;width=2;}
                else {i+=1;continue;}
            }
            1=>{if c==b'\'' {
                if next==Some(b'\''){width=2;}else{state=0;}
            }}
            2=>{if c==b'"'{
                if next==Some(b'"'){width=2;}else{state=0;}
            }}
            3=>{if c==b'\n'{state=0;}}
            4=>{if c==b'}'{state=0;}}
            5=>{if c==b'*'&&next==Some(b')'){width=2;state=0;}}
            _=>{}
        }
        for byte in &mut output[i..(i+width).min(input.len())]{
            if *byte!=b'\n'&&*byte!=b'\r'{*byte=b' ';}
        }
        i+=width;
    }
    String::from_utf8(output).unwrap_or_default()
}

fn may_mutate(method:&str)->bool{
    matches!(method.to_ascii_uppercase().as_str(),
        "SETRANGE"|"SETFILTER"|"SETCURRENTKEY"|"SETVIEW"|"RESET"|"INIT"|
        "MODIFY"|"MODIFYALL"|"INSERT"|"DELETE"|"DELETEALL"|"VALIDATE"|"RENAME"|"TRANSFERFIELDS")
}
fn summarize_target(source:&str)->Result<TargetSummary,String>{
    let signatures=procedure_signatures(source)?;
    let recovered=call_recovery::extract(source)?;
    let scoped=crate::procedure_scopes::analyze(source,&recovered.calls)?;
    let mut direct:BTreeMap<String,BTreeSet<String>>=BTreeMap::new();
    for site in &recovered.calls{
        if !may_mutate(&site.method){continue;}
        let Some(proc)=scoped.procedures.iter()
            .find(|p|site.byte_offset>=p.start&&site.byte_offset<p.end) else{continue;};
        let key=proc.procedure.to_ascii_lowercase();
        if let Some(sig)=signatures.iter().find(|sig|sig.name.eq_ignore_ascii_case(&proc.procedure)){
            if sig.parameters.iter().any(|formal|
                formal.by_ref&&formal.name.eq_ignore_ascii_case(&site.receiver)){
                direct.entry(key).or_default().insert(site.receiver.to_ascii_lowercase());
            }
        }
    }
    for proc in &scoped.procedures{
        let section=&source[proc.start..proc.end];
        let Some(end)=crate::procedure_body::body_end(section) else{continue;};
        let Ok(bare)=crate::bare_calls::extract(&section[..end]) else{continue;};
        if let Some(sig)=signatures.iter().find(|sig|sig.name.eq_ignore_ascii_case(&proc.procedure)){
            for call in bare{
                if may_mutate(&call.method)&&sig.parameters.iter().any(|formal|
                    formal.by_ref&&formal.name.eq_ignore_ascii_case(&call.receiver)){
                    direct.entry(proc.procedure.to_ascii_lowercase()).or_default()
                        .insert(call.receiver.to_ascii_lowercase());
                }
            }
        }
    }
    // Assignments to VAR scalar formals mutate the caller even without a
    // receiver method. Match only a complete assignment target, never equality.
    let assignment=regex::Regex::new(r"(?i)\b([A-Za-z_][A-Za-z_0-9]*)\s*:=").map_err(|e|e.to_string())?;
    for proc in &scoped.procedures {
        let section=&source[proc.start..proc.end];
        let Some(begin)=regex::Regex::new(r"(?i)\bBEGIN\b").map_err(|e|e.to_string())?.find(section) else {continue;};
        let Some(sig)=signatures.iter().find(|sig|sig.name.eq_ignore_ascii_case(&proc.procedure)) else {continue;};
        let executable=mask_non_code(&section[begin.end()..]);
        for cap in assignment.captures_iter(&executable) {
            let Some(name)=cap.get(1) else {continue;};
            if sig.parameters.iter().any(|formal|formal.by_ref&&formal.name.eq_ignore_ascii_case(name.as_str())) {
                direct.entry(proc.procedure.to_ascii_lowercase()).or_default().insert(name.as_str().to_ascii_lowercase());
            }
        }
    }
    // The existing intra-object Rust VAR fixed point can prove a possible
    // mutation via local calls, but NOT through a second external Codeunit.
    // Failure to analyze stays unavailable rather than implying purity.
    let semantic=crate::semantic_lineage::analyze(source,&recovered.calls,&scoped).ok();
    let intraobject_transitive=semantic.as_ref().map(|analysis|analysis.propagated_var_mutations.clone());
    let local_calls=semantic.map(|analysis|analysis.var_calls).unwrap_or_default();
    let external_calls=crate::cross_object::analyze(source,&recovered.calls,&scoped)
        .map(|analysis|analysis.calls).unwrap_or_default();
    Ok(TargetSummary{signatures,direct,intraobject_transitive,local_calls,external_calls,scoped})
}
/// Compute potential VAR mutations reachable through verified local and typed
/// cross-object calls. Active nodes prevent cycles; unknown bindings add no edges.
/// This is may-effect evidence, not a runtime execution or CFG proof.
fn trace_var_mutations(
    key:&(String,u32), procedure:&str,
    sources:&BTreeMap<(String,u32),String>,
    cache:&mut TargetEffectsCache,
    active:&mut BTreeSet<(String,u32,String)>,
)->(BTreeSet<String>,bool){
    let node=(key.0.clone(),key.1,procedure.to_ascii_lowercase());
    if let Some(result)=cache.acyclic_mutations.get(&node){return (result.clone(),false);}
    if !active.insert(node.clone()){return (BTreeSet::new(),true);}
    let mut encountered_cycle=false;
    let result=(||{
        let summary=cache.targets.entry(key.clone()).or_insert_with(||match sources.get(key){
            Some(source)=>summarize_target(source),
            None=>Err("target object absent from candidate source snapshot".into()),
        }).clone();
        let Ok(summary)=summary else{return BTreeSet::new()};
        let mut mutations=summary.direct.get(&node.2).cloned().unwrap_or_default();
        if let Some(intra)=summary.intraobject_transitive.as_ref().and_then(|m|m.get(&node.2)){
            mutations.extend(intra.iter().cloned());
        }
        let Some(signature)=summary.signatures.iter().find(|p|p.name.eq_ignore_ascii_case(procedure)) else {
            return mutations;
        };
        let formals=signature.parameters.iter().filter(|p|p.by_ref)
            .map(|p|p.name.to_ascii_lowercase()).collect::<BTreeSet<_>>();
        // Local calls are admitted only after the existing local binding validator.
        for call in summary.local_calls.iter().filter(|c|
            c.status=="resolved"&&c.caller.eq_ignore_ascii_case(procedure)){
            let (child,cycle)=trace_var_mutations(key,&call.callee,sources,cache,active);
            encountered_cycle|=cycle;
            for (formal,actual) in &call.bindings{
                if child.contains(&formal.to_ascii_lowercase())&&formals.contains(&actual.to_ascii_lowercase()){
                    mutations.insert(actual.to_ascii_lowercase());
                }
            }
        }
        let Some(source)=sources.get(key) else{return mutations};
        let Some(scope)=summary.scoped.procedures.iter().find(|p|p.procedure.eq_ignore_ascii_case(procedure)) else{
            return mutations;
        };
        let Ok(types)=caller_types(source,procedure,scope) else{return mutations};
        for call in summary.external_calls.iter().filter(|c|
            c.caller_procedure.as_deref().is_some_and(|p|p.eq_ignore_ascii_case(procedure))){
            let target_key=(call.target.object_type.to_ascii_lowercase(),call.target.object_id);
            let target=cache.targets.entry(target_key.clone()).or_insert_with(||match sources.get(&target_key){
                Some(source)=>summarize_target(source),
                None=>Err("target object absent from candidate source snapshot".into()),
            }).clone();
            let Ok(target)=target else{continue};
            let matching=target.signatures.iter().filter(|p|p.name.eq_ignore_ascii_case(&call.method)).collect::<Vec<_>>();
            if matching.len()!=1{continue;}
            let Ok(args)=bind_call(&matching[0].parameters,&call.arguments,&types) else{continue};
            if args.iter().any(|a|a.by_ref&&a.type_matches!=Some(true)){continue;}
            let Ok(edges)=validated_var_edges(procedure,&call.method,&args) else{continue};
            let (child,cycle)=trace_var_mutations(&target_key,&call.method,sources,cache,active);
            encountered_cycle|=cycle;
            for (_,formal,actual) in edges{
                if child.contains(&formal.to_ascii_lowercase())&&formals.contains(&actual.to_ascii_lowercase()){
                    mutations.insert(actual.to_ascii_lowercase());
                }
            }
        }
        mutations
    })();
    active.remove(&node);
    if !encountered_cycle {cache.acyclic_mutations.insert(node,result.clone());}
    (result,encountered_cycle)
}
pub fn analyze(
    typed:&ObjectReceiverEvidence,
    caller:&ScopedAnalysis,
    caller_source:&str,
    sources:&BTreeMap<(String,u32),String>,
    cache:&mut TargetEffectsCache,
)->CrossObjectEffectsEvidence{
    let mut calls=Vec::new();
    let mut caller_type_cache=BTreeMap::<String,Result<BTreeMap<String,String>,String>>::new();
    let mut unresolved_by_category=BTreeMap::<String,usize>::new();
    let mut missing_procedure_by_target=BTreeMap::<String,usize>::new();
    let (mut verified,mut direct_effects,mut intraobject_effects,mut cross_effects,mut unresolved)=(0usize,0usize,0usize,0usize,0usize);
    for site in &typed.calls{
        let key=(site.target.object_type.to_ascii_lowercase(),site.target.object_id);
        let summary=cache.targets.entry(key.clone()).or_insert_with(||match sources.get(&key){
            Some(source)=>summarize_target(source),
            None=>Err("target object absent from candidate source snapshot".into())
        }).clone();
        let mut event=CrossObjectVarEffect{
            caller_procedure:site.caller_procedure.clone(),
            receiver:site.receiver.clone(),callee_object:site.target.clone(),
            callee_procedure:site.method.clone(),byte_offset:site.byte_offset,
            bindings:Vec::new(),possibly_mutated_actuals:Vec::new(),
            intraobject_propagated_actuals:Vec::new(),cross_object_propagated_actuals:Vec::new(),
            status:"unresolved".into(),reason:None,unresolved_category:None,
        };
        let outcome=(||->Result<(),String>{
            let target=summary.as_ref().map_err(Clone::clone)?;
            let matches:Vec<_>=target.signatures.iter().filter(|p|p.name.eq_ignore_ascii_case(&site.method)).collect();
            if matches.len()!=1{return Err(format!("Expected one target procedure, found {}",matches.len()));}
            let caller_proc=site.caller_procedure.as_ref().ok_or("Caller procedure not resolved")?;
            let caller_symbols=caller.procedures.iter().find(|p|p.procedure.eq_ignore_ascii_case(caller_proc))
                .ok_or("Caller scope missing")?;
            let types=caller_type_cache.entry(caller_proc.to_ascii_lowercase())
                .or_insert_with(||caller_types(caller_source,caller_proc,caller_symbols))
                .as_ref().map_err(Clone::clone)?;
            let bound=bind_call(&matches[0].parameters,&site.arguments,&types)?;
            // Diagnose the exact VAR failure before propagation. A missing
            // caller declaration and a genuine type mismatch are distinct.
            for arg in &bound {
                if !arg.by_ref {continue;}
                if !arg.actual.chars().all(|c|c.is_ascii_alphanumeric()||c=='_')
                    || arg.actual.chars().next().is_some_and(|c|c.is_ascii_digit()){
                    return Err(format!("Non-variable VAR actual: {}",arg.actual));
                }
                match arg.type_matches {
                    None=>return Err(format!("Unknown VAR actual type: {} -> {} (formal {})",
                        arg.actual,site.method,arg.formal)),
                    Some(false)=>return Err(format!("Mismatched VAR actual type: {} has {}, expected {}",
                        arg.actual,arg.resolved_type.as_deref().unwrap_or("unknown"),
                        matches[0].parameters.iter().find(|p|p.name==arg.formal)
                            .map_or("unknown",|p|p.type_name.as_str()))),
                    Some(true)=>{},
                }
            }
            let edges=validated_var_edges(caller_proc,&site.method,&bound)?;
            event.bindings=edges.iter().map(|(_,formal,actual)|(formal.clone(),actual.clone())).collect();
            let direct=target.direct.get(&site.method.to_ascii_lowercase());
            event.possibly_mutated_actuals=edges.iter()
                .filter(|(_,formal,_)|direct.is_some_and(|values|values.contains(&formal.to_ascii_lowercase())))
                .map(|(_,_,actual)|actual.clone()).collect();
            let transitive=target.intraobject_transitive.as_ref()
                .and_then(|by_proc|by_proc.get(&site.method.to_ascii_lowercase()));
            event.intraobject_propagated_actuals=edges.iter()
                .filter(|(_,formal,_)|transitive.is_some_and(|names|
                    names.contains(&formal.to_ascii_lowercase())))
                .map(|(_,_,actual)|actual.clone()).collect();
            let (reachable,_cycle)=trace_var_mutations(&key,&site.method,sources,cache,&mut BTreeSet::new());
            event.cross_object_propagated_actuals=edges.iter()
                .filter(|(_,formal,actual)|reachable.contains(&formal.to_ascii_lowercase())
                    && !event.possibly_mutated_actuals.contains(actual)
                    && !event.intraobject_propagated_actuals.contains(actual))
                .map(|(_,_,actual)|actual.clone()).collect();
            event.status=if !event.possibly_mutated_actuals.is_empty(){
                "direct_may_mutate_var".into()
            }else if !event.intraobject_propagated_actuals.is_empty(){
                "intraobject_transitive_may_mutate_var".into()
            }else if !event.cross_object_propagated_actuals.is_empty(){
                "cross_object_transitive_may_mutate_var".into()
            }else{
                "binding_verified_effect_unproven".into()
            };
            Ok(())
        })();
        match outcome{
            Ok(())=>{
                verified+=1;
                if !event.possibly_mutated_actuals.is_empty(){direct_effects+=1;}
                if !event.intraobject_propagated_actuals.is_empty(){intraobject_effects+=1;}
                if !event.cross_object_propagated_actuals.is_empty(){cross_effects+=1;}
            }
            Err(error)=>{
                // NAV object runtime methods are not declared PROCEDURE headers.
                // Classify their missing signatures separately, but do not mark
                // binding or VAR effects verified without a runtime contract.
                let builtin=matches!(site.target.object_type.as_str(),
                    "codeunit"|"page"|"report"|"query"|"xmlport")
                    && match site.target.object_type.as_str(){
                        "codeunit"=>matches!(site.method.to_ascii_uppercase().as_str(),"RUN"|"RUNMODAL"),
                        "page"|"report"|"xmlport"=>matches!(site.method.to_ascii_uppercase().as_str(),
                            "RUN"|"RUNMODAL"|"SETTABLEVIEW"|"SETRECORD"|"GETRECORD"|"USEREQUESTPAGE"),
                        "query"=>matches!(site.method.to_ascii_uppercase().as_str(),
                            "OPEN"|"CLOSE"|"READ"|"SETFILTER"|"SETRANGE"|"SETCURRENTKEY"|"SAVEASCSV"|"SAVEASXML"),
                        _=>false,
                    };
                let category=if error.contains("Expected one target procedure, found 0")&&builtin{
                    "nav_builtin_runtime_method_unverified"
                }else if error.contains("target object absent"){"target_missing"}
                    else if error.contains("Expected one target procedure, found 0"){"target_procedure_missing"}
                    else if error.contains("Expected one target procedure"){"target_procedure_ambiguous"}
                    else if error.contains("Argument count mismatch"){"argument_count_mismatch"}
                    else if error.contains("Caller procedure not resolved")||error.contains("Caller scope missing"){"caller_scope_missing"}
                    else if error.contains("Non-variable VAR actual"){"var_actual_expression"}
                    else if error.contains("Unknown VAR actual type"){"var_actual_type_unknown"}
                    else if error.contains("Mismatched VAR actual type"){"var_actual_type_mismatch"}
                    else if error.contains("Unresolved VAR binding"){"var_type_unresolved_or_mismatch"}
                    else{"target_analysis_or_binding_error"};
                if category=="target_procedure_missing"||category=="nav_builtin_runtime_method_unverified"{
                    let name=format!("{} {}.{}",site.target.object_type,site.target.object_id,site.method);
                    *missing_procedure_by_target.entry(name).or_default()+=1;
                }
                event.unresolved_category=Some(category.into());
                *unresolved_by_category.entry(category.into()).or_default()+=1;
                event.reason=Some(error);unresolved+=1;
            }
        }
        calls.push(event);
    }
    CrossObjectEffectsEvidence{
        calls,verified_parameter_bindings:verified,
        directly_observed_var_effects:direct_effects,
        intraobject_propagated_var_effects:intraobject_effects,
        cross_object_propagated_var_effects:cross_effects,
        unresolved_calls:unresolved,unresolved_by_category,missing_procedure_by_target,
        limitations:vec![
            "Target identities and parameter types are validated only for candidate objects present in the pinned source snapshot.".into(),
            "Cross-object transitive VAR may-effects use verified typed edges and cycle-safe traversal; unresolved signatures and bindings are not proof of purity.".into(),
            "No control-flow proof that any mutating operation executes.".into(),
        ],
    }
}
#[cfg(test)]
mod tests{
    use super::*;
    use crate::call_sites::extract_call_sites;
    use crate::procedure_scopes;
    use crate::cross_object;
    #[test]
    fn known_cross_object_var_mutation_is_direct_may_only(){
        let caller="PROCEDURE Call@1();\nVAR\nHeader : Record 36;\nPost : Codeunit 80;\nBEGIN\nPost.Process(Header);\nEND;";
        let callee="OBJECT Codeunit 80 Test\nPROCEDURE Process@1(VAR H : Record 36);\nBEGIN\nH.MODIFY;\nEND;";
        let sites=extract_call_sites(caller).unwrap();
        let scopes=procedure_scopes::analyze(caller,&sites).unwrap();
        let typed=cross_object::analyze(caller,&sites,&scopes).unwrap();
        let sources=BTreeMap::from([(("codeunit".into(),80),callee.to_string())]);
        let r=analyze(&typed,&scopes,caller,&sources,&mut TargetEffectsCache::default());
        assert_eq!(r.verified_parameter_bindings,1);
        assert_eq!(r.directly_observed_var_effects,1);
        assert_eq!(r.calls[0].possibly_mutated_actuals,vec!["Header"]);
        assert_eq!(r.calls[0].status,"direct_may_mutate_var");
    }
    #[test]
    fn caches_target_summary_across_callers(){
        let caller="PROCEDURE Call@1();\nVAR\nHeader : Record 36;\nPost : Codeunit 80;\nBEGIN\nPost.Process(Header);\nEND;";
        let callee="OBJECT Codeunit 80 Test\nPROCEDURE Process@1(VAR H : Record 36);\nBEGIN\nH.MODIFY;\nEND;";
        let sites=extract_call_sites(caller).unwrap();
        let scopes=procedure_scopes::analyze(caller,&sites).unwrap();
        let typed=cross_object::analyze(caller,&sites,&scopes).unwrap();
        let sources=BTreeMap::from([(("codeunit".into(),80),callee.to_string())]);
        let mut cache=TargetEffectsCache::default();
        let first=analyze(&typed,&scopes,caller,&sources,&mut cache);
        let second=analyze(&typed,&scopes,caller,&sources,&mut cache);
        assert_eq!(cache.targets.len(),1);
        assert_eq!(first.directly_observed_var_effects,second.directly_observed_var_effects);
    }
    #[test]
    fn target_local_call_propagates_var_effect_to_external_caller(){
        let caller="PROCEDURE Call@1();\nVAR\nHeader : Record 36;\nPost : Codeunit 80;\nBEGIN\nPost.Process(Header);\nEND;";
        let callee="OBJECT Codeunit 80 Test\nPROCEDURE Process@1(VAR H : Record 36);\nBEGIN\nChange(H);\nEND;\nPROCEDURE Change@2(VAR H : Record 36);\nBEGIN\nH.MODIFY;\nEND;";
        let sites=extract_call_sites(caller).unwrap();
        let scopes=procedure_scopes::analyze(caller,&sites).unwrap();
        let typed=cross_object::analyze(caller,&sites,&scopes).unwrap();
        let sources=BTreeMap::from([(("codeunit".into(),80),callee.to_string())]);
        let r=analyze(&typed,&scopes,caller,&sources,&mut TargetEffectsCache::default());
        assert_eq!(r.calls.len(),1);
        assert_eq!(r.calls[0].status,"intraobject_transitive_may_mutate_var");
        assert_eq!(r.calls[0].intraobject_propagated_actuals,vec!["Header"]);
    }
    #[test]
    fn scalar_var_formal_binding_is_type_checked(){
        let caller="PROCEDURE Call@1();\nVAR\nCount : Integer;\nPost : Codeunit 80;\nBEGIN\nPost.Process(Count);\nEND;";
        let callee="OBJECT Codeunit 80 Test\nPROCEDURE Process@1(VAR N : Integer);\nBEGIN\nN := N + 1;\nEND;";
        let sites=extract_call_sites(caller).unwrap();
        let scopes=procedure_scopes::analyze(caller,&sites).unwrap();
        let typed=cross_object::analyze(caller,&sites,&scopes).unwrap();
        let sources=BTreeMap::from([(("codeunit".into(),80),callee.to_string())]);
        let report=analyze(&typed,&scopes,caller,&sources,&mut TargetEffectsCache::default());
        assert_eq!(report.verified_parameter_bindings,1);
        assert_eq!(report.unresolved_calls,0);
        assert_eq!(report.calls[0].bindings,vec![("N".into(),"Count".into())]);
    }
    #[test]
    fn scalar_var_assignment_is_direct_mutation(){
        let caller="PROCEDURE Call@1();\nVAR\nCount : Integer;\nPost : Codeunit 80;\nBEGIN\nPost.Process(Count);\nEND;";
        let callee="OBJECT Codeunit 80 Test\nPROCEDURE Process@1(VAR N : Integer);\nBEGIN\nN := N + 1;\nEND;";
        let sites=extract_call_sites(caller).unwrap();
        let scopes=procedure_scopes::analyze(caller,&sites).unwrap();
        let typed=cross_object::analyze(caller,&sites,&scopes).unwrap();
        let sources=BTreeMap::from([(("codeunit".into(),80),callee.to_string())]);
        let report=analyze(&typed,&scopes,caller,&sources,&mut TargetEffectsCache::default());
        assert_eq!(report.directly_observed_var_effects,1);
        assert_eq!(report.calls[0].possibly_mutated_actuals,vec!["Count"]);
    }
    #[test]
    fn transitive_across_three_codeunits_and_cycle_is_detected(){
        let caller="PROCEDURE Call@1();\nVAR\nHeader : Record 36;\nNext : Codeunit 80;\nBEGIN\nNext.Process(Header);\nEND;";
        let mid="OBJECT Codeunit 80 Middle\nPROCEDURE Process@1(VAR H : Record 36);\nVAR\nNext : Codeunit 81;\nBEGIN\nNext.Change(H);\nEND;";
        let leaf="OBJECT Codeunit 81 Leaf\nPROCEDURE Change@1(VAR H : Record 36);\nVAR\nBack : Codeunit 80;\nBEGIN\nBack.Process(H);\nH.MODIFY;\nEND;";
        let sites=extract_call_sites(caller).unwrap();
        let scopes=procedure_scopes::analyze(caller,&sites).unwrap();
        let typed=cross_object::analyze(caller,&sites,&scopes).unwrap();
        let sources=BTreeMap::from([
            (("codeunit".into(),80),mid.to_string()),
            (("codeunit".into(),81),leaf.to_string()),
        ]);
        let report=analyze(&typed,&scopes,caller,&sources,&mut TargetEffectsCache::default());
        assert_eq!(report.verified_parameter_bindings,1);
        assert_eq!(report.cross_object_propagated_var_effects,1);
        assert_eq!(report.calls[0].cross_object_propagated_actuals,vec!["Header"]);
    }
    #[test]
    fn scalar_assignment_in_literal_and_comments_is_not_effect(){
        let caller="PROCEDURE Call@1();\nVAR\nCount : Integer;\nPost : Codeunit 80;\nBEGIN\nPost.Process(Count);\nEND;";
        let callee="OBJECT Codeunit 80 Test\nPROCEDURE Process@1(VAR N : Integer);\nBEGIN\nMESSAGE('N := 3');\n// N := 4;\n{ N := 5; }\n(* N := 6; *)\nEND;";
        let sites=extract_call_sites(caller).unwrap();
        let scopes=procedure_scopes::analyze(caller,&sites).unwrap();
        let typed=cross_object::analyze(caller,&sites,&scopes).unwrap();
        let sources=BTreeMap::from([(("codeunit".into(),80),callee.to_string())]);
        let result=analyze(&typed,&scopes,caller,&sources,&mut TargetEffectsCache::default());
        assert_eq!(result.verified_parameter_bindings,1);
        assert_eq!(result.directly_observed_var_effects,0);
        assert!(result.calls[0].possibly_mutated_actuals.is_empty());
    }
    #[test]
    fn scalar_var_mismatch_stays_unresolved(){
        let caller="PROCEDURE Call@1();\nVAR\nCount : Boolean;\nPost : Codeunit 80;\nBEGIN\nPost.Process(Count);\nEND;";
        let callee="OBJECT Codeunit 80 Test\nPROCEDURE Process@1(VAR N : Integer);\nBEGIN\nN := N + 1;\nEND;";
        let sites=extract_call_sites(caller).unwrap();
        let scopes=procedure_scopes::analyze(caller,&sites).unwrap();
        let typed=cross_object::analyze(caller,&sites,&scopes).unwrap();
        let sources=BTreeMap::from([(("codeunit".into(),80),callee.to_string())]);
        let report=analyze(&typed,&scopes,caller,&sources,&mut TargetEffectsCache::default());
        assert_eq!(report.unresolved_by_category.get("var_actual_type_mismatch"),Some(&1));
    }
    #[test]
    fn undeclared_var_actual_remains_unknown(){
        let caller="PROCEDURE Call@1();\nVAR\nPost : Codeunit 80;\nBEGIN\nPost.Process(Unknown);\nEND;";
        let callee="OBJECT Codeunit 80 Test\nPROCEDURE Process@1(VAR N : Integer);\nBEGIN\nN := N + 1;\nEND;";
        let sites=extract_call_sites(caller).unwrap();
        let scopes=procedure_scopes::analyze(caller,&sites).unwrap();
        let typed=cross_object::analyze(caller,&sites,&scopes).unwrap();
        let sources=BTreeMap::from([(("codeunit".into(),80),callee.to_string())]);
        let report=analyze(&typed,&scopes,caller,&sources,&mut TargetEffectsCache::default());
        assert_eq!(report.unresolved_by_category.get("var_actual_type_unknown"),Some(&1));
        assert_eq!(report.verified_parameter_bindings,0);
    }
    #[test]
    fn missing_target_is_explicitly_unresolved(){
        let caller="PROCEDURE Call@1();\nVAR\nPost : Codeunit 80;\nBEGIN\nPost.Process(H);\nEND;";
        let sites=extract_call_sites(caller).unwrap();
        let scopes=procedure_scopes::analyze(caller,&sites).unwrap();
        let typed=cross_object::analyze(caller,&sites,&scopes).unwrap();
        let r=analyze(&typed,&scopes,caller,&BTreeMap::new(),&mut TargetEffectsCache::default());
        assert_eq!(r.unresolved_calls,1);
        assert!(r.calls[0].reason.as_ref().unwrap().contains("absent"));
        assert_eq!(r.unresolved_by_category.get("target_missing"),Some(&1));
        assert_eq!(r.calls[0].unresolved_category.as_deref(),Some("target_missing"));
    }
}
