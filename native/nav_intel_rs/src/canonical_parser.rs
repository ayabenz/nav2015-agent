//! Rust projection of nav_ai.analysis.parser.parse_nav_text (version 0.3.1).
//! Exact JSON/value parity must be independently established with the Python
//! parser before any output can be admitted to the canonical local cache.
use regex::Regex;
use serde_json::{json,Value,Map};
use std::collections::BTreeMap;

fn regex(pattern:&str)->Result<Regex,String>{Regex::new(pattern).map_err(|e|e.to_string())}
fn as_object(value:Value)->Map<String,Value>{value.as_object().cloned().unwrap_or_default()}
fn section_ranges(lines:&[&str])->Result<BTreeMap<String,(usize,usize)>,String>{
    let re=regex(r"^  ([A-Z][A-Z0-9 -]*)\s*$")?;
    let allowed=["OBJECT-PROPERTIES","PROPERTIES","FIELDS","KEYS","FIELDGROUPS","CONTROLS",
        "ACTIONS","CODE","REQUESTPAGE","DATAITEMS","ELEMENTS"];
    let mut starts=Vec::new();
    for (index,line) in lines.iter().enumerate(){
        if let Some(c)=re.captures(line){
            let name=c[1].trim();
            if allowed.contains(&name){starts.push((name.to_string(),index));}
        }
    }
    let mut ranges=BTreeMap::new();
    for (i,(name,start)) in starts.iter().enumerate(){
        let end=starts.get(i+1).map_or(lines.len().saturating_sub(1),|next|next.1.saturating_sub(1));
        ranges.insert(name.clone(),(*start,end));
    }
    Ok(ranges)
}
fn properties(lines:&[&str],start:usize,end:usize)->Result<Value,String>{
    let re=regex(r"^\s*([A-Za-z][A-Za-z0-9 .()/-]*)=(.*?);?\s*$")?;
    let mut result=Map::new();
    for idx in start+1..end.min(lines.len()){
        let line=lines[idx];
        if line.trim_start().starts_with("//"){continue;}
        if let Some(cap)=re.captures(line){
            result.insert(cap[1].trim().to_string(),json!({
                "value":cap[2].trim(),"line":idx+1
            }));
        }
    }
    Ok(Value::Object(result))
}
fn fields(lines:&[&str],start:usize,end:usize)->Result<Value,String>{
    let re=regex(r"^\s*\{\s*(\d+)\s*;\s*;\s*([^;]+?)\s*;\s*([^;}]+?)\s*(?:;|\}|$)")?;
    let mut rows=Vec::new();
    let mut idx=start+1;
    while idx<end.min(lines.len()){
        let Some(c)=re.captures(lines[idx]) else{idx+=1;continue};
        let id=c[1].parse::<u32>().map_err(|e|e.to_string())?;
        let mut depth=0i64;
        let mut stop=idx;
        while stop<end.min(lines.len()){
            depth+=lines[stop].bytes().filter(|b|*b==b'{').count() as i64;
            depth-=lines[stop].bytes().filter(|b|*b==b'}').count() as i64;
            if depth<=0{break;}
            stop+=1;
        }
        rows.push(json!({"id":id,"name":c[2].trim(),"data_type":c[3].trim(),
            "line_start":idx+1,"line_end":stop+1,"raw":lines[idx]}));
        idx=stop+1;
    }
    Ok(json!(rows))
}
fn keys(lines:&[&str],start:usize,end:usize)->Result<Value,String>{
    let re=regex(r"^\s*\{\s*;\s*(.+?)\s*\}\s*$")?;
    let mut rows=Vec::new();
    for idx in start+1..end.min(lines.len()){
        if lines[idx].trim().starts_with('{')&&lines[idx].contains(';'){
            if let Some(c)=re.captures(lines[idx]){
                rows.push(json!({"definition":c[1].trim(),"line":idx+1,"raw":lines[idx]}));
            }
        }
    }
    Ok(json!(rows))
}
fn controls(lines:&[&str],start:usize,end:usize)->Result<Vec<Value>,String>{
    let re=regex(r"^\s*\{\s*(\d+)\s*;\s*(\d+)\s*;\s*([A-Za-z][A-Za-z0-9_]*)\s*;?\s*$")?;
    let mut rows=Vec::new();
    for idx in start+1..end.min(lines.len()){
        if let Some(c)=re.captures(lines[idx]){
            rows.push(json!({"id":c[1].parse::<u32>().map_err(|e|e.to_string())?,
                "indent":c[2].parse::<u32>().map_err(|e|e.to_string())?,
                "control_type":c[3].to_string(),"line":idx+1,"raw":lines[idx].trim()}));
        }
    }
    Ok(rows)
}
/// Equivalent to Python _split_top_level(..., delimiter=';') with NAV quotes.
fn split_top_level(value:&str)->Vec<String>{
    let mut parts=Vec::new();
    let mut current=String::new();
    let mut depth=0usize;
    let mut quoted=false;
    let chars=value.chars().collect::<Vec<_>>();
    let mut i=0;
    while i<chars.len(){
        let ch=chars[i];
        if ch=='"'{
            if quoted&&chars.get(i+1)==Some(&'"'){
                current.push('"');current.push('"');i+=2;continue;
            }
            quoted=!quoted;
        }else if !quoted{
            match ch{
                '['|'('|'{' => depth+=1,
                ']'|')'|'}' => depth=depth.saturating_sub(1),
                ';' if depth==0 => {
                    let part=current.trim();
                    parts.push(part.to_string());current.clear();i+=1;continue;
                },
                _=>{},
            }
        }
        current.push(ch);i+=1;
    }
    if !current.is_empty(){parts.push(current.trim().into());}
    parts.into_iter().filter(|p|!p.is_empty()).collect()
}
fn parameters(signature:&str)->Result<Value,String>{
    let Some(open)=signature.find('(') else{return Ok(json!([]))};
    let Some(close)=signature.rfind(')') else{return Ok(json!([]))};
    if close<open{return Ok(json!([]));}
    let matcher=regex(r"(?i)^(VAR\s+)?(.+?)\s*:\s*(.+)$")?;
    let id=regex(r"@\d+$")?;
    let mut rows=Vec::new();
    for part in split_top_level(&signature[open+1..close]){
        if let Some(c)=matcher.captures(&part){
            let raw_name=id.replace(c[2].trim(),"").into_owned();
            rows.push(json!({"name":raw_name.trim_matches('"'),"by_reference":c.get(1).is_some(),
                "data_type":c[3].trim(),"raw":part}));
        }
    }
    Ok(json!(rows))
}
fn procedures(lines:&[&str],start:usize,end:usize)->Result<Value,String>{
    let re=regex(r"(?i)^\s*(LOCAL\s+)?PROCEDURE\s+(.+?)\s*$")?;
    let name_re=regex(r"^([^(@]+)")?;
    let return_re=regex(r"\)\s*:\s*(.+)$")?;
    let mut decls=Vec::new();
    for idx in start+1..end.min(lines.len()){
        if let Some(c)=re.captures(lines[idx]){
            decls.push((idx,c[2].trim().to_string(),c.get(1).is_some()));
        }
    }
    let mut rows=Vec::new();
    for (index,(decl_idx,declaration,is_local)) in decls.iter().enumerate(){
        let mut stop=decls.get(index+1).map_or(end,|next|next.0);
        if index+1==decls.len(){
            for j in decl_idx+1..end.saturating_sub(1).min(lines.len().saturating_sub(1)){
                if lines[j].trim()=="BEGIN"&&lines[j+1].trim()=="{" {stop=j;break;}
            }
        }
        let signature=declaration.trim_end_matches(';').trim();
        let name=name_re.captures(signature).map_or(signature,|m|m.get(1).unwrap().as_str()).trim();
        let return_type=return_re.captures(signature).map(|c|c[1].trim().to_string());
        rows.push(json!({"name":name,"signature":signature,
            "parameters":parameters(signature)?,"return_type":return_type,
            "local":is_local,"line_start":decl_idx+1,"line_end":stop,
            "raw":lines[*decl_idx..stop.min(lines.len())].join("\n")}));
    }
    Ok(json!(rows))
}
fn variables(lines:&[&str],start:usize,end:usize)->Result<Value,String>{
    let re=regex(r#"^\s*(?:"([^"]+)"|([A-Za-z_][A-Za-z0-9 ._/-]*?))(?:@(\d+))?\s*:\s*(.+?)\s*;\s*$"#)?;
    let block=regex(r"(?i)^(VAR|LOCAL VAR)$")?;
    let mut in_var=false;
    let mut rows=Vec::new();
    for idx in start+1..end.min(lines.len()){
        let line=lines[idx].trim();
        if block.is_match(line){in_var=true;continue;}
        if in_var&&["BEGIN","END;","END."].contains(&line.to_ascii_uppercase().as_str()){
            in_var=false;
        }
        if !in_var{continue;}
        if let Some(c)=re.captures(lines[idx]){
            let name=c.get(1).or_else(||c.get(2)).ok_or("Missing variable name")?.as_str();
            let nav_id=c.get(3).map(|m|m.as_str().parse::<u32>()).transpose().map_err(|e|e.to_string())?;
            rows.push(json!({"name":name.trim(),"nav_id":nav_id,
                "data_type":c[4].trim(),"line":idx+1,"raw":line}));
        }
    }
    Ok(json!(rows))
}
fn triggers(lines:&[&str],ranges:&BTreeMap<String,(usize,usize)>)->Result<Value,String>{
    let re=regex(r"^\s*(On[A-Za-z0-9]+)\s*=")?;
    let mut rows=Vec::new();
    for name in ["PROPERTIES","CONTROLS","ACTIONS"]{
        if let Some(&(start,end))=ranges.get(name){
            for idx in start+1..end.min(lines.len()){
                if let Some(c)=re.captures(lines[idx]){
                    rows.push(json!({"name":c[1].to_string(),"section":name,
                        "line":idx+1,"raw":lines[idx].trim()}));
                }
            }
        }
    }
    Ok(json!(rows))
}
fn dependencies(text:&str)->Result<Value,String>{
    let vars=regex(r#"^\s*(?:"([^"]+)"|([A-Za-z_][A-Za-z0-9 ._/-]*?))(?:@(\d+))?\s*:\s*(.+?)\s*;\s*$"#)?;
    let reference=regex(r"(?i)\b(Record|Codeunit|Page|Report|XMLport|Query)\s+(\d+)\b")?;
    let prop=regex(r"(?i)^(?:SourceTable|TableNo)\s*=\s*(\d+)")?;
    let run=regex(r"(?i)^RunObject\s*=\s*(Table|Page|Codeunit|Report|XMLport|Query)\s+(\d+)")?;
    let mut found:BTreeMap<(String,u32),(Vec<usize>,Vec<String>)>=BTreeMap::new();
    let mut add=|kind:String,id:u32,line:usize,evidence:&str|{
        let entry=found.entry((kind,id)).or_default();
        if !entry.0.contains(&line){entry.0.push(line);}
        if !entry.1.iter().any(|s|s==evidence){entry.1.push(evidence.into());}
    };
    for (offset,line) in text.lines().enumerate(){
        let stripped=line.trim();
        if stripped.is_empty()||stripped.starts_with("//"){continue;}
        if let Some(c)=vars.captures(line){
            if let Some(found)=reference.captures(&c[4]){
                let kind=found[1].to_ascii_lowercase();
                let kind=if kind=="record"{"Table".to_string()}else{
                    let mut chars=kind.chars();
                    format!("{}{}",chars.next().unwrap().to_ascii_uppercase(),chars.as_str())
                };
                add(kind,found[2].parse().map_err(|e:std::num::ParseIntError|e.to_string())?,offset+1,"variable_declaration");
            }
        }
        if let Some(c)=prop.captures(stripped){
            add("Table".into(),c[1].parse::<u32>().map_err(|e|e.to_string())?,offset+1,"object_property");
        }
        if let Some(c)=run.captures(stripped){
            let mut chars=c[1].to_ascii_lowercase().chars().collect::<Vec<_>>();
            chars[0]=chars[0].to_ascii_uppercase();
            add(chars.into_iter().collect(),c[2].parse::<u32>().map_err(|e|e.to_string())?,offset+1,"object_property");
        }
    }
    Ok(json!(found.into_iter().map(|((kind,id),(lines,kinds))|json!({
        "object_type":kind,"object_id":id,"evidence":lines,
        "evidence_kind":kinds,"confidence":"static"
    })).collect::<Vec<_>>()))
}
pub fn parse_nav_text(text:&str,source_file:&str)->Result<Value,String>{
    let lines=text.lines().collect::<Vec<_>>();
    let header=lines.iter().copied().find(|line|!line.trim().is_empty()).unwrap_or("");
    let matcher=regex(r"(?i)^OBJECT\s+(Table|Page|Codeunit|Report|XMLport|MenuSuite|Form|Dataport|Query)\s+(\d+)\s+(.+?)\s*$")?;
    let c=matcher.captures(header.trim()).ok_or_else(||format!("{source_file}: not a NAV object"))?;
    let mut kind=c[1].to_ascii_lowercase();
    if let Some(first)=kind.get_mut(0..1){first.make_ascii_uppercase();}
    let id=c[2].parse::<u32>().map_err(|e|e.to_string())?;
    let object_name=c[3].trim();
    let ranges=section_ranges(&lines)?;
    let object_props=if let Some(&(start,end))=ranges.get("OBJECT-PROPERTIES"){
        properties(&lines,start,end)?
    }else{json!({})};
    let props=if let Some(&(start,end))=ranges.get("PROPERTIES"){
        properties(&lines,start,end)?
    }else{json!({})};
    let get_range=|section:&str|ranges.get(section).copied();
    let f=if let Some((s,e))=get_range("FIELDS"){fields(&lines,s,e)?}else{json!([])};
    let k=if let Some((s,e))=get_range("KEYS"){keys(&lines,s,e)?}else{json!([])};
    let mut c=if let Some((s,e))=get_range("CONTROLS"){controls(&lines,s,e)?}else{vec![]};
    let mut a=if let Some((s,e))=get_range("ACTIONS"){controls(&lines,s,e)?}else{vec![]};
    if let Some((s,e))=get_range("PROPERTIES"){
        a.extend(controls(&lines,s,e)?.into_iter().filter(|v|v["control_type"].as_str()
            .is_some_and(|s|s.to_ascii_lowercase().starts_with("action"))));
    }
    if let Some((s,e))=get_range("CONTROLS"){
        c=controls(&lines,s,e)?.into_iter().filter(|v|!v["control_type"].as_str()
            .is_some_and(|s|s.to_ascii_lowercase().starts_with("action"))).collect();
    }
    let procs=if let Some((s,e))=get_range("CODE"){procedures(&lines,s,e)?}else{json!([])};
    let vars=if let Some((s,e))=get_range("CODE"){variables(&lines,s,e)?}else{json!([])};
    // Python dict keeps section declaration order; BTreeMap is only the
    // lookup index. Sort by the original source position for cache hashing.
    let mut section_rows=ranges.iter().collect::<Vec<_>>();
    section_rows.sort_by_key(|(_, (start,_))|*start);
    let section_json=section_rows.into_iter().map(|(name,(start,end))|
        (name.clone(),json!({"line_start":start+1,"line_end":end+1})))
        .collect::<Map<_,_>>();
    let object=json!({
        "type":kind,"id":id,"name":object_name,
        "modified":object_props.get("Modified").and_then(|v|v.get("value"))
            .and_then(Value::as_str).is_some_and(|s|s.to_ascii_lowercase()=="yes"),
        "date":object_props.get("Date").and_then(|v|v.get("value")),
        "time":object_props.get("Time").and_then(|v|v.get("value")),
        "version_list":object_props.get("Version List").and_then(|v|v.get("value")),
        "classification":"unclassified"
    });
    Ok(json!({
        "parser_version":"0.3.1",
        "object":object,
        "source":{"file":source_file,"line_count":lines.len(),
            "sha256":crate::hash(text.as_bytes()),
            "encoding":"utf-8 (decoded with replacement if invalid bytes)"},
        "sections":Value::Object(section_json),
        "properties":props,"fields":f,"keys":k,
        "controls":c,"actions":a,
        "triggers":triggers(&lines,&ranges)?,
        "variables":vars,"procedures":procs,
        "dependencies":dependencies(text)?
    }))
}
#[cfg(test)]
mod tests{
    use super::*;
    #[test]
    fn canonical_parser_extracts_codeunit_procedure_and_parameters(){
        let source="OBJECT Codeunit 80 Sales-Post\n  CODE\n  {\n    PROCEDURE Post@1(VAR Header@2 : Record 36);\n    BEGIN\n      Header.MODIFY;\n    END;\n  }";
        let parsed=parse_nav_text(source,"test.txt").unwrap();
        assert_eq!(parsed["parser_version"],"0.3.1");
        assert_eq!(parsed["object"]["id"],80);
        assert_eq!(parsed["procedures"][0]["name"],"Post");
        assert_eq!(parsed["procedures"][0]["parameters"][0]["name"],"Header");
        assert_eq!(parsed["procedures"][0]["parameters"][0]["by_reference"],true);
    }
    #[test]
    fn canonical_parser_rejects_non_object(){
        assert!(parse_nav_text("PROCEDURE Hi();","fixture").is_err());
    }
}
