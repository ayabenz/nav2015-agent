//! C/AL receiver operations without parentheses (e.g. Header.MODIFY;).
//! Preserve original byte offsets while suppressing strings and comments.
use regex::Regex;
use serde::{Serialize,Deserialize};
#[derive(Debug,Clone,Serialize,Deserialize)]
pub struct BareRecordCall {
    pub receiver:String,
    pub method:String,
    pub byte_offset:usize,
}
pub fn extract(source:&str)->Result<Vec<BareRecordCall>,String>{
    let mut masked=source.as_bytes().to_vec();
    let bytes=source.as_bytes();
    let mut p=0usize;
    while p<bytes.len(){
        if bytes[p]==b'"' {
            let begin=p;p+=1;
            let mut closed=false;
            while p<bytes.len(){
                if bytes[p]==b'"'{
                    if bytes.get(p+1)==Some(&b'"'){p+=2;}else{p+=1;closed=true;break;}
                }else{p+=1;}
            }
            if !closed{return Err(format!("Unterminated C/AL quoted identifier at byte {begin}"));}
            for c in &mut masked[begin..p]{if *c!=b'\n'{*c=b' ';}}
            continue;
        }
        if bytes[p]==b'\''{
            let begin=p;p+=1;
            let mut closed=false;
            while p<bytes.len(){
                if bytes[p]==b'\''{
                    if bytes.get(p+1)==Some(&b'\''){p+=2;}else{p+=1;closed=true;break;}
                }else{p+=1;}
            }
            if !closed{return Err(format!("Unterminated C/AL literal at byte {begin}"));}
            for c in &mut masked[begin..p]{if *c!=b'\n'{*c=b' ';}}
            continue;
        }
        if bytes[p]==b'/'&&bytes.get(p+1)==Some(&b'/'){
            let begin=p;p+=2;
            while p<bytes.len()&&bytes[p]!=b'\n'{p+=1;}
            masked[begin..p].fill(b' ');
            continue;
        }
        if bytes[p]==b'('&&bytes.get(p+1)==Some(&b'*'){
            let begin=p;p+=2;
            while p+1<bytes.len()&&!(bytes[p]==b'*'&&bytes[p+1]==b')'){p+=1;}
            if p+1>=bytes.len(){return Err(format!("Unterminated comment at byte {begin}"));}
            p+=2;
            for c in &mut masked[begin..p]{if *c!=b'\n'{*c=b' ';}}
            continue;
        }
        p+=1;
    }
    let clean=std::str::from_utf8(&masked).map_err(|e|e.to_string())?;
    let re=Regex::new(r"(?i)\b([A-Za-z_][A-Za-z_0-9]*)[ \t]*\.[ \t]*(MODIFY|INSERT|DELETE|RESET|INIT|MODIFYALL|DELETEALL)[ \t]*;")
        .map_err(|e|e.to_string())?;
    Ok(re.captures_iter(clean).filter_map(|cap|{
        Some(BareRecordCall{
            receiver:cap.get(1)?.as_str().into(),
            method:cap.get(2)?.as_str().to_ascii_uppercase(),
            byte_offset:cap.get(1)?.start(),
        })
    }).collect())
}
#[cfg(test)]
mod tests{
    use super::*;
    #[test]
    fn ignores_literals_comments_and_parenthesized_calls(){
        let s="Header.MODIFY; // Bad.DELETE;\n(* Fake.RESET; *)\nTxt := 'Fake.MODIFY;';\n\"Quoted.DELETE;\" := 1;\nHeader.DELETE();";
        let calls=extract(s).unwrap();
        assert_eq!(calls.len(),1);
        assert_eq!(calls[0].receiver,"Header");
        assert_eq!(calls[0].method,"MODIFY");
    }
}
