//! Conservative native CALL argument binding and transitive VAR propagation.
//! Unknown or ambiguous symbols are retained as unresolved, never silently guessed.
use crate::bindings::FormalParameter;
use serde::{Deserialize, Serialize};
use std::collections::{BTreeMap, BTreeSet, VecDeque};

#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize)]
pub struct BoundArgument {
    pub formal: String,
    pub actual: String,
    pub by_ref: bool,
    pub resolved_type: Option<String>,
    pub type_matches: Option<bool>,
}

pub fn split_actual_arguments(input: &str) -> Result<Vec<String>, String> {
    if input.trim().is_empty() { return Ok(Vec::new()); }
    let mut args=Vec::new();
    let mut start=0;
    let mut depth=0usize;
    let mut quote=false;
    let mut chars=input.char_indices().peekable();
    while let Some((pos,c))=chars.next() {
        if c=='\'' {
            if quote && chars.peek().is_some_and(|(_,n)|*n=='\'') { chars.next(); }
            else { quote=!quote; }
        } else if !quote {
            match c {
                '('|'[' => depth+=1,
                ')'|']' => depth=depth.checked_sub(1).ok_or("Unbalanced closing delimiter")?,
                ',' if depth==0 => {
                    let value=input[start..pos].trim();
                    if value.is_empty() { return Err("Empty actual argument".into()); }
                    args.push(value.to_string());
                    start=pos+1;
                }
                _=>{}
            }
        }
    }
    if quote || depth!=0 { return Err("Unterminated actual argument expression".into()); }
    let last=input[start..].trim();
    if last.is_empty() { return Err("Empty trailing actual argument".into()); }
    args.push(last.to_string());
    Ok(args)
}

pub fn bind_call(
    formals: &[FormalParameter],
    actuals: &[String],
    symbols: &BTreeMap<String,String>,
) -> Result<Vec<BoundArgument>,String> {
    if formals.len()!=actuals.len() {
        return Err(format!("Argument count mismatch: expected {}, got {}",formals.len(),actuals.len()));
    }
    Ok(formals.iter().zip(actuals).map(|(formal,actual)| {
        let resolved_type=symbols.get(&actual.to_ascii_lowercase()).cloned();
        let type_matches=resolved_type.as_ref().map(|t|t.eq_ignore_ascii_case(&formal.type_name));
        BoundArgument { formal:formal.name.clone(),actual:actual.clone(),by_ref:formal.by_ref,resolved_type,type_matches }
    }).collect())
}

/// Propagate known VAR mutations across directed caller -> callee binding edges.
/// The graph is finite; cycles converge via a monotone set union.
pub fn propagate_mutations(
    direct: &BTreeMap<String,BTreeSet<String>>,
    edges: &BTreeMap<String,Vec<(String,String,String)>>,
) -> BTreeMap<String,BTreeSet<String>> {
    let mut effects=direct.clone();
    let mut nodes=BTreeSet::new();
    nodes.extend(direct.keys().cloned());
    for (caller, bindings) in edges {
        nodes.insert(caller.clone());
        for (callee,_,_) in bindings { nodes.insert(callee.clone()); }
    }
    let mut reverse:BTreeMap<String,BTreeSet<String>>=BTreeMap::new();
    for (caller,bindings) in edges {
        for (callee,_,_) in bindings { reverse.entry(callee.clone()).or_default().insert(caller.clone()); }
    }
    let mut pending:VecDeque<String>=nodes.iter().cloned().collect();
    let mut queued=nodes;
    while let Some(caller)=pending.pop_front() {
        queued.remove(&caller);
        let mut updated=effects.get(&caller).cloned().unwrap_or_default();
        if let Some(bindings)=edges.get(&caller) {
            for (callee,formal,actual) in bindings {
                if effects.get(callee).is_some_and(|set|set.contains(formal)) { updated.insert(actual.clone()); }
            }
        }
        if effects.get(&caller)!=Some(&updated) {
            effects.insert(caller.clone(),updated);
            if let Some(parents)=reverse.get(&caller) {
                for parent in parents {
                    if queued.insert(parent.clone()) { pending.push_back(parent.clone()); }
                }
            }
        }
    }
    effects
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn actuals_respect_nested_calls_and_quotes() {
        assert_eq!(split_actual_arguments("Header, Calc(1,2), 'a,b'").unwrap(),
            vec!["Header","Calc(1,2)","'a,b'"]);
        assert!(split_actual_arguments("Header,").is_err());
    }
    #[test]
    fn binds_typed_var_without_guessing() {
        let formal=FormalParameter{name:"Header".into(),by_ref:true,type_name:"Record 36".into()};
        let symbols=BTreeMap::from([("salesheader".into(),"Record 36".into())]);
        let result=bind_call(&[formal],&["SalesHeader".into()],&symbols).unwrap();
        assert_eq!(result[0].type_matches,Some(true));
        assert!(result[0].by_ref);
    }
    #[test]
    fn propagates_across_cycles() {
        let direct=BTreeMap::from([("C".into(),BTreeSet::from(["z".into()]))]);
        let edges=BTreeMap::from([
            ("A".into(),vec![("B".into(),"y".into(),"x".into())]),
            ("B".into(),vec![("C".into(),"z".into(),"y".into()),("A".into(),"x".into(),"other".into())])
        ]);
        let result=propagate_mutations(&direct,&edges);
        assert!(result["A"].contains("x"));
        assert!(result["B"].contains("y"));
    }
}

/// A resolved CALL binding is eligible for VAR propagation only when the
/// actual argument is a known variable of a matching type.
pub fn validated_var_edges(
    caller: &str,
    callee: &str,
    arguments: &[BoundArgument],
) -> Result<Vec<(String,String,String)>,String> {
    let mut result=Vec::new();
    for arg in arguments {
        if !arg.by_ref { continue; }
        if arg.type_matches!=Some(true) {
            return Err(format!("Unresolved VAR binding {} -> {}: {}",caller,callee,arg.formal));
        }
        if !arg.actual.chars().all(|c|c.is_ascii_alphanumeric()||c=='_')
            || arg.actual.chars().next().is_some_and(|c|c.is_ascii_digit()) {
            return Err(format!("Non-variable VAR actual: {}",arg.actual));
        }
        result.push((callee.to_string(),arg.formal.clone(),arg.actual.clone()));
    }
    Ok(result)
}

#[cfg(test)]
mod binding_gate_tests {
    use super::*;
    #[test]
    fn rejects_ambiguous_var_bindings() {
        let unresolved=BoundArgument {formal:"H".into(),actual:"Header".into(),by_ref:true,resolved_type:None,type_matches:None};
        assert!(validated_var_edges("A","B",&[unresolved]).is_err());
    }
    #[test]
    fn accepts_known_var_bindings_only() {
        let known=BoundArgument {formal:"H".into(),actual:"Header".into(),by_ref:true,resolved_type:Some("Record 36".into()),type_matches:Some(true)};
        assert_eq!(validated_var_edges("A","B",&[known]).unwrap(),vec![("B".into(),"H".into(),"Header".into())]);
    }
}
