//! Conservative three-valued condition evaluation for NAV C/AL.
//! Unsupported syntax returns Unknown rather than assuming true or false.
use serde::{Deserialize, Serialize};
use std::collections::BTreeMap;

#[derive(Debug, Clone, Copy, PartialEq, Eq, Serialize, Deserialize)]
pub enum Truth { True, False, Unknown }

impl Truth {
    pub fn not(self)->Self { match self {Self::True=>Self::False,Self::False=>Self::True,Self::Unknown=>Self::Unknown} }
    pub fn and(self,rhs:Self)->Self {
        match (self,rhs) {(Self::False,_)|(_,Self::False)=>Self::False,(Self::True,Self::True)=>Self::True,_=>Self::Unknown}
    }
    pub fn or(self,rhs:Self)->Self {
        match (self,rhs) {(Self::True,_)|(_,Self::True)=>Self::True,(Self::False,Self::False)=>Self::False,_=>Self::Unknown}
    }
}

pub fn evaluate_simple(expression:&str, values:&BTreeMap<String,String>)->Truth {
    let expr=expression.trim();
    if expr.eq_ignore_ascii_case("TRUE") {return Truth::True;}
    if expr.eq_ignore_ascii_case("FALSE") {return Truth::False;}
    if let Some(rest)=expr.strip_prefix("NOT ").or_else(||expr.strip_prefix("not ")) {
        return evaluate_simple(rest,values).not();
    }
    for op in ["<>",">=","<=","=","<",">"] {
        if let Some((left,right))=expr.split_once(op) {
            let left=left.trim();
            let right=right.trim();
            let lhs=values.get(&left.to_ascii_lowercase()).map(String::as_str).unwrap_or(left);
            let rhs=values.get(&right.to_ascii_lowercase()).map(String::as_str).unwrap_or(right);
            // Unknown variable names must not be interpreted as string literals.
            let is_literal=|s:&str|s.starts_with('\'')&&s.ends_with('\'') || s.parse::<f64>().is_ok()
                || s.eq_ignore_ascii_case("TRUE") || s.eq_ignore_ascii_case("FALSE");
            if !values.contains_key(&left.to_ascii_lowercase())&&!is_literal(left) {return Truth::Unknown;}
            if !values.contains_key(&right.to_ascii_lowercase())&&!is_literal(right) {return Truth::Unknown;}
            let result=if let (Ok(a),Ok(b))=(lhs.parse::<f64>(),rhs.parse::<f64>()) {
                match op {"="=>a==b,"<>"=>a!=b,">"=>a>b,"<"=>a<b,">="=>a>=b,"<="=>a<=b,_=>unreachable!()}
            } else {
                let a=lhs.to_ascii_lowercase();
                let b=rhs.to_ascii_lowercase();
                match op {"="=>a==b,"<>"=>a!=b,">"=>a>b,"<"=>a<b,">="=>a>=b,"<="=>a<=b,_=>unreachable!()}
            };
            return if result {Truth::True} else {Truth::False};
        }
    }
    Truth::Unknown
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn unknown_is_not_assumed_false() {
        assert_eq!(evaluate_simple("Missing = 2",&BTreeMap::new()),Truth::Unknown);
        assert_eq!(Truth::Unknown.and(Truth::False),Truth::False);
        assert_eq!(Truth::Unknown.or(Truth::True),Truth::True);
    }
    #[test]
    fn evaluates_known_values() {
        let values=BTreeMap::from([("quantity".into(),"5".into())]);
        assert_eq!(evaluate_simple("Quantity >= 3",&values),Truth::True);
        assert_eq!(evaluate_simple("Quantity = 2",&values),Truth::False);
    }
}
