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
                ch==' '||ch=='}'||ch=='\\'||ch=='t')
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
/// Python source-catalog Table exports are iterated by their textual member
/// names, not numeric object IDs. This order affects json.dumps memo hashes.
fn python_catalog_table_order(ids:&std::collections::BTreeSet<u32>)->Vec<u32>{
    let mut result=ids.iter().copied().collect::<Vec<_>>();
    result.sort_by_key(|id|format!("Table {id}"));
    result
}
/// Persisted Python global-analysis Table graph evidence, loaded without
/// rebuilding the graph and without running any Python process.
pub struct TableUsageIndex{
    pub graph_sha256:String,
    pub reached_object_count:usize,
    pub required_table_ids:std::collections::BTreeSet<u32>,
    pub unknown_table_nodes:Vec<String>,
    pub aggregate:Vec<Value>,
    pub by_procedure:std::collections::BTreeMap<String,Vec<Value>>,
}
pub fn read_persisted_table_usage(
    path:&std::path::Path,
    reached_objects:&std::collections::BTreeSet<String>,
    reached_procedures:&std::collections::BTreeSet<String>,
)->Result<TableUsageIndex,String>{
    use rusqlite::{Connection,OpenFlags,params_from_iter};
    let raw=std::fs::read(path).map_err(|e|format!("Read pinned depgraph: {e}"))?;
    if raw.len()<16||&raw[..16]!=b"SQLite format 3\0"{
        return Err(format!("Not a SQLite dependency graph: {}",path.display()));
    }
    let db=Connection::open_with_flags(path,OpenFlags::SQLITE_OPEN_READ_ONLY|
        OpenFlags::SQLITE_OPEN_NO_MUTEX).map_err(|e|e.to_string())?;
    let has_table:bool=db.query_row(
        "SELECT EXISTS(SELECT 1 FROM sqlite_master WHERE type='table' AND name='table_usage')",
        [],|row|row.get::<_,i64>(0)).map_err(|e|e.to_string())?!=0;
    if !has_table{return Err("Pinned depgraph has no table_usage index".into());}
    let mut required=std::collections::BTreeSet::new();
    let mut unknown=std::collections::BTreeSet::new();
    let mut aggregate=Vec::new();
    if !reached_objects.is_empty(){
        let placeholders=std::iter::repeat("?").take(reached_objects.len())
            .collect::<Vec<_>>().join(",");
        // Exact Python source_discovery.py grouping and ORDER BY contract.
        let sql=format!("SELECT table_node,table_name,usage,SUM(count) AS count,MAX(new_vs_original) AS new_vs_original FROM table_usage WHERE src_object IN ({placeholders}) GROUP BY table_node,table_name,usage ORDER BY usage,table_node");
        let mut stmt=db.prepare(&sql).map_err(|e|e.to_string())?;
        let mut rows=stmt.query(params_from_iter(reached_objects.iter()))
            .map_err(|e|e.to_string())?;
        while let Some(row)=rows.next().map_err(|e|e.to_string())?{
            let node:String=row.get(0).map_err(|e|e.to_string())?;
            let name:Option<String>=row.get(1).map_err(|e|e.to_string())?;
            let usage:Option<String>=row.get(2).map_err(|e|e.to_string())?;
            let count:Option<i64>=row.get(3).map_err(|e|e.to_string())?;
            let change:Option<i64>=row.get(4).map_err(|e|e.to_string())?;
            if let Some(id)=node.strip_prefix("Table ").and_then(|s|s.parse::<u32>().ok()){
                required.insert(id);
            }else{unknown.insert(node.clone());}
            aggregate.push(json!({
                "table_node":node,"table_name":name,"usage":usage,
                "count":count,"new_vs_original":change,
            }));
        }
    }
    let mut by_procedure=std::collections::BTreeMap::new();
    if !reached_procedures.is_empty(){
        let mut stmt=db.prepare("SELECT table_node,table_name,usage,count,new_vs_original FROM table_usage WHERE src=? ORDER BY usage,table_node")
            .map_err(|e|e.to_string())?;
        for procedure in reached_procedures{
            let rows=stmt.query_map([procedure],|row|{
                Ok(json!({
                    "table_node":row.get::<_,String>(0)?,
                    "table_name":row.get::<_,Option<String>>(1)?,
                    "usage":row.get::<_,Option<String>>(2)?,
                    "count":row.get::<_,Option<i64>>(3)?,
                    "new_vs_original":row.get::<_,Option<i64>>(4)?,
                }))
            }).map_err(|e|e.to_string())?;
            let mut usages=Vec::new();
            for row in rows{usages.push(row.map_err(|e|e.to_string())?);}
            by_procedure.insert(procedure.clone(),usages);
        }
    }
    Ok(TableUsageIndex{
        graph_sha256:crate::hash(&raw),
        reached_object_count:reached_objects.len(),
        required_table_ids:required,
        unknown_table_nodes:unknown.into_iter().collect(),
        aggregate,by_procedure,
    })
}
/// Build the declared Table metadata context from actually reached CALL graph
/// objects. The Python contract uses reached-source declarations and separate
/// persisted table_usage evidence, not every recursively referenced object.
/// This evidence stays incomplete until table_usage is independently indexed.
pub fn reached_source_table_context(
    blocks:&std::collections::BTreeMap<(String,u32),String>,
    origins:&crate::canonical_source::SourceIndex,
    reached_objects:&std::collections::BTreeSet<String>,
)->Result<Value,String>{
    reached_source_table_context_with_usage(blocks,origins,reached_objects,None)
}
pub fn reached_source_table_context_with_usage(
    blocks:&std::collections::BTreeMap<(String,u32),String>,
    origins:&crate::canonical_source::SourceIndex,
    reached_objects:&std::collections::BTreeSet<String>,
    usage:Option<&TableUsageIndex>,
)->Result<Value,String>{
    let mut required=std::collections::BTreeSet::<u32>::new();
    let source_table=re(r"(?i)\bSourceTable\s*=\s*Table\s*(\d+)")?;
    for name in reached_objects{
        let (kind,id)=name.rsplit_once(' ')
            .ok_or_else(||format!("Invalid reached object {name}"))?;
        let id=id.parse::<u32>().map_err(|e|e.to_string())?;
        let key=(kind.to_ascii_lowercase(),id);
        let raw=blocks.get(&key)
            .ok_or_else(||format!("Reached object source unavailable {name}"))?;
        let origin=origins.origins.get(name)
            .ok_or_else(||format!("Reached source origin unverified: {name}"))?;
        if crate::hash(raw.as_bytes())!=origin.raw_block_sha256{
            return Err(format!("Reached source hash differs: {name}"));
        }
        if let Some(cap)=source_table.captures(raw){
            required.insert(cap[1].parse::<u32>().map_err(|e|e.to_string())?);
        }
        // Match Python source_discovery: parse each reached object, combine
        // object-level variables with the exact procedure declaration, then
        // collect Record table IDs. Regex-scanning entire executable source
        // incorrectly counts quoted values and non-declaration references.
        let parsed=crate::canonical_parser::parse_nav_text(raw,&origin.source_path)?;
        // Python's persisted dependency graph can reference a Table through
        // object properties as well as Record variable declarations. Preserve
        // these independently parsed static edges, without claiming that
        // dependency-index coverage is complete.
        for dependency in parsed["dependencies"].as_array().into_iter().flatten(){
            if dependency["object_type"].as_str().is_some_and(|kind|kind.eq_ignore_ascii_case("Table")){
                if let Some(id)=dependency["object_id"].as_u64()
                    .and_then(|value|u32::try_from(value).ok()){
                    required.insert(id);
                }
            }
        }
        let declarations=parsed["variables"].as_array().into_iter().flatten()
            .filter_map(|value|value["raw"].as_str()).collect::<Vec<_>>().join("\n");
        for procedure in parsed["procedures"].as_array().into_iter().flatten(){
            let Some(body)=procedure["raw"].as_str() else{continue};
            let variables=format!("{declarations}\n{body}");
            let records=parse_record_variables(&variables)?;
            for table in records.as_object().into_iter().flat_map(|map|map.values()){
                if let Some(id)=table.as_u64().and_then(|id|u32::try_from(id).ok()){
                    required.insert(id);
                }
            }
        }
    }
    if let Some(usage)=usage{
        if usage.reached_object_count!=reached_objects.len(){
            return Err("Pinned depgraph Table usage reachability mismatch".into());
        }
        required.extend(usage.required_table_ids.iter().copied());
    }
    // Do not recursively scan Table definitions for new dependencies. Python's
    // table IDs come from reached source declarations and persisted graph
    // table_usage, not every Table dependency's own Record declarations.
    let mut loaded=Map::new();
    let mut missing=Vec::new();
    let mut status=Vec::new();
    // Python build_source_catalog uses source labels in lexical order:
    // Table10.txt, Table1001.txt, Table18.txt, not ascending numeric IDs.
    // local_analysis_cache keys hash json.dumps(..., sort_keys=False), so the
    // insertion order of 'tables' MUST exactly follow catalog source order.
    let ordered=python_catalog_table_order(&required);
    for id in &ordered{
        let label=format!("Table {id}");
        match (blocks.get(&("table".into(),*id)),origins.origins.get(&label)){
            (Some(raw),Some(origin))=>{
                if crate::hash(raw.as_bytes())!=origin.raw_block_sha256{
                    return Err(format!("Table source hash differs: {label}"));
                }
                let mut metadata=parse_table_metadata(raw,&origin.source_path)?;
                if let Some(fields)=metadata["fields"].as_object_mut(){
                    for field in fields.values_mut(){
                        let line=field["line"].as_u64().ok_or("Table field line missing")?;
                        field["line"]=json!(line+origin.object_line_offset as u64);
                    }
                }
                loaded.insert(id.to_string(),metadata);
            },
            _=>{
                missing.push(*id);
                status.push(json!({"table_id":id,"status":"missing","candidates":[]}));
            },
        }
    }
    Ok(json!({
        "tables":loaded,
        "required_source_declaration_ids":required,
        "missing_source_declaration_ids":missing,
        "table_source_status":status,
        "table_dependency_coverage_complete":false,
        "reached_source_object_count":reached_objects.len(),
        "graph_table_usage_loaded":usage.is_some(),
        "graph_table_usage_sha256":usage.map(|g|g.graph_sha256.clone()),
        "table_usage_summary":usage.map(|g|g.aggregate.clone()),
        "table_usage_by_procedure":usage.map(|g|g.by_procedure.clone()),
        "table_usage_unknown_nodes":usage.map(|g|g.unknown_table_nodes.clone()),
        "reason":if usage.is_some(){
            "persisted_graph_usage_loaded; exact_table_source_and_global_catalog_coverage_not_verified"
        }else{
            "reached_sources_verified; persisted_table_usage_graph_unavailable"
        },
    }))
}
/// Source-backed partial Table context for reached Rust objects. This is
/// intentionally NOT the Python global dependency-graph coverage declaration:
/// Python additionally consumes the persisted table_usage index and symbol
/// catalog. Until that evidence is included, complete=false by design.
pub fn source_table_context(
    blocks:&std::collections::BTreeMap<(String,u32),String>,
    origins:&crate::canonical_source::SourceIndex,
)->Result<Value,String>{
    let record=re(r"(?i)\b(?:TEMPORARY\s+)?Record\s+(\d+)\b")?;
    let source_table=re(r"(?i)\bSourceTable\s*=\s*Table\s*(\d+)\b")?;
    let mut required=std::collections::BTreeSet::new();
    let mut loaded=Map::new();
    let mut source_status=Vec::new();
    for ((_kind,_id),raw) in blocks{
        for captures in record.captures_iter(raw).chain(source_table.captures_iter(raw)){
            required.insert(captures[1].parse::<u32>().map_err(|e|e.to_string())?);
        }
    }
    for ((kind,id),raw) in blocks{
        if kind!="table"{continue;}
        let label=format!("Table {id}");
        let Some(origin)=origins.origins.get(&label) else{continue};
        if crate::hash(raw.as_bytes())!=origin.raw_block_sha256{
            return Err(format!("Table origin hash differs: {label}"));
        }
        let mut metadata=parse_table_metadata(raw,&origin.source_path)?;
        if let Some(fields)=metadata["fields"].as_object_mut(){
            for field in fields.values_mut(){
                let line=field["line"].as_u64().ok_or("Table field line missing")?;
                field["line"]=json!(line+origin.object_line_offset as u64);
            }
        }
        loaded.insert(id.to_string(),metadata);
    }
    let mut missing=Vec::new();
    for id in &required{
        if !loaded.contains_key(id.to_string().as_str()){
            missing.push(*id);
            source_status.push(json!({"table_id":id,"status":"missing","candidates":[]}));
        }
    }
    Ok(json!({
        "tables":loaded,
        "required_source_declaration_ids":required,
        "missing_source_declaration_ids":missing,
        "table_source_status":source_status,
        "table_dependency_coverage_complete":false,
        "reason":"persisted_python_table_usage_graph_and_symbol_catalog_unverified"
    }))
}
#[cfg(test)]
mod tests{
    use super::*;
    #[test]
    fn source_catalog_table_order_is_lexical_not_numeric(){
        let ids=std::collections::BTreeSet::from([2,10,18,1001,1002]);
        assert_eq!(python_catalog_table_order(&ids),vec![10,1001,1002,18,2]);
    }
    #[test]
    fn persisted_sqlite_table_usage_matches_python_grouping_and_procedure_rows(){
        let path=std::env::temp_dir().join(format!(
            "nav-table-usage-contract-{}.sqlite",std::process::id()));
        let _=std::fs::remove_file(&path);
        {
            let db=rusqlite::Connection::open(&path).unwrap();
            db.execute_batch(
                "CREATE TABLE table_usage (src TEXT,src_object TEXT,table_node TEXT,
                    table_name TEXT,usage TEXT,count INTEGER,new_vs_original INTEGER);
                 INSERT INTO table_usage VALUES
                    ('Codeunit 80.Go','Codeunit 80','Table 18','Customer','READ',2,0),
                    ('Codeunit 80.Post','Codeunit 80','Table 18','Customer','READ',3,1),
                    ('Codeunit 80.Go','Codeunit 80','Table 42','Caption','WRITE',1,0),
                    ('Codeunit 81.Go','Codeunit 81','Table 90','Other','READ',50,1);"
            ).unwrap();
        }
        let reached=std::collections::BTreeSet::from(["Codeunit 80".into()]);
        let procedures=std::collections::BTreeSet::from([
            "Codeunit 80.Go".into(),"Codeunit 80.Post".into()]);
        let result=read_persisted_table_usage(&path,&reached,&procedures).unwrap();
        assert_eq!(result.required_table_ids,
            std::collections::BTreeSet::from([18,42]));
        assert!(result.unknown_table_nodes.is_empty());
        assert_eq!(result.aggregate.len(),2);
        assert_eq!(result.aggregate[0]["table_node"],"Table 18");
        assert_eq!(result.aggregate[0]["count"],5);
        assert_eq!(result.aggregate[0]["new_vs_original"],1);
        assert_eq!(result.by_procedure["Codeunit 80.Go"].len(),2);
        assert_eq!(result.by_procedure["Codeunit 80.Post"][0]["count"],3);
        assert_eq!(result.graph_sha256.len(),64);
        let _=std::fs::remove_file(path);
    }
    #[test]
    fn reached_context_tracks_table_object_property_without_fake_coverage(){
        let raw="OBJECT Codeunit 80 Test\n  PROPERTIES\n  {\n    TableNo=42;\n  }\n  CODE\n  {\n    PROCEDURE Go@1();\n    BEGIN\n    END;\n  }";
        let blocks=std::collections::BTreeMap::from([
            (("codeunit".into(),80),raw.into()),
        ]);
        let origins=crate::canonical_source::SourceIndex{
            schema_version:1,source_zip:"test.zip".into(),
            origins:std::collections::BTreeMap::from([(
                "Codeunit 80".into(),crate::canonical_source::SourceOrigin{
                    source_path:"/source/Codeunit80.txt".into(),
                    source_label:"Codeunit80.txt".into(),object_line_offset:0,
                    raw_block_sha256:crate::hash(raw.as_bytes()),
                    member_sha256:crate::hash(raw.as_bytes()),
                }
            )]),
            missing:vec![],ambiguous:vec![],canonical_equivalent:false,
        };
        let reached=std::collections::BTreeSet::from(["Codeunit 80".into()]);
        let context=reached_source_table_context(&blocks,&origins,&reached).unwrap();
        assert_eq!(context["required_source_declaration_ids"],json!([42]));
        assert_eq!(context["missing_source_declaration_ids"],json!([42]));
        assert_eq!(context["table_dependency_coverage_complete"],false);
    }
    #[test]
    fn reached_table_context_does_not_scan_unreached_table_references(){
        let cu80="OBJECT Codeunit 80 A\n  CODE\n  {\n    PROCEDURE Main@1(VAR Customer@1 : Record 18);\n    BEGIN\n    END;\n  }";
        let cu81="OBJECT Codeunit 81 B\n  CODE\n  {\n    PROCEDURE Other@1(VAR Sales@1 : Record 37);\n    BEGIN\n    END;\n  }";
        let tab18="OBJECT Table 18 Customer\n  FIELDS\n  {\n    { 1 ; ;No. ;Code20 }\n  }";
        let tab37="OBJECT Table 37 Sales\n  FIELDS\n  {\n    { 1 ; ;No. ;Code20 }\n  }";
        let blocks=std::collections::BTreeMap::from([
            (("codeunit".into(),80),cu80.into()),
            (("codeunit".into(),81),cu81.into()),
            (("table".into(),18),tab18.into()),
            (("table".into(),37),tab37.into()),
        ]);
        let origin=|name:&str,raw:&str|{
            crate::canonical_source::SourceOrigin{
                source_path:format!("/snap/{name}.txt"),source_label:format!("{name}.txt"),
                object_line_offset:0,raw_block_sha256:crate::hash(raw.as_bytes()),
                member_sha256:crate::hash(raw.as_bytes()),
            }
        };
        let origins=crate::canonical_source::SourceIndex{
            schema_version:1,source_zip:"test.zip".into(),
            origins:std::collections::BTreeMap::from([
                ("Codeunit 80".into(),origin("cu80",cu80)),
                ("Codeunit 81".into(),origin("cu81",cu81)),
                ("Table 18".into(),origin("table18",tab18)),
                ("Table 37".into(),origin("table37",tab37)),
            ]),
            missing:vec![],ambiguous:vec![],canonical_equivalent:false,
        };
        let reached=std::collections::BTreeSet::from(["Codeunit 80".into()]);
        let context=reached_source_table_context(&blocks,&origins,&reached).unwrap();
        assert_eq!(context["required_source_declaration_ids"],json!([18]));
        assert!(context["tables"].get("18").is_some());
        assert!(context["tables"].get("37").is_none());
        assert_eq!(context["table_dependency_coverage_complete"],false);
    }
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
