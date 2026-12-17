//! Direct source CALL binding projection compatible with
//! nav_ai.analysis.interprocedural.analyze_direct_call_bindings.
//! Outputs are static evidence only. Full parity is independently checked
//! before admission to Python local_analysis_cache.
use regex::Regex;
use serde_json::{json,Value};
use std::collections::BTreeMap;

fn re(p:&str)->Result<Regex,String>{Regex::new(p).map_err(|e|e.to_string())}
fn char_index(s:&str,byte:usize)->usize{s[..byte].chars().count()}
fn byte_index(s:&str,index:usize)->usize{
    s.char_indices().nth(index).map(|(at,_)|at).unwrap_or(s.len())
}
fn slice_chars(s:&str,start:usize,end:usize)->&str{
    &s[byte_index(s,start)..byte_index(s,end)]
}
fn mask_non_code(source:&str)->Result<String,String>{
    let mut characters=source.chars().collect::<Vec<_>>();
    for pattern in [r"'(?:''|[^'])*'",r"//[^\n]*",r"\{[^{}]*\}"]{
        for found in re(pattern)?.find_iter(source){
            if pattern.starts_with(r"\{"){
                let prior=source[..found.start()].rfind('\n').map_or(0,|p|p+1);
                let after=source[found.end()..].find('\n')
                    .map_or(source.len(),|pos|found.end()+pos);
                let structural=found.as_str().contains('\n')
                    &&source[prior..found.start()].trim().is_empty()
                    &&source[found.end()..after].trim().is_empty();
                if structural{continue;}
            }
            for index in char_index(source,found.start())..char_index(source,found.end()){
                if characters[index]!='\n'{characters[index]=' ';}
            }
        }
    }
    Ok(characters.into_iter().collect())
}
fn split_args(src:&str)->Vec<String>{
    let mut args=Vec::new();
    let mut current=String::new();
    let mut depth=0usize;
    let mut quoted=false;
    let chars=src.chars().collect::<Vec<_>>();
    let mut i=0;
    while i<chars.len(){
        let ch=chars[i];
        if ch=='\''{
            if quoted&&chars.get(i+1)==Some(&'\''){
                current.push(ch);current.push(ch);i+=2;continue;
            }
            quoted=!quoted;
        }else if !quoted{
            if "([{".contains(ch){depth+=1;}
            else if ")]}".contains(ch){depth=depth.saturating_sub(1);}
            else if ch==','&&depth==0{
                args.push(current.trim().into());current.clear();i+=1;continue;
            }
        }
        current.push(ch);i+=1;
    }
    if !current.is_empty()||!src.trim().is_empty(){args.push(current.trim().into());}
    args
}
#[derive(Debug,Clone)]
struct Candidate{
    procedure:String,
    receiver:Option<String>,
    actuals:Vec<String>,
    start:usize,
    evidence:&'static str,
    parenthesized:bool,
}
fn qualified_calls(source:&str)->Result<Vec<Candidate>,String>{
    let masked=mask_non_code(source)?;
    let regex=re(r#"(?i)(?P<receiver>"[^"]+"|[A-Za-z_][A-Za-z0-9_@]*)\s*\.\s*(?P<procedure>"[^"]+"|[A-Za-z_][A-Za-z0-9_@]*)\s*\("#)?;
    let no_arg=re(r#"(?i)(?P<receiver>"[^"]+"|[A-Za-z_][A-Za-z0-9_@]*)\s*\.\s*(?P<procedure>"[^"]+"|[A-Za-z_][A-Za-z0-9_@]*)"#)?;
    // NAV permits parameterless calls in statements, IF predicates, and
    // nested expressions. Inspect the syntactic terminator explicitly instead
    // of matching it with a second regex whose match is not bound to the CALL.
    fn no_arg_end(tail:&str)->bool {
        let mut chars=tail.chars().peekable();
        while matches!(chars.peek().copied(),Some(' '|'\t')) { chars.next(); }
        match chars.peek().copied(){
            None|Some(';'|','|')'|']'|'\r'|'\n')=>true,
            Some(_) => {
                let rest=chars.collect::<String>();
                ["THEN","ELSE","DO"].iter().any(|keyword|{
                    rest.get(..keyword.len()).is_some_and(|word|word.eq_ignore_ascii_case(keyword))
                    && rest[keyword.len()..].chars().next()
                        .is_none_or(|c|!c.is_alphanumeric()&&c!='_')
                })
            }
        }
    }
    let bytes=masked.as_bytes();
    let mut spans=Vec::new();
    let mut out=Vec::new();
    for caps in regex.captures_iter(&masked){
        let found=caps.get(0).ok_or("Matched CALL no span")?;
        let mut depth=1i32;
        let mut at=found.end();
        while at<bytes.len()&&depth>0{
            if bytes[at]==b'(' {depth+=1;}
            else if bytes[at]==b')'{depth-=1;}
            at+=1;
        }
        if depth!=0{continue;}
        spans.push((found.start(),found.end()));
        let begin=char_index(&masked,found.end());
        let end=char_index(&masked,at-1);
        out.push(Candidate{
            receiver:Some(caps["receiver"].trim_matches('"').into()),
            procedure:caps["procedure"].trim_matches('"').into(),
            actuals:split_args(slice_chars(source,begin,end)),
            start:char_index(&masked,found.start()),
            evidence:"direct_static_call_syntax",
            parenthesized:true,
        });
    }
    spans.sort_unstable();
    let(mut idx,mut span_end)=(0usize,0usize);
    for caps in no_arg.captures_iter(&masked){
        let found=caps.get(0).ok_or("Matched no-arg CALL no span")?;
        if !no_arg_end(&masked[found.end()..]){continue;}
        while idx<spans.len()&&spans[idx].0<=found.start(){
            span_end=span_end.max(spans[idx].1);idx+=1;
        }
        if found.start()<span_end{continue;}
        out.push(Candidate{
            receiver:Some(caps["receiver"].trim_matches('"').into()),
            procedure:caps["procedure"].trim_matches('"').into(),
            actuals:vec![],
            start:char_index(&masked,found.start()),
            evidence:"direct_static_call_syntax",
            parenthesized:false,
        });
    }
    Ok(out)
}
// A broad no-arg regex consumes a receiver.method prefix even when its tail
// is not a legal CALL terminator. Unlike Python's lookahead, post-filtering
// cannot rewind Regex::captures_iter and recover an overlapping suffix CALL.
// Recover only the requested callee (without assuming a dynamic receiver).
fn recover_target_no_arg_calls(source:&str,target:&str,calls:&mut Vec<Candidate>)
    ->Result<(),String>{
    let masked=mask_non_code(source)?;
    let name=regex::escape(target.trim_matches('"'));
    let pattern=re(&format!(
        r#"(?i)(?P<receiver>"[^"]+"|[A-Za-z_][A-Za-z0-9_@]*)\s*\.\s*(?P<procedure>"?{}"?)"#,
        name
    ))?;
    let paren=re(r"^\s*\(")?;
    let terminator=re(r"(?i)^\s*(?:[;,\)\]\r\n]|$|THEN\b|ELSE\b|DO\b)")?;
    let mut recovered=Vec::new();
    for caps in pattern.captures_iter(&masked){
        let Some(found)=caps.get(0) else{continue};
        let tail=&masked[found.end()..];
        if paren.is_match(tail)||!terminator.is_match(tail){continue;}
        let receiver=caps["receiver"].trim_matches('"');
        let procedure=caps["procedure"].trim_matches('"');
        let start=char_index(&masked,found.start());
        if calls.iter().any(|site|site.start==start&&
            site.receiver.as_deref().is_some_and(|v|v.eq_ignore_ascii_case(receiver))&&
            site.procedure.eq_ignore_ascii_case(procedure)){continue;}
        recovered.push(Candidate{
            receiver:Some(receiver.into()),procedure:procedure.into(),
            actuals:vec![],start,evidence:"direct_static_call_syntax",parenthesized:false,
        });
    }
    if recovered.is_empty(){return Ok(());}
    // Python emits all parenthesized qualified calls first, followed by
    // unparenthesized qualified calls in lexical order.
    let first_no_arg=calls.iter().position(|site|!site.parenthesized&&
        site.evidence=="direct_static_call_syntax");
    let insert_at=first_no_arg.unwrap_or(calls.len());
    let mut no_args=calls.split_off(insert_at);
    no_args.extend(recovered);
    no_args.sort_by_key(|site|site.start);
    calls.extend(no_args);
    Ok(())
}
fn unqualified_calls(source:&str,name:&str)->Result<Vec<Candidate>,String>{
    let masked=mask_non_code(source)?;
    let token=name.trim_matches('"');
    let regex=re(&format!(r#"(?i)"?{}"?"#,regex::escape(token)))?;
    let declaration=re(r"(?i)\b(?:LOCAL\s+)?PROCEDURE\s*$")?;
    let tail_words=re(r"(?i)^(?:THEN|ELSE|DO)\b")?;
    let characters=masked.chars().collect::<Vec<_>>();
    let mut found=Vec::new();
    for match_ in regex.find_iter(&masked){
        let start=char_index(&masked,match_.start());
        let end=char_index(&masked,match_.end());
        let previous=if start>0{Some(characters[start-1])}else{None};
        let after=characters.get(end).copied();
        if previous.is_some_and(|c|c.is_alphanumeric()||"_ .@\"".contains(c)&&c!=' ') ||
            after.is_some_and(|c|c.is_alphanumeric()||"_@\"".contains(c)){continue;}
        let line_start=masked[..match_.start()].rfind('\n').map_or(0,|v|v+1);
        if declaration.is_match(&masked[line_start..match_.start()]){continue;}
        let mut cursor=end;
        while cursor<characters.len()&&characters[cursor].is_whitespace(){cursor+=1;}
        let actuals=if characters.get(cursor)==Some(&'('){
            let mut depth=1i32;
            let mut close=cursor+1;
            while close<characters.len()&&depth>0{
                if characters[close]=='(' {depth+=1;}
                else if characters[close]==')' {depth-=1;}
                close+=1;
            }
            if depth!=0{continue;}
            split_args(slice_chars(source,cursor+1,close-1))
        }else{
            let tail=characters[cursor..(cursor+16).min(characters.len())]
                .iter().collect::<String>();
            if cursor<characters.len()&&!";\r\n".contains(characters[cursor])
                &&!tail_words.is_match(&tail){continue;}
            Vec::new()
        };
        found.push(Candidate{
            procedure:token.into(),receiver:None,actuals,start,
            evidence:"same_object_unqualified_call_syntax",parenthesized:false,
        });
    }
    Ok(found)
}
fn record_types(parsed:&Value,block:&str)->Result<BTreeMap<String,String>,String>{
    let mut types=BTreeMap::new();
    let reference=re(r"(?i)\bRecord\s+(\d+)\b")?;
    for row in parsed["variables"].as_array().into_iter().flatten(){
        let Some(name)=row["name"].as_str() else{continue};
        if let Some(v)=row["data_type"].as_str().and_then(|s|reference.captures(s)){
            types.insert(name.to_lowercase(),format!("Table {}",&v[1]));
        }
    }
    for proc in parsed["procedures"].as_array().into_iter().flatten(){
        for param in proc["parameters"].as_array().into_iter().flatten(){
            let Some(name)=param["name"].as_str() else{continue};
            if let Some(v)=param["data_type"].as_str().and_then(|s|reference.captures(s)){
                types.insert(name.to_lowercase(),format!("Table {}",&v[1]));
            }
        }
    }
    let props=re(r"(?i)\bTableNo\s*=\s*(\d+)")?;
    if let Some(c)=props.captures(block){types.insert("rec".into(),format!("Table {}",&c[1]));}
    let vars=re(r#"(?mi)^\s*(?:"(?P<quoted>[^"]+)"|(?P<name>[A-Za-z_][A-Za-z0-9_ ./-]*?))(?:@\d+)?\s*:\s*(?P<type>Record\s+\d+|Boolean|Integer|Codeunit\s+\d+)\s*;"#)?;
    for cap in vars.captures_iter(block){
        let name=cap.name("quoted").or_else(||cap.name("name"))
            .map(|m|m.as_str().trim()).unwrap_or("");
        if name.is_empty(){continue;}
        let data=cap.name("type").map(|m|m.as_str()).unwrap_or("");
        let value=if let Some(record)=reference.captures(data){
            format!("Table {}",&record[1])
        }else{
            let mut chars=data.to_lowercase().chars().collect::<Vec<_>>();
            if let Some(first)=chars.first_mut(){*first=first.to_ascii_uppercase();}
            chars.into_iter().collect()
        };
        types.insert(name.to_lowercase(),value);
    }
    Ok(types)
}
fn target_object(parsed:&Value)->Result<String,String>{
    Ok(format!("{} {}",parsed["object"]["type"].as_str()
        .ok_or("Missing NAV kind")?,parsed["object"]["id"].as_u64()
        .ok_or("Missing NAV id")?))
}
fn normalized_source(source:&str)->Result<String,String>{
    // Python _object normalizes indented NAV object section headers to two
    // leading spaces before parsing/call-site line determination.
    let section=re(r"(?m)^[ \t]+(OBJECT-PROPERTIES|PROPERTIES|FIELDS|KEYS|FIELDGROUPS|CONTROLS|ACTIONS|CODE|REQUESTPAGE|DATAITEMS|ELEMENTS)\s*$")?;
    Ok(section.replace_all(source,"  $1").into_owned())
}
/// Immutable object analysis reused across direct CALL edges in the focused
/// condition path. The standard analyze() API stays backward compatible.
pub struct PreparedBindingSource{
    block:String,
    parsed:Value,
    receiver_types:BTreeMap<String,String>,
    qualified:Vec<Candidate>,
}
pub fn prepare_binding_source(source:&str,file:&str)->Result<PreparedBindingSource,String>{
    let block=normalized_source(source)?;
    let parsed=crate::canonical_parser::parse_nav_text(&block,file)?;
    let receiver_types=record_types(&parsed,&block)?;
    let qualified=qualified_calls(&block)?;
    Ok(PreparedBindingSource{block,parsed,receiver_types,qualified})
}
pub fn analyze(caller_source:&str,callee_source:&str,callee_procedure:&str,
    caller_file:&str,callee_file:&str)->Result<Value,String>{
    let caller=prepare_binding_source(caller_source,caller_file)?;
    let callee=prepare_binding_source(callee_source,callee_file)?;
    analyze_prepared(&caller,&callee,callee_procedure,caller_file)
}
pub fn analyze_prepared(
    caller_source:&PreparedBindingSource,callee_source:&PreparedBindingSource,
    callee_procedure:&str,caller_file:&str)->Result<Value,String>{
    let caller_block=&caller_source.block;
    let caller=&caller_source.parsed;
    let callee=&callee_source.parsed;
    let targets=callee["procedures"].as_array().ok_or("Missing callee procedures")?
        .iter().filter(|p|p["name"].as_str()
            .is_some_and(|n|n.eq_ignore_ascii_case(callee_procedure)))
        .collect::<Vec<_>>();
    if targets.len()!=1{return Err(format!(
        "Expected one callee procedure {callee_procedure:?}; found {}",targets.len()));}
    let target=targets[0];
    let receiver_types=&caller_source.receiver_types;
    let target_label=target_object(callee)?;
    let caller_label=target_object(caller)?;
    let same_object=target_label.eq_ignore_ascii_case(&caller_label);
    let mut candidates=caller_source.qualified.clone();
    recover_target_no_arg_calls(&caller_block,callee_procedure,&mut candidates)?;
    if same_object{candidates.extend(unqualified_calls(&caller_block,callee_procedure)?);}
    let reference=re(r"(?i)\bRecord\s+(\d+)")?;
    let mut bindings=Vec::new();
    for candidate in candidates{
        if !candidate.procedure.eq_ignore_ascii_case(callee_procedure){continue;}
        if let Some(receiver)=&candidate.receiver{
            let Some(actual_type)=receiver_types.get(&receiver.to_lowercase()) else{continue};
            if actual_type!=&target_label{continue;}
        }else if !same_object{continue;}
        let formals=target["parameters"].as_array().ok_or("Target formals missing")?;
        let mut mapped=Vec::new();
        for (index,formal) in formals.iter().enumerate(){
            let formal_name=formal["name"].as_str().ok_or("Parameter name missing")?;
            let formal_type=formal["data_type"].as_str().ok_or("Parameter type missing")?;
            let by_ref=formal["by_reference"].as_bool().unwrap_or(false);
            let Some(actual)=candidate.actuals.get(index) else{
                mapped.push(json!({
                    "parameter":formal_name,"state":"missing_argument",
                    "formal_type":formal_type,"by_reference":by_ref
                }));
                continue;
            };
            let record_type=receiver_types.get(&actual.trim_matches('"').to_lowercase());
            let literal=actual.eq_ignore_ascii_case("TRUE")||actual.eq_ignore_ascii_case("FALSE");
            let formal_record=reference.captures(formal_type);
            let type_match=if let (Some(known),Some(record))=(record_type,formal_record){
                json!(known==&format!("Table {}",&record[1]))
            }else if literal&&formal_type.eq_ignore_ascii_case("boolean"){
                json!("compatible_literal")
            }else{json!("unresolved")};
            mapped.push(json!({
                "parameter":formal_name,
                "formal_type":formal_type,
                "by_reference":by_ref,
                "argument":actual,
                "argument_record_type":record_type,
                "type_match":type_match,
                "binding_kind":if record_type.is_some(){"record_variable"}
                    else if literal{"boolean_literal"}else{"symbolic_expression"},
                "runtime_value_known":false
            }));
        }
        let position=byte_index(&caller_block,candidate.start);
        bindings.push(json!({
            "caller_object":caller_label,
            "caller_object_name":caller["object"]["name"],
            "callee_procedure":target["name"],
            "receiver":candidate.receiver,
            "line":caller_block[..position].bytes().filter(|b|*b==b'\n').count()+1,
            "arguments":mapped,
            "source_file":caller_file,
            "evidence":candidate.evidence,
            "runtime_evaluated":false
        }));
    }
    Ok(json!({
        "analysis":"direct_interprocedural_argument_binding",
        "callee":format!("{target_label}.{}",target["name"].as_str().ok_or("Target name missing")?),
        "formal_parameters":target["parameters"],
        "call_sites":bindings,
        "runtime_evaluated":false,
        "limitations":[
            "Direct receiver.Procedure(...) calls, qualified no-argument calls, and same-object unqualified procedure calls are recognized.",
            "Cross-object WITH-scoped or unqualified calls, dynamic dispatch and indirect callbacks are not resolved.",
            "Argument expressions are preserved symbolically; no runtime value is inferred.",
            "VAR parameters are marked by-reference; conditional and nested side effects are not fully propagated.",
            "Source line numbers are relative to the supplied caller export."
        ]
    }))
}
#[cfg(test)]
mod tests{
    use super::*;
    #[test]
    fn overlapping_broad_call_does_not_hide_target_suffix(){
        // A broad scanner sees Foo.Bar first, but Python's lookahead
        // rejects that prefix and recognizes Bar.Lock.
        let source="IF NOT Foo.Bar.Lock THEN\n  ERROR(DimMgt.GetDimCombErr);";
        let mut candidates=qualified_calls(source).unwrap();
        recover_target_no_arg_calls(source,"Lock",&mut candidates).unwrap();
        assert!(candidates.iter().any(|s|s.receiver.as_deref()==Some("Bar")
            &&s.procedure=="Lock"&&s.actuals.is_empty()));
        recover_target_no_arg_calls(source,"GetDimCombErr",&mut candidates).unwrap();
        assert!(candidates.iter().any(|s|s.receiver.as_deref()==Some("DimMgt")
            &&s.procedure=="GetDimCombErr"&&s.actuals.is_empty()));
    }
    #[test]
    fn nav_parameterless_calls_in_conditions_and_expressions(){
        let source="IF GLSetup.OptimGLEntLockForMultiuserEnv THEN\n  ReservEntry2.Lock;\nERROR(DimMgt.GetDimCombErr);\n  ReservEntry.UpdateItemTracking;";
        let sites=qualified_calls(source).unwrap();
        let observed=sites.iter().filter(|c|c.actuals.is_empty())
            .map(|c|format!("{}.{}",c.receiver.as_deref().unwrap_or(""),c.procedure))
            .collect::<Vec<_>>();
        assert_eq!(observed,vec![
            "GLSetup.OptimGLEntLockForMultiuserEnv",
            "ReservEntry2.Lock",
            "DimMgt.GetDimCombErr",
            "ReservEntry.UpdateItemTracking",
        ]);
    }
    #[test]
    fn qualified_literal_and_local_noarg_binding(){
        let caller="OBJECT Codeunit 80 A\n  CODE\n  {\n    VAR\n      RecordVar@1 : Record 36;\n    PROCEDURE Caller@2();\n    BEGIN\n      RecordVar.SetStuff(TRUE);\n      LocalCall;\n    END;\n    PROCEDURE LocalCall@3();\n    BEGIN\n    END;\n  }";
        let callee="OBJECT Table 36 Sales Header\n  CODE\n  {\n    PROCEDURE SetStuff@1(Val@2 : Boolean);\n    BEGIN\n    END;\n  }";
        let prepared_caller=prepare_binding_source(caller,"caller.txt").unwrap();
        let prepared_callee=prepare_binding_source(callee,"callee.txt").unwrap();
        let cached=analyze_prepared(&prepared_caller,&prepared_callee,"SetStuff","caller.txt").unwrap();
        let value=analyze(caller,callee,"SetStuff","caller.txt","callee.txt").unwrap();
        assert_eq!(value,cached);
        assert_eq!(value["callee"],"Table 36.SetStuff");
        assert_eq!(value["call_sites"][0]["arguments"][0]["type_match"],"compatible_literal");
        let same=analyze(caller,caller,"LocalCall","caller.txt","caller.txt").unwrap();
        assert!(same["call_sites"].as_array().unwrap().len()>=1);
        let cached_local=analyze_prepared(&prepared_caller,&prepared_caller,"LocalCall","caller.txt").unwrap();
        assert_eq!(same,cached_local);
    }
}
