//! Native parity-oriented C/AL condition normalizer.
//! Consumes the same ASCII tokenizer as the verified control-flow backend.
use serde_json::{json, Value};

#[derive(Clone)]
struct Token { upper:String,start:usize,end:usize }

fn raw(source:&str,t:&[Token],start:usize,end:usize)->String{
    if start>=end {return String::new();}
    source[t[start].start..t[end-1].end].trim().to_string()
}
fn wrapped(t:&[Token],start:usize,end:usize)->bool{
    if end-start<2||t[start].upper!="("||t[end-1].upper!=")"{return false;}
    let mut depth=0i32;
    for (i,item) in t.iter().enumerate().take(end).skip(start){
        if item.upper=="("{depth+=1;}
        if item.upper==")"{depth-=1;if depth==0&&i!=end-1{return false;}}
    }
    depth==0
}
fn split(t:&[Token],start:usize,end:usize,op:&str)->Vec<(usize,usize)>{
    let(mut depth,mut from,mut result)=(0i32,start,Vec::new());
    for (i,item) in t.iter().enumerate().take(end).skip(start){
        match item.upper.as_str() {
            "("|"["=>depth+=1, ")"|"]"=>depth-=1,
            v if depth==0&&v==op=>{result.push((from,i));from=i+1;}
            _=>{}
        }
    }
    if !result.is_empty(){result.push((from,end));}
    result
}
fn expression(source:&str,t:&[Token],mut start:usize,mut end:usize)->Value{
    while wrapped(t,start,end){start+=1;end-=1;}
    for op in ["OR","AND"]{
        let parts=split(t,start,end,op);
        if !parts.is_empty(){
            return json!({"type":"boolean","operator":op,
                "operands":parts.into_iter().map(|(a,b)|expression(source,t,a,b)).collect::<Vec<_>>()});
        }
    }
    if start<end&&t[start].upper=="NOT"{
        return json!({"type":"not","operand":expression(source,t,start+1,end)});
    }
    let mut depth=0i32;
    for i in start..end{
        let value=t[i].upper.as_str();
        if value=="("||value=="["{depth+=1;continue;}
        if value==")"||value=="]"{depth-=1;continue;}
        if depth==0&&["=","<>","<",">","<=",">=","IN"].contains(&value){
            let left=raw(source,t,start,i);
            let right=raw(source,t,i+1,end);
            let mut result=json!({"type":"comparison","operator":value,"left":left,"right":right});
            if value=="IN"&&right.starts_with('[')&&right.ends_with(']'){
                let inner_start=i+2;let inner_end=end-1;
                let mut pieces=Vec::new();
                let(mut nesting,mut from)=(0i32,inner_start);
                for j in inner_start..inner_end{
                    let v=t[j].upper.as_str();
                    if v=="("||v=="["{nesting+=1;}
                    else if v==")"||v=="]"{nesting-=1;}
                    else if v==","&&nesting==0{
                        pieces.push(raw(source,t,from,j));from=j+1;
                    }
                }
                if from<inner_end{pieces.push(raw(source,t,from,inner_end));}
                result["values"]=json!(pieces);
            }
            return result;
        }
    }
    json!({"type":"operand","value":raw(source,t,start,end)})
}
pub fn normalize_condition_ascii(source:&str)->Result<String,String>{
    if !source.is_ascii(){return Err("Native condition normalization requires ASCII".into());}
    let tokens=crate::tokenize_cal_ascii(source).map_err(|e|e.to_string())?;
    let list:Vec<Token>=tokens.into_iter().map(|(_,upper,_,start,end,_)|Token{upper,start,end}).collect();
    serde_json::to_string(&expression(source,&list,0,list.len())).map_err(|e|e.to_string())
}
#[cfg(test)]
mod tests{
    use super::*;
    #[test]
    fn matches_nested_and_in_tree(){
        let raw=normalize_condition_ascii("NOT (A = 1 OR B IN [1,2])").unwrap();
        let result:Value=serde_json::from_str(&raw).unwrap();
        assert_eq!(result["type"],"not");
        assert_eq!(result["operand"]["operator"],"OR");
        assert_eq!(result["operand"]["operands"][1]["values"],json!(["1","2"]));
    }
    #[test]
    fn preserves_opaque_operands(){
        let result:Value=serde_json::from_str(&normalize_condition_ascii("Something(1)").unwrap()).unwrap();
        assert_eq!(result,json!({"type":"operand","value":"Something(1)"}));
    }
}
