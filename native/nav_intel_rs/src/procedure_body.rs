//! Conservative NAV procedure body boundary detection.
//! Return None rather than truncate a procedure when syntax is ambiguous.
fn ident(c:u8)->bool { c.is_ascii_alphanumeric()||c==b'_' }
fn keyword_eq(source:&[u8],start:usize,end:usize,word:&[u8])->bool{
    source[start..end].eq_ignore_ascii_case(word)
}
/// End byte (exclusive) of the first complete BEGIN...END; body within a
/// procedure's declared source range. Handles nested BEGIN/CASE and REPEAT.
/// Unknown or malformed lexical state returns None (no guessed truncation).
pub fn body_end(source:&str)->Option<usize>{
    let bytes=source.as_bytes();
    let mut p=0usize;
    let mut depth=0usize;
    let mut started=false;
    while p<bytes.len(){
        let c=bytes[p];
        if c==b'/'&&bytes.get(p+1)==Some(&b'/'){
            p+=2;
            while p<bytes.len()&&bytes[p]!=b'\n'{p+=1;}
            continue;
        }
        if c==b'('&&bytes.get(p+1)==Some(&b'*'){
            p+=2;
            let mut closed=false;
            while p+1<bytes.len(){
                if bytes[p]==b'*'&&bytes[p+1]==b')'{p+=2;closed=true;break;}
                p+=1;
            }
            if !closed{return None;}
            continue;
        }
        if c==b'\''||c==b'"'{
            let quote=c;
            p+=1;
            let mut closed=false;
            while p<bytes.len(){
                if bytes[p]==quote {
                    if bytes.get(p+1)==Some(&quote){p+=2;}
                    else{p+=1;closed=true;break;}
                }else{p+=1;}
            }
            if !closed{return None;}
            continue;
        }
        if !c.is_ascii_alphabetic()&&c!=b'_' {p+=1;continue;}
        let start=p;
        while p<bytes.len()&&ident(bytes[p]){p+=1;}
        // Skip symbol-qualified references such as Header.END.
        if start>0&&bytes[start-1]==b'.'{continue;}
        let end=p;
        if keyword_eq(bytes,start,end,b"BEGIN") {
            started=true;
            depth+=1;
        }else if started&&
          (keyword_eq(bytes,start,end,b"CASE")||keyword_eq(bytes,start,end,b"REPEAT")){
            depth+=1;
        }else if started&&
          (keyword_eq(bytes,start,end,b"END")||keyword_eq(bytes,start,end,b"UNTIL")){
            depth=depth.checked_sub(1)?;
            if depth==0 {
                let mut after=end;
                while after<bytes.len()&&bytes[after].is_ascii_whitespace(){after+=1;}
                if bytes.get(after)==Some(&b';') {return Some(after+1);}
                return None;
            }
        }
    }
    None
}
#[cfg(test)]
mod tests{
    use super::*;
    #[test]
    fn ends_before_invalid_metadata_after_procedure(){
        let s="PROCEDURE Run@1();\nBEGIN\nHeader.MODIFY;\nEND;\nCaption='unbalanced";
        assert_eq!(&s[body_end(s).unwrap()-4..body_end(s).unwrap()],"END;");
    }
    #[test]
    fn nested_begin_case_repeat_and_escaped_quotes(){
        let s="PROCEDURE Run@1();\nBEGIN\nIF X THEN BEGIN\nCASE X OF\n1: REPEAT X:=X+1; UNTIL X>3;\nEND;\nEND;\nMessage('END; '' test');\nEND;\nOther='bad";
        let end=body_end(s).unwrap();
        assert_eq!(&s[end-4..end],"END;");
        assert!(s[end..].contains("Other="));
    }
    #[test]
    fn rejects_unclosed_body(){
        assert!(body_end("PROCEDURE Run@1();\nBEGIN\nIF X THEN BEGIN\nEND;").is_none());
        assert!(body_end("PROCEDURE Run@1();\nBEGIN\nMessage('bad);\nEND;").is_none());
    }
}
