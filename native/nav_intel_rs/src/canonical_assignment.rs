//! Native projection of Python assignment_flow path-sensitive static analysis.
//! No runtime values or implicit side effects are inferred.
use regex::Regex;
use serde_json::{json,Value,Map};
use std::collections::BTreeSet;
fn rx(s:&str)->Result<Regex,String>{Regex::new(s).map_err(|e|e.to_string())}
fn key(s:&str)->String{s.chars().filter(|c|!c.is_whitespace()).collect::<String>().to_lowercase()}
fn refs(expression:&str)->Result<Vec<String>,String>{
    let mut masked=rx(r"'(?:''|[^'])*'")?.replace_all(expression," ").to_string();
    let fields=rx(r#"(?P<variable>\b[A-Za-z_][A-Za-z0-9_@]*)\s*\.\s*(?P<field>"(?:[^"]|"")*")"#)?;
    let mut qualified=std::collections::BTreeMap::<String,String>::new();
    let mut n=0usize;
    masked=fields.replace_all(&masked,|c:&regex::Captures<'_>|{
        let token=format!("NAVFIELDREF{n}");n+=1;
        qualified.insert(token.clone(),format!("{}.{}",&c["variable"],&c["field"]));token
    }).into_owned();
    masked=rx(r#""(?:""|[^"])*""#)?.replace_all(&masked," ").into_owned();
    let matcher=rx(r#"(?i)\b[A-Za-z_][A-Za-z0-9_@]*(?:\s*\.\s*(?:"(?:[^"]|"")*"|[A-Za-z_][A-Za-z0-9_ ]*))?"#)?;
    let keywords=["AND","OR","NOT","TRUE","FALSE","THEN","ELSE","IF","CASE","OF",
        "BEGIN","END","IN","MOD","DIV","XOR","EXIT","ERROR","MESSAGE","TESTFIELD","FIELDERROR"];
    let mut values=Vec::new();let mut seen=BTreeSet::new();
    for m in matcher.find_iter(&masked){
        if m.start()>0&&masked[..m.start()].ends_with('.') {continue;}
        let name=m.as_str().trim();
        if masked[..m.start()].trim_end().ends_with("::")||
            keywords.contains(&name.to_uppercase().as_str()){continue;}
        if masked[m.end()..].trim_start().starts_with('('){continue;}
        let name=qualified.get(name).map(String::as_str).unwrap_or(name);
        if seen.insert(key(name)){values.push(name.to_string());}
    }
    Ok(values)
}
fn assignment(src:&str,line:u64,file:&str)->Result<Option<Value>,String>{
    let matcher=rx(r#"(?s)^\s*(?P<target>[A-Za-z_][A-Za-z0-9_@]*(?:\s*\.\s*(?:"(?:[^"]|"")*"|[A-Za-z_][A-Za-z0-9_ ]*))?)\s*:=\s*(?P<value>.*?)\s*;?\s*$"#)?;
    let Some(c)=matcher.captures(src) else{return Ok(None)};
    let target=c["target"].trim();let value=c["value"].trim().trim_end_matches(';').trim();
    if target.is_empty()||value.is_empty(){return Ok(None);}
    Ok(Some(json!({"target":target,"target_key":key(target),"expression":value,
        "line":line,"source_file":file,"kind":"explicit_assignment","evaluated":false,
        "expression_references":refs(value)?})))
}
fn call_re()->Result<Regex,String>{rx(r"(?i)\b[A-Za-z_][A-Za-z0-9_@]*\s*\(")}
fn record_call(src:&str)->Result<bool,String>{
    let methods="CALCFIELDS|CALCSUMS|COUNT|FIELDERROR|FIND|FINDFIRST|FINDLAST|FINDSET|GET|ISEMPTY|RESET|SETCURRENTKEY|SETFILTER|SETRANGE|TESTFIELD";
    Ok(rx(&format!(r"(?i)\b[A-Za-z_][A-Za-z0-9_@]*\s*\.\s*(?:{methods})\s*(?:\(|\b)"))?.is_match(src))
}
fn dependency_chain(item:&Value,values:&Map<String,Value>,seen:&BTreeSet<String>)->Vec<Value>{
    let item_key=item["target_key"].as_str().unwrap_or("").to_string();
    if seen.contains(&item_key){return vec![json!({"state":"cycle","target":item["target"]})];}
    let mut seen=seen.clone();seen.insert(item_key);
    item["expression_references"].as_array().into_iter().flatten()
        .filter_map(|r|r.as_str()).map(|reference|{
            if let Some(upstream)=values.get(&key(reference)){
                let mut assignment=upstream.clone();
                if let Some(map)=assignment.as_object_mut(){map.remove("expression_references");}
                json!({"state":"resolved","reference":reference,
                    "assignment":assignment,
                    "upstream":dependency_chain(upstream,values,&seen)})
            }else{json!({"state":"unresolved","reference":reference})}
        }).collect()
}
#[derive(Clone)]
struct State{values:Map<String,Value>,path:Vec<Value>,count:usize}
struct Engine<'a>{
    source_file:&'a str,effects:&'a Value,max:usize,
    events:Vec<Value>,observed:usize,compactions:usize,compacted:usize,
}
impl<'a> Engine<'a>{
    fn compact(&mut self,states:Vec<State>)->Vec<State>{
        self.observed=self.observed.max(states.len());
        if states.len()<=self.max{return states;}
        let group_size=states.len().div_ceil(self.max);
        let mut out=Vec::new();
        for group in states.chunks(group_size){
            let mut common=group[0].values.clone();
            common.retain(|k,v|group.iter().skip(1).all(|s|s.values.get(k)==Some(v)));
            let mut path=group[0].path.clone();
            for state in group.iter().skip(1){
                let mut limit=0usize;
                while limit<path.len().min(state.path.len())&&path[limit]==state.path[limit]{limit+=1;}
                path.truncate(limit);
            }
            let count=group.iter().map(|s|s.count).sum();
            path.push(json!({"merged_paths":count,"reason":"path_state_limit"}));
            out.push(State{values:common,path,count});
        }
        self.compactions+=1;self.compacted+=states.len()-out.len();
        out
    }
    fn walk(&mut self,node:&mut Value,states:Vec<State>)->Result<Vec<State>,String>{
        if node.is_null(){return Ok(states);}
        if let Some(array)=node.as_array_mut(){
            let mut current=states;
            for child in array{current=self.walk(child,current)?;}
            return Ok(current);
        }
        match node["type"].as_str().unwrap_or(""){
            "block"=>match node.get_mut("children"){
                Some(children)=>self.walk(children,states),None=>Ok(states)},
            "statement"=>self.statement(node,states),
            "if"=>self.if_branch(node,states),
            "case"=>self.case_branch(node,states),
            _=>Ok(states),
        }
    }
    fn statement(&mut self,node:&Value,mut states:Vec<State>)->Result<Vec<State>,String>{
        let line=node["line_start"].as_u64().unwrap_or(1);
        let source=node["source"].as_str().unwrap_or("");
        let effects=self.effects.get(line.to_string()).and_then(Value::as_array);
        let has_call=call_re()?.is_match(source);
        let explicit=assignment(source,line,self.source_file)?;
        let known=has_call&&record_call(source)?;
        for state in &mut states{
            if let Some(effects)=effects.filter(|v|!v.is_empty()&&has_call){
                let invalidated=state.values.keys().cloned().collect::<Vec<_>>();
                state.values.clear();
                if !invalidated.is_empty(){
                    self.events.push(json!({"kind":"interprocedural_call_invalidation",
                        "line":line,"source":source,"invalidated":invalidated,
                        "path":state.path,"source_file":self.source_file}));
                }
                for effect in effects{
                    let target=effect["target"].as_str().unwrap_or("").trim();
                    let expression=effect["expression"].as_str().unwrap_or("").trim();
                    if target.is_empty()||expression.is_empty(){continue;}
                    let mut mapped=json!({"target":target,"target_key":key(target),
                        "expression":expression,"line":line,
                        "source_file":effect.get("callee_source_file").cloned()
                            .unwrap_or(json!("<callee>")),
                        "kind":"explicit_assignment","evaluated":false,
                        "expression_references":refs(expression)?,"interprocedural":true,
                        "callee_line":effect.get("callee_line").cloned(),
                        "callee_parameter":effect.get("callee_parameter").cloned(),
                        "mapping":effect.get("mapping").cloned()});
                    state.values.insert(mapped["target_key"].as_str().unwrap_or("").into(),mapped.clone());
                    mapped["kind"]=json!("interprocedural_var_mutation");
                    mapped["path"]=json!(state.path);
                    self.events.push(mapped);
                }
                continue;
            }
            if let Some(explicit)=&explicit{
                if call_re()?.is_match(explicit["expression"].as_str().unwrap_or("")){
                    let invalidated=state.values.keys().cloned().collect::<Vec<_>>();
                    state.values.clear();
                    if !invalidated.is_empty(){
                        self.events.push(json!({"kind":"unknown_call_invalidation",
                            "line":line,"source":source,"invalidated":invalidated,
                            "path":state.path,"source_file":self.source_file}));
                    }
                }
                state.values.insert(explicit["target_key"].as_str().unwrap_or("").into(),explicit.clone());
                let mut event=explicit.clone();event["path"]=json!(state.path);
                self.events.push(event);
            }else if has_call&&!known{
                let invalidated=state.values.keys().cloned().collect::<Vec<_>>();
                state.values.clear();
                if !invalidated.is_empty(){
                    self.events.push(json!({"kind":"unknown_call_invalidation",
                        "line":line,"source":source,"invalidated":invalidated,
                        "path":state.path,"source_file":self.source_file}));
                }
            }
        }
        Ok(states)
    }
    fn if_branch(&mut self,node:&mut Value,states:Vec<State>)->Result<Vec<State>,String>{
        let condition=node["condition"].as_str().unwrap_or("").to_string();
        let references=refs(&condition)?;
        let alternatives=states.iter().map(|state|{
            let mut known=Vec::new();let mut seen=BTreeSet::new();
            for name in &references{
                let k=key(name);
                if let Some(value)=state.values.get(&k){
                    if seen.insert(k){
                        let mut item=value.clone();
                        item["referenced_as"]=json!(name);
                        item["dependency_chain"]=json!(dependency_chain(value,&state.values,&BTreeSet::new()));
                        known.push(item);
                    }
                }
            }
            json!({"path":state.path,"known_assignments":known,
                "unresolved_references":references.iter().filter(|name|
                    !state.values.contains_key(&key(name))).collect::<Vec<_>>()})
        }).collect::<Vec<_>>();
        node["assignment_context"]=json!({
            "alternatives":alternatives,
            "state":if states.len()==1{"path_specific"}else{"multiple_incoming_paths"},
            "runtime_evaluated":false,
            "meaning":"latest explicit assignments visible on each static source path; expressions are not evaluated"
        });
        let(mut positive,mut negative)=(Vec::new(),Vec::new());
        for state in states{
            let mut yes=state.clone();let mut no=state;
            yes.path.push(json!({"if":condition,"outcome":true}));
            no.path.push(json!({"if":condition,"outcome":false}));
            positive.push(yes);negative.push(no);
        }
        if let Some(then)=node.get_mut("true_branch"){
            positive=self.walk(then,positive)?;
        }
        if node.get("false_branch").is_some_and(|v|!v.is_null()){
            negative=self.walk(node.get_mut("false_branch").ok_or("Missing else")?,negative)?;
        }
        positive.extend(negative);
        Ok(self.compact(positive))
    }
    fn case_branch(&mut self,node:&mut Value,states:Vec<State>)->Result<Vec<State>,String>{
        let expression=node["expression"].as_str().unwrap_or("").to_string();
        let arms=node["arms"].as_array().ok_or("Missing CASE arms")?;
        let mut outcomes=arms.iter().enumerate().map(|(i,arm)|
            (i,format!("{} IN ({})",expression,arm["labels"].as_str().unwrap_or(""))))
            .collect::<Vec<_>>();
        let has_default=node.get("default").is_some_and(|v|!v.is_null());
        if has_default||!outcomes.is_empty(){
            outcomes.push((usize::MAX,format!("{expression} unmatched")));
        }
        let mut branched=Vec::new();
        for state in states.clone(){
            for (index,predicate) in &outcomes{
                let mut next=state.clone();
                next.path.push(json!({"case":predicate}));
                if *index==usize::MAX{
                    if has_default{
                        let default=node.get_mut("default").ok_or("Missing default")?;
                        branched.extend(self.walk(default,vec![next])?);
                    }else{branched.push(next);}
                }else{
                    let child=node.get_mut("arms").and_then(Value::as_array_mut)
                        .and_then(|a|a.get_mut(*index)).ok_or("Missing CASE arm")?;
                    branched.extend(self.walk(child.get_mut("body")
                        .ok_or("Missing CASE body")?,vec![next])?);
                }
            }
        }
        Ok(self.compact(if branched.is_empty(){states}else{branched}))
    }
}
pub fn analyze(nodes:&mut Value,source_file:&str,
    effects:&Value,max_path_states:usize)->Result<Value,String>{
    if max_path_states==0{return Err("Invalid path state limit".into());}
    let mut engine=Engine{
        source_file,effects,max:max_path_states,events:Vec::new(),
        observed:1,compactions:0,compacted:0,
    };
    let final_states=engine.walk(nodes,vec![State{
        values:Map::new(),path:vec![],count:1
    }])?;
    Ok(json!({
        "analysis":"path_sensitive_static_assignment_flow",
        "runtime_evaluated":false,
        "events":engine.events,
        "final_path_count":final_states.iter().map(|s|s.count).sum::<usize>(),
        "retained_path_state_count":final_states.len(),
        "max_path_states":max_path_states,
        "max_observed_path_states":engine.observed,
        "path_compaction_count":engine.compactions,
        "compacted_path_count":engine.compacted,
        "limitations":[
            "Only simple explicit := statements in parsed statement nodes are tracked.",
            "Assignment expressions are preserved symbolically and are never evaluated.",
            "Unknown procedure calls invalidate all tracked values because VAR mutation cannot be ruled out; recognized calls restore only explicitly mapped VAR effects.",
            "Interprocedural parameter/return flow, WITH scope, implicit database changes and trigger side effects are not modeled.",
            "A static path is a syntactic possibility, not proof that NAV executed it.",
            "When path counts exceed max_path_states, groups of paths are merged and only assignments common to every path in a group are retained."
        ]
    }))
}
#[cfg(test)]
mod tests{
    use super::*;
    #[test]
    fn if_branch_tracks_symbolic_assignments(){
        let mut tree=crate::canonical_cfg::analyze(
            "BEGIN\n X:=1;\n IF X = 1 THEN X:=2 ELSE X:=3;\nEND;",
            None,None,None,None,"sample",0).unwrap();
        let flow=analyze(&mut tree["nodes"],"sample",&json!({}),128).unwrap();
        assert_eq!(flow["events"].as_array().unwrap().len(),3);
        assert_eq!(flow["final_path_count"],2);
        assert_eq!(tree["nodes"][0]["children"][1]["assignment_context"]["state"],"path_specific");
    }
}
