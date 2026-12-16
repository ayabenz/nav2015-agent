//! Recover receiver CALLs in explicit C/AL procedure regions when non-code
//! Report/XMLport metadata contains unmatched apostrophes. Never invent calls.
use crate::call_sites::{extract_call_sites,CallSite};
use crate::procedure_scopes;
use serde::{Serialize,Deserialize};
use std::collections::BTreeMap;
#[derive(Debug,Clone,Serialize,Deserialize)]
pub struct RecoveredCalls{
    pub calls:Vec<CallSite>,
    pub incomplete_procedures:Vec<String>,
}
pub fn extract(source:&str)->Result<RecoveredCalls,String>{
    let full=extract_call_sites(source)?;
    let scopes=procedure_scopes::analyze(source,&[])?;
    let mut indexed:BTreeMap<usize,CallSite>=BTreeMap::new();
    for site in full{indexed.insert(site.byte_offset,site);}
    let mut incomplete=Vec::new();
    for proc in &scopes.procedures{
        let entire_section=&source[proc.start..proc.end];
        let slice=match crate::procedure_body::body_end(entire_section){
            Some(end)=>&entire_section[..end],
            None=>entire_section,
        };
        let local=match extract_call_sites(slice){
            Ok(calls)=>calls,
            Err(error)=>{
                incomplete.push(format!("{}: {}",proc.procedure,error));
                continue;
            }
        };
        for mut site in local{
            site.byte_offset+=proc.start;
            if let Some(previous)=indexed.get(&site.byte_offset){
                if previous!=&site{
                    return Err(format!("Conflicting receiver CALL at byte {}",site.byte_offset));
                }
            }else{indexed.insert(site.byte_offset,site);}
        }
    }
    Ok(RecoveredCalls{
        calls:indexed.into_values().collect(),
        incomplete_procedures:incomplete,
    })
}
#[cfg(test)]
mod tests{
    use super::*;
    #[test]
    fn recovers_report_calls_after_unclosed_metadata_quote(){
        let src="OBJECT Report 27 Test\nCaption='broken metadata\nPROCEDURE Run@1();\nVAR\nH : Record 36;\nBEGIN\nH.FINDSET();\nEND;";
        let recovered=extract(src).unwrap();
        assert!(recovered.incomplete_procedures.is_empty());
        assert_eq!(recovered.calls.len(),1);
        assert_eq!(recovered.calls[0].receiver,"H");
        assert_eq!(recovered.calls[0].method,"FINDSET");
        assert_eq!(&src[recovered.calls[0].byte_offset..recovered.calls[0].byte_offset+1],"H");
    }
    #[test]
    fn doesnt_double_count_existing_calls(){
        let src="PROCEDURE Run@1();\nBEGIN\nH.GET(1);\nEND;";
        let recovered=extract(src).unwrap();
        assert_eq!(recovered.calls.len(),1);
    }
}
