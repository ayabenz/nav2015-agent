//! Conservative standalone Rust C/AL boolean-expression AST.
//! No Python tokenizer or runtime. Unsupported constructs stay opaque, not "false".
use serde::{Serialize,Deserialize};

#[derive(Debug,Clone,PartialEq,Eq,Serialize,Deserialize)]
#[serde(tag="type",rename_all="snake_case")]
pub enum ConditionAst {
    Boolean { operator:String, operands:Vec<ConditionAst> },
    Not { operand:Box<ConditionAst> },
    Comparison { operator:String, left:String, right:String, #[serde(skip_serializing_if="Option::is_none")] values:Option<Vec<String>> },
    Operand { value:String },
}
#[derive(Clone,Copy,PartialEq,Eq)]
enum Quote { None, Single, Double }
fn top_level(source:&str)->Vec<(usize,usize)>{
    let bytes=source.as_bytes();
    let(mut depth,mut quote,mut i)=(0i32,Quote::None,0usize);
    let mut found=Vec::new();
    while i<bytes.len(){
        let c=bytes[i];
        match quote {
            Quote::Single=>{
                if c==b'\''{
                    if i+1<bytes.len()&&bytes[i+1]==b'\''{i+=2;continue;}
                    quote=Quote::None;
                }
            }
            Quote::Double=>{
                if c==b'"'{
                    if i+1<bytes.len()&&bytes[i+1]==b'"'{i+=2;continue;}
                    quote=Quote::None;
                }
            }
            Quote::None=>{
                if c==b'\'' {quote=Quote::Single;}
                else if c==b'"'{quote=Quote::Double;}
                else if c==b'('||c==b'['{depth+=1;}
                else if c==b')'||c==b']'{depth-=1;}
                else if depth==0{found.push((i,c as usize));}
            }
        }
        i+=1;
    }
    found
}
fn fully_wrapped(s:&str)->bool{
    let s=s.trim();
    if !(s.starts_with('(')&&s.ends_with(')')){return false;}
    let mut depth=0i32;
    let mut quote=Quote::None;
    let bytes=s.as_bytes();
    let mut i=0;
    while i<bytes.len(){
        let c=bytes[i];
        match quote{
            Quote::Single=>{
                if c==b'\''{if bytes.get(i+1)==Some(&b'\''){i+=2;continue;}quote=Quote::None;}
            }
            Quote::Double=>{
                if c==b'"'{if bytes.get(i+1)==Some(&b'"'){i+=2;continue;}quote=Quote::None;}
            }
            Quote::None=>{
                if c==b'\''{quote=Quote::Single;}
                else if c==b'"'{quote=Quote::Double;}
                else if c==b'(' {depth+=1;}
                else if c==b')'{
                    depth-=1;
                    if depth==0&&i!=bytes.len()-1{return false;}
                }
            }
        }
        i+=1;
    }
    depth==0 && quote==Quote::None
}
fn word_at(source:&str,pos:usize,word:&str)->bool{
    if source.len()<pos+word.len(){return false;}
    let s=&source.as_bytes()[pos..pos+word.len()];
    let preceding=pos==0||!source.as_bytes()[pos-1].is_ascii_alphanumeric()&&source.as_bytes()[pos-1]!=b'_';
    let following=pos+word.len()==source.len()||!source.as_bytes()[pos+word.len()].is_ascii_alphanumeric()&&source.as_bytes()[pos+word.len()]!=b'_';
    preceding&&following&&s.eq_ignore_ascii_case(word.as_bytes())
}
fn split_boolean(source:&str,word:&str)->Option<Vec<String>>{
    let positions=top_level(source).into_iter().filter_map(|(p,_)|word_at(source,p,word).then_some(p)).collect::<Vec<_>>();
    if positions.is_empty(){return None;}
    let mut result=Vec::new();
    let mut start=0;
    for p in positions {
        if p<start{continue;}
        result.push(source[start..p].trim().to_owned());
        start=p+word.len();
    }
    result.push(source[start..].trim().to_owned());
    if result.iter().any(String::is_empty){return None;}
    Some(result)
}
// The Python condition tokenizer discards C/AL line comments before
// normalization. A comment placed between AND and an inner parenthesized
// boolean group is not an operand: parse the first non-comment token instead.
// Restrict this to *leading* comments to preserve raw text of ordinary
// unsupported expressions and avoid changing unrelated canonical evidence.
fn skip_leading_line_comments(mut expression:&str)->&str{
    loop{
        expression=expression.trim_start();
        if !expression.starts_with("//"){return expression;}
        let Some(end)=expression.find('\n') else{return "";};
        expression=&expression[end+1..];
    }
}
/// AST preserves unknown operands, top-level OR/AND precedence, parentheses and comparisons.
/// Full symbol/field resolution and NAV option semantics are separate acceptance gates.
pub fn normalize_condition(expression:&str)->ConditionAst{
    let mut expr=skip_leading_line_comments(expression.trim());
    while fully_wrapped(expr){
        expr=skip_leading_line_comments(expr[1..expr.len()-1].trim());
    }
    for op in ["OR","AND"] {
        if let Some(parts)=split_boolean(expr,op){
            return ConditionAst::Boolean{operator:op.into(),operands:parts.iter().map(|x|normalize_condition(x)).collect()};
        }
    }
    if word_at(expr,0,"NOT"){
        let rest=expr[3..].trim();
        if !rest.is_empty(){
            return ConditionAst::Not{operand:Box::new(normalize_condition(rest))};
        }
    }
    let bytes=expr.as_bytes();
    for (i,_) in top_level(expr){
        for op in ["<>","<=",">=","=",">","<","IN"]{
            if (op=="IN"&&word_at(expr,i,"IN"))
                || (op!="IN"&&bytes.get(i..i+op.len()).is_some_and(|b|b==op.as_bytes())){
                let lhs=expr[..i].trim();
                let rhs=expr[i+op.len()..].trim();
                if !lhs.is_empty()&&!rhs.is_empty(){
                    let values=if op=="IN" && rhs.starts_with('[') && rhs.ends_with(']') {
                        let inner=&rhs[1..rhs.len()-1];
                        let mut from=0;
                        let mut parts=Vec::new();
                        for (pos,ch) in top_level(inner){
                            if ch==b',' as usize {
                                parts.push(inner[from..pos].trim().to_string());
                                from=pos+1;
                            }
                        }
                        if from<inner.len(){parts.push(inner[from..].trim().to_string());}
                        Some(parts)
                    }else{None};
                    return ConditionAst::Comparison{
                        operator:op.into(),left:lhs.into(),right:rhs.into(),values,
                    };
                }
            }
        }
    }
    ConditionAst::Operand{value:expr.into()}
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn precedence_and_quoted_fields(){
        let ast=normalize_condition("NOT (Rec.\"Posting Date\" = 0D OR Amount > 5) AND Flag = TRUE");
        let ConditionAst::Boolean{operator,operands}=ast else{panic!("expected AND")};
        assert_eq!(operator,"AND");
        assert_eq!(operands.len(),2);
        let ConditionAst::Not{operand}= &operands[0] else{panic!("expected NOT")};
        assert!(matches!(operand.as_ref(),ConditionAst::Boolean{operator,..} if operator=="OR"));
    }
    #[test]
    fn quoted_operator_is_not_a_comparison(){
        let ast=normalize_condition("Text = 'A AND B = C'");
        assert_eq!(ast,ConditionAst::Comparison{operator:"=".into(),left:"Text".into(),right:"'A AND B = C'".into(),values:None});
    }
    #[test]
    fn comment_before_parenthesized_boolean_group_is_not_an_operand(){
        // Codeunit 22.ReApply: Python skips the comment token immediately
        // before the parenthesized OR group. Keeping it as an operand
        // previously caused one differing condition explanation out of 998.
        let source=r#"NOT ((ItemLedgEntry.Quantity > 0) AND // not(Costprovider(ItemLedgEntry))
                ((ItemLedgEntry."Entry Type" = ItemLedgEntry2."Entry Type"::Purchase) OR
                 (ItemLedgEntry."Entry Type" = ItemLedgEntry2."Entry Type"::"Positive Adjmt.") OR
                 (ItemLedgEntry."Entry Type" = ItemLedgEntry2."Entry Type"::Output) OR
                 (ItemLedgEntry."Entry Type" = ItemLedgEntry2."Entry Type"::"Assembly Output"))
                )"#;
        let ConditionAst::Not{operand}=normalize_condition(source) else{
            panic!("expected outer NOT");
        };
        let ConditionAst::Boolean{operator,operands}=operand.as_ref() else{
            panic!("expected top-level AND");
        };
        assert_eq!(operator,"AND");
        assert_eq!(operands.len(),2);
        let ConditionAst::Boolean{operator,operands}= &operands[1] else{
            panic!("C/AL comment must not hide the nested OR group");
        };
        assert_eq!(operator,"OR");
        assert_eq!(operands.len(),4);
        assert!(matches!(&operands[0],ConditionAst::Comparison{operator,..} if operator=="="));
        assert!(matches!(&operands[3],ConditionAst::Comparison{operator,..} if operator=="="));
        assert_eq!(normalize_condition("// note\\nRec.GET(1)"),
                   ConditionAst::Operand{value:"Rec.GET(1)".into()});
    }
    #[test]
    fn opaque_function_call_is_not_guessed(){
        assert_eq!(normalize_condition("Rec.FINDFIRST()"),ConditionAst::Operand{value:"Rec.FINDFIRST()".into()});
    }
}
