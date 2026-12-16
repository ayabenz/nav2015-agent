//! Procedure-local Record symbol resolution. Unsupported scopes remain explicitly unresolved.
use crate::call_sites::CallSite;
use regex::Regex;
use serde::{Serialize,Deserialize};
use std::collections::BTreeMap;
use std::sync::OnceLock;

#[derive(Debug,Clone,Serialize,Deserialize)]
pub struct ProcedureSymbols {
    pub procedure: String,
    pub start: usize,
    pub end: usize,
    pub records: BTreeMap<String,u32>,
}
#[derive(Debug,Clone,Serialize,Deserialize)]
pub struct ScopedReceiver {
    pub byte_offset: usize,
    pub receiver: String,
    pub method: String,
    pub procedure: Option<String>,
    pub table_id: Option<u32>,
    pub status: String,
}
#[derive(Debug,Clone,Serialize,Deserialize)]
pub struct ScopedAnalysis {
    pub procedures: Vec<ProcedureSymbols>,
    pub receivers: Vec<ScopedReceiver>,
    pub resolved: usize,
    pub unresolved: usize,
    pub limitations: Vec<String>,
}
fn procedure_regex()->&'static Regex {
    static RE:OnceLock<Regex>=OnceLock::new();
    RE.get_or_init(||Regex::new(r#"(?mi)^[ \t]*(?:LOCAL[ \t]+)?PROCEDURE[ \t]+(?:"([^"]+)"|([A-Za-z_][A-Za-z0-9_]*))(?:@\d+)?[ \t]*\("#).unwrap())
}
fn declaration_regex()->&'static Regex {
    static RE:OnceLock<Regex>=OnceLock::new();
    RE.get_or_init(||Regex::new(r#"(?i)(?:"([^"]+)"|([A-Za-z_][A-Za-z0-9_]*))(?:@\d+)?\s*:\s*(?:TEMPORARY\s+)?Record\s+(\d+)\b"#).unwrap())
}
fn scope_records(section:&str)->Result<BTreeMap<String,u32>,String>{
    let mut records=BTreeMap::new();
    for cap in declaration_regex().captures_iter(section){
        let name=cap.get(1).or_else(||cap.get(2)).ok_or("Missing Record symbol")?.as_str().to_ascii_lowercase();
        let id=cap.get(3).ok_or("Missing Record type")?.as_str().parse::<u32>().map_err(|e|e.to_string())?;
        if let Some(previous)=records.insert(name.clone(),id){
            if previous!=id {return Err(format!("Conflicting Record type in one scope for {name}: {previous}/{id}"));}
        }
    }
    Ok(records)
}
/// Locate procedure declarations and constrain variable scanning to the header before BEGIN.
/// Source before the first procedure is not implicitly considered global: NAV object
/// sections can contain unrelated triggers and global declarations.
pub fn analyze(source:&str,calls:&[CallSite])->Result<ScopedAnalysis,String>{
    let headers=procedure_regex().captures_iter(source).filter_map(|cap|{
        Some((cap.get(0)?.start(),cap.get(0)?.end(),
            cap.get(1).or_else(||cap.get(2))?.as_str().to_string()))
    }).collect::<Vec<_>>();
    let begin_regex=Regex::new(r"(?i)\bBEGIN\b").map_err(|e|e.to_string())?;
    let mut procedures=Vec::new();
    for (i,(start,header_end,name)) in headers.iter().enumerate(){
        let end=headers.get(i+1).map_or(source.len(),|h|h.0);
        let tail=&source[*header_end..end];
        let declaration_end=begin_regex.find(tail).map_or(tail.len(),|m|m.start());
        let records=scope_records(&tail[..declaration_end])?;
        procedures.push(ProcedureSymbols{procedure:name.clone(),start:*start,end,records});
    }
    let mut receivers=Vec::with_capacity(calls.len());
    let (mut resolved,mut unresolved)=(0usize,0usize);
    for site in calls {
        let scope=procedures.iter().find(|p|site.byte_offset>=p.start&&site.byte_offset<p.end);
        let table_id=scope.and_then(|p|p.records.get(&site.receiver.to_ascii_lowercase()).copied());
        let status=if table_id.is_some(){resolved+=1;"procedure_local_record"}else{unresolved+=1;"unresolved"};
        receivers.push(ScopedReceiver{
            byte_offset:site.byte_offset,receiver:site.receiver.clone(),method:site.method.clone(),
            procedure:scope.map(|p|p.procedure.clone()),table_id,status:status.into(),
        });
    }
    Ok(ScopedAnalysis{procedures,receivers,resolved,unresolved,limitations:vec![
        "Only procedure-local Record declarations before BEGIN are resolved.".into(),
        "Global variables, implicit Rec/xRec, WITH, shadowing and cross-object aliases remain unresolved.".into(),
        "Resolved receiver type does not prove execution path or CALL VAR propagation.".into(),
    ]})
}
#[cfg(test)]
mod tests{
    use super::*;
    use crate::call_sites::extract_call_sites;
    #[test]
    fn identical_record_names_in_distinct_procedures_do_not_conflict(){
        let src="PROCEDURE First@1();\nVAR\nHeader@2 : Record 36;\nBEGIN\nHeader.FINDSET();\nEND;\nPROCEDURE Second@2();\nVAR\nHeader@3 : Record 37;\nBEGIN\nHeader.FINDFIRST();\nEND;";
        let analysis=analyze(src,&extract_call_sites(src).unwrap()).unwrap();
        assert_eq!(analysis.resolved,2);
        assert_eq!(analysis.unresolved,0);
        assert_eq!(analysis.receivers[0].table_id,Some(36));
        assert_eq!(analysis.receivers[1].table_id,Some(37));
    }
    #[test]
    fn untyped_and_outside_procedure_calls_are_unknown(){
        let src="Header.FINDSET();\nPROCEDURE Do@1();\nBEGIN\nOther.FINDFIRST();\nEND;";
        let analysis=analyze(src,&extract_call_sites(src).unwrap()).unwrap();
        assert_eq!(analysis.resolved,0);
        assert_eq!(analysis.unresolved,2);
    }
    #[test]
    fn conflicting_types_in_same_procedure_fail_closed(){
        let src="PROCEDURE Do@1();\nVAR\nHeader : Record 36;\nHeader : Record 37;\nBEGIN\nHeader.FINDSET();";
        assert!(analyze(src,&extract_call_sites(src).unwrap()).is_err());
    }
}
