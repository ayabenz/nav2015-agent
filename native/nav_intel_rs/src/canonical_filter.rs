//! Python record_filters.analyze_record_filter_paths static path semantics.
use regex::Regex;
use serde_json::{json,Value,Map};
use std::collections::BTreeMap;
fn rx(p:&str)->Result<Regex,String>{Regex::new(p).map_err(|e|e.to_string())}
fn byte_at(source:&str,offset:usize)->usize{
    source.char_indices().nth(offset).map(|(at,_)|at).unwrap_or(source.len())
}
fn part(source:&str,start:usize,end:usize)->&str{
    &source[byte_at(source,start)..byte_at(source,end)]
}
fn split_args(source:&str,tokens:&[Value],start:usize,end:usize)->Vec<String>{
    let mut parts=Vec::new();
    let(mut depth,mut begin)=(0i32,start);
    for i in start..end{
        let value=tokens[i]["value"].as_str().unwrap_or("");
        if value=="("||value=="["{depth+=1;}
        else if value==")"||value=="]"{depth-=1;}
        else if value==","&&depth==0{
            parts.push(if i>begin{
                part(source,tokens[begin]["start"].as_u64().unwrap_or(0) as usize,
                    tokens[i-1]["end"].as_u64().unwrap_or(0) as usize).trim().to_string()
            }else{String::new()});
            begin=i+1;
        }
    }
    if begin<end{
        parts.push(part(source,tokens[begin]["start"].as_u64().unwrap_or(0) as usize,
            tokens[end-1]["end"].as_u64().unwrap_or(0) as usize).trim().into());
    }
    parts
}
fn unquote(s:&str)->String{
    let s=s.trim();
    if s.starts_with('"')&&s.ends_with('"')&&s.len()>=2{
        s[1..s.len()-1].replace("\"\"","\"")
    }else{s.into()}
}
fn field_resolution(receiver:&str,field:&str,variables:&Value,tables:&Value)->Value{
    let key=receiver.to_lowercase();
    let table_id=variables.get(&key).and_then(Value::as_u64);
    let mut resolution=json!({
        "variable":receiver,"field":field,"resolution":"unresolved",
        "reason":Value::Null
    });
    match table_id{
        None=>resolution["reason"]=json!("record_variable_not_found"),
        Some(id)=>{
            let table=tables.get(id.to_string());
            if let Some(table)=table{
                resolution["table_id"]=json!(id);
                resolution["table_name"]=table["table_name"].clone();
                resolution["table_source"]=table["source_file"].clone();
                if let Some(metadata)=table["fields"].get(field.to_lowercase()){
                    resolution["resolution"]=json!("resolved");
                    resolution["field_id"]=metadata["id"].clone();
                    resolution["field_type"]=metadata["data_type"].clone();
                    resolution["field_source"]=metadata["source_file"].clone();
                    resolution["field_line"]=metadata["line"].clone();
                    resolution["option_values"]=metadata["option_values"].clone();
                }else{
                    resolution["reason"]=json!("field_not_found");
                }
            }else{
                resolution["table_id"]=json!(id);
                resolution["reason"]=json!("table_metadata_not_found");
            }
        }
    }
    resolution
}
#[derive(Clone)]
struct State{
    filters:BTreeMap<String,Map<String,Value>>,
    path:Vec<Value>,count:usize,
}
struct Analyzer<'a>{
    file:&'a str,variables:&'a Value,tables:&'a Value,effects:&'a Value,
    max:usize,events:Vec<Value>,lookups:Vec<Value>,
    observed:usize,compactions:usize,compacted:usize,
}
impl<'a> Analyzer<'a>{
    fn compact(&mut self,states:Vec<State>)->Vec<State>{
        self.observed=self.observed.max(states.len());
        if states.len()<=self.max{return states;}
        let group_size=states.len().div_ceil(self.max);
        let mut merged=Vec::new();
        for group in states.chunks(group_size){
            let mut common=BTreeMap::new();
            for (receiver,fields) in &group[0].filters{
                let mut shared=Map::new();
                for (field,detail) in fields{
                    if group.iter().skip(1).all(|s|
                        s.filters.get(receiver).and_then(|m|m.get(field))==Some(detail)){
                        shared.insert(field.clone(),detail.clone());
                    }
                }
                if !shared.is_empty(){common.insert(receiver.clone(),shared);}
            }
            let mut path=group[0].path.clone();
            for state in group.iter().skip(1){
                let mut limit=0usize;
                while limit<path.len().min(state.path.len())&&path[limit]==state.path[limit]{limit+=1;}
                path.truncate(limit);
            }
            let count=group.iter().map(|s|s.count).sum();
            path.push(json!({"merged_paths":count,"reason":"path_state_limit"}));
            merged.push(State{filters:common,path,count});
        }
        self.compactions+=1;self.compacted+=states.len()-merged.len();
        merged
    }
    fn lookup(&mut self,method:&str,receiver:&str,line:u64,state:&State,in_condition:bool){
        let active=state.filters.get(&receiver.to_lowercase())
            .map(|m|m.values().cloned().collect::<Vec<_>>()).unwrap_or_default();
        self.lookups.push(json!({
            "operation":method,"record_variable":receiver,"line":line,
            "active_filters":active,"path_conditions":state.path,
            "filter_state":"path_specific","result":"unknown_static",
            "runtime_evaluated":false,
            "meaning":if in_condition{
                "IF predicate performs a lookup with filters on this possible source path"
            }else{
                "lookup attempted with filters on this possible source path; row existence remains runtime-dependent"
            }
        }));
    }
    fn scan_statement(&mut self,source:&str,line_start:u64,state:&mut State)->Result<(),String>{
        let tokens=crate::canonical_cfg::tokenize(source)?;
        let field_re=rx(r#"(?i)^(?:(?P<var>[A-Za-z_][A-Za-z0-9_@]*)\s*\.\s*)?(?P<field>"(?:[^"]|"")*"|[A-Za-z_][A-Za-z0-9_ ]*)$"#)?;
        let mut i=0usize;
        while i+2<tokens.len(){
            if tokens[i]["kind"]!="WORD"||tokens[i+1]["value"]!="."||
                tokens[i+2]["kind"]!="WORD"{i+=1;continue;}
            let receiver=tokens[i]["value"].as_str().unwrap_or("").to_string();
            let method=tokens[i+2]["upper"].as_str().unwrap_or("").to_string();
            let (args,close)=if tokens.get(i+3).is_some_and(|v|v["value"]=="("){
                let mut depth=1i32;
                let mut close=i+4;
                while close<tokens.len()&&depth>0{
                    if tokens[close]["value"]=="("{depth+=1;}
                    else if tokens[close]["value"]==")"{depth-=1;}
                    close+=1;
                }
                if depth>0{i+=1;continue;}
                (split_args(source,&tokens,i+4,close-1),close)
            }else if ["RESET","FINDFIRST","FINDLAST","FINDSET"].contains(&method.as_str()){
                (vec![],i+3)
            }else{i+=1;continue;};
            let key=receiver.to_lowercase();
            let line=line_start+tokens[i]["line"].as_u64().unwrap_or(1)-1;
            let existing=state.filters.entry(key).or_default();
            if method=="RESET"{
                existing.clear();
                self.events.push(json!({"operation":"RESET",
                    "record_variable":receiver,"line":line,"path":state.path}));
            }else if (method=="SETRANGE"||method=="SETFILTER")&&!args.is_empty(){
                if let Some(c)=field_re.captures(args[0].trim()){
                    let name=unquote(c.name("field").ok_or("Missing filter field")?.as_str())
                        .trim().to_string();
                    let field_key=name.to_lowercase();
                    let mut resolution=Value::Null;
                    let operation=if method=="SETRANGE"&&args.len()==1{
                        existing.shift_remove(&field_key);
                        "SETRANGE_CLEAR"
                    }else{
                        resolution=field_resolution(&receiver,&name,self.variables,self.tables);
                        let detail=json!({
                            "operation":method,"record_variable":receiver,
                            "field":name,"arguments":args[1..],
                            "line":line,"source_file":self.file,
                            "table_id":self.variables.get(receiver.to_lowercase()),
                            "field_resolution":resolution
                        });
                        existing.insert(field_key,detail);
                        method.as_str()
                    };
                    self.events.push(json!({
                        "operation":operation,"record_variable":receiver,
                        "field":name,"arguments":args[1..],
                        "field_resolution":if resolution.is_null(){Value::Null}else{resolution},
                        "line":line,"filters_after":existing.values().cloned().collect::<Vec<_>>(),
                        "path":state.path
                    }));
                }
            }else if ["FINDFIRST","FINDLAST","FINDSET","FIND"].contains(&method.as_str()){
                self.lookup(&method,&receiver,line,state,false);
            }
            i=close;
        }
        Ok(())
    }
    fn walk(&mut self,node:&Value,states:Vec<State>)->Result<Vec<State>,String>{
        if node.is_null(){return Ok(states);}
        if let Some(items)=node.as_array(){
            let mut current=states;
            for child in items{current=self.walk(child,current)?;}
            return Ok(current);
        }
        match node["type"].as_str().unwrap_or(""){
            "block"=>self.walk(&node["children"],states),
            "statement"=>{
                let line=node["line_start"].as_u64().unwrap_or(1);
                let source=node["source"].as_str().unwrap_or("");
                let effects=self.effects.get(line.to_string()).and_then(Value::as_array);
                let mut states=states;
                for state in &mut states{
                    self.scan_statement(source,line,state)?;
                    for effect in effects.into_iter().flatten(){
                        let receiver=effect["record_variable"].as_str().unwrap_or("").trim();
                        if receiver.is_empty(){continue;}
                        let key=receiver.to_lowercase();
                        let filters=state.filters.entry(key.clone()).or_default();
                        let operation=effect["operation"].as_str().unwrap_or("");
                        let field_name=effect["field"].as_str().unwrap_or("").trim();
                        if operation=="RESET"{filters.clear();}
                        else if operation=="SETRANGE_CLEAR"&&!field_name.is_empty(){
                            filters.shift_remove(&field_name.to_lowercase());
                        }else if ["SETRANGE","SETFILTER"].contains(&operation)&&!field_name.is_empty(){
                            let resolved=field_resolution(receiver,field_name,self.variables,self.tables);
                            let detail=json!({
                                "operation":operation,"record_variable":receiver,
                                "field":field_name,
                                "arguments":effect.get("arguments").cloned().unwrap_or(json!([])),
                                "line":line,"source_file":self.file,
                                "table_id":self.variables.get(&key),
                                "field_resolution":resolved,
                                "interprocedural":true,
                                "callee_line":effect.get("callee_line").cloned(),
                                "callee_source_file":effect.get("callee_source_file").cloned(),
                                "callee_parameter":effect.get("callee_parameter").cloned()
                            });
                            filters.insert(field_name.to_lowercase(),detail);
                        }else{continue;}
                        self.events.push(json!({
                            "operation":operation,"record_variable":receiver,
                            "field":if field_name.is_empty(){Value::Null}else{json!(field_name)},
                            "line":line,"filters_after":filters.values().cloned().collect::<Vec<_>>(),
                            "path":state.path,"interprocedural":true,
                            "callee_line":effect.get("callee_line").cloned(),
                            "callee_source_file":effect.get("callee_source_file").cloned(),
                            "callee_parameter":effect.get("callee_parameter").cloned(),
                            "arguments":effect.get("arguments").cloned().unwrap_or(json!([]))
                        }));
                    }
                }
                Ok(states)
            },
            "if"=>{
                let condition=node["condition"].as_str().unwrap_or("");
                let line=node["condition_span"]["line_start"].as_u64()
                    .or_else(||node["line_start"].as_u64()).unwrap_or(1);
                let regex=rx(r"(?i)\b(?P<var>[A-Za-z_][A-Za-z0-9_@]*)\s*\.\s*FINDFIRST\b")?;
                let(mut positive,mut negative)=(Vec::new(),Vec::new());
                for state in states{
                    for found in regex.captures_iter(condition){
                        self.lookup("FINDFIRST",&found["var"],line,&state,true);
                    }
                    let mut yes=state.clone();let mut no=state;
                    yes.path.push(json!({"if":condition,"outcome":true}));
                    no.path.push(json!({"if":condition,"outcome":false}));
                    positive.push(yes);negative.push(no);
                }
                positive=self.walk(&node["true_branch"],positive)?;
                if !node["false_branch"].is_null(){
                    negative=self.walk(&node["false_branch"],negative)?;
                }
                positive.extend(negative);
                Ok(self.compact(positive))
            },
            "case"=>{
                let expression=node["expression"].as_str().unwrap_or("");
                let arms=node["arms"].as_array().ok_or("Missing CASE arms")?;
                let mut outcomes=arms.iter().map(|arm|
                    (format!("{} IN ({})",expression,arm["labels"].as_str().unwrap_or("")),
                     arm.get("body").cloned().unwrap_or(Value::Null))).collect::<Vec<_>>();
                if !node["default"].is_null(){
                    outcomes.push((format!("ELSE ({expression} unmatched)"),node["default"].clone()));
                }else if !outcomes.is_empty(){
                    outcomes.push((format!("ELSE ({expression} unmatched)"),Value::Null));
                }
                if outcomes.is_empty(){return Ok(states);}
                let mut branched=Vec::new();
                for state in states{
                    for (predicate,body) in &outcomes{
                        let mut next=state.clone();
                        next.path.push(json!({"case":predicate}));
                        branched.extend(self.walk(body,vec![next])?);
                    }
                }
                Ok(self.compact(branched))
            },
            _=>Ok(states),
        }
    }
}
pub fn analyze(nodes:&Value,variables:&Value,tables:&Value,file:&str,
    effects:&Value,max_path_states:usize)->Result<Value,String>{
    if max_path_states==0{return Err("Path state budget must be positive".into());}
    let mut engine=Analyzer{
        file,variables,tables,effects,max:max_path_states,
        events:vec![],lookups:vec![],observed:1,compactions:0,compacted:0,
    };
    let final_states=engine.walk(nodes,vec![State{
        filters:BTreeMap::new(),path:vec![],count:1
    }])?;
    Ok(json!({
        "analysis":"path_sensitive_static_record_filter_flow",
        "runtime_evaluated":false,
        "events":engine.events,"lookups":engine.lookups,
        "final_path_count":final_states.iter().map(|s|s.count).sum::<usize>(),
        "retained_path_state_count":final_states.len(),
        "max_path_states":max_path_states,
        "max_observed_path_states":engine.observed,
        "path_compaction_count":engine.compactions,
        "compacted_path_count":engine.compacted,
        "limitations":[
            "Paths represent syntactic IF/CASE alternatives, not evaluated runtime conditions.",
            "Boolean predicates are preserved as source text; values and SETFILTER placeholders are not evaluated.",
            "Only operations represented by parsed statement nodes are interpreted; opaque or unsupported C/AL constructs may be omitted.",
            "Only explicitly mapped direct-call VAR Record filter effects are modeled; nested calls, WITH scopes, RecordRef/FieldRef and database state are not modeled.",
            "Every lookup result remains unknown_static.",
            "When path counts exceed max_path_states, states are conservatively merged and only identical active filters are retained."
        ]
    }))
}
#[cfg(test)]
mod tests{
    use super::*;
    #[test]
    fn clear_middle_filter_preserves_python_dict_insertion_order(){
        // Python dict.pop("Applies-to Doc. Type") must never move the
        // last inserted filter into the removed field's slot.
        let source=concat!(
            "BEGIN\n",
            " ItemChargeAssgntSales.SETRANGE(\"Document Type\",A);\n",
            " ItemChargeAssgntSales.SETRANGE(\"Document No.\",B);\n",
            " ItemChargeAssgntSales.SETRANGE(\"Document Line No.\",C);\n",
            " ItemChargeAssgntSales.SETRANGE(\"Applies-to Doc. Type\",D);\n",
            " ItemChargeAssgntSales.SETRANGE(\"Applies-to Doc. No.\",E);\n",
            " ItemChargeAssgntSales.SETRANGE(\"Applies-to Doc. Line No.\",F);\n",
            " ItemChargeAssgntSales.SETRANGE(\"Applies-to Doc. Type\");\n",
            "END;"
        );
        let tree=crate::canonical_cfg::analyze(source,None,None,None,None,"source.txt",0).unwrap();
        let result=analyze(&tree["nodes"],&json!({}),&json!({}),"source.txt",&json!({}),128).unwrap();
        let after=result["events"][6]["filters_after"].as_array().unwrap();
        let fields=after.iter().map(|e|e["field"].as_str().unwrap()).collect::<Vec<_>>();
        assert_eq!(fields,vec![
            "Document Type","Document No.","Document Line No.",
            "Applies-to Doc. No.","Applies-to Doc. Line No."
        ]);
    }
    #[test]
    fn filter_reset_and_lookup_are_path_specific(){
        let tree=crate::canonical_cfg::analyze(
            "BEGIN\n Rec.SETRANGE(\"No.\",'A');\n IF Rec.FINDFIRST THEN Rec.RESET;\nEND;",
            None,None,None,None,"source.txt",0).unwrap();
        let filters=analyze(&tree["nodes"],&json!({"rec":36}),&json!({}),"source.txt",
            &json!({}),128).unwrap();
        assert_eq!(filters["events"].as_array().unwrap().len(),2);
        assert_eq!(filters["lookups"].as_array().unwrap().len(),1);
        assert_eq!(filters["final_path_count"],2);
    }
}
