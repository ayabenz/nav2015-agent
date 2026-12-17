//! Pure Rust implementation of nav_ai.analysis.control_flow.analyze_control_flow.
//! It reconstructs the Python conservative IF/CASE/BEGIN syntax tree (not
//! execution), preserving Python character offsets, source lines and order.
//! Equality must be checked against the independent canonical Python module.
use regex::Regex;
use serde_json::{json,Map,Value};

#[derive(Clone,Debug)]
struct Token {
    value:String,upper:String,
    kind:String,
    start:usize,end:usize, // Python Unicode character offsets
    start_byte:usize,end_byte:usize,
    line:usize,
}
fn lexer(source:&str)->Result<Vec<Token>,String>{
    let pattern=concat!(
        r"(?s)(?P<WS>\s+)|(?P<LINE>//[^\r\n]*)|",
        r"(?P<BLOCK>\{(?:[^{}]|\{[^{}]*\})*\})|",
        r"(?P<SQ>'(?:''|[^'])*')|",
        r#"(?P<DQ>"(?:""|[^"])*")|"#,
        r"(?P<OP><=|>=|<>|:=|::|\.\.|[=<>+\-*/])|",
        r"(?P<WORD>[A-Za-z_][A-Za-z0-9_@]*)|",
        r"(?P<NUM>\d+(?:\.\d+)?)|(?P<PUNC>[\[\]().,:;])|(?P<OTHER>.)"
    );
    let regex=Regex::new(pattern).map_err(|e|e.to_string())?;
    let mut out=Vec::new();
    for capture in regex.captures_iter(source){
        let matched=capture.get(0).ok_or("Missing lexer match")?;
        let kind=["WS","LINE","BLOCK","SQ","DQ","OP","WORD","NUM","PUNC","OTHER"]
            .into_iter().find(|key|capture.name(key).is_some())
            .ok_or("Unclassified control-flow token")?;
        if ["WS","LINE","BLOCK"].contains(&kind){continue;}
        let value=matched.as_str();
        let start_byte=matched.start();
        out.push(Token{
            value:value.to_string(),
            upper:if kind=="WORD"{value.to_uppercase()}else{value.into()},
            kind:kind.into(),
            start:source[..start_byte].chars().count(),
            end:source[..matched.end()].chars().count(),
            start_byte,
            end_byte:matched.end(),
            line:source[..start_byte].bytes().filter(|b|*b==b'\n').count()+1,
        });
    }
    Ok(out)
}
/// Exact public token projection used by Python record-filter parser.
pub fn tokenize(source:&str)->Result<Vec<Value>,String>{
    Ok(lexer(source)?.into_iter().map(|token|json!({
        "value":token.value,"upper":token.upper,"kind":token.kind,
        "start":token.start,"end":token.end,"line":token.line
    })).collect())
}
struct Parser<'a>{
    source:&'a str,
    tokens:Vec<Token>,
    i:usize,
    diagnostics:Vec<String>,
}
impl<'a> Parser<'a>{
    fn new(source:&'a str)->Result<Self,String>{
        Ok(Self{source,tokens:lexer(source)?,i:0,diagnostics:Vec::new()})
    }
    fn peek(&self,value:Option<&str>)->bool{
        self.tokens.get(self.i).is_some_and(|token|value.is_none_or(|v|token.upper==v))
    }
    fn take(&mut self)->Option<&Token>{
        let index=self.i;
        self.i+=1;
        self.tokens.get(index)
    }
    fn line_at(&self,offset:usize)->usize{
        self.source.chars().take(offset).filter(|c|*c=='\n').count()+1
    }
    fn span(&self,start:usize,end:usize)->Value{
        if start>=end{
            let pos=if start>0{self.tokens.get(start-1).map(|t|t.end).unwrap_or(0)}else{0};
            let line=self.line_at(pos);
            return json!({"start":pos,"end":pos,"line_start":line,"line_end":line});
        }
        let a=&self.tokens[start];
        let b=&self.tokens[end-1];
        json!({"start":a.start,"end":b.end,
            "line_start":a.line,"line_end":b.line})
    }
    fn node(&self,kind:&str,fields:&[(&str,Value)],start:usize,end:usize)->Value{
        let mut m=Map::new();
        m.insert("type".into(),json!(kind));
        for (name,value) in fields{
            m.insert((*name).into(),value.clone());
        }
        let span=self.span(start,end);
        for (name,value) in span.as_object().into_iter().flat_map(|m|m.iter()){
            m.insert(name.clone(),value.clone());
        }
        Value::Object(m)
    }
    fn expr_until(&mut self,stop:&[&str])->(String,usize,usize){
        let start=self.i;
        let mut depth=0usize;
        while self.i<self.tokens.len(){
            let upper=&self.tokens[self.i].upper;
            if depth==0&&stop.contains(&upper.as_str()){break;}
            if upper=="("||upper=="["{depth+=1;}
            else if upper==")"||upper=="]"{depth=depth.saturating_sub(1);}
            self.i+=1;
        }
        if self.i==start{return (String::new(),start,self.i);}
        let bytes_start=self.tokens[start].start_byte;
        let bytes_end=self.tokens[self.i-1].end_byte;
        (self.source[bytes_start..bytes_end].trim().into(),start,self.i)
    }
    fn statement(&mut self)->Option<Value>{
        if self.i>=self.tokens.len(){return None;}
        if self.peek(Some("BEGIN")){return Some(self.block());}
        if self.peek(Some("IF")){return Some(self.if_node());}
        if self.peek(Some("CASE")){return Some(self.case_node());}
        Some(self.opaque())
    }
    fn block(&mut self)->Value{
        let start=self.i;self.take();
        let mut children=Vec::new();
        while self.i<self.tokens.len()&&!self.peek(Some("END")){
            let before=self.i;
            if let Some(node)=self.statement(){children.push(node);}
            if self.i==before{self.i+=1;}
        }
        if self.peek(Some("END")){
            self.take();
            if self.peek(Some(";")){self.take();}
        }else{
            self.diagnostics.push(format!("Unclosed BEGIN at line {}",self.tokens[start].line));
        }
        self.node("block",&[("children",json!(children))],start,self.i)
    }
    fn if_node(&mut self)->Value{
        let start=self.i;self.take();
        let (condition,first,last)=self.expr_until(&["THEN"]);
        if !self.peek(Some("THEN")){
            self.diagnostics.push(format!("IF without THEN at line {}",self.tokens[start].line));
            return self.node("unresolved",&[("expression",json!(condition))],start,self.i);
        }
        self.take();
        let true_branch=self.statement();
        let false_branch=if self.peek(Some("ELSE")){
            self.take();
            self.statement()
        }else{None};
        self.node("if",&[
            ("condition",json!(condition)),
            ("condition_span",self.span(first,last)),
            ("true_branch",json!(true_branch)),
            ("false_branch",json!(false_branch))
        ],start,self.i)
    }
    fn case_node(&mut self)->Value{
        let start=self.i;self.take();
        let (expression,first,last)=self.expr_until(&["OF"]);
        if !self.peek(Some("OF")){
            self.diagnostics.push(format!("CASE without OF at line {}",self.tokens[start].line));
            return self.node("unresolved",&[("expression",json!(expression))],start,self.i);
        }
        self.take();
        let mut arms=Vec::new();
        let mut default=None;
        while self.i<self.tokens.len()&&!self.peek(Some("END")){
            if self.peek(Some("ELSE")){
                self.take();
                default=self.statement();
                continue;
            }
            let (labels,first,last)=self.expr_until(&[":","END","ELSE"]);
            if !self.peek(Some(":")){
                if !labels.is_empty(){
                    self.diagnostics.push(format!(
                        "CASE arm without ':' near line {}",self.tokens[first].line));
                }
                break;
            }
            self.take();
            let body=self.statement();
            arms.push(json!({
                "labels":labels,"label_span":self.span(first,last),"body":body
            }));
            if self.peek(Some(";")){self.take();}
        }
        if self.peek(Some("END")){
            self.take();
            if self.peek(Some(";")){self.take();}
        }else{
            self.diagnostics.push(format!("Unclosed CASE at line {}",self.tokens[start].line));
        }
        self.node("case",&[
            ("expression",json!(expression)),
            ("expression_span",self.span(first,last)),
            ("arms",json!(arms)),
            ("default",json!(default))
        ],start,self.i)
    }
    fn opaque(&mut self)->Value{
        let start=self.i;
        let mut depth=0usize;
        while self.i<self.tokens.len(){
            let upper=&self.tokens[self.i].upper;
            if depth==0&&(upper=="ELSE"||upper=="END"){break;}
            if upper=="("||upper=="["{depth+=1;}
            else if upper==")"||upper=="]"{depth=depth.saturating_sub(1);}
            let stop=depth==0&&self.tokens[self.i].value==";";
            self.take();
            if stop{break;}
        }
        if self.i==start{
            // Python leaves the token in place and increments the cursor
            // outside parse_statement. Keep a typed diagnostic rather than
            // dereferencing tokens[i-1] on an invalid empty span.
            return self.node("statement",&[("source",json!(""))],start,start);
        }
        let source=self.source[self.tokens[start].start_byte..self.tokens[self.i-1].end_byte].trim();
        self.node("statement",&[("source",json!(source))],start,self.i)
    }
}
fn shift_lines(value:&mut Value,delta:usize){
    match value{
        Value::Object(object)=>{
            for key in ["line_start","line_end"]{
                if let Some(Value::Number(number))=object.get_mut(key){
                    if let Some(line)=number.as_u64(){*number=serde_json::Number::from(line+delta as u64);}
                }
            }
            for child in object.values_mut(){shift_lines(child,delta);}
        },
        Value::Array(items)=>for child in items{shift_lines(child,delta);},
        _=>{},
    }
}
/// The Python result contains analysis context and raw AST, without semantic
/// enrichment. Rust canonical condition_cache must NOT be populated from this
/// alone: it also requires assignment_flow, filter paths, table semantics, etc.
pub fn analyze(source:&str,object_type:Option<&str>,object_id:Option<u32>,
    object_name:Option<&str>,procedure:Option<&str>,
    source_file:&str,line_offset:usize)->Result<Value,String>{
    let mut parser=Parser::new(source)?;
    let mut nodes=Vec::new();
    while parser.i<parser.tokens.len(){
        let before=parser.i;
        if let Some(node)=parser.statement(){nodes.push(node);}
        if parser.i==before{parser.i+=1;}
    }
    let mut tree=json!(nodes);
    shift_lines(&mut tree,line_offset);
    let mut result=Map::new();
    result.insert("object".into(),json!({"type":object_type,"id":object_id,"name":object_name}));
    result.insert("procedure".into(),json!(procedure));
    result.insert("source_file".into(),json!(source_file));
    result.insert("analysis".into(),json!("static_source_structure"));
    result.insert("runtime_evaluated".into(),json!(false));
    result.insert("nodes".into(),tree);
    result.insert("diagnostics".into(),json!(parser.diagnostics));
    Ok(Value::Object(result))
}
#[cfg(test)]
mod tests{
    use super::*;
    #[test]
    fn if_case_and_source_spans_are_retained(){
        let value=analyze("BEGIN\n IF Flag THEN X := 1 ELSE X := 2;\n CASE T OF\n 1: Y:=1;\n ELSE Y:=0;\n END;\nEND;",
            Some("Codeunit"),Some(80),Some("Post"),Some("Run"),"source.txt",10).unwrap();
        assert_eq!(value["analysis"],"static_source_structure");
        assert_eq!(value["nodes"][0]["type"],"block");
        assert_eq!(value["nodes"][0]["children"][0]["type"],"if");
        assert_eq!(value["nodes"][0]["children"][0]["line_start"],12);
        assert_eq!(value["nodes"][0]["children"][1]["type"],"case");
    }
    #[test]
    fn unicode_offsets_are_char_not_byte(){
        let value=analyze("BEGIN\n  X := 'café';\nEND;",None,None,None,None,
            "s",0).unwrap();
        let statement=&value["nodes"][0]["children"][0];
        assert_eq!(statement["source"],"X := 'café';");
        assert_eq!(statement["end"].as_u64().unwrap(),20);
    }
}
