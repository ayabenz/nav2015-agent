//! Unqualified same-object procedure invocations with conservative source offsets.
//! Only standalone statement calls to uniquely declared procedures are admitted.
use crate::bindings::ProcedureSignature;
use crate::call_effects::split_actual_arguments;
use crate::procedure_scopes::ScopedAnalysis;
use regex::Regex;
use serde::{Serialize,Deserialize};
use std::collections::{BTreeMap,BTreeSet};
#[derive(Debug,Clone,Serialize,Deserialize)]
pub struct LocalInvocation {
    pub caller:String,
    pub callee:String,
    pub byte_offset:usize,
    pub arguments:Vec<String>,
}
fn closing_paren(source:&str,open:usize)->Result<usize,String>{
    let bytes=source.as_bytes();
    let(mut depth,mut quote,mut i)=(0usize,false,open);
    while i<bytes.len(){
        match bytes[i]{
            b'\''=>{
                if quote&&bytes.get(i+1)==Some(&b'\''){i+=2;continue;}
                quote=!quote;
            }
            b'(' if !quote=>depth+=1,
            b')' if !quote=>{
                depth=depth.checked_sub(1).ok_or("unbalanced call")?;
                if depth==0{return Ok(i);}
            }
            _=>{}
        }
        i+=1;
    }
    Err("unterminated local invocation".into())
}
pub fn extract(source:&str,scopes:&ScopedAnalysis,signatures:&[ProcedureSignature])->Result<Vec<LocalInvocation>,String>{
    let mut unique=BTreeMap::new();
    let mut duplicate=BTreeSet::new();
    for sig in signatures{
        let key=sig.name.to_ascii_lowercase();
        if unique.insert(key.clone(),sig.name.clone()).is_some(){duplicate.insert(key);}
    }
    // Anchor at statement beginning, or after a simple IF ... THEN on same line.
    // Qualified calls are captured separately by call_sites.
    let re=Regex::new(r"(?mi)^[ \t]*(?:(?:IF\b[^\r\n;]*?\bTHEN[ \t]+))?([A-Za-z_][A-Za-z0-9_]*)[ \t]*\(")
        .map_err(|e|e.to_string())?;
    let mut result=Vec::new();
    for cap in re.captures_iter(source){
        let Some(name)=cap.get(1) else{continue};
        let Some(whole)=cap.get(0) else{continue};
        let key=name.as_str().to_ascii_lowercase();
        if !unique.contains_key(&key)||duplicate.contains(&key){continue;}
        let Some(caller)=scopes.procedures.iter().find(|p|name.start()>=p.start&&name.start()<p.end) else{continue;};
        // Exclude declarations and local variable declaration sections.
        let before=&source[caller.start..name.start()];
        let begin=Regex::new(r"(?i)\bBEGIN\b").map_err(|e|e.to_string())?;
        if !begin.is_match(before){continue;}
        let open=whole.end()-1;
        let close=closing_paren(source,open)?;
        if close>=caller.end {continue;}
        let after=source[close+1..].trim_start();
        // Only accept a complete statement, not a nested expression.
        if !after.starts_with(';'){continue;}
        result.push(LocalInvocation{
            caller:caller.procedure.clone(),callee:unique[&key].clone(),
            byte_offset:name.start(),
            arguments:split_actual_arguments(&source[open+1..close])?,
        });
    }
    Ok(result)
}
#[cfg(test)]
mod tests{
    use super::*;
    use crate::call_sites::extract_call_sites;
    use crate::bindings::procedure_signatures;
    use crate::procedure_scopes::analyze;
    #[test]
    fn recognizes_direct_self_call_but_not_procedure_declaration(){
        let source="PROCEDURE Caller@1();\nVAR\nHeader : Record 36;\nBEGIN\nChange(Header);\nEND;\nPROCEDURE Change@2(VAR H : Record 36);\nBEGIN\nH.MODIFY();\nEND;";
        let scopes=analyze(source,&extract_call_sites(source).unwrap()).unwrap();
        let calls=extract(source,&scopes,&procedure_signatures(source).unwrap()).unwrap();
        assert_eq!(calls.len(),1);
        assert_eq!(calls[0].caller,"Caller");
        assert_eq!(calls[0].arguments,vec!["Header"]);
    }
    #[test]
    fn ignores_unknown_and_qualified_invocations(){
        let source="PROCEDURE Caller@1();\nBEGIN\nMissing(1);\nCU.Change(1);\nEND;\nPROCEDURE Change@2(X : Integer);\nBEGIN\nEND;";
        let scopes=analyze(source,&extract_call_sites(source).unwrap()).unwrap();
        assert!(extract(source,&scopes,&procedure_signatures(source).unwrap()).unwrap().is_empty());
    }
}
