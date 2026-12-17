//! Source-level CALL argument extraction with byte offsets and nested expression handling.
//! This scanner intentionally does not infer receiver types.
use crate::call_effects::split_actual_arguments;
use serde::{Deserialize, Serialize};

#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize)]
pub struct CallSite {
    pub receiver: String,
    pub method: String,
    pub arguments: Vec<String>,
    pub byte_offset: usize,
}

fn ident(c:u8)->bool { c.is_ascii_alphanumeric() || c==b'_' || c==b'@' }
fn whitespace(bytes:&[u8],mut p:usize)->usize {
    while p<bytes.len() && bytes[p].is_ascii_whitespace(){p+=1;}
    p
}

/// Return CALL sites with syntactically balanced actual arguments.
/// Quoted strings and C/AL comments are skipped; unresolved symbols remain unresolved.
pub fn extract_call_sites(source:&str)->Result<Vec<CallSite>,String>{
    let b=source.as_bytes();
    let mut p=0usize;
    let mut calls=Vec::new();
    while p<b.len(){
        if p+1<b.len() && b[p]==b'/' && b[p+1]==b'/' {
            p+=2;while p<b.len()&&b[p]!=b'\n'{p+=1;}continue;
        }
        if p+1<b.len() && b[p]==b'(' && b[p+1]==b'*' {
            p+=2;while p+1<b.len()&&!(b[p]==b'*'&&b[p+1]==b')'){p+=1;}
            if p+1>=b.len(){return Err("Unterminated C/AL block comment".into());}
            p+=2;continue;
        }
        if b[p]==b'\'' {
            p+=1;
            while p<b.len() {
                if b[p]==b'\'' {if p+1<b.len()&&b[p+1]==b'\''{p+=2;}else{p+=1;break;}}
                else{p+=1;}
            }
            continue;
        }
        if !b[p].is_ascii_alphabetic() && b[p]!=b'_' {p+=1;continue;}
        let start=p;
        while p<b.len()&&ident(b[p]){p+=1;}
        let receiver=&source[start..p];
        let dot=whitespace(b,p);
        if dot>=b.len()||b[dot]!=b'.'{continue;}
        let method_start=whitespace(b,dot+1);
        if method_start>=b.len()||(!b[method_start].is_ascii_alphabetic()&&b[method_start]!=b'_'){continue;}
        let mut method_end=method_start;
        while method_end<b.len()&&ident(b[method_end]){method_end+=1;}
        let method=&source[method_start..method_end];
        let open=whitespace(b,method_end);
        if open>=b.len()||b[open]!=b'(' {p=method_end;continue;}
        let mut depth=1usize;
        let mut i=open+1;
        let mut quoted=false;
        while i<b.len(){
            if b[i]==b'\'' {
                if quoted&&i+1<b.len()&&b[i+1]==b'\''{i+=2;continue;}
                quoted=!quoted;
            }else if !quoted{
                if b[i]==b'(' {depth+=1;}
                if b[i]==b')' {depth-=1;if depth==0{break;}}
            }
            i+=1;
        }
        if depth!=0{return Err(format!("Unterminated CALL arguments at byte {start}"));}
        let arguments=split_actual_arguments(&source[open+1..i])?;
        calls.push(CallSite{receiver:receiver.to_string(),method:method.to_string(),arguments,byte_offset:start});
        p=i+1;
    }
    Ok(calls)
}

#[cfg(test)]
mod tests{
    use super::*;
    #[test]
    fn extracts_nested_arguments_and_ignores_comments(){
        let source="CU.Post(Header, Calc(1,2)); // Fake.Call(0)\n(* X.Fake(2) *)\nText := 'Fake.Call(3)';\nRec.GET(1);";
        let calls=extract_call_sites(source).unwrap();
        assert_eq!(calls.len(),2);
        assert_eq!(calls[0].arguments,vec!["Header","Calc(1,2)"]);
        assert_eq!(calls[1].method,"GET");
    }
    #[test]
    fn malformed_call_fails_closed(){
        assert!(extract_call_sites("CU.Post(Header").is_err());
    }
}
