//! Python branch_effects.summarize_all_branch_effects exact static semantics.
//! Enumerates recognizable source effects under unknown IF/CASE paths without
//! claiming that the NAV runtime executed any branch.
use regex::Regex;
use serde_json::{json,Value};
use std::collections::BTreeMap;
use std::sync::OnceLock;

fn patterns()->&'static [(&'static str,Regex)]{
    static ONCE:OnceLock<Vec<(&'static str,Regex)>>=OnceLock::new();
    ONCE.get_or_init(||[
        ("error",r"\bERROR\s*\("),
        ("message",r"\bMESSAGE\s*\("),
        ("confirmation",r"\bCONFIRM\s*\("),
        ("exit",r"\bEXIT\s*(?:\([^;]*\))?\s*;?"),
        ("commit",r"\bCOMMIT\s*;"),
        ("record_write",r"\b[A-Za-z_][A-Za-z0-9_@]*\s*\.\s*(?:INSERT|MODIFY|DELETE|RENAME|DELETEALL|MODIFYALL)\s*(?:\(|;|$)"),
        ("record_validation",r"\b[A-Za-z_][A-Za-z0-9_@]*\s*\.\s*(?:VALIDATE|TESTFIELD|FIELDERROR)\s*\("),
        ("record_filter",r"\b[A-Za-z_][A-Za-z0-9_@]*\s*\.\s*(?:SETRANGE|SETFILTER|RESET|SETCURRENTKEY)\s*(?:\(|;|$)"),
        ("record_lookup",r"\b[A-Za-z_][A-Za-z0-9_@]*\s*\.\s*(?:GET|FIND|FINDFIRST|FINDLAST|FINDSET|ISEMPTY|COUNT)\s*(?:\(|;|$)"),
        ("record_calculation",r"\b[A-Za-z_][A-Za-z0-9_@]*\s*\.\s*(?:CALCFIELDS|CALCSUMS)\s*\("),
        ("object_run",r"\b(?:CODEUNIT|REPORT|PAGE)\s*\.\s*RUN\w*\s*\("),
    ].into_iter().map(|(name,p)|(
        name,Regex::new(&format!("(?i){p}")).expect("Static valid branch effect regex")
    )).collect()).as_slice()
}
pub fn summarize_all(nodes:&Value)->Vec<Value>{
    fn walk(node:&Value,path:&[String],certainty:&str,effects:&mut Vec<Value>){
        match node{
            Value::Array(children)=>for child in children{walk(child,path,certainty,effects);},
            Value::Object(fields)=>{
                let kind=fields.get("type").and_then(Value::as_str).unwrap_or("");
                match kind{
                    "statement"=>{
                        let source=fields.get("source").and_then(Value::as_str).unwrap_or("");
                        for (action,re) in patterns(){
                            if re.is_match(source){
                                effects.push(json!({
                                    "action":action,"source":source,
                                    "line_start":fields.get("line_start"),
                                    "line_end":fields.get("line_end"),
                                    "branch_path":path,"certainty":certainty,
                                    "runtime_executed":false
                                }));
                            }
                        }
                    },
                    "block"=>walk(fields.get("children").unwrap_or(&Value::Null),
                        path,certainty,effects),
                    "if"=>{
                        let condition=fields.get("condition").and_then(Value::as_str)
                            .unwrap_or("").trim();
                        let mut branch=path.to_vec();
                        branch.push(format!("IF ({condition}) THEN"));
                        walk(fields.get("true_branch").unwrap_or(&Value::Null),
                            &branch,"condition_not_evaluated",effects);
                        if let Some(node)=fields.get("false_branch").filter(|v|!v.is_null()){
                            let mut branch=path.to_vec();
                            branch.push(format!("IF ({condition}) ELSE"));
                            walk(node,&branch,"condition_not_evaluated",effects);
                        }
                    },
                    "case"=>{
                        let expr=fields.get("expression").and_then(Value::as_str)
                            .unwrap_or("").trim();
                        if let Some(arms)=fields.get("arms").and_then(Value::as_array){
                            for arm in arms{
                                let labels=arm.get("labels").and_then(Value::as_str)
                                    .unwrap_or("").trim();
                                let mut branch=path.to_vec();
                                branch.push(format!("CASE ({expr}) = {labels}"));
                                walk(arm.get("body").unwrap_or(&Value::Null),
                                    &branch,"case_not_evaluated",effects);
                            }
                        }
                        if let Some(node)=fields.get("default").filter(|v|!v.is_null()){
                            let mut branch=path.to_vec();
                            branch.push(format!("CASE ({expr}) ELSE"));
                            walk(node,&branch,"case_not_evaluated",effects);
                        }
                    },
                    _=>{},
                }
            },
            _=>{},
        }
    }
    let mut effects=Vec::new();
    walk(nodes,&[],"procedure_reachable_not_runtime_proven",&mut effects);
    effects
}
pub fn action_counts(effects:&[Value])->BTreeMap<String,usize>{
    let mut result=BTreeMap::new();
    for effect in effects {
        if let Some(action)=effect.get("action").and_then(Value::as_str){
            *result.entry(action.to_string()).or_insert(0)+=1;
        }
    }
    result
}
#[cfg(test)]
mod tests{
    use super::*;
    #[test]
    fn nested_if_preserves_path_order_and_never_claims_execution(){
        let nodes=json!([{"type":"if","condition":"Ok",
            "true_branch":{"type":"block","children":[
                {"type":"statement","source":"Sales.MODIFY;","line_start":3,"line_end":3},
                {"type":"statement","source":"ERROR('fail');","line_start":4,"line_end":4}
            ]},
            "false_branch":{"type":"statement","source":"MESSAGE('skip');",
                "line_start":5,"line_end":5}
        }]);
        let effects=summarize_all(&nodes);
        assert_eq!(effects.len(),3);
        assert_eq!(effects[0]["action"],"record_write");
        assert_eq!(effects[0]["branch_path"],json!(["IF (Ok) THEN"]));
        assert_eq!(effects[2]["branch_path"],json!(["IF (Ok) ELSE"]));
        assert_eq!(effects[2]["certainty"],"condition_not_evaluated");
        assert_eq!(effects[0]["runtime_executed"],false);
        assert_eq!(action_counts(&effects)["record_write"],1);
    }
    #[test]
    fn case_arms_do_not_assert_runtime_choice(){
        let nodes=json!([{"type":"case","expression":"Status","arms":[
            {"labels":"Open","body":{"type":"statement","source":"COMMIT;",
                "line_start":8,"line_end":8}}
        ],"default":null}]);
        let effects=summarize_all(&nodes);
        assert_eq!(effects.len(),1);
        assert_eq!(effects[0]["certainty"],"case_not_evaluated");
        assert_eq!(effects[0]["branch_path"],json!(["CASE (Status) = Open"]));
    }
}
