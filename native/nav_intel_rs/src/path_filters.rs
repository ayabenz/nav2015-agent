//! Path-alternative filter evidence over the conservative C/AL procedure CFG.
//! All values are static syntax; no claim of canonical execution completeness.
use crate::call_sites::CallSite;
use crate::control_flow::ProcedureGraph;
use crate::procedure_scopes::ScopedAnalysis;
use serde::{Serialize,Deserialize};
use std::collections::{BTreeMap,BTreeSet,VecDeque};

#[derive(Debug,Clone,Serialize,Deserialize)]
pub struct FilterAlternative {
    pub required_conditions:Vec<String>,
    pub filters:BTreeMap<String,Vec<String>>,
    pub unknown_effects:bool,
}
#[derive(Debug,Clone,Serialize,Deserialize)]
pub struct PathFilterSnapshot {
    pub procedure:String,
    pub receiver:String,
    pub table_id:u32,
    pub byte_offset:usize,
    pub alternatives:Vec<FilterAlternative>,
    pub incomplete:bool,
}
#[derive(Debug,Clone,PartialEq,Eq,PartialOrd,Ord)]
struct State {
    guards:BTreeSet<String>,
    filters:BTreeMap<(String,String),Vec<String>>,
    unknown:bool,
}
impl State {
    fn empty()->Self{Self{guards:BTreeSet::new(),filters:BTreeMap::new(),unknown:false}}
}
fn lookup(method:&str)->bool{
    matches!(method.to_ascii_uppercase().as_str(),"FIND"|"FINDSET"|"FINDFIRST"|"FINDLAST"|"GET")
}
pub fn analyze(calls:&[CallSite],scoped:&ScopedAnalysis,graphs:&[ProcedureGraph])
    ->Result<Vec<PathFilterSnapshot>,String>
{
    if calls.len()!=scoped.receivers.len(){return Err("CALL scope mismatch in filter paths".into());}
    let mut snapshots=Vec::new();
    for graph in graphs {
        let mut events:BTreeMap<usize,Vec<(&CallSite,&crate::procedure_scopes::ScopedReceiver)>>=BTreeMap::new();
        let mut lookups=BTreeMap::new();
        for (call,receiver) in calls.iter().zip(&scoped.receivers){
            if !receiver.procedure.as_deref().is_some_and(|name|name.eq_ignore_ascii_case(&graph.procedure)){continue;}
            let Some(table_id)=receiver.table_id else{continue;};
            let node=graph.nodes.iter()
                .filter(|node|node.start<=call.byte_offset&&call.byte_offset<node.end)
                .min_by_key(|node|node.end.saturating_sub(node.start));
            if let Some(node)=node{
                events.entry(node.id).or_default().push((call,receiver));
                if lookup(&call.method){
                    lookups.insert(call.byte_offset,(call.receiver.clone(),table_id));
                }
            }
        }
        for list in events.values_mut(){list.sort_by_key(|(call,_)|call.byte_offset);}
        if lookups.is_empty(){continue;}
        let mut incoming=vec![BTreeSet::<State>::new();graph.nodes.len()];
        let mut processed=vec![BTreeSet::<State>::new();graph.nodes.len()];
        incoming[graph.entry].insert(State::empty());
        let mut queue=VecDeque::from([graph.entry]);
        let mut at_lookup:BTreeMap<usize,BTreeSet<State>>=BTreeMap::new();
        let mut incomplete=!graph.unmodeled.is_empty();
        let mut iterations=0usize;
        while let Some(id)=queue.pop_front(){
            if iterations>=100_000 {incomplete=true;break;}
            let unprocessed=incoming[id].difference(&processed[id]).cloned().collect::<Vec<_>>();
            for original in unprocessed {
                iterations+=1;
                processed[id].insert(original.clone());
                let mut state=original;
                if let Some(operations)=events.get(&id){
                    for (call,receiver) in operations {
                        let var=call.receiver.to_ascii_lowercase();
                        let method=call.method.to_ascii_uppercase();
                        match method.as_str() {
                            "RESET"=>{
                                state.filters.retain(|(r,_),_|r!=&var);
                            }
                            "SETRANGE"|"SETFILTER"=>{
                                if let Some(arg)=call.arguments.first(){
                                    let field=arg.trim().trim_matches('"').replace("\"\"","\"").to_ascii_lowercase();
                                    if field.is_empty(){state.unknown=true;continue;}
                                    let key=(var.clone(),field);
                                    if method=="SETRANGE"&&call.arguments.len()==1{state.filters.remove(&key);}
                                    else{state.filters.insert(key,call.arguments[1..].to_vec());}
                                }else{state.unknown=true;}
                            }
                            "SETVIEW"|"SETCURRENTKEY"=>{
                                state.unknown=true;
                            }
                            _=>{}
                        }
                        if lookup(&method)&&receiver.table_id.is_some(){
                            at_lookup.entry(call.byte_offset).or_default().insert(state.clone());
                        }
                    }
                }
                for edge in &graph.nodes[id].edges{
                    let mut next=state.clone();
                    if let Some(condition)=&edge.predicate{next.guards.insert(condition.clone());}
                    if incoming[edge.to].contains(&next){continue;}
                    if incoming[edge.to].len()>=64{incomplete=true;continue;}
                    incoming[edge.to].insert(next);
                    queue.push_back(edge.to);
                }
            }
        }
        for (offset,(receiver,table_id)) in lookups {
            let key=receiver.to_ascii_lowercase();
            let alternatives=at_lookup.remove(&offset).unwrap_or_default().into_iter()
                .map(|path|{
                    let filters=path.filters.into_iter().filter_map(|((var,field),values)|
                        if var==key{Some((field,values))}else{None}).collect();
                    FilterAlternative{required_conditions:path.guards.into_iter().collect(),
                        filters,unknown_effects:path.unknown}
                }).collect();
            snapshots.push(PathFilterSnapshot{
                procedure:graph.procedure.clone(),receiver,table_id,byte_offset:offset,
                alternatives,incomplete,
            });
        }
    }
    snapshots.sort_by_key(|snapshot|snapshot.byte_offset);
    Ok(snapshots)
}
#[cfg(test)]
mod tests{
    use super::*;
    use crate::{call_sites,control_flow,procedure_scopes};
    #[test]
    fn preserves_two_branch_filter_values_at_join(){
        let source="PROCEDURE Run@1();\nVAR\nH : Record 36;\nBEGIN\nIF Flag THEN BEGIN\nH.SETRANGE(\"No.\",A);\nEND ELSE BEGIN\nH.SETRANGE(\"No.\",B);\nEND;\nH.FINDSET();\nEND;";
        let calls=call_sites::extract_call_sites(source).unwrap();
        let scoped=procedure_scopes::analyze(source,&calls).unwrap();
        let graphs=control_flow::analyze(source,&scoped).unwrap();
        let paths=analyze(&calls,&scoped,&graphs).unwrap();
        assert_eq!(paths.len(),1);
        assert_eq!(paths[0].alternatives.len(),2);
        let values=paths[0].alternatives.iter().map(|a|a.filters["no."][0].clone())
            .collect::<BTreeSet<_>>();
        assert_eq!(values,BTreeSet::from(["A".into(),"B".into()]));
        assert!(!paths[0].incomplete);
    }
    #[test]
    fn simple_unconditional_filter_has_one_path(){
        let source="PROCEDURE Run@1();\nVAR\nH : Record 36;\nBEGIN\nH.SETFILTER(\"No.\",Pattern);\nH.FINDSET();\nEND;";
        let calls=call_sites::extract_call_sites(source).unwrap();
        let scoped=procedure_scopes::analyze(source,&calls).unwrap();
        let graphs=control_flow::analyze(source,&scoped).unwrap();
        let paths=analyze(&calls,&scoped,&graphs).unwrap();
        assert_eq!(paths.len(),1);
        assert_eq!(paths[0].alternatives[0].filters["no."],vec!["Pattern"]);
    }
}
