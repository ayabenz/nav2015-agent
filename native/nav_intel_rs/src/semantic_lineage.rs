//! Conservative interprocedural VAR and branch-conditioned field lineage.
//! Evidence is static and may be incomplete; no synthetic canonical acceptance.
use crate::bindings::{procedure_signatures,ProcedureSignature};
use crate::call_effects::{bind_call,validated_var_edges,propagate_mutations};
use crate::call_sites::CallSite;
use crate::procedure_scopes::ScopedAnalysis;
use serde::{Serialize,Deserialize};
use std::collections::{BTreeMap,BTreeSet};

#[derive(Debug,Clone,Serialize,Deserialize)]
pub struct FieldLineage {
    pub procedure: Option<String>,
    pub receiver:String,
    pub table_id: Option<u32>,
    pub operation:String,
    pub field:Option<String>,
    pub inputs:Vec<String>,
    pub byte_offset:usize,
    pub condition:Option<String>,
    pub conditional:bool,
    pub definitely_applied:bool,
}
#[derive(Debug,Clone,Serialize,Deserialize)]
pub struct VarCallEvidence {
    pub caller:String,
    pub callee:String,
    pub byte_offset:usize,
    pub bindings:Vec<(String,String)>,
    pub status:String,
    pub reason:Option<String>,
}
#[derive(Debug,Clone,Serialize,Deserialize)]
pub struct SemanticEvidence {
    pub field_lineage:Vec<FieldLineage>,
    pub filter_snapshots:Vec<FilterSnapshot>,
    pub var_calls:Vec<VarCallEvidence>,
    pub propagated_var_mutations:BTreeMap<String,BTreeSet<String>>,
    pub condition_lineage:Vec<ConditionEvidence>,
    pub control_flow:Vec<crate::control_flow::ProcedureGraph>,
    pub path_filter_snapshots:Vec<crate::path_filters::PathFilterSnapshot>,
    pub bare_scan_errors:Vec<String>,
    pub limitations:Vec<String>,
}
#[derive(Debug,Clone,Serialize,Deserialize)]
pub struct FilterSnapshot {
    pub procedure:Option<String>,
    pub receiver:String,
    pub table_id:Option<u32>,
    pub byte_offset:usize,
    pub definite_filters:BTreeMap<String,Vec<String>>,
    pub possible_filters:BTreeSet<String>,
    pub path_ambiguous:bool,
}
#[derive(Debug,Clone,Serialize,Deserialize)]
pub struct ConditionEvidence {
    pub procedure:Option<String>,
    pub expression:String,
    pub byte_offset:usize,
    pub ast:crate::condition_ast::ConditionAst,
    pub truth:String,
}
fn words_before(source:&str,offset:usize)->&str{
    let start=source[..offset].rfind('\n').map_or(0,|p|p+1);
    &source[start..offset]
}
fn branch_condition(source:&str,offset:usize)->Option<String>{
    // Only a same-line IF/THEN is attributed. Complex nesting remains unknown.
    let prefix=words_before(source,offset);
    let upper=prefix.to_ascii_uppercase();
    let start=upper.find("IF ")?;
    let then=upper[start+3..].find(" THEN")?+start+3;
    Some(prefix[start+3..then].trim().to_string())
}
#[derive(Debug)]
struct GuardRegion {
    start:usize,
    end:usize,
    predicate:String,
}
/// Recover provable lexical IF/THEN/ELSE BEGIN regions without claiming that
/// this is a complete C/AL CFG. Opaque CASE/loops remain conservative unknowns.
fn structured_guard_regions(source:&str,scoped:&ScopedAnalysis)->Result<Vec<GuardRegion>,String>{
    let masked=crate::cross_object_effects::mask_non_code(source);
    let branch=regex::Regex::new(r"(?is)\bIF\s+([^;]{1,500}?)\s+THEN\s+(BEGIN)\b")
        .map_err(|e|e.to_string())?;
    let block=regex::Regex::new(r"(?i)\b(?:BEGIN|END)\b").map_err(|e|e.to_string())?;
    let else_begin=regex::Regex::new(r"(?i)^\s*ELSE\s+BEGIN\b").map_err(|e|e.to_string())?;
    let begin_keyword=regex::Regex::new(r"(?i)\bBEGIN\b").map_err(|e|e.to_string())?;
    let control_keyword=regex::Regex::new(r"(?i)\b(?:THEN|BEGIN|END|IF)\b")
        .map_err(|e|e.to_string())?;
    let mut regions=Vec::new();
    for scope in &scoped.procedures {
        let code=&masked[scope.start..scope.end];
        for cap in branch.captures_iter(code){
            let Some(condition)=cap.get(1) else {continue};
            // Reject accidental matches that swallowed another structured IF.
            let raw=condition.as_str();
            if control_keyword.is_match(raw){continue;}
            let Some(open)=cap.get(2) else{continue};
            let matching_end=|from:usize|->Option<(usize,usize)>{
                let mut depth=1usize;
                for word in block.find_iter(&code[from..]){
                    if word.as_str().eq_ignore_ascii_case("BEGIN"){depth+=1;}
                    else {depth-=1;if depth==0{return Some((from+word.start(),from+word.end()));}}
                }
                None
            };
            let Some((end_start,end_end))=matching_end(open.end()) else{continue};
            let predicate=source[scope.start+condition.start()..scope.start+condition.end()].trim().to_string();
            regions.push(GuardRegion{
                start:scope.start+open.end(),end:scope.start+end_start,predicate:predicate.clone(),
            });
            let rest=&code[end_end..];
            if let Some(other)=else_begin.find(rest){
                if let Some(else_open)=begin_keyword.find(&rest[..other.end()]){
                    let start=end_end+else_open.end();
                    if let Some((else_end,_))=matching_end(start){
                        regions.push(GuardRegion{
                            start:scope.start+start,end:scope.start+else_end,
                            predicate:format!("NOT ({predicate})"),
                        });
                    }
                }
            }
        }
    }
    Ok(regions)
}
fn guarded_condition(regions:&[GuardRegion],offset:usize)->Option<String>{
    let conditions=regions.iter().filter(|region|region.start<=offset&&offset<region.end)
        .map(|region|region.predicate.as_str()).collect::<Vec<_>>();
    if conditions.is_empty(){None}else{Some(conditions.join(" AND "))}
}

fn field_arg(value:Option<&String>)->Option<String>{
    value.map(|s|s.trim().trim_matches('"').replace("\"\"","\""))
        .filter(|s|!s.is_empty())
}
fn is_record_method(op:&str)->bool{
    matches!(op,"SETRANGE"|"SETFILTER"|"RESET"|"GET"|"FIND"|"FINDSET"|"FINDFIRST"|"FINDLAST"|"MODIFY"|"INSERT"|"DELETE"|"VALIDATE"|"RENAME"|"TRANSFERFIELDS")
}
pub fn analyze(source:&str,calls:&[CallSite],scoped:&ScopedAnalysis)->Result<SemanticEvidence,String>{
    if calls.len()!=scoped.receivers.len(){return Err("CALL evidence length mismatch".into());}
    let signatures=procedure_signatures(source)?;
    let mut signatures_by_name:BTreeMap<String,&ProcedureSignature>=BTreeMap::new();
    let mut duplicates=BTreeSet::new();
    for signature in &signatures {
        let key=signature.name.to_ascii_lowercase();
        if signatures_by_name.insert(key.clone(),signature).is_some(){duplicates.insert(key);}
    }
    let mut direct:BTreeMap<String,BTreeSet<String>>=BTreeMap::new();
    let mut lineage=Vec::new();
    let mut filter_snapshots=Vec::new();
    let mut definite_filters:BTreeMap<(String,String),BTreeMap<String,Vec<String>>>=BTreeMap::new();
    let mut uncertain_filters:BTreeMap<(String,String),BTreeSet<String>>=BTreeMap::new();
    let mut condition_lineage=Vec::new();
    let mut edges:BTreeMap<String,Vec<(String,String,String)>>=BTreeMap::new();
    let mut var_calls=Vec::new();
    let guard_regions=structured_guard_regions(source,scoped)?;
    let control_flow=crate::control_flow::analyze(source,scoped)?;
    let path_filter_snapshots=crate::path_filters::analyze(calls,scoped,&control_flow)?;
    let branch_keyword=regex::Regex::new(r"(?i)\b(?:IF|CASE|ELSE|REPEAT|WHILE|FOR)\b").map_err(|e|e.to_string())?;
    for (site,receiver) in calls.iter().zip(&scoped.receivers) {
        if site.byte_offset!=receiver.byte_offset{return Err("CALL offset mismatch".into());}
        let op=site.method.to_ascii_uppercase();
        let conditional=match receiver.procedure.as_deref()
            .and_then(|procedure|crate::control_flow::guard_context(&control_flow,procedure,site.byte_offset)){
                Some(guards) if guards.is_empty()=>None,
                Some(guards)=>Some(guards.join(" AND ")),
                None=>guarded_condition(&guard_regions,site.byte_offset)
                    .or_else(||branch_condition(source,site.byte_offset)),
            };
        // After any potentially branching statement in the current procedure,
        // linear order cannot establish must-execute effects without a CFG.
        let procedure_start=scoped.procedures.iter().find(|p|site.byte_offset>=p.start&&site.byte_offset<p.end)
            .map_or(0,|p|p.start);
        let path_ambiguous=conditional.is_some()||branch_keyword.is_match(&source[procedure_start..site.byte_offset]);
        if is_record_method(&op) {
            let scope_key=(receiver.procedure.as_deref().unwrap_or("<object>").to_ascii_lowercase(),
                           site.receiver.to_ascii_lowercase());
            let definite=definite_filters.entry(scope_key.clone()).or_default();
            let uncertain=uncertain_filters.entry(scope_key.clone()).or_default();
            match op.as_str() {
                "RESET" => {
                    if !path_ambiguous {definite.clear();uncertain.clear();}
                    else {uncertain.extend(definite.keys().cloned());definite.clear();}
                }
                "SETRANGE"|"SETFILTER" if !site.arguments.is_empty() => {
                    if let Some(field)=field_arg(site.arguments.first()) {
                        let key=field.to_ascii_lowercase();
                        if !path_ambiguous {
                            uncertain.remove(&key);
                            if op=="SETRANGE" && site.arguments.len()==1 {definite.remove(&key);}
                            else {definite.insert(key,site.arguments[1..].to_vec());}
                        } else {
                            definite.remove(&key);
                            uncertain.insert(key);
                        }
                    }
                }
                "FIND"|"FINDFIRST"|"FINDLAST"|"FINDSET"|"GET" => {
                    filter_snapshots.push(FilterSnapshot{
                        procedure:receiver.procedure.clone(),receiver:site.receiver.clone(),
                        table_id:receiver.table_id,byte_offset:site.byte_offset,
                        definite_filters:definite.clone(),possible_filters:uncertain.clone(),
                        path_ambiguous:path_ambiguous||!uncertain.is_empty()||receiver.table_id.is_none()
                    });
                }
                _=>{}
            }
            let field=if matches!(op.as_str(),"SETRANGE"|"SETFILTER"|"VALIDATE"){field_arg(site.arguments.first())}else{None};
            // A source-order SETRANGE is NOT definite if this method may be conditional.
            let definite=receiver.table_id.is_some()&&!path_ambiguous;
            lineage.push(FieldLineage{
                procedure:receiver.procedure.clone(),receiver:site.receiver.clone(),
                table_id:receiver.table_id,operation:op.clone(),field,
                inputs:site.arguments.clone(),byte_offset:site.byte_offset,
                condition:conditional.clone(),conditional:path_ambiguous,
                definitely_applied:definite
            });
            if matches!(op.as_str(),"MODIFY"|"INSERT"|"DELETE"|"VALIDATE"|"RENAME") {
                if let Some(procedure)=&receiver.procedure {
                    if let Some(signature)=signatures_by_name.get(&procedure.to_ascii_lowercase()){
                        if signature.parameters.iter().any(|p|p.by_ref&&p.name.eq_ignore_ascii_case(&site.receiver)){
                            direct.entry(procedure.to_ascii_lowercase()).or_default()
                                .insert(site.receiver.to_ascii_lowercase());
                        }
                    }
                }
            }
        }
        // Receiver.method can designate a different object or a variable;
        // only an explicit SELF/THIS receiver is treated as a same-object invocation.
        if !site.receiver.eq_ignore_ascii_case("self")&&!site.receiver.eq_ignore_ascii_case("this"){continue;}
        let Some(caller)=&receiver.procedure else{continue;};
        let callee_key=site.method.to_ascii_lowercase();
        let caller_key=caller.to_ascii_lowercase();
        let mut record=VarCallEvidence{caller:caller.clone(),callee:site.method.clone(),
            byte_offset:site.byte_offset,bindings:Vec::new(),status:"unresolved".into(),reason:None};
        if duplicates.contains(&callee_key){
            record.reason=Some("ambiguous same-object procedure name".into());
        }else if let Some(target)=signatures_by_name.get(&callee_key) {
            let symbols=scoped.procedures.iter().find(|p|p.procedure.eq_ignore_ascii_case(caller))
                .map(|p|p.records.iter().map(|(k,v)|(k.clone(),format!("Record {v}"))).collect::<BTreeMap<_,_>>())
                .unwrap_or_default();
            match bind_call(&target.parameters,&site.arguments,&symbols)
                .and_then(|args|validated_var_edges(&caller_key,&callee_key,&args)){
                Ok(validated)=>{
                    record.status="resolved".into();
                    record.bindings=validated.iter().map(|(_,formal,actual)|(formal.clone(),actual.clone())).collect();
                    edges.entry(caller_key).or_default().extend(validated.into_iter().map(|(c,f,a)|
                        (c,f.to_ascii_lowercase(),a.to_ascii_lowercase())));
                }
                Err(error)=>record.reason=Some(error),
            }
        }else{record.reason=Some("callee not declared on current object".into());}
        var_calls.push(record);
    }
    // Unqualified same-object calls (Foo(Header)) are common in C/AL.
    // Admit only standalone statements resolving to a unique local procedure.
    for site in crate::local_invocations::extract(source,scoped,&signatures)? {
        let caller_key=site.caller.to_ascii_lowercase();
        let callee_key=site.callee.to_ascii_lowercase();
        let mut evidence=VarCallEvidence{
            caller:site.caller.clone(),callee:site.callee.clone(),
            byte_offset:site.byte_offset,bindings:Vec::new(),
            status:"unresolved".into(),reason:None,
        };
        if let Some(target)=signatures_by_name.get(&callee_key) {
            let symbols=scoped.procedures.iter().find(|p|p.procedure.eq_ignore_ascii_case(&site.caller))
                .map(|p|p.records.iter().map(|(k,v)|(k.clone(),format!("Record {v}"))).collect::<BTreeMap<_,_>>())
                .unwrap_or_default();
            match bind_call(&target.parameters,&site.arguments,&symbols)
                .and_then(|args|validated_var_edges(&caller_key,&callee_key,&args)){
                Ok(validated)=>{
                    evidence.status="resolved".into();
                    evidence.bindings=validated.iter().map(|(_,formal,actual)|
                        (formal.clone(),actual.clone())).collect();
                    edges.entry(caller_key).or_default().extend(validated.into_iter().map(|(c,f,a)|
                        (c,f.to_ascii_lowercase(),a.to_ascii_lowercase())));
                }
                Err(error)=>evidence.reason=Some(error),
            }
        }
        var_calls.push(evidence);
    }
    // Report/XMLport metadata can contain unmatched apostrophes that are not
    // executable C/AL. Never scan the entire object as a code region.
    let mut bare_scan_errors=Vec::new();
    for scope in &scoped.procedures {
        let entire_section=&source[scope.start..scope.end];
        let section=match crate::procedure_body::body_end(entire_section){
            Some(end)=>&entire_section[..end],
            None=>entire_section, // preserve partial receipts when body is ambiguous
        };
        let bare_calls=match crate::bare_calls::extract(section){
            Ok(calls)=>calls,
            Err(error)=>{
                // A trailing unterminated NAV quote must not erase mutation
                // evidence *before* that byte. Recover the valid prefix only.
                // The remainder stays explicitly incomplete in the receipt.
                let prefix=error.rsplit_once(" at byte ")
                    .and_then(|(_,value)|value.parse::<usize>().ok())
                    .and_then(|offset|section.get(..offset));
                match prefix.and_then(|before|crate::bare_calls::extract(before).ok()){
                    Some(calls)=>{
                        bare_scan_errors.push(format!(
                            "{}: {}; recovered {} preceding operations, suffix unavailable",
                            scope.procedure,error,calls.len()));
                        calls
                    }
                    None=>{
                        bare_scan_errors.push(format!("{}: {}",scope.procedure,error));
                        continue; // Preserve all other valid procedure evidence.
                    }
                }
            }
        };
        for bare in bare_calls {
            let absolute_offset=scope.start+bare.byte_offset;
            let Some(&table_id)=scope.records.get(&bare.receiver.to_ascii_lowercase()) else{continue;};
            let prior=&source[scope.start..absolute_offset];
            let guard=match crate::control_flow::guard_context(&control_flow,&scope.procedure,absolute_offset){
                Some(guards) if guards.is_empty()=>None,
                Some(guards)=>Some(guards.join(" AND ")),
                None=>guarded_condition(&guard_regions,absolute_offset),
            };
            let conditional=guard.is_some()||branch_keyword.is_match(prior);
            lineage.push(FieldLineage{
                procedure:Some(scope.procedure.clone()),receiver:bare.receiver.clone(),
                table_id:Some(table_id),operation:bare.method.clone(),field:None,
                inputs:Vec::new(),byte_offset:absolute_offset,
                condition:guard,conditional,definitely_applied:!conditional,
            });
            if matches!(bare.method.as_str(),"MODIFY"|"INSERT"|"DELETE"|"MODIFYALL"|"DELETEALL"){
                if let Some(signature)=signatures_by_name.get(&scope.procedure.to_ascii_lowercase()){
                    if signature.parameters.iter().any(|p|
                        p.by_ref&&p.name.eq_ignore_ascii_case(&bare.receiver)){
                        direct.entry(scope.procedure.to_ascii_lowercase()).or_default()
                            .insert(bare.receiver.to_ascii_lowercase());
                    }
                }
            }
        }
    }
    lineage.sort_by_key(|record|record.byte_offset);
        // An IF expression is evidence of a condition, not a proof of either branch.
    let re=regex::Regex::new(r"(?i)\bIF\s+([^\r\n;]+?)\s+THEN\b").map_err(|e|e.to_string())?;
    for found in re.captures_iter(source){
        let Some(expression)=found.get(1) else{continue};
        let procedure=scoped.procedures.iter().find(|p|expression.start()>=p.start&&expression.start()<p.end)
            .map(|p|p.procedure.clone());
        condition_lineage.push(ConditionEvidence{procedure,expression:expression.as_str().into(),
            byte_offset:expression.start(),ast:crate::condition_ast::normalize_condition(expression.as_str()),
            truth:"unknown".into()});
    }
    let propagated_var_mutations=propagate_mutations(&direct,&edges);
    Ok(SemanticEvidence{field_lineage:lineage,filter_snapshots,var_calls,propagated_var_mutations,
        condition_lineage,control_flow,path_filter_snapshots,bare_scan_errors,limitations:vec![
            "CALL propagation requires verified same-object procedures, including standalone unqualified calls.".into(),
            "Expression-context calls, duplicate local names and cross-object receiver dispatch remain unresolved.".into(),
            "Bare Record RESET/INIT effects are emitted as evidence; filter-state snapshots do not yet consume them.".into(),
            "Conservative IF/ELSE, CASE, WHILE, FOR and REPEAT CFG nodes and path-predicate intersections are emitted; exceptional/dynamic constructs and canonical path-state joins remain unsupported.".into(),
            "Branch-alternative filter states are exploratory static syntax with explicit incompleteness flags; no canonical path execution or table-field validation.".into(),
            "VAR effects record static mutation candidates, not verified runtime mutations.".into(),
            "Bare mutation scan is limited to explicit PROCEDURE scopes; triggers and other executable regions are not yet covered.".into(),
        ]})
}
#[cfg(test)]
mod tests{
    use super::*;
    use crate::call_sites::extract_call_sites;
    use crate::procedure_scopes;
    #[test]
    fn conditional_filters_do_not_claim_definite_effects(){
        let src="PROCEDURE Run@1();\nVAR\nH : Record 36;\nBEGIN\nIF Flag THEN H.SETRANGE(\"No.\",Value);\nH.FINDSET();\nEND;";
        let calls=extract_call_sites(src).unwrap();
        let scopes=procedure_scopes::analyze(src,&calls).unwrap();
        let report=analyze(src,&calls,&scopes).unwrap();
        assert_eq!(report.field_lineage.len(),2);
        assert!(report.field_lineage[0].conditional);
        assert!(!report.field_lineage[0].definitely_applied);
        assert!(!report.field_lineage[1].definitely_applied); // Prior IF makes reachability unknown without CFG.
        assert_eq!(report.condition_lineage.len(),1);
        assert_eq!(report.filter_snapshots.len(),1);
        assert!(report.filter_snapshots[0].path_ambiguous);
        assert!(report.filter_snapshots[0].possible_filters.contains("no."));
    }
    #[test]
    fn multiline_branch_filter_is_not_definite(){
        let src="PROCEDURE Run@1();\nVAR\nH : Record 36;\nBEGIN\nIF Flag THEN BEGIN\n  H.SETRANGE(\"No.\",X);\nEND;\nH.FINDSET();\nEND;";
        let calls=extract_call_sites(src).unwrap();
        let scopes=procedure_scopes::analyze(src,&calls).unwrap();
        let report=analyze(src,&calls,&scopes).unwrap();
        assert!(!report.field_lineage[0].definitely_applied);
        assert!(report.filter_snapshots[0].path_ambiguous);
    }
    #[test]
    fn statement_after_if_join_does_not_inherit_branch_predicate(){
        let src="PROCEDURE Run@1();\nVAR\nH : Record 36;\nBEGIN\nIF Flag THEN BEGIN H.RESET(); END;\nH.FINDSET();\nEND;";
        let calls=extract_call_sites(src).unwrap();
        let scoped=procedure_scopes::analyze(src,&calls).unwrap();
        let result=analyze(src,&calls,&scoped).unwrap();
        assert_eq!(result.field_lineage.len(),2);
        assert_eq!(result.field_lineage[0].condition.as_deref(),Some("Flag"));
        assert_eq!(result.field_lineage[1].condition,None);
    }
    #[test]
    fn nested_multiline_if_guards_are_reported_in_field_lineage(){
        let src="PROCEDURE Run@1();\nVAR\nH : Record 36;\nBEGIN\nIF First THEN BEGIN\n IF Second THEN BEGIN\n  H.SETRANGE(\"No.\",X);\n END;\nEND;\nEND;";
        let calls=extract_call_sites(src).unwrap();
        let scopes=procedure_scopes::analyze(src,&calls).unwrap();
        let report=analyze(src,&calls,&scopes).unwrap();
        assert_eq!(report.field_lineage[0].condition.as_deref(),Some("First AND Second"));
        assert!(!report.field_lineage[0].definitely_applied);
    }
    #[test]
    fn multiline_else_guard_keeps_negated_condition(){
        let src="PROCEDURE Run@1();\nVAR\nH : Record 36;\nBEGIN\nIF Flag THEN BEGIN\n H.RESET();\nEND ELSE BEGIN\n H.SETRANGE(\"No.\",X);\nEND;\nEND;";
        let calls=extract_call_sites(src).unwrap();
        let scopes=procedure_scopes::analyze(src,&calls).unwrap();
        let report=analyze(src,&calls,&scopes).unwrap();
        assert_eq!(report.field_lineage[1].condition.as_deref(),Some("NOT (Flag)"));
        assert!(!report.field_lineage[1].definitely_applied);
    }
    #[test]
    fn malformed_report_metadata_does_not_drop_procedure_evidence(){
        let src="OBJECT Report 27\nCaption='Unterminated object metadata\nPROCEDURE Run@1();\nVAR\nH : Record 36;\nBEGIN\nH.MODIFY;\nEND;";
        let calls=extract_call_sites(src).unwrap();
        let scopes=procedure_scopes::analyze(src,&calls).unwrap();
        let report=analyze(src,&calls,&scopes).unwrap();
        assert!(report.bare_scan_errors.is_empty());
        assert!(report.field_lineage.iter().any(|x|x.operation=="MODIFY"&&x.table_id==Some(36)));
    }
    #[test]
    fn malformed_suffix_preserves_preceding_bare_mutation_as_partial(){
        let src="PROCEDURE Run@1();\nVAR\nH : Record 36;\nBEGIN\nH.MODIFY;\nMessage('dangling);\nEND;";
        let calls=extract_call_sites(src).unwrap();
        let scopes=procedure_scopes::analyze(src,&calls).unwrap();
        let report=analyze(src,&calls,&scopes).unwrap();
        assert_eq!(report.bare_scan_errors.len(),1);
        assert!(report.bare_scan_errors[0].contains("suffix unavailable"));
        assert!(report.field_lineage.iter().any(|x|x.operation=="MODIFY"&&x.table_id==Some(36)));
    }
    #[test]
    fn balanced_body_excludes_unmatched_report_metadata(){
        let src="PROCEDURE Run@1();\nVAR\nH : Record 36;\nBEGIN\nH.MODIFY;\nEND;\nCaption='dangling";
        let calls=extract_call_sites(src).unwrap();
        let scopes=procedure_scopes::analyze(src,&calls).unwrap();
        let report=analyze(src,&calls,&scopes).unwrap();
        assert!(report.bare_scan_errors.is_empty());
        assert!(report.field_lineage.iter().any(|x|x.operation=="MODIFY"&&x.table_id==Some(36)));
    }
    #[test]
    fn bare_modify_propagates_var_mutation(){
        let src="PROCEDURE Caller@1();\nVAR\nHeader : Record 36;\nBEGIN\nChange(Header);\nEND;\nPROCEDURE Change@2(VAR H : Record 36);\nBEGIN\nH.MODIFY;\nEND;";
        let calls=extract_call_sites(src).unwrap();
        let scopes=procedure_scopes::analyze(src,&calls).unwrap();
        let report=analyze(src,&calls,&scopes).unwrap();
        assert!(report.propagated_var_mutations.get("caller").unwrap().contains("header"));
        assert!(report.field_lineage.iter().any(|f|f.operation=="MODIFY"&&f.table_id==Some(36)));
    }
    #[test]
    fn unqualified_var_propagation(){
        let src="PROCEDURE Caller@1();\nVAR\nHeader : Record 36;\nBEGIN\nChange(Header);\nEND;\nPROCEDURE Change@2(VAR H : Record 36);\nBEGIN\nH.MODIFY();\nEND;";
        let calls=extract_call_sites(src).unwrap();
        let scopes=procedure_scopes::analyze(src,&calls).unwrap();
        let report=analyze(src,&calls,&scopes).unwrap();
        assert_eq!(report.var_calls.len(),1);
        assert_eq!(report.var_calls[0].status,"resolved");
        assert!(report.propagated_var_mutations.get("caller").unwrap().contains("header"));
    }
    #[test]
    fn var_mutations_require_proven_binding(){
        let src="PROCEDURE Caller@1();\nVAR\nH : Record 36;\nBEGIN\nSELF.Change(H);\nEND;\nPROCEDURE Change@2(VAR H : Record 36);\nBEGIN\nH.MODIFY();\nEND;";
        let calls=extract_call_sites(src).unwrap();
        let scopes=procedure_scopes::analyze(src,&calls).unwrap();
        let report=analyze(src,&calls,&scopes).unwrap();
        assert_eq!(report.var_calls.len(),1);
        assert_eq!(report.var_calls[0].status,"resolved");
        assert!(report.propagated_var_mutations.get("caller").unwrap().contains("h"));
    }
}
