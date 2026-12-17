//! Python semantic_conditions.parse_table_metadata source-backed table catalog.
//! This produces value evidence only; full filter/condition cache parity needs
//! independent validation of Record variables and path-sensitive filters.
use regex::Regex;
use serde_json::{json,Value,Map};
fn re(s:&str)->Result<Regex,String>{Regex::new(s).map_err(|e|e.to_string())}
pub fn parse_table_metadata(source:&str,source_file:&str)->Result<Value,String>{
    let lines=source.lines().collect::<Vec<_>>();
    let header=lines.iter().find(|line|!line.trim().is_empty())
        .copied().unwrap_or("").trim();
    let header_re=re(r"(?i)^OBJECT\s+Table\s+(\d+)\s+(.+)$")?;
    let header=header_re.captures(header)
        .ok_or_else(||format!("{source_file}: expected OBJECT Table header"))?;
    let table_id=header[1].parse::<u32>().map_err(|e|e.to_string())?;
    let table_name=header[2].trim();
    let field_re=re(r"(?i)^\s*\{\s*(?P<id>\d+)\s*;\s*;\s*(?P<name>[^;]+?)\s*;\s*(?P<type>[^;}]+?)\s*(?:;|\}|$)")?;
    let options_re=re(r"(?i)\bOptionString\s*=\s*([^;\r\n]+)")?;
    let mut fields=Map::new();
    let mut i=0usize;
    while i<lines.len(){
        let Some(c)=field_re.captures(lines[i]) else{i+=1;continue;};
        let start=i;
        let mut depth=0i64;
        let mut body=Vec::new();
        while i<lines.len(){
            let line=lines[i];
            body.push(line);
            depth+=line.bytes().filter(|b|*b==b'{').count() as i64;
            depth-=line.bytes().filter(|b|*b==b'}').count() as i64;
            i+=1;
            if depth<=0{break;}
        }
        if depth<=0&&i<lines.len()&&lines[i].trim()=="{"{
            depth=0;
            while i<lines.len(){
                let line=lines[i];body.push(line);
                depth+=line.bytes().filter(|b|*b==b'{').count() as i64;
                depth-=line.bytes().filter(|b|*b==b'}').count() as i64;
                i+=1;
                if depth<=0{break;}
            }
        }
        let body=body.join("\n");
        let option_values=options_re.captures(&body)
            .map(|c|c[1].trim_end_matches(|ch:char|
                ch==' '||ch=='}'||ch=='\t'||ch=='\\'||ch=='t')
                .split(',').map(|x|x.trim().to_string()).collect::<Vec<_>>())
            .unwrap_or_default();
        let name=c["name"].trim();
        fields.insert(name.to_lowercase(),json!({
            "id":c["id"].parse::<u32>().map_err(|e|e.to_string())?,
            "name":name,"data_type":c["type"].trim(),
            "option_values":option_values,
            "source_file":source_file,"line":start+1
        }));
    }
    let keys_re=re(r"(?is)\bKEYS\s*\{(.*?)\n\s*\}")?;
    let key_re=re(r"\{\s*([^;{}]*)\s*;\s*([^;{}]+?)\s*;\s*([^;{}]+?)\s*;")?;
    let mut keys=Vec::new();
    if let Some(block)=keys_re.captures(source){
        for c in key_re.captures_iter(&block[1]){
            let name=c[2].trim();
            let key_fields=c[3].split(',').filter_map(|field|{
                let field=field.trim();
                if field.is_empty(){None}else{Some(field.trim_matches('"'))}
            }).collect::<Vec<_>>();
            keys.push(json!({"name":name,"fields":key_fields}));
        }
    }
    Ok(json!({
        "table_id":table_id,"table_name":table_name,"source_file":source_file,
        "fields":Value::Object(fields),"keys":keys
    }))
}
pub fn parse_record_variables(source:&str)->Result<Value,String>{
    let matcher=re(r#"(?i)(?:"(?P<quoted>[^"]+)"|(?P<plain>[A-Za-z_][A-Za-z0-9_]*))(?:@\d+)?\s*:\s*(?:TEMPORARY\s+)?Record\s+(?P<table_id>\d+)"#)?;
    let mut result=Map::new();
    for cap in matcher.captures_iter(source){
        let name=cap.name("quoted").or_else(||cap.name("plain"))
            .ok_or("Variable name missing")?.as_str().to_lowercase();
        let id=cap["table_id"].parse::<u32>().map_err(|e|e.to_string())?;
        result.insert(name,json!(id));
    }
    Ok(Value::Object(result))
}
#[cfg(test)]
mod tests{
    use super::*;
    #[test]
    fn parse_option_fields_and_source_lines(){
        let raw="OBJECT Table 36 Header\n  FIELDS\n  {\n    { 1 ; ;No. ;Code20 }\n    { 2 ; ;Status ;Option\n    {\n       OptionString=Open,Released;\n    }\n    }\n  }";
        let value=parse_table_metadata(raw,"table36.txt").unwrap();
        assert_eq!(value["table_id"],36);
        assert_eq!(value["fields"]["status"]["option_values"],json!(["Open","Released"]));
        assert_eq!(value["fields"]["no."]["line"],4);
    }
    #[test]
    fn parse_record_variables_with_temporary(){
        assert_eq!(parse_record_variables(
            "Foo@1 : Record 36; Bar : TEMPORARY Record 37;").unwrap(),
            json!({"foo":36,"bar":37}));
    }
}
