//! Conservative C/AL procedure CFG. Edges are source-evidenced, not runtime proofs.
//! Unsupported constructs remain explicitly noncanonical.
use crate::procedure_scopes::ScopedAnalysis;
use regex::Regex;
use serde::{Deserialize,Serialize};
use std::collections::{BTreeSet,VecDeque};

#[derive(Debug,Clone,Serialize,Deserialize)]
pub struct Edge { pub to:usize, pub predicate:Option<String> }
#[derive(Debug,Clone,Serialize,Deserialize)]
pub struct Node {
    pub id:usize, pub kind:String, pub start:usize, pub end:usize,
    pub expression:Option<String>, pub edges:Vec<Edge>,
    pub required_path_predicates:Vec<String>,
}
#[derive(Debug,Clone,Serialize,Deserialize)]
pub struct ProcedureGraph {
    pub procedure:String, pub entry:usize, pub exit:usize,
    pub nodes:Vec<Node>, pub unmodeled:Vec<String>,
    pub canonical_complete:bool,
}
#[derive(Debug,Clone)]
struct Tok { word:String, start:usize, end:usize }
enum Statement {
    Sequence(Vec<Statement>),
    Atomic(usize,usize,String),
    Decision(usize,String,Box<Statement>,Option<Box<Statement>>),
    Loop(usize,String,Box<Statement>),
    Repeat(usize,String,Box<Statement>),
    Dispatch(usize,String,Vec<(String,Statement)>),
    Terminate(usize,usize),
}
struct Parser<'a> {
    source:&'a str, tokens:Vec<Tok>, cursor:usize, unmodeled:Vec<String>,
}
impl<'a> Parser<'a> {
    fn at(&self,word:&str)->bool{
        self.tokens.get(self.cursor).is_some_and(|t|t.word.eq_ignore_ascii_case(word))
    }
    fn eat(&mut self,word:&str)->bool{
        if self.at(word){self.cursor+=1;true}else{false}
    }
    fn position(&self)->usize{self.tokens.get(self.cursor).map_or(self.source.len(),|t|t.start)}
    fn span(&self,at:usize)->usize{self.tokens.get(at).map_or(self.source.len(),|t|t.start)}
    fn expression_until(&mut self,keyword:&str)->Option<String>{
        let start=self.position();
        let mut depth=0usize;
        while let Some(tok)=self.tokens.get(self.cursor){
            if depth==0&&tok.word.eq_ignore_ascii_case(keyword){
                let result=self.source.get(start..tok.start)?.trim().to_string();
                self.cursor+=1;
                return Some(result);
            }
            if tok.word=="("{depth+=1;}
            if tok.word==")"{depth=depth.saturating_sub(1);}
            self.cursor+=1;
        }
        None
    }
    fn seq(&mut self)->Statement{
        let mut children=Vec::new();
        while self.cursor<self.tokens.len()&&!self.at("END")&&!self.at("UNTIL")&&!self.at("ELSE"){
            if self.eat(";"){continue;}
            let before=self.cursor;
            children.push(self.statement());
            if self.cursor==before {
                self.unmodeled.push(format!("Parser stalled at {}",self.position()));
                self.cursor+=1;
            }
        }
        Statement::Sequence(children)
    }
    fn atomic(&mut self)->Statement{
        let start=self.position();
        let first=self.tokens.get(self.cursor).map(|x|x.word.to_ascii_uppercase()).unwrap_or_default();
        let mut depth=0usize;
        while let Some(tok)=self.tokens.get(self.cursor){
            let word=tok.word.to_ascii_uppercase();
            if depth==0&&matches!(word.as_str(),";"|"END"|"ELSE"|"UNTIL"){break;}
            if word=="("{depth+=1;}
            if word==")"{depth=depth.saturating_sub(1);}
            self.cursor+=1;
        }
        let end=self.tokens.get(self.cursor).map_or(self.source.len(),|t|t.start);
        if start==end&&self.cursor<self.tokens.len(){self.cursor+=1;}
        if first=="EXIT"||first=="ERROR" {Statement::Terminate(start,end)}
        else {Statement::Atomic(start,end,first)}
    }
    fn statement(&mut self)->Statement{
        let start=self.position();
        if self.eat("BEGIN"){
            let seq=self.seq();
            if !self.eat("END"){self.unmodeled.push(format!("Unclosed BEGIN at {start}"));}
            return seq;
        }
        if self.eat("IF"){
            let Some(cond)=self.expression_until("THEN") else {
                self.unmodeled.push(format!("IF without THEN at {start}"));
                return Statement::Atomic(start,self.position(),"unknown".into());
            };
            let yes=Box::new(self.statement());
            let no=if self.eat("ELSE"){Some(Box::new(self.statement()))}else{None};
            return Statement::Decision(start,cond,yes,no);
        }
        let for_loop=self.at("FOR");
        if self.eat("WHILE")||self.eat("FOR"){
            let Some(cond)=self.expression_until("DO") else {
                self.unmodeled.push(format!("Loop without DO at {start}"));
                return Statement::Atomic(start,self.position(),"unknown".into());
            };
            // FOR i := from TO/DOWNTO to is not a Boolean predicate.
            // Preserve iteration/termination as symbolic control-flow edges.
            let condition=if for_loop{format!("FOR {cond}")}else{cond};
            return Statement::Loop(start,condition,Box::new(self.statement()));
        }
        if self.eat("WITH"){
            let Some(_)=self.expression_until("DO") else {
                self.unmodeled.push(format!("WITH without DO at {start}"));
                return Statement::Atomic(start,self.position(),"unknown".into());
            };
            self.unmodeled.push(format!("WITH implicit receiver at {start}"));
            return self.statement();
        }
        if self.eat("REPEAT"){
            let inner=self.seq();
            if !self.eat("UNTIL"){self.unmodeled.push(format!("REPEAT without UNTIL at {start}"));}
            let expr=self.expression_until(";").unwrap_or_else(||{
                self.unmodeled.push(format!("UNTIL without terminator at {start}"));
                "unknown".into()
            });
            return Statement::Repeat(start,expr,Box::new(inner));
        }
        if self.eat("CASE"){
            let expr=self.expression_until("OF").unwrap_or_else(||{
                self.unmodeled.push(format!("CASE without OF at {start}"));
                "unknown".into()
            });
            let mut branches=Vec::new();
            while self.cursor<self.tokens.len()&&!self.at("END"){
                if self.eat(";"){continue;}
                // C/AL CASE ELSE has no colon. Preserve the default branch
                // rather than searching across END for a non-existent ':'.
                if self.eat("ELSE"){
                    let branch=self.statement();
                    branches.push(("ELSE".into(),branch));
                    self.eat(";");
                    break;
                }
                let Some(label)=self.expression_until(":") else {
                    self.unmodeled.push(format!("Unparsed CASE arm at {}",self.position()));
                    break;
                };
                let branch=self.statement();
                branches.push((label,branch));
                self.eat(";");
            }
            if !self.eat("END"){self.unmodeled.push(format!("CASE without END at {start}"));}
            return Statement::Dispatch(start,expr,branches);
        }
        self.atomic()
    }
}
struct Builder { nodes:Vec<Node>, exit:usize }
impl Builder {
    fn new(end:usize)->Self{
        Self{nodes:vec![Node{id:0,kind:"exit".into(),start:end,end,
            expression:None,edges:Vec::new(),required_path_predicates:Vec::new()}],exit:0}
    }
    fn node(&mut self,kind:&str,start:usize,end:usize,expression:Option<String>,edges:Vec<Edge>)->usize{
        let id=self.nodes.len();
        self.nodes.push(Node{id,kind:kind.into(),start,end,expression,edges,required_path_predicates:Vec::new()});
        id
    }
    fn edge(to:usize,predicate:Option<String>)->Edge{Edge{to,predicate}}
    fn emit(&mut self,stmt:&Statement,next:usize)->usize{
        match stmt{
            Statement::Sequence(children)=>{
                let mut following=next;
                for child in children.iter().rev(){following=self.emit(child,following);}
                following
            }
            Statement::Atomic(start,end,kind)=>self.node(kind,*start,*end,None,vec![Self::edge(next,None)]),
            Statement::Terminate(start,end)=>self.node("exit_statement",*start,*end,None,vec![Self::edge(self.exit,None)]),
            Statement::Decision(at,expr,yes,no)=>{
                let left=self.emit(yes,next);
                let right=no.as_ref().map_or(next,|other|self.emit(other,next));
                self.node("if",*at,*at,Some(expr.clone()),vec![
                    Self::edge(left,Some(expr.clone())),
                    Self::edge(right,Some(format!("NOT ({expr})"))),
                ])
            }
            Statement::Loop(at,expr,body)=>{
                let guard=self.node("loop",*at,*at,Some(expr.clone()),Vec::new());
                let child=self.emit(body,guard);
                self.nodes[guard].edges=if expr.starts_with("FOR "){
                    vec![Self::edge(child,Some(format!("ITERATION ({expr})"))),
                        Self::edge(next,Some(format!("FINISHED ({expr})")))]
                }else{
                    vec![Self::edge(child,Some(expr.clone())),
                        Self::edge(next,Some(format!("NOT ({expr})")))]
                };
                guard
            }
            Statement::Repeat(at,expr,body)=>{
                let guard=self.node("until",*at,*at,Some(expr.clone()),Vec::new());
                let child=self.emit(body,guard);
                self.nodes[guard].edges=vec![Self::edge(next,Some(expr.clone())),
                    Self::edge(child,Some(format!("NOT ({expr})")))];
                child
            }
            Statement::Dispatch(at,expr,branches)=>{
                let has_else=branches.iter().any(|(label,_)|label=="ELSE");
                let mut edges=branches.iter().map(|(label,arm)|
                    Self::edge(self.emit(arm,next),
                        Some(if label=="ELSE" {format!("CASE ELSE ({expr})")}
                            else {format!("({expr}) IN ({label})")})))
                    .collect::<Vec<_>>();
                // Only CASE without ELSE has an implicit fall-through.
                if !has_else{edges.push(Self::edge(next,None));}
                self.node("case",*at,*at,Some(expr.clone()),edges)
            }
        }
    }
    fn required_paths(&mut self,entry:usize){
        let mut states:Vec<Option<BTreeSet<String>>>=vec![None;self.nodes.len()];
        states[entry]=Some(BTreeSet::new());
        let mut todo=VecDeque::from([entry]);
        while let Some(id)=todo.pop_front(){
            let Some(prior)=states[id].clone() else{continue};
            for edge in self.nodes[id].edges.clone(){
                let mut candidate=prior.clone();
                if let Some(test)=edge.predicate{candidate.insert(test);}
                let updated=match &states[edge.to]{
                    Some(before)=>before.intersection(&candidate).cloned().collect(),
                    None=>candidate,
                };
                if states[edge.to].as_ref()!=Some(&updated){
                    states[edge.to]=Some(updated);
                    todo.push_back(edge.to);
                }
            }
        }
        for (node,context) in self.nodes.iter_mut().zip(states){
            node.required_path_predicates=context.unwrap_or_default().into_iter().collect();
        }
    }
}
pub fn analyze(source:&str,scoped:&ScopedAnalysis)->Result<Vec<ProcedureGraph>,String>{
    let masked=crate::cross_object_effects::mask_non_code(source);
    let lexer=Regex::new(r"(?i)[A-Za-z_][A-Za-z_0-9]*|[0-9]+|[;:(),]").map_err(|e|e.to_string())?;
    let begin_keyword=Regex::new(r"(?i)\bBEGIN\b").map_err(|e|e.to_string())?;
    let mut output=Vec::new();
    for scope in &scoped.procedures{
        let section=&masked[scope.start..scope.end];
        let Some(begin)=begin_keyword.find(section) else{continue};
        let body=&section[begin.start()..];
        let tokens=lexer.find_iter(body).map(|m|Tok{
            word:m.as_str().to_string(),start:scope.start+begin.start()+m.start(),
            end:scope.start+begin.start()+m.end(),
        }).collect::<Vec<_>>();
        let mut parser=Parser{source,tokens,cursor:0,unmodeled:Vec::new()};
        let stmt=parser.statement();
        // A lexical parse that stops early must never be reported as complete
        // CFG evidence. Keep the prefix graph but record the unparsed suffix.
        while parser.eat(";"){}
        if parser.cursor<parser.tokens.len(){
            parser.unmodeled.push(format!("Unparsed procedure suffix at {}",parser.position()));
        }
        let mut builder=Builder::new(scope.end);
        let entry=builder.emit(&stmt,builder.exit);
        builder.required_paths(entry);
        output.push(ProcedureGraph{
            procedure:scope.procedure.clone(),entry,exit:builder.exit,nodes:builder.nodes,
            canonical_complete:false,unmodeled:parser.unmodeled,
        });
    }
    Ok(output)
}
/// Some(empty) proves that the parsed operation has no mandatory guard.
/// None means it could not be mapped to a modeled statement.
pub fn guard_context(graphs:&[ProcedureGraph],procedure:&str,offset:usize)->Option<Vec<String>>{
    let graph=graphs.iter().find(|g|g.procedure.eq_ignore_ascii_case(procedure))?;
    let node=graph.nodes.iter().filter(|node|node.start<=offset&&offset<node.end)
        .min_by_key(|node|node.end.saturating_sub(node.start))?;
    Some(node.required_path_predicates.clone())
}
pub fn predicate_for_offset(graphs:&[ProcedureGraph],procedure:&str,offset:usize)->Option<String>{
    guard_context(graphs,procedure,offset)
        .filter(|conditions|!conditions.is_empty()).map(|conditions|conditions.join(" AND "))
}
#[cfg(test)]
mod tests {
    use super::*;
    use crate::{call_sites,procedure_scopes};
    fn graph(src:&str)->ProcedureGraph{
        let calls=call_sites::extract_call_sites(src).unwrap();
        let scoped=procedure_scopes::analyze(src,&calls).unwrap();
        analyze(src,&scoped).unwrap().remove(0)
    }
    #[test]
    fn if_else_branches_have_distinct_path_guards(){
        let g=graph("PROCEDURE Run@1();\nBEGIN\nIF Flag THEN BEGIN\nH.MODIFY();\nEND ELSE BEGIN\nH.INSERT();\nEND;\nH.FINDSET();\nEND;");
        assert!(g.nodes.iter().any(|n|n.kind=="H"&&n.required_path_predicates.contains(&"Flag".into())));
        assert!(g.nodes.iter().any(|n|n.kind=="H"&&n.required_path_predicates.contains(&"NOT (Flag)".into())));
        assert!(g.nodes.iter().any(|n|n.kind=="H"&&n.required_path_predicates.is_empty()));
    }
    #[test]
    fn loop_body_has_condition_and_exit_has_fallthrough(){
        let g=graph("PROCEDURE Run@1();\nBEGIN\nWHILE Flag DO BEGIN\nH.MODIFY();\nEND;\nH.FINDSET();\nEND;");
        assert!(g.nodes.iter().any(|n|n.kind=="loop"));
        assert!(g.nodes.iter().any(|n|n.kind=="H"&&n.required_path_predicates.contains(&"Flag".into())));
    }
    #[test]
    fn case_else_without_colon_creates_explicit_default_edge(){
        let g=graph("PROCEDURE Run@1();\nBEGIN\nCASE X OF\n  1: H.MODIFY();\n  ELSE H.INSERT();\nEND;\nH.FINDSET();\nEND;");
        let dispatch=g.nodes.iter().find(|n|n.kind=="case").unwrap();
        assert_eq!(dispatch.edges.len(),2);
        assert!(dispatch.edges.iter().any(|e|e.predicate.as_deref()==Some("CASE ELSE (X)")));
        assert!(g.unmodeled.is_empty(),"{:?}",g.unmodeled);
    }
    #[test]
    fn trailing_unparsed_tokens_are_reported_fail_closed(){
        let g=graph("PROCEDURE Run@1();\nBEGIN\nH.MODIFY();\nEND;\nEND;");
        assert!(g.unmodeled.iter().any(|reason|reason.starts_with("Unparsed procedure suffix")));
        assert!(!g.canonical_complete);
    }
    #[test]
    fn for_loop_uses_symbolic_iteration_and_not_boolean_negation(){
        let g=graph("PROCEDURE Run@1();\nBEGIN\nFOR I := 1 TO 3 DO BEGIN\nH.MODIFY();\nEND;\nH.FINDSET();\nEND;");
        let loop_node=g.nodes.iter().find(|n|n.kind=="loop").unwrap();
        assert!(loop_node.edges.iter().any(|e|e.predicate.as_deref().is_some_and(|p|p.starts_with("ITERATION (FOR "))));
        assert!(loop_node.edges.iter().any(|e|e.predicate.as_deref().is_some_and(|p|p.starts_with("FINISHED (FOR "))));
        assert!(loop_node.edges.iter().all(|e|!e.predicate.as_deref().unwrap_or("").starts_with("NOT (FOR ")));
    }
    #[test]
    fn repeat_and_case_create_branch_nodes(){
        let g=graph("PROCEDURE Run@1();\nBEGIN\nREPEAT H.MODIFY(); UNTIL Done;\nCASE X OF\n  1: H.INSERT();\n  2: H.DELETE();\nEND;\nEND;");
        assert!(g.nodes.iter().any(|n|n.kind=="until"));
        assert!(g.nodes.iter().any(|n|n.kind=="case"));
        assert!(!g.canonical_complete);
    }
}
