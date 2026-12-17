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
    let begin=Regex::new(r"(?i)\bBEGIN\b").map_err(|e|e.to_string())?;
    for cap in re.captures_iter(source){
        let Some(name)=cap.get(1) else{continue};
        let Some(whole)=cap.get(0) else{continue};
        let key=name.as_str().to_ascii_lowercase();
        if !unique.contains_key(&key)||duplicate.contains(&key){continue;}
        let Some(caller)=scopes.procedures.iter().find(|p|name.start()>=p.start&&name.start()<p.end) else{continue;};
        // Exclude declarations and local variable declaration sections.
        let before=&source[caller.start..name.start()];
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
/// Include expression-context local invocations when the target is a unique
/// declared procedure and the call is in an executable procedure body.
/// The strict standalone extractor remains unchanged for VAR propagation.
pub fn extract_for_graph(source:&str,scopes:&ScopedAnalysis,signatures:&[ProcedureSignature])
    ->Result<Vec<LocalInvocation>,String>
{
    let mut result=extract(source,scopes,signatures)?;
    let mut seen=result.iter().map(|c|c.byte_offset).collect::<BTreeSet<_>>();
    let masked=crate::cross_object_effects::mask_non_code(source);
    let re=Regex::new(r"(?i)\b([A-Za-z_][A-Za-z0-9_]*)[ \t]*\(")
        .map_err(|e|e.to_string())?;
    let mut by_name=BTreeMap::new();
    let mut duplicates=BTreeSet::new();
    for signature in signatures{
        let name=signature.name.to_ascii_lowercase();
        if by_name.insert(name.clone(),signature).is_some(){duplicates.insert(name);}
    }
    let begin=Regex::new(r"(?i)\bBEGIN\b").map_err(|e|e.to_string())?;
    for cap in re.captures_iter(&masked){
        let Some(name)=cap.get(1) else{continue};
        let Some(whole)=cap.get(0) else{continue};
        let key=name.as_str().to_ascii_lowercase();
        let Some(signature)=by_name.get(&key) else{continue};
        if duplicates.contains(&key)||seen.contains(&name.start()){continue;}
        let preceding=masked[..name.start()].trim_end();
        if preceding.ends_with('.')||preceding.ends_with('@') {continue;}
        let Some(caller)=scopes.procedures.iter().find(|scope|
            scope.start<=name.start()&&name.start()<scope.end) else{continue};
        let section=&source[caller.start..caller.end];
        let Some(begin_at)=begin.find(section) else{continue};
        let body_start=caller.start+begin_at.end();
        let body_end=crate::procedure_body::body_end(section)
            .map(|end|caller.start+end).unwrap_or(caller.end);
        if name.start()<body_start||name.start()>=body_end{continue;}
        // Reject local symbol shadowing of the procedure identifier.
        let header=&section[..begin_at.start()];
        let escaped=regex::escape(name.as_str());
        let declaration=Regex::new(&format!(
            r"(?im)^[ \t]*{escaped}(?:@\d+)?[ \t]*:"))
            .map_err(|e|e.to_string())?;
        if declaration.is_match(header){continue;}
        let open=whole.end()-1;
        let close=match closing_paren(source,open){Ok(end)=>end,Err(_)=>continue};
        if close>=body_end{continue;}
        let args=split_actual_arguments(&source[open+1..close])?;
        // A syntactic signature is not argument type verification; arity
        // still filters unrelated methods and malformed calls.
        if args.len()!=signature.parameters.len(){continue;}
        result.push(LocalInvocation{
            caller:caller.procedure.clone(),
            callee:signature.name.clone(),
            byte_offset:name.start(),
            arguments:args,
        });
        seen.insert(name.start());
    }
    // NAV C/AL accepts zero-argument local calls without parentheses. The
    // canonical dependency index also recognizes these source-level symbols.
    let zero_arg=by_name.iter().filter(|(name,sig)|
        sig.parameters.is_empty()&&!duplicates.contains(*name))
        .map(|(name,_)|regex::escape(name)).collect::<Vec<_>>();
    if !zero_arg.is_empty(){
        let bare=Regex::new(&format!(r"(?i)\b({})\b",zero_arg.join("|")))
            .map_err(|e|e.to_string())?;
        for scope in &scopes.procedures{
            let section=&source[scope.start..scope.end];
            let Some(begin_at)=begin.find(section) else{continue};
            let body_start=scope.start+begin_at.end();
            let body_end=crate::procedure_body::body_end(section)
                .map(|end|scope.start+end).unwrap_or(scope.end);
            for cap in bare.captures_iter(&masked[body_start..body_end]){
                let Some(matched)=cap.get(1) else{continue};
                let offset=body_start+matched.start();
                if seen.contains(&offset){continue;}
                let preceding=masked[..offset].trim_end();
                if preceding.ends_with('.')||preceding.ends_with('@'){continue;}
                let following=masked[offset+matched.len()..].trim_start();
                if following.starts_with('('){continue;}
                let key=matched.as_str().to_ascii_lowercase();
                let Some(target)=by_name.get(&key) else{continue};
                // Reject collisions with a variable declared on the same scope.
                let header=&section[..begin_at.start()];
                let escaped=regex::escape(matched.as_str());
                let declaration=Regex::new(&format!(
                    r"(?im)^[ \t]*{escaped}(?:@\d+)?[ \t]*:"))
                    .map_err(|e|e.to_string())?;
                if declaration.is_match(header){continue;}
                result.push(LocalInvocation{
                    caller:scope.procedure.clone(),callee:target.name.clone(),
                    byte_offset:offset,arguments:Vec::new(),
                });
                seen.insert(offset);
            }
        }
    }
    result.sort_by_key(|call|call.byte_offset);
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
    fn recovers_zero_argument_cal_calls_without_parentheses(){
        let source="PROCEDURE Go@1();\nBEGIN\nHelper;\nMESSAGE('Helper');\nEND;\nPROCEDURE Helper@2();\nBEGIN\nEND;";
        let scoped=analyze(source,&extract_call_sites(source).unwrap()).unwrap();
        let signatures=procedure_signatures(source).unwrap();
        let calls=extract_for_graph(source,&scoped,&signatures).unwrap();
        assert_eq!(calls.len(),1);
        assert_eq!(calls[0].callee,"Helper");
    }
    #[test]
    fn recognizes_expression_context_unique_local_procedure_only(){
        let source="PROCEDURE Go@1();\nVAR\nH : Integer;\nBEGIN\nH := Compute(H) + 1;\nMESSAGE('Compute(H)');\nOther.Compute(H);\nEND;\nPROCEDURE Compute@2(Value : Integer);\nBEGIN\nEXIT(Value);\nEND;";
        let scopes=analyze(source,&extract_call_sites(source).unwrap()).unwrap();
        let signatures=procedure_signatures(source).unwrap();
        let calls=extract_for_graph(source,&scopes,&signatures).unwrap();
        assert_eq!(calls.len(),1);
        assert_eq!(calls[0].callee,"Compute");
    }
    #[test]
    fn ignores_unknown_and_qualified_invocations(){
        let source="PROCEDURE Caller@1();\nBEGIN\nMissing(1);\nCU.Change(1);\nEND;\nPROCEDURE Change@2(X : Integer);\nBEGIN\nEND;";
        let scopes=analyze(source,&extract_call_sites(source).unwrap()).unwrap();
        assert!(extract(source,&scopes,&procedure_signatures(source).unwrap()).unwrap().is_empty());
    }
}
