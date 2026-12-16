//! Procedure-scoped conservative Record lookup evidence for native Hardened.
//! Unlike the legacy flat declaration scanner, same-named variables in
//! different procedures cannot contaminate one another's table identity.
use crate::call_sites::CallSite;
use crate::procedure_scopes::ScopedAnalysis;
use crate::record_semantics::{NativeRecordAnalysis,RecordFilter,RecordLookup};
use regex::Regex;
use std::collections::{BTreeMap,BTreeSet};

fn field(argument: &str)->Option<String>{
    let text=argument.trim();
    let text=if text.starts_with('"'){text}else{text.rsplit_once('.').map_or(text,|(_,right)|right.trim())};
    let name=if text.starts_with('"')&&text.ends_with('"')&&text.len()>1{
        text[1..text.len()-1].replace("\"\"","\"")
    }else{text.into()};
    (!name.is_empty()).then_some(name)
}
pub fn analyze(source:&str,calls:&[CallSite],scopes:&ScopedAnalysis)->Result<NativeRecordAnalysis,String>{
    if calls.len()!=scopes.receivers.len(){return Err("Scoped Record CALL length mismatch".into());}
    let mut variables=BTreeMap::new();
    for scope in &scopes.procedures{
        for (name,id) in &scope.records{
            variables.insert(format!("{}::{name}",scope.procedure.to_ascii_lowercase()),*id);
        }
    }
    let mut states:BTreeMap<(String,String),BTreeMap<String,RecordFilter>>=BTreeMap::new();
    let mut uncertain:BTreeSet<(String,String)>=BTreeSet::new();
    let mut events=Vec::new();
    let mut lookups=Vec::new();
    let(mut typed,mut unresolved)=(0usize,0usize);
    let mut seen=BTreeSet::new();
    let branch=Regex::new(r"(?i)\b(?:IF|ELSE|CASE|REPEAT|WHILE|FOR)\b").map_err(|e|e.to_string())?;
    for (site,resolved) in calls.iter().zip(&scopes.receivers){
        if site.byte_offset!=resolved.byte_offset {return Err("Scoped Record CALL offset mismatch".into());}
        if !seen.insert(site.byte_offset){return Err("Duplicate scoped CALL offset".into());}
        let Some(table_id)=resolved.table_id else{unresolved+=1;continue;};
        typed+=1;
        let scope=scopes.procedures.iter().find(|s|site.byte_offset>=s.start&&site.byte_offset<s.end);
        let scope_id=scope.map_or("<outside>".to_string(),|s|s.procedure.to_ascii_lowercase());
        let key=(scope_id,site.receiver.to_ascii_lowercase());
        let state=states.entry(key.clone()).or_default();
        let ambiguous=scope.is_some_and(|s|branch.is_match(&source[s.start..site.byte_offset]));
        if ambiguous {
            // Cannot claim any filter must hold after unmodelled branches.
            state.clear();
            uncertain.insert(key.clone());
        }
        let op=site.method.to_ascii_uppercase();
        match op.as_str(){
            "RESET"=>{
                state.clear();
                events.push(RecordFilter{operation:op,receiver:site.receiver.clone(),
                    table_id,field:None,arguments:Vec::new(),byte_offset:site.byte_offset});
            }
            "SETRANGE"|"SETFILTER" if !site.arguments.is_empty()=>{
                let Some(name)=field(&site.arguments[0]) else{continue;};
                if op=="SETRANGE"&&site.arguments.len()==1 {
                    state.remove(&name.to_ascii_lowercase());
                    events.push(RecordFilter{operation:"SETRANGE_CLEAR".into(),receiver:site.receiver.clone(),
                        table_id,field:Some(name),arguments:Vec::new(),byte_offset:site.byte_offset});
                }else{
                    let filter=RecordFilter{operation:op,receiver:site.receiver.clone(),table_id,
                        field:Some(name.clone()),arguments:site.arguments[1..].to_vec(),
                        byte_offset:site.byte_offset};
                    if !ambiguous{state.insert(name.to_ascii_lowercase(),filter.clone());}
                    events.push(filter);
                }
            }
            "FIND"|"FINDFIRST"|"FINDLAST"|"FINDSET"=>{
                lookups.push(RecordLookup{operation:op,receiver:site.receiver.clone(),
                    table_id,active_filters:state.values().cloned().collect(),
                    branch_ambiguous:ambiguous||uncertain.contains(&key),
                    runtime_evaluated:false,byte_offset:site.byte_offset});
            }
            _=>{}
        }
    }
    Ok(NativeRecordAnalysis{
        variables,filter_events:events,lookups,typed_receiver_calls:typed,
        unresolved_receiver_calls:unresolved,
        limitations:vec![
            "Procedure identity and global/local shadowing are accounted for; implicit Rec/xRec and WITH aliases unresolved.".into(),
            "Branch-dependent filters are not assumed definite; unmodelled CFG paths remain ambiguous.".into(),
            "Interprocedural VAR effects are recorded in semantic_lineage, not applied to these Record snapshots.".into(),
            "Lookup results are static evidence, never runtime evaluated.".into(),
        ],
    })
}
#[cfg(test)]
mod tests{
    use super::*;
    use crate::call_sites::extract_call_sites;
    use crate::procedure_scopes;
    #[test]
    fn same_record_symbol_in_different_procedures_keeps_its_table(){
        let src="PROCEDURE One@1();\nVAR\nH : Record 36;\nBEGIN\nH.SETRANGE(\"No.\",A);\nH.FINDSET();\nEND;\nPROCEDURE Two@2();\nVAR\nH : Record 37;\nBEGIN\nH.FINDFIRST();\nEND;";
        let calls=extract_call_sites(src).unwrap();
        let scoped=procedure_scopes::analyze(src,&calls).unwrap();
        let evidence=analyze(src,&calls,&scoped).unwrap();
        assert_eq!(evidence.lookups.len(),2);
        assert_eq!(evidence.lookups[0].table_id,36);
        assert_eq!(evidence.lookups[1].table_id,37);
        assert!(evidence.lookups[1].active_filters.is_empty());
        assert_eq!(evidence.unresolved_receiver_calls,0);
    }
    #[test]
    fn branch_filter_does_not_invent_must_apply_state(){
        let src="PROCEDURE One@1();\nVAR\nH : Record 36;\nBEGIN\nIF Flag THEN H.SETRANGE(\"No.\",A);\nH.FINDFIRST();\nEND;";
        let calls=extract_call_sites(src).unwrap();
        let scoped=procedure_scopes::analyze(src,&calls).unwrap();
        let evidence=analyze(src,&calls,&scoped).unwrap();
        assert!(evidence.lookups[0].branch_ambiguous);
        assert!(evidence.lookups[0].active_filters.is_empty());
    }
}
