//! Source-backed NAV Field/Option metadata enrichment.
//! This is diagnostic until strict Python canonical parity is demonstrated.
use regex::Regex;
use serde_json::{json,Value};
use std::collections::BTreeSet;
fn pattern(text:&str)->Result<Regex,String>{Regex::new(text).map_err(|e|e.to_string())}
fn unquote(s:&str)->String{let s=s.trim();if s.starts_with('"')&&s.ends_with('"')&&s.len()>1{
    s[1..s.len()-1].replace("\"\"","\"")
}else{s.to_string()}}
fn reference(variable:&str,field:&str,vars:&Value,tables:&Value)->Value{
    let mut result=json!({"variable":variable,"field":field,"resolution":"unresolved","reason":null});
    let Some(id)=vars.get(variable.to_lowercase()).and_then(Value::as_u64) else{
        result["reason"]=json!("record_variable_not_found");return result;
    };
    result["table_id"]=json!(id);
    let Some(table)=tables.get(id.to_string()) else{
        result["reason"]=json!("table_metadata_not_found");return result;
    };
    result["table_name"]=table["table_name"].clone();
    result["table_source"]=table["source_file"].clone();
    if let Some(meta)=table["fields"].get(field.to_lowercase()){
        result["resolution"]=json!("resolved");
        result["field_id"]=meta["id"].clone();
        result["field_type"]=meta["data_type"].clone();
        result["field_source"]=meta["source_file"].clone();
        result["field_line"]=meta["line"].clone();
        result["option_values"]=meta["option_values"].clone();
    }else{result["reason"]=json!("field_not_found");}
    result
}
/// Resolve field references without guessing unknown Record variables or runtime values.
pub fn resolve(expression:&str,vars:&Value,tables:&Value,default_table:Option<u32>)->Result<Value,String>{
    let access=pattern(r#"(?i)(?P<var>[A-Za-z_][A-Za-z0-9_@]*)\s*\.\s*(?P<field>"(?:[^"]|"")*"|[A-Za-z_][A-Za-z0-9_ ]*)"#)?;
    let option=pattern(r#"(?i)(?P<var>[A-Za-z_][A-Za-z0-9_@]*)\s*\.\s*(?P<field>"(?:[^"]|"")*"|[A-Za-z_][A-Za-z0-9_ ]*)\s*::\s*(?:"(?P<qualified>[^"]+)"\s*::\s*)?(?P<option>"(?:[^"]|"")*"|[A-Za-z_][A-Za-z0-9_ ]*)"#)?;
    let unqualified_option=pattern(r#"(?i)(?P<field>"(?:[^"]|"")*"|[A-Za-z_][A-Za-z0-9_ ]*)\s*::\s*(?P<option>"(?:[^"]|"")*"|[A-Za-z_][A-Za-z0-9_ ]*)"#)?;
    let quoted=pattern(r#""(?P<field>(?:[^"]|"")+)"#)?;
    // Mirror Python _UNQUALIFIED_FIELD_RE.sub(" ", expression) without
    // unsupported lookbehind. Examine every quote position, rather than
    // asking regex.find_at to search ahead after a rejected qualified quote:
    // find_at can skip a closing quote and partially consume a later field.
    let bytes=expression.as_bytes();
    let mut masked=String::with_capacity(expression.len());
    let mut position=0usize;
    let mut copied=0usize;
    while position<bytes.len(){
        if bytes[position]!=b'"' {position+=1;continue;}
        let preceding=expression[..position].chars().next_back();
        if preceding.is_some_and(|c|c.is_alphanumeric()||c=='_'||c=='.'){
            position+=1;
            continue;
        }
        let mut closing=position+1;
        let mut matched=None;
        while closing<bytes.len(){
            if bytes[closing]!=b'"'{closing+=1;continue;}
            if closing==position+1 {closing+=1;continue;}
            // Python's quoted-field regex treats doubled quotes as a
            // single escaped quote inside the captured identifier.
            if closing+1<bytes.len() && bytes[closing+1]==b'"' {
                closing+=2;
                continue;
            }
            matched=Some(closing);
            break;
        }
        if let Some(end)=matched{
            masked.push_str(&expression[copied..position]);
            masked.push(' ');
            copied=end+1;
            position=copied;
        }else{
            position+=1;
        }
    }
    masked.push_str(&expression[copied..]);
    let qualified_expression=masked;
    let mut refs=Vec::new();
    let mut seen=BTreeSet::new();
    let method_names=["GET","ISEMPTY","COUNT","FIND","FINDFIRST","FINDLAST","FINDSET",
        "CALCFIELDS","CALCSUMS","TESTFIELD","FIELDERROR","SETRANGE","SETFILTER",
        "RESET","SETCURRENTKEY"];
    for c in access.captures_iter(&qualified_expression){
        let m=c.get(0).ok_or("Missing Record access")?;
        // Python _ACCESS_RE has (?<!["A-Za-z0-9_@.]) at match start.
        // Reject Record-like fragments inside quoted field names.
        if qualified_expression[..m.start()].chars().next_back().is_some_and(
            |c|c=='"'||c.is_ascii_alphanumeric()||c=='_'||c=='@'||c=='.'){
            continue;
        }
        let var=c.name("var").ok_or("Missing variable")?.as_str();
        let field=unquote(c.name("field").ok_or("Missing field")?.as_str()).trim().to_string();
        if qualified_expression[m.end()..].trim_start().starts_with('(')||
            method_names.contains(&field.to_ascii_uppercase().as_str()){continue;}
        if seen.insert((var.to_lowercase(),field.to_lowercase())){
            refs.push(reference(var,&field,vars,tables));
        }
    }
    // Resolve explicit quoted current-record fields only for a known SourceTable.
    if let Some(id)=default_table{
        if let Some(table)=tables.get(id.to_string()){
            for cap in quoted.captures_iter(expression){
                let m=cap.get(0).ok_or("Missing quoted field")?;
                if expression[..m.start()].trim_end().ends_with("::") ||
                   expression[..m.start()].trim_end().ends_with('.') ||
                   expression[..m.start()].chars().next_back().is_some_and(
                       |c|c.is_alphanumeric()||c=='_'||c=='.') {continue;}
                let field=unquote(m.as_str());
                if !seen.insert(("rec".into(),field.to_lowercase())){continue;}
                if !table["fields"].get(field.to_lowercase()).is_some(){continue;}
                let mut rec=reference("Rec",&field,vars,tables);
                // Rec can be implicit when SourceTable is defined.
                if rec["resolution"]!="resolved"{
                    let mut synthetic=vars.clone();
                    if let Some(m)=synthetic.as_object_mut(){m.insert("rec".into(),json!(id));}
                    rec=reference("Rec",&field,&synthetic,tables);
                }
                rec["implicit_source_table"]=json!(true);
                refs.push(rec);
            }
        }
    }
    let mut options=Vec::new();
    for c in option.captures_iter(expression){
        let var=c.name("var").ok_or("Missing option variable")?.as_str();
        let field=unquote(c.name("field").ok_or("Missing option field")?.as_str());
        let member=unquote(c.name("option").ok_or("Missing option member")?.as_str()).trim().to_string();
        let found=refs.iter().find(|r|r["variable"].as_str().is_some_and(|s|s.eq_ignore_ascii_case(var))&&
            r["field"].as_str().is_some_and(|s|s.eq_ignore_ascii_case(&field)));
        if let Some(f)=found.filter(|f|f["resolution"]=="resolved"){
            let allowed=f["option_values"].as_array().cloned().unwrap_or_default();
            let valid=allowed.iter().any(|v|v.as_str().is_some_and(|s|s.eq_ignore_ascii_case(&member)));
            options.push(json!({"variable":var,"field":field,"option":member,
                "resolution":if valid{"resolved"}else{"unverified"},"allowed_values":allowed}));
        }else{
            options.push(json!({"variable":var,"field":field,"option":member,
                "resolution":"unresolved","reason":"field_reference_unresolved"}));
        }
    }
    if let Some(id)=default_table{
        if let Some(table)=tables.get(id.to_string()){
            for cap in unqualified_option.captures_iter(expression){
                let m=cap.get(0).ok_or("Missing Option match")?;
                if expression[..m.start()].trim_end().ends_with('.'){continue;}
                let field=unquote(cap.name("field").ok_or("Missing implicit Option field")?.as_str());
                let member=unquote(cap.name("option").ok_or("Missing implicit Option member")?.as_str()).trim().to_string();
                let Some(meta)=table["fields"].get(field.to_lowercase()) else{continue};
                let allowed=meta["option_values"].as_array().cloned().unwrap_or_default();
                let valid=allowed.iter().any(|v|v.as_str().is_some_and(|s|s.eq_ignore_ascii_case(&member)));
                options.push(json!({"variable":"Rec","field":field,"option":member,
                    "resolution":if valid{"resolved"}else{"unverified"},
                    "allowed_values":allowed,"implicit_source_table":true}));
            }
        }
    }
    Ok(json!({"expression":expression,"field_references":refs,"option_members":options}))
}
/// Preserve assignment target and value evidence without evaluating NAV expressions.
pub fn resolve_assignment(target:&str,expression:&str,vars:&Value,tables:&Value)->Result<Value,String>{
    let resolved=resolve(target,vars,tables,None)?;
    let field=resolved["field_references"].as_array().and_then(|xs|xs.first());
    let target_resolution=field.cloned().unwrap_or_else(||json!({
        "resolution":"unresolved",
        "reason":"assignment_target_not_a_resolved_record_field"
    }));
    let option_re=pattern(r#"(?i)(?:(?:[A-Za-z_][A-Za-z0-9_@]*)\s*\.\s*)?(?P<field>"(?:[^"]|"")*"|[A-Za-z_][A-Za-z0-9_ ]*)\s*::\s*(?:(?P<qualifier>"(?:[^"]|"")*"|[A-Za-z_][A-Za-z0-9_ ]*)\s*::\s*)?(?P<option>"(?:[^"]|"")*"|[A-Za-z_][A-Za-z0-9_ ]*)"#)?;
    let value=if let Some(m)=option_re.captures(expression){
        let name=unquote(m.name("field").ok_or("Missing option field")?.as_str());
        let qualifier=m.name("qualifier").map(|m|unquote(m.as_str())).unwrap_or_default();
        let member=unquote(m.name("option").ok_or("Missing option value")?.as_str()).trim().to_string();
        let matching=field.is_some_and(|f|f["field"].as_str().is_some_and(|x|
            x.eq_ignore_ascii_case(&name)||x.eq_ignore_ascii_case(&qualifier)));
        if matching && target_resolution["resolution"]=="resolved"{
            let allowed=target_resolution["option_values"].as_array().cloned().unwrap_or_default();
            let known=allowed.iter().any(|x|x.as_str().is_some_and(|v|v.eq_ignore_ascii_case(&member)));
            json!({"kind":"option_member","field":target_resolution["field"],
                "option":member,"resolution":if known{"resolved"}else{"unverified"},
                "allowed_values":allowed,"source":expression,"evaluated":false})
        }else{
            json!({"kind":"option_member","field":name,"option":member,"resolution":"unresolved",
                "reason":"option_member_does_not_match_resolved_assignment_target",
                "source":expression,"evaluated":false})
        }
    }else if target_resolution["resolution"]=="resolved"{
        json!({"kind":"expression","source":expression,
            "resolution":"not_option_or_unresolved_expression",
            "field_type":target_resolution["field_type"],"evaluated":false})
    }else{
        json!({"kind":"symbolic_expression","source":expression,"resolution":"unresolved",
            "reason":"assignment_value_not_a_resolved_option_member"})
    };
    Ok(json!({"target":target,"expression":expression,
        "target_resolution":target_resolution,"value_resolution":value,"evaluated":false}))
}
pub fn enrich_assignments(flow:&mut Value,nodes:&mut Value,vars:&Value,tables:&Value)->Result<(),String>{
    if let Some(events)=flow.get_mut("events").and_then(Value::as_array_mut){
        for event in events{
            if matches!(event["kind"].as_str(),Some("explicit_assignment"|"interprocedural_var_mutation")){
                let target=event["target"].as_str().unwrap_or("").to_owned();
                let expr=event["expression"].as_str().unwrap_or("").to_owned();
                event["semantic_assignment"]=resolve_assignment(&target,&expr,vars,tables)?;
            }
        }
    }
    fn walk(value:&mut Value,vars:&Value,tables:&Value)->Result<(),String>{
        match value{
            Value::Array(xs)=>for x in xs{walk(x,vars,tables)?;},
            Value::Object(map)=>{
                if let Some(alternatives)=map.get_mut("assignment_context")
                    .and_then(|c|c.get_mut("alternatives")).and_then(Value::as_array_mut){
                    for alt in alternatives{
                        for assignment in alt["known_assignments"].as_array_mut().into_iter().flatten(){
                            let target=assignment["target"].as_str().unwrap_or("").to_owned();
                            let expr=assignment["expression"].as_str().unwrap_or("").to_owned();
                            assignment["semantic_assignment"]=resolve_assignment(&target,&expr,vars,tables)?;
                        }
                    }
                }
                for child in map.values_mut(){
                    if child.is_object()||child.is_array(){walk(child,vars,tables)?;}
                }
            },
            _=>{},
        }
        Ok(())
    }
    walk(nodes,vars,tables)
}


fn describe_operand(expression:&str,vars:&Value,tables:&Value,default_table:Option<u32>)
    ->Result<Value,String>{
    let resolved=resolve(expression,vars,tables,default_table)?;
    if let Some(option)=resolved["option_members"].as_array().and_then(|v|v.first()){
        return Ok(json!({"kind":"option_member","source":expression,
            "field":option["field"],"option":option["option"],
            "resolution":option["resolution"],
            "allowed_values":option.get("allowed_values").cloned().unwrap_or(json!([]))}));
    }
    if let Some(field)=resolved["field_references"].as_array().and_then(|v|v.first()){
        return Ok(json!({"kind":"field_reference","source":expression,
            "variable":field["variable"],"table_id":field.get("table_id"),
            "table_name":field.get("table_name"),"field_id":field.get("field_id"),
            "field":field["field"],"data_type":field.get("field_type"),
            "resolution":field["resolution"],"reason":field.get("reason")}));
    }
    let trimmed=expression.trim();
    let is_number=pattern(r"^-?\d+(?:\.\d+)?$")?.is_match(trimmed);
    let kind=if trimmed.len()>=2&&trimmed.starts_with('\'')&&trimmed.ends_with('\''){
        "string_literal"
    }else if is_number{"numeric_literal"}
    else if trimmed.eq_ignore_ascii_case("true")||trimmed.eq_ignore_ascii_case("false"){
        "boolean_literal"
    }else{"raw_expression"};
    Ok(json!({"kind":kind,"source":expression}))
}
/// Describe a normalized C/AL predicate without running or evaluating it.
pub fn explain(ast:&Value,vars:&Value,tables:&Value,default_table:Option<u32>)
    ->Result<Value,String>{
    match ast["type"].as_str().unwrap_or(""){
        "operand"=>describe_operand(ast["value"].as_str().unwrap_or(""),vars,tables,default_table),
        "comparison"=>{
            let lhs=describe_operand(ast["left"].as_str().unwrap_or(""),vars,tables,default_table)?;
            let rhs=if let Some(values)=ast.get("values").and_then(Value::as_array){
                Value::Array(values.iter().map(|v|
                    describe_operand(v.as_str().unwrap_or(""),vars,tables,default_table))
                    .collect::<Result<Vec<_>,_>>()?)
            }else{
                describe_operand(ast["right"].as_str().unwrap_or(""),vars,tables,default_table)?
            };
            Ok(json!({"type":"comparison","operator":ast["operator"],
                "left":lhs,"right":rhs,"evaluated":false}))
        },
        "boolean"=>Ok(json!({"type":"boolean","operator":ast["operator"],
            "operands":ast["operands"].as_array().into_iter().flatten()
                .map(|part|explain(part,vars,tables,default_table))
                .collect::<Result<Vec<_>,_>>()?,"evaluated":false})),
        "not"=>Ok(json!({"type":"not","operand":explain(&ast["operand"],vars,tables,default_table)?,
            "evaluated":false})),
        _=>Ok(json!({"type":"unresolved","source":ast,"evaluated":false}))
    }
}
pub fn enrich_control_flow(nodes:&mut Value,vars:&Value,tables:&Value,default_table:Option<u32>)->Result<(),String>{
    match nodes{
        Value::Array(items)=>for node in items{enrich_control_flow(node,vars,tables,default_table)?;},
        Value::Object(map)=>{
            let predicate=if map.get("type").and_then(Value::as_str)==Some("if"){
                Some(("condition","normalized_condition","condition_resolution"))
            }else if map.get("type").and_then(Value::as_str)==Some("case"){
                Some(("expression","normalized_expression","expression_resolution"))
            }else{None};
            if let Some((field,normalized,resolved))=predicate{
                if let Some(expr)=map.get(field).and_then(Value::as_str).map(str::to_string){
                    let ast=crate::condition_ast::normalize_condition(&expr);
                    let normalized_value=serde_json::to_value(ast).map_err(|e|e.to_string())?;
                    let explanation=explain(&normalized_value,vars,tables,default_table)?;
                    map.insert(normalized.into(),normalized_value);
                    map.insert(resolved.into(),resolve(&expr,vars,tables,default_table)?);
                    map.insert(if field=="condition"{"condition_explanation".into()}
                        else{"expression_explanation".into()},explanation);
                }
            }
            for child in map.values_mut(){
                if child.is_array()||child.is_object(){
                    enrich_control_flow(child,vars,tables,default_table)?;
                }
            }
        },
        _=>{},
    }
    Ok(())
}
#[cfg(test)]
mod tests{
    use super::*;
    #[test]
    fn source_backed_field_and_option_resolution(){
        let vars=json!({"header":36});
        let tables=json!({"36":{"table_name":"Sales Header","source_file":"Table36.txt",
            "fields":{"status":{"id":120,"data_type":"Option","source_file":"Table36.txt",
                "line":9,"option_values":["Open","Released"]}}}});
        let result=resolve("Header.Status::Released = Header.Status::Missing",&vars,&tables,None).unwrap();
        assert_eq!(result["field_references"].as_array().unwrap().len(),1);
        assert_eq!(result["field_references"][0]["field_id"],120);
        assert_eq!(result["option_members"][0]["resolution"],"resolved");
        assert_eq!(result["option_members"][1]["resolution"],"unverified");
        let unresolved=resolve("Unknown.Status = 1",&vars,&tables,None).unwrap();
        assert_eq!(unresolved["field_references"][0]["reason"],"record_variable_not_found");
        let assignment=resolve_assignment("Header.Status","Status::Released",&vars,&tables).unwrap();
        assert_eq!(assignment["target_resolution"]["field_id"],120);
        assert_eq!(assignment["value_resolution"]["resolution"],"resolved");
        let unknown=resolve_assignment("Header.Status","Status::Archived",&vars,&tables).unwrap();
        assert_eq!(unknown["value_resolution"]["resolution"],"unverified");
        let ast=serde_json::to_value(crate::condition_ast::normalize_condition(
            "Header.Status::Released = TRUE AND NOT (2 > 1)")).unwrap();
        let explanation=explain(&ast,&vars,&tables,None).unwrap();
        assert_eq!(explanation["type"],"boolean");
        assert_eq!(explanation["operands"][0]["left"]["kind"],"option_member");
        assert_eq!(explanation["operands"][0]["left"]["resolution"],"resolved");
        assert_eq!(explanation["operands"][1]["type"],"not");
        let qualified=resolve("Header.Status::\"Posting\"::Released",
            &vars,&tables,None).unwrap();
        assert_eq!(qualified["option_members"][0]["option"],"Released");
        let implicit=resolve("Status::Released",&vars,&tables,Some(36)).unwrap();
        assert_eq!(implicit["option_members"][0]["resolution"],"resolved");
        assert_eq!(implicit["option_members"][0]["implicit_source_table"],true);
        let blank=resolve("Header.Status::\" \"",&vars,&tables,None).unwrap();
        assert_eq!(blank["option_members"][0]["option"],"");
        let assignment_blank=resolve_assignment("Header.Status","Status::\" \"",&vars,&tables).unwrap();
        assert_eq!(assignment_blank["value_resolution"]["option"],"");
        let implicit_blank=resolve("Status::\" \"",&vars,&tables,Some(36)).unwrap();
        assert_eq!(implicit_blank["option_members"][0]["option"],"");
        // Python hides unqualified quoted fields before Record.Field scanning.
        let quoted_dotted=resolve("\"Gen. Bus. Posting Group\" = Header.Status",
            &vars,&tables,None).unwrap();
        assert_eq!(quoted_dotted["field_references"].as_array().unwrap().len(),1);
        assert_eq!(quoted_dotted["field_references"][0]["variable"],"Header");
        let quoted_source=resolve("\"Gen. Bus. Posting Group\" = Header.Status",
            &vars,&tables,Some(36)).unwrap();
        assert_eq!(quoted_source["field_references"].as_array().unwrap().len(),1);
        // Python masks a quoted cross-expression span starting at the
        // closing quote of the first qualified field.
        let overlapping=resolve("Header.\"Line Discount %\" <> Header.\"Line Discount %\"",
            &vars,&tables,None).unwrap();
        assert_eq!(overlapping["field_references"].as_array().unwrap().len(),1);
        assert_eq!(overlapping["field_references"][0]["field"],"Line Discount % Line Discount %");
        assert_eq!(overlapping["field_references"][0]["resolution"],"unresolved");
        let dotted=resolve("Header.\"Qty. to Asm. to Order (Base)\" = 0",
            &vars,&tables,None).unwrap();
        assert_eq!(dotted["field_references"].as_array().unwrap().len(),1);
        assert_eq!(dotted["field_references"][0]["variable"],"Header");
        assert_eq!(dotted["field_references"][0]["field"],"Qty. to Asm. to Order (Base)");
        // Actual pinned Codeunit80 residuals from run 50044477289.
        let one_quoted=resolve("BinContent.\"Quantity (Base)\" < ABS(QuantityBase)",
            &vars,&tables,None).unwrap();
        assert_eq!(one_quoted["field_references"].as_array().unwrap().len(),1);
        assert_eq!(one_quoted["field_references"][0]["variable"],"BinContent");
        assert_eq!(one_quoted["field_references"][0]["field"],"Quantity (Base)");
        let cross_record=resolve(
            "SalesLine.\"Line Discount %\" <> JobPlanningLine.\"Line Discount %\"",
            &vars,&tables,None).unwrap();
        assert_eq!(cross_record["field_references"].as_array().unwrap().len(),1);
        assert_eq!(cross_record["field_references"][0]["field"],
            "Line Discount % Line Discount %");
        let multiline=resolve(
            "(ItemJnlLine2.\"Quantity (Base)\" <> 0) AND\n         ((ItemJnlLine2.\"Serial No.\" <> '') OR (ItemJnlLine2.\"Lot No.\" <> ''))",
            &vars,&tables,None).unwrap();
        assert_eq!(multiline["field_references"].as_array().unwrap().len(),2);
        assert_eq!(multiline["field_references"][0]["field"],"Quantity (Base) Serial No.");
        assert_eq!(multiline["field_references"][1]["field"],"Lot No.");




    }
}
