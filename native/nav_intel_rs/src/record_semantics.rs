//! Conservative native C/AL Record-variable bindings and source-order filter effects.
//! Does not pretend that syntactic receiver matching proves runtime lookup success.
//! Branch paths, WITH scopes, implicit symbols and interprocedural effects are unresolved.
use crate::call_sites::CallSite;
use regex::Regex;
use serde::{Deserialize,Serialize};
use std::collections::{BTreeMap,BTreeSet};
use std::sync::OnceLock;

#[derive(Debug,Clone,PartialEq,Eq,Serialize,Deserialize)]
pub struct RecordFilter {
    pub operation:String,
    pub receiver:String,
    pub table_id:u32,
    pub field:Option<String>,
    pub arguments:Vec<String>,
    pub byte_offset:usize,
}
#[derive(Debug,Clone,PartialEq,Eq,Serialize,Deserialize)]
pub struct RecordLookup {
    pub operation:String,
    pub receiver:String,
    pub table_id:u32,
    pub active_filters:Vec<RecordFilter>,
    pub branch_ambiguous:bool,
    pub runtime_evaluated:bool,
    pub byte_offset:usize,
}
#[derive(Debug,Clone,PartialEq,Eq,Serialize,Deserialize)]
pub struct NativeRecordAnalysis {
    pub variables:BTreeMap<String,u32>,
    pub filter_events:Vec<RecordFilter>,
    pub lookups:Vec<RecordLookup>,
    pub typed_receiver_calls:usize,
    pub unresolved_receiver_calls:usize,
    pub limitations:Vec<String>,
}
fn declarations()->&'static Regex {
    static RE:OnceLock<Regex>=OnceLock::new();
    RE.get_or_init(||Regex::new(r#"(?i)(?:"([^"]+)"|([A-Za-z_][A-Za-z0-9_]*))(?:@\d+)?\s*:\s*(?:TEMPORARY\s+)?Record\s+(\d+)"#).expect("record declaration regex"))
}
pub fn record_variables(source:&str)->Result<BTreeMap<String,u32>,String>{
    let mut values=BTreeMap::new();
    for capture in declarations().captures_iter(source) {
        let name=capture.get(1).or_else(||capture.get(2)).ok_or("Missing variable name")?.as_str().to_ascii_lowercase();
        let table_id=capture.get(3).ok_or("Missing table ID")?.as_str().parse::<u32>().map_err(|e|e.to_string())?;
        if let Some(previous)=values.insert(name.clone(),table_id){
            if previous!=table_id{
                return Err(format!("Ambiguous Record variable {name}: Table {previous} vs {table_id}"));
            }
        }
    }
    Ok(values)
}
fn normalized_field(argument:&str)->Option<String>{
    let field=argument.trim();
    let field=if field.starts_with('"'){field} else {field.split_once('.').map_or(field,|(_,last)|last.trim())};
    let field=field.strip_prefix('"').and_then(|stripped|stripped.strip_suffix('"'))
        .map(|v|v.replace("\"\"","\"")).unwrap_or_else(||field.to_string());
    if field.is_empty() {None} else {Some(field)}
}
fn is_branching(source:&str)->bool{
    static BRANCH:OnceLock<Regex>=OnceLock::new();
    BRANCH.get_or_init(||Regex::new(r"(?i)\b(?:IF|CASE|ELSE)\b").unwrap()).is_match(source)
}
pub fn analyze_record_calls(source:&str,calls:&[CallSite])->Result<NativeRecordAnalysis,String>{
    let variables=record_variables(source)?;
    let mut active:BTreeMap<String,BTreeMap<String,RecordFilter>>=BTreeMap::new();
    let(mut events,mut lookups,mut typed,mut unresolved)=(Vec::new(),Vec::new(),0usize,0usize);
    let branching=is_branching(source);
    let mut previously_seen=BTreeSet::new();
    for site in calls{
        if !previously_seen.insert(site.byte_offset){return Err("Duplicate CALL byte offset".into());}
        let key=site.receiver.to_ascii_lowercase();
        let Some(&table_id)=variables.get(&key) else {
            unresolved+=1;continue;
        };
        typed+=1;
        let method=site.method.to_ascii_uppercase();
        let state=active.entry(key).or_default();
        match method.as_str(){
            "RESET"=>{state.clear();events.push(RecordFilter{operation:method,receiver:site.receiver.clone(),table_id,field:None,arguments:Vec::new(),byte_offset:site.byte_offset});}
            "SETRANGE"|"SETFILTER" if !site.arguments.is_empty()=>{
                let field=normalized_field(&site.arguments[0]);
                let Some(field)=field else {continue};
                if method=="SETRANGE"&&site.arguments.len()==1 {
                    state.remove(&field.to_ascii_lowercase());
                    events.push(RecordFilter{operation:"SETRANGE_CLEAR".into(),receiver:site.receiver.clone(),table_id,field:Some(field),arguments:Vec::new(),byte_offset:site.byte_offset});
                }else{
                    let filter=RecordFilter{operation:method,receiver:site.receiver.clone(),table_id,
                        field:Some(field.clone()),arguments:site.arguments[1..].to_vec(),
                        byte_offset:site.byte_offset};
                    state.insert(field.to_ascii_lowercase(),filter.clone());
                    events.push(filter);
                }
            }
            "FIND"|"FINDFIRST"|"FINDLAST"|"FINDSET"=>{
                lookups.push(RecordLookup{operation:method,receiver:site.receiver.clone(),table_id,
                    active_filters:state.values().cloned().collect(),branch_ambiguous:branching,
                    runtime_evaluated:false,byte_offset:site.byte_offset});
            }
            _=>{}
        }
    }
    Ok(NativeRecordAnalysis{
        variables,filter_events:events,lookups,typed_receiver_calls:typed,
        unresolved_receiver_calls:unresolved,
        limitations:vec![
            "Variable declarations are matched syntactically; per-procedure shadowing is not modeled.".into(),
            "Filter effects follow source order only; branch-dependent filter state is ambiguous.".into(),
            "Record field existence, WITH/RecordRef aliases and interprocedural mutations are not resolved.".into(),
            "Lookup result is not runtime evaluated.".into(),
        ],
    })
}
#[cfg(test)]
mod tests{
    use super::*;
    use crate::call_sites::extract_call_sites;
    #[test]
    fn record_filters_track_reset_clear_and_lookup(){
        let text="VAR SalesHeader@1 : Record 36;\nBEGIN\nSalesHeader.SETRANGE(\"Document Type\",SalesHeader.\"Document Type\"::Order);\nSalesHeader.SETFILTER(\"No.\",'%1',No);\nIF SalesHeader.FINDFIRST() THEN\n  SalesHeader.RESET();\nSalesHeader.SETRANGE(\"No.\");\nEND;";
        let calls=extract_call_sites(text).unwrap();
        let r=analyze_record_calls(text,&calls).unwrap();
        assert_eq!(r.variables.get("salesheader"),Some(&36));
        assert_eq!(r.lookups.len(),1);
        assert_eq!(r.lookups[0].active_filters.len(),2);
        assert!(r.lookups[0].branch_ambiguous);
        assert_eq!(r.filter_events.len(),4);
        assert!(r.filter_events.iter().any(|v|v.operation=="SETRANGE_CLEAR"));
    }
    #[test]
    fn quoted_dotted_field_name_preserved(){
        assert_eq!(normalized_field("\"Gen. Bus. Posting Group\""),Some("Gen. Bus. Posting Group".into()));
    }
    #[test]
    fn unknown_receivers_not_treated_as_resolved(){
        let text="VAR Header : Record 36;\nBEGIN\nOther.SETFILTER(Field,'x');\nHeader.GET(1);\nEND";
        let r=analyze_record_calls(text,&extract_call_sites(text).unwrap()).unwrap();
        assert_eq!(r.typed_receiver_calls,1);
        assert_eq!(r.unresolved_receiver_calls,1);
    }
    #[test]
    fn conflicting_table_declarations_fail_closed(){
        assert!(record_variables("Header : Record 36;\nHeader : Record 37;").is_err());
    }
}
