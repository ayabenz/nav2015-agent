//! Source-verified procedure call graph for native canonical migration.
//! This is a bounded graph-evidence builder, not a canonical Python trace.
use crate::bindings::{procedure_signatures,ProcedureSignature};
use crate::{call_recovery,cross_object,local_invocations,procedure_scopes};
use serde::{Deserialize,Serialize};
use std::collections::{BTreeMap,BTreeSet,VecDeque};

type ObjectKey=(String,u32);
fn node_name(key:&ObjectKey,name:&str)->String{
    format!("{} {}.{}",key.0.to_ascii_titlecase(),key.1,name)
}
trait TitleCase { fn to_ascii_titlecase(&self)->String; }
impl TitleCase for str {
    fn to_ascii_titlecase(&self)->String {
        let mut chars=self.chars();
        chars.next().map_or(String::new(),|first|
            first.to_ascii_uppercase().to_string()+&chars.as_str().to_ascii_lowercase())
    }
}
#[derive(Debug,Clone,Serialize,Deserialize)]
pub struct TraceEdge {
    pub src:String,pub dst:String,pub byte_offset:usize,
    pub src_depth:usize,pub dst_depth:usize,
    pub tree_edge:bool,pub kind:String,
}
#[derive(Debug,Clone,Serialize,Deserialize)]
pub struct TraceGap {
    pub caller:String,pub receiver:String,pub method:String,
    pub byte_offset:usize,pub category:String,
}
#[derive(Debug,Clone,Serialize,Deserialize)]
pub struct TraceReport {
    pub root:String,pub max_depth:usize,pub max_nodes:usize,
    pub nodes:BTreeMap<String,usize>,pub edges:Vec<TraceEdge>,
    pub unresolved:Vec<TraceGap>,pub frontier:Vec<String>,
    pub truncated:bool,pub canonical_equivalent:bool,
    pub limitations:Vec<String>,
}
/// Topology-backed projection for the canonical candidate contract.
/// The full source CALL index can establish src/dst, depth, and BFS order,
/// but it cannot establish the lexical byte offset for every CALL site.
/// Preserve those offsets as null and retain the independent scanner report.
pub fn project_indexed_candidate_graph(root:&str,
    index:&crate::canonical_index::Traversal,scan:&TraceReport,
    max_depth:usize,max_nodes:usize)->serde_json::Value {
    let edges=index.call_edges.iter().map(|edge|serde_json::json!({
        "src":edge.src,"dst":edge.dst,
        "src_depth":edge.src_depth,"dst_depth":edge.dst_depth,
        "tree_edge":edge.tree_edge,
        "byte_offset":null,"kind":"indexed_dependency_graph",
    })).collect::<Vec<_>>();
    serde_json::json!({
        "root":root,
        "max_depth":max_depth,
        "max_nodes":max_nodes,
        "nodes":index.depths,
        "edges":edges,
        "unresolved":scan.unresolved,
        "frontier":index.frontier,
        "truncated":index.truncated,
        "canonical_equivalent":false,
        "source_scan_node_count":scan.nodes.len(),
        "source_scan_edge_count":scan.edges.len(),
        "limitations":[
            "Graph topology is proven by full-source index, not individual source CALL offsets.",
            "Index-only CALL byte offsets are unavailable (null); source-scanner evidence is separate.",
            "Graph parity does not establish CFG, condition, filter, lineage, or canonical artifact parity.",
        ],
    })
}

#[cfg(test)]
mod indexed_projection_tests {
    use super::*;
    #[test]
    fn index_projection_retains_all_proven_edges_without_inventing_offsets(){
        let index=crate::canonical_index::Traversal{
            depths:BTreeMap::from([
                ("Codeunit 80.A".into(),0),
                ("Codeunit 80.B".into(),0),
                ("Table 98.C".into(),1),
            ]),
            parents:BTreeMap::from([("Table 98.C".into(),"Codeunit 80.A".into())]),
            edges:vec![("Codeunit 80.A".into(),"Table 98.C".into())],
            call_edges:vec![crate::canonical_index::CanonicalCallEdge{
                src:"Codeunit 80.A".into(),dst:"Table 98.C".into(),
                src_depth:0,dst_depth:1,tree_edge:true,
            }],
            frontier:vec![],expanded:vec!["Codeunit 80.A".into()],
            truncated:false,completed_depth:1,unresolved:vec![],
            object_dispatch:vec![],omitted_root_count:0,
        };
        let scan=TraceReport{
            root:"Codeunit 80".into(),max_depth:2,max_nodes:1000,
            nodes:BTreeMap::from([("Codeunit 80.A".into(),0)]),
            edges:vec![],unresolved:vec![],frontier:vec![],
            truncated:false,canonical_equivalent:false,limitations:vec![],
        };
        let out=project_indexed_candidate_graph("Codeunit 80",&index,&scan,2,1000);
        assert_eq!(out["nodes"].as_object().unwrap().len(),3);
        assert_eq!(out["edges"].as_array().unwrap().len(),1);
        assert_eq!(out["edges"][0]["src"],"Codeunit 80.A");
        assert_eq!(out["edges"][0]["byte_offset"],serde_json::Value::Null);
        assert_eq!(out["source_scan_edge_count"],0);
        assert_eq!(out["canonical_equivalent"],false);
    }
}

#[derive(Clone)]
struct Summarized {
    signatures:Vec<ProcedureSignature>,
    typed:Vec<cross_object::TypedObjectCall>,
    local:Vec<local_invocations::LocalInvocation>,
    unknown:Vec<(String,String,String,usize)>,
}
fn summary(key:&ObjectKey,sources:&BTreeMap<ObjectKey,String>)
    ->Result<Summarized,String>
{
    let source=sources.get(key).ok_or_else(||format!("Source absent: {} {}",key.0,key.1))?;
    let signatures=procedure_signatures(source)?;
    let recovered=call_recovery::extract(source)?;
    let scoped=procedure_scopes::analyze(source,&recovered.calls)?;
    let typed=cross_object::analyze(source,&recovered.calls,&scoped)?;
    let mut typed_calls=typed.calls;
    // NAV Record variables may call custom Table procedures. Those are real
    // procedure edges, distinct from built-in Record methods such as MODIFY.
    let typed_offsets=typed_calls.iter().map(|c|c.byte_offset).collect::<BTreeSet<_>>();
    for (call,receiver) in recovered.calls.iter().zip(&scoped.receivers){
        let Some(table_id)=receiver.table_id else{continue;};
        if typed_offsets.contains(&call.byte_offset){continue;}
        if ["SETRANGE","SETFILTER","SETCURRENTKEY","SETVIEW","GET","FIND","FINDFIRST",
            "FINDLAST","FINDSET","NEXT","COUNT","ISEMPTY","MODIFY","MODIFYALL","INSERT",
            "DELETE","DELETEALL","RESET","INIT","VALIDATE","RENAME","CALCFIELDS",
            "CALCSUMS","TRANSFERFIELDS","LOCKTABLE","SETRECFILTER","COPYFILTER",
            "COPYFILTERS","MARK","MARKEDONLY","SETLOADFIELDS","LOADFIELDS","CHANGECOMPANY"]
            .contains(&call.method.to_ascii_uppercase().as_str()){continue;}
        typed_calls.push(cross_object::TypedObjectCall{
            caller_procedure:receiver.procedure.clone(),
            receiver:call.receiver.clone(),method:call.method.clone(),
            target:cross_object::ObjectTarget{object_type:"table".into(),object_id:table_id},
            arguments:call.arguments.clone(),byte_offset:call.byte_offset,
        });
    }
    let mut local=local_invocations::extract_for_graph(source,&scoped,&signatures)?;
    for call in &recovered.calls {
        if !(call.receiver.eq_ignore_ascii_case("SELF")||call.receiver.eq_ignore_ascii_case("THIS")){continue;}
        let matches=signatures.iter().filter(|sig|sig.name.eq_ignore_ascii_case(&call.method)).collect::<Vec<_>>();
        if matches.len()!=1||matches[0].parameters.len()!=call.arguments.len(){continue;}
        let Some(scope)=scoped.procedures.iter().find(|p|call.byte_offset>=p.start&&call.byte_offset<p.end) else{continue};
        local.push(local_invocations::LocalInvocation{
            caller:scope.procedure.clone(),callee:matches[0].name.clone(),
            byte_offset:call.byte_offset,arguments:call.arguments.clone(),
        });
    }
    local.sort_by_key(|c|c.byte_offset);
    let typed_offsets=typed_calls.iter().map(|c|c.byte_offset).collect::<BTreeSet<_>>();
    let unknown=recovered.calls.iter().filter(|site|!typed_offsets.contains(&site.byte_offset))
        .filter_map(|site|{
            let scope=scoped.procedures.iter().find(|p|
                site.byte_offset>=p.start&&site.byte_offset<p.end)?;
            if site.receiver.eq_ignore_ascii_case("SELF")||site.receiver.eq_ignore_ascii_case("THIS"){
                return None;
            }
            Some((scope.procedure.clone(),site.receiver.clone(),site.method.clone(),site.byte_offset))
        }).collect();
    Ok(Summarized{signatures,typed:typed_calls,local,unknown})
}
fn canonical_procedure<'a>(summ:&'a Summarized,name:&str)->Option<&'a str>{
    let mut matches=summ.signatures.iter().filter(|p|p.name.eq_ignore_ascii_case(name));
    let first=matches.next()?;
    if matches.next().is_some(){return None;}
    Some(first.name.as_str())
}
fn push_edge(src:&str,depth:usize,dst_key:&ObjectKey,callee:&str,
    site:usize,kind:&str,visited:&mut BTreeMap<String,usize>,
    todo:&mut VecDeque<(ObjectKey,String,usize)>,max_depth:usize,max_nodes:usize,
    edges:&mut Vec<TraceEdge>,frontier:&mut BTreeSet<String>,truncated:&mut bool)
{
    let dst=node_name(dst_key,callee);
    let child_depth=depth+1;
    let known_depth=visited.get(&dst).copied();
    if known_depth.is_none() {
        if child_depth>max_depth {frontier.insert(src.to_string());return;}
        if visited.len()>=max_nodes {
            frontier.insert(src.to_string());*truncated=true;return;
        }
        visited.insert(dst.clone(),child_depth);
        todo.push_back((dst_key.clone(),callee.to_string(),child_depth));
    }
    edges.push(TraceEdge{
        src:src.to_string(),dst,byte_offset:site,src_depth:depth,
        dst_depth:known_depth.unwrap_or(child_depth),
        tree_edge:known_depth.is_none(),kind:kind.to_string()
    });
}
/// Expand a bounded, explicitly typed procedure graph. Absent targets,
/// untyped receiver dispatch, or ambiguous signatures remain unresolved.
pub fn analyze(root:&ObjectKey,sources:&BTreeMap<ObjectKey,String>,
    max_depth:usize,max_nodes:usize)->Result<TraceReport,String>
{
    if max_nodes==0{return Err("max_nodes must be positive".into());}
    let mut cache=BTreeMap::<ObjectKey,Result<Summarized,String>>::new();
    let seed=summary(root,sources)?;
    let mut visited=BTreeMap::new();
    let mut todo=VecDeque::new();
    let mut frontier=BTreeSet::new();
    let mut truncated=false;
    // The Python canonical traversal seeds procedures in lexical node order,
    // then object-code and trigger scopes. Preserve the same root budget order.
    let mut roots=seed.signatures.iter().map(|sig|sig.name.clone()).collect::<Vec<_>>();
    roots.sort_by_key(|name|node_name(root,name));
    roots.dedup_by(|a,b|a.eq_ignore_ascii_case(b));
    for proc in roots {
        let id=node_name(root,&proc);
        if visited.contains_key(&id){continue;}
        if visited.len()>=max_nodes {frontier.insert(id);truncated=true;continue;}
        visited.insert(id.clone(),0);
        todo.push_back((root.clone(),proc,0));
    }
    for scope in [format!("{} {}",root.0.to_ascii_titlecase(),root.1),
                  format!("{} {} TRIGGERS",root.0.to_ascii_titlecase(),root.1)]{
        if visited.len()>=max_nodes {frontier.insert(scope);truncated=true;continue;}
        visited.insert(scope,0);
    }
    cache.insert(root.clone(),Ok(seed));
    let (mut edges,mut unresolved)=(Vec::new(),Vec::new());
    while let Some((key,procedure,depth))=todo.pop_front() {
        let src=node_name(&key,&procedure);
        let current=cache.entry(key.clone()).or_insert_with(||summary(&key,sources)).clone();
        let Ok(current)=current else {
            unresolved.push(TraceGap{caller:src,receiver:String::new(),method:String::new(),
                byte_offset:0,category:"object_source_or_scope_unavailable".into()});
            continue;
        };
        for local in current.local.iter().filter(|c|c.caller.eq_ignore_ascii_case(&procedure)) {
            if let Some(callee)=canonical_procedure(&current,&local.callee){
                push_edge(&src,depth,&key,callee,local.byte_offset,"local_signature",
                    &mut visited,&mut todo,max_depth,max_nodes,&mut edges,&mut frontier,&mut truncated);
            }
        }
        for call in current.typed.iter().filter(|c|c.caller_procedure.as_deref()
            .is_some_and(|p|p.eq_ignore_ascii_case(&procedure))) {
            let target=(call.target.object_type.to_ascii_lowercase(),call.target.object_id);
            let other=cache.entry(target.clone()).or_insert_with(||summary(&target,sources)).clone();
            let Ok(other)=other else{
                unresolved.push(TraceGap{caller:src.clone(),receiver:call.receiver.clone(),
                    method:call.method.clone(),byte_offset:call.byte_offset,
                    category:"callee_source_or_scope_unavailable".into()});
                continue;
            };
            if let Some(callee)=canonical_procedure(&other,&call.method) {
                push_edge(&src,depth,&target,callee,call.byte_offset,"typed_target_signature",
                    &mut visited,&mut todo,max_depth,max_nodes,&mut edges,&mut frontier,&mut truncated);
            }else{
                unresolved.push(TraceGap{caller:src.clone(),receiver:call.receiver.clone(),
                    method:call.method.clone(),byte_offset:call.byte_offset,
                    category:"callee_signature_missing_or_ambiguous".into()});
            }
        }
        for (caller,receiver,method,byte_offset) in current.unknown.iter()
            .filter(|(caller,_,_,_)|caller.eq_ignore_ascii_case(&procedure)){
            // Record operations must not become invented procedure edges.
            if ["SETRANGE","SETFILTER","MODIFY","VALIDATE","GET","FIND","FINDSET",
                "INSERT","DELETE","RESET","INIT","CALCFIELDS","TRANSFERFIELDS"]
                .contains(&method.to_ascii_uppercase().as_str()){continue;}
            unresolved.push(TraceGap{caller:node_name(&key,caller),receiver:receiver.clone(),
                method:method.clone(),byte_offset:*byte_offset,
                category:"receiver_target_unverified".into()});
        }
    }
    // The canonical Global Analysis CALL index stores one src/dst relation
    // per pair, not one edge for each syntactic occurrence of the call.
    edges.sort_by(|a,b|(&a.src,&a.dst,a.byte_offset).cmp(&(&b.src,&b.dst,b.byte_offset)));
    edges.dedup_by(|a,b|a.src==b.src&&a.dst==b.dst);
    Ok(TraceReport{
        root:format!("{} {}",root.0.to_ascii_titlecase(),root.1),
        max_depth,max_nodes,nodes:visited,edges,unresolved,
        frontier:frontier.into_iter().collect(),truncated,canonical_equivalent:false,
        limitations:vec![
            "Source-level evidence only; Python canonical graph identity/edge equivalence not established.".into(),
            "Only explicit typed object receivers and standalone unique local procedure calls are connected.".into(),
            "No proof of executable CALL paths, implicit WITH dispatch, runtime builtins or argument binding.".into(),
        ],
    })
}
#[cfg(test)]
mod tests{
    use super::*;
    #[test]
    fn resolves_typed_two_object_and_local_edges_without_inventing_missing_target(){
        let a="OBJECT Codeunit 80 A\nPROCEDURE Go@1();\nVAR\nB : Codeunit 81;\nBEGIN\nB.Change();\nLocal();\nEND;\nPROCEDURE Local@2();\nBEGIN\nEND;";
        let b="OBJECT Codeunit 81 B\nPROCEDURE Change@1();\nBEGIN\nEND;";
        let sources=BTreeMap::from([
            (("codeunit".into(),80),a.into()),(("codeunit".into(),81),b.into())
        ]);
        let result=analyze(&("codeunit".into(),80),&sources,2,50).unwrap();
        assert_eq!(result.edges.len(),2);
        assert!(result.edges.iter().any(|e|e.dst=="Codeunit 81.Change"));
        assert!(result.edges.iter().any(|e|e.dst=="Codeunit 80.Local"));
        assert_eq!(result.nodes["Codeunit 81.Change"],1);
        assert!(!result.canonical_equivalent);
    }
    #[test]
    fn repeated_calls_do_not_duplicate_canonical_pair_edges(){
        let src="OBJECT Codeunit 80 A\nPROCEDURE Run@1();\nBEGIN\nHelper();\nHelper();\nEND;\nPROCEDURE Helper@2();\nBEGIN\nEND;";
        let sources=BTreeMap::from([(("codeunit".into(),80),src.into())]);
        let result=analyze(&("codeunit".into(),80),&sources,2,50).unwrap();
        assert_eq!(result.edges.iter().filter(|e|e.src=="Codeunit 80.Run"&&e.dst=="Codeunit 80.Helper").count(),1);
    }
    #[test]
    fn record_custom_table_method_is_a_typed_procedure_edge(){
        let a="OBJECT Codeunit 80 A\nPROCEDURE Post@1();\nVAR\nLine : Record 1003;\nBEGIN\nLine.UpdateQtyToInvoice();\nLine.MODIFY();\nEND;";
        let b="OBJECT Table 1003 B\nPROCEDURE UpdateQtyToInvoice@1();\nBEGIN\nEND;";
        let sources=BTreeMap::from([(("codeunit".into(),80),a.into()),(("table".into(),1003),b.into())]);
        let report=analyze(&("codeunit".into(),80),&sources,2,50).unwrap();
        assert!(report.edges.iter().any(|e|e.dst=="Table 1003.UpdateQtyToInvoice"));
        assert!(!report.edges.iter().any(|e|e.dst.ends_with(".MODIFY")));
    }
    #[test]
    fn explicit_self_receiver_has_local_procedure_edge(){
        let src="OBJECT Codeunit 80 Test\nPROCEDURE Go@1();\nBEGIN\nSELF.Helper();\nEND;\nPROCEDURE Helper@2();\nBEGIN\nEND;";
        let sources=BTreeMap::from([(("codeunit".into(),80),src.into())]);
        let result=analyze(&("codeunit".into(),80),&sources,2,50).unwrap();
        assert!(result.edges.iter().any(|e|e.src=="Codeunit 80.Go"&&e.dst=="Codeunit 80.Helper"));
    }
    #[test]
    fn canonical_root_scopes_and_shortest_existing_node_depth_are_kept(){
        let a="OBJECT Codeunit 80 A\nPROCEDURE Go@1();\nVAR\nB : Codeunit 81;\nBEGIN\nB.Back();\nEND;";
        let b="OBJECT Codeunit 81 B\nPROCEDURE Back@1();\nVAR\nA : Codeunit 80;\nBEGIN\nA.Go();\nEND;";
        let sources=BTreeMap::from([(("codeunit".into(),80),a.into()),(("codeunit".into(),81),b.into())]);
        let report=analyze(&("codeunit".into(),80),&sources,2,50).unwrap();
        assert_eq!(report.nodes["Codeunit 80"],0);
        assert_eq!(report.nodes["Codeunit 80 TRIGGERS"],0);
        assert!(report.edges.iter().any(|e|e.src=="Codeunit 81.Back"&&e.dst=="Codeunit 80.Go"&&e.dst_depth==0&&!e.tree_edge));
    }
    #[test]
    fn caps_cross_object_cycles_and_retains_frontier(){
        let a="OBJECT Codeunit 80 A\nPROCEDURE Go@1();\nVAR\nB : Codeunit 81;\nBEGIN\nB.Change();\nEND;";
        let b="OBJECT Codeunit 81 B\nPROCEDURE Change@1();\nVAR\nA : Codeunit 80;\nBEGIN\nA.Go();\nEND;";
        let sources=BTreeMap::from([
            (("codeunit".into(),80),a.into()),(("codeunit".into(),81),b.into())
        ]);
        let report=analyze(&("codeunit".into(),80),&sources,1,50).unwrap();
        assert_eq!(report.nodes.len(),4);
        // Canonical depth-boundary closed cycles are complete, not truncated.
        assert!(!report.truncated);
        assert!(report.frontier.is_empty());
        assert!(report.edges.iter().any(|e|e.src=="Codeunit 81.Change"&&e.dst=="Codeunit 80.Go"));
    }
}
