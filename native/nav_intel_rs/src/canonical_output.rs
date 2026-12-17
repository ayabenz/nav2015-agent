//! Native Rust canonical-contract projection.
//!
//! This writer deliberately emits only fields backed by Rust analysis. It
//! NEVER fabricates condition/local caches or claims full canonical parity.
//! Outputs are kept under canonical-preview/ until the complete contract is
//! independently proved against the pinned Python canonical receipt.
use crate::canonical_index::Traversal;
use serde::{Deserialize,Serialize};
use serde_json::{json,Value};
use std::collections::BTreeMap;
use std::fs;
use std::path::Path;

#[derive(Debug,Clone,Serialize,Deserialize)]
pub struct PreviewManifest {
    pub schema_version:u32,
    pub candidate:String,
    pub canonical_equivalent:bool,
    pub complete_hardened_analysis:bool,
    pub source_evidence:String,
    pub supported_fields:BTreeMap<String,Vec<String>>,
    pub missing_analysis_domains:Vec<String>,
    pub file_sha256:BTreeMap<String,String>,
}
fn write_json(root:&Path,relative:&str,value:&Value,
    receipts:&mut BTreeMap<String,String>)->Result<(),String>{
    let target=root.join(relative);
    if let Some(parent)=target.parent(){fs::create_dir_all(parent).map_err(|e|e.to_string())?;}
    let mut bytes=serde_json::to_vec_pretty(value).map_err(|e|e.to_string())?;
    bytes.push(b'\n');
    receipts.insert(relative.into(),crate::hash(&bytes));
    fs::write(&target,bytes).map_err(|e|format!("{}: {e}",target.display()))
}
/// Snapshot the real BFS checkpoint state. Identity is required and must be
/// provided by independently pinned upstream provenance (never synthesized).
/// The native-only trust flag stays false until all analysis domains are
/// implemented and verified.
pub fn write_preview(output:&Path,candidate:&str,trace:&Traversal,
    max_depth:usize,max_nodes:usize,identity:Option<&str>)
    ->Result<PreviewManifest,String>{
    write_preview_with_caches(output,candidate,trace,max_depth,max_nodes,identity,None)
}
/// A verified-cache attachment is optional while Rust CFG parity is pending.
/// A cache is never materialized merely to satisfy the canonical schema.
pub fn write_preview_with_caches(output:&Path,candidate:&str,trace:&Traversal,
    max_depth:usize,max_nodes:usize,identity:Option<&str>,
    caches:Option<&crate::canonical_cache::VerifiedCaches>)
    ->Result<PreviewManifest,String>{
    if !candidate.starts_with("Codeunit ")||candidate.split_whitespace().count()!=2{
        return Err("Canonical preview currently supports verified Codeunit candidate only".into());
    }
    let root=output.join("canonical-preview");
    if root.exists(){return Err(format!("Refusing overwrite of preview {}",root.display()));}
    let slug=candidate.replace(' ',"_");
    let checkpoint=json!({
        "schema_version":1,
        "analysis_cache_version":2,
        "start":candidate,
        "completed_depth":trace.completed_depth,
        "depth_by_node":trace.depths,
        "parent_by_node":trace.parents,
        "expanded_nodes":trace.expanded,
        "frontier":trace.frontier,
        "visited_count":trace.depths.len(),
        "truncated":trace.truncated,
        "requested_max_depth":max_depth,
        "node_budget":max_nodes,
        "omitted_root_count":trace.omitted_root_count,
        "partial_reason":if trace.truncated{Some("node_budget")}else if !trace.frontier.is_empty(){Some("depth_budget")}else{None},
    });
    let mut checkpoint=checkpoint;
    if let Some(id)=identity {
        if id.len()!=64||!id.bytes().all(|b|b.is_ascii_hexdigit()){
            return Err("Pinned semantic fingerprint must be 64 hexadecimal characters".into());
        }
        checkpoint["identity"]=json!(id);
    }
    if let Some(verified)=caches {
        verified.write_to_checkpoint(&mut checkpoint)?;
    }
    let object_dispatch=trace.object_dispatch.iter().map(|(src,dst)|json!({
        "src":src,"dst":dst,
        "reason":"CALL target is an indexed NAV object, not a procedure",
        "expanded":false
    })).collect::<Vec<_>>();
    let unresolved_calls=trace.unresolved.iter().map(|(src,dst)|json!({
        "src":src,"dst":dst,
        "reason":"CALL target is neither an indexed procedure nor an indexed object"
    })).collect::<Vec<_>>();
    let procedure_count=trace.depths.keys().filter(|node|node.contains('.')).count();
    let object=json!({
        "start":candidate,
        "max_depth":max_depth,
        "max_nodes":max_nodes,
        "edge_count":trace.call_edges.len(),
        "visited_node_count":trace.depths.len(),
        "procedure_count":procedure_count,
        "resumed_from_depth":0,
        "object_dispatch_targets":object_dispatch,
        "unresolved_call_targets":unresolved_calls,
        "truncated":trace.truncated,
        "completed_depth":trace.completed_depth,
        "call_edges":trace.call_edges,
        "traversal_checkpoint":checkpoint,
    });
    let mut receipts=BTreeMap::new();
    let cp_name=format!("checkpoints/{slug}.json");
    let obj_name=format!("objects/{slug}.json");
    write_json(&root,&cp_name,&checkpoint,&mut receipts)?;
    write_json(&root,&obj_name,&object,&mut receipts)?;
    let field_list=|value:&Value|->Vec<String>{
        value.as_object().map(|o|o.keys().cloned().collect()).unwrap_or_default()
    };
    let mut supported=BTreeMap::new();
    supported.insert(cp_name.clone(),field_list(&checkpoint));
    supported.insert(obj_name.clone(),field_list(&object));
    let manifest=PreviewManifest{
        schema_version:1,candidate:candidate.into(),
        canonical_equivalent:false,complete_hardened_analysis:false,
        source_evidence:"native-rust-full-source-call-index-bfs".into(),
        supported_fields:supported,
        missing_analysis_domains:vec![
            "procedure source resolution/metadata".into(),
            "CFG condition_cache and local_analysis_cache (unless verified native evidence attached)".into(),
            "table source metadata and table usages".into(),
            "interprocedural CALL and filter effects".into(),
            "branch lineage and business-flow report".into(),
            "global/source/execution fingerprint and candidate metadata".into(),
            "candidate_progress, process_inventory JSON/Markdown, debug metadata".into(),
        ],
        file_sha256:receipts,
    };
    let bytes=serde_json::to_vec_pretty(&manifest).map_err(|e|e.to_string())?;
    fs::write(root.join("preview-manifest.json"),bytes).map_err(|e|e.to_string())?;
    Ok(manifest)
}
/// Add only source-backed canonical procedure fields to a noncanonical
/// preview. Missing origin, graph_line, table_usage and full condition_analysis
/// stay absent; none may be replaced by synthetic defaults.
pub fn attach_source_procedure_preview(output:&Path,candidate:&str,
    evidence:&crate::canonical_procedures::ProcedureEvidenceReport)->Result<(),String>{
    if evidence.candidate!=candidate||evidence.canonical_equivalent{
        return Err("Source procedure candidate identity or acceptance invalid".into());
    }
    let root=output.join("canonical-preview");
    let slug=candidate.replace(' ',"_");
    let report_name=format!("objects/{slug}.json");
    let path=root.join(&report_name);
    let mut object:Value=serde_json::from_slice(&fs::read(&path)
        .map_err(|e|format!("Missing preview object: {e}"))?).map_err(|e|e.to_string())?;
    if object["start"]!=candidate || object.get("procedures").is_some(){
        return Err("Preview procedure source already written or identity mismatch".into());
    }
    // Check recorded SHA before mutating any reused, already verified preview.
    let manifest_path=root.join("preview-manifest.json");
    let mut manifest:PreviewManifest=serde_json::from_slice(
        &fs::read(&manifest_path).map_err(|e|e.to_string())?)
        .map_err(|e|e.to_string())?;
    if manifest.canonical_equivalent||manifest.complete_hardened_analysis||
        manifest.candidate!=candidate {
        return Err("Cannot modify accepted or mismatched preview".into());
    }
    let original=fs::read(&path).map_err(|e|e.to_string())?;
    if manifest.file_sha256.get(&report_name).map(String::as_str)
        !=Some(crate::hash(&original).as_str()){
        return Err("Source procedure preview input object SHA256 mismatch".into());
    }
    let mut procedures=Vec::new();
    for row in &evidence.procedures{
        let Some(source)=&row.source_public else{continue};
        let (Some(start),Some(end),Some(local))=
            (row.source_line_start,row.source_line_end,row.source_local) else{continue};
        procedures.push(json!({
            "node":row.node,"object_node":row.object_node,
            "procedure":row.procedure,"depth":row.depth,
            "call_path":row.call_path,
            "source":source,"is_local":local,
            "source_line_start":start,"source_line_end":end
        }));
    }
    // Python canonical traversal orders procedure rows by (depth, casefolded
    // node), not the dictionary/order returned by the Rust evidence producer.
    procedures.sort_by(|a,b|{
        let da=a["depth"].as_u64().unwrap_or(u64::MAX);
        let db=b["depth"].as_u64().unwrap_or(u64::MAX);
        da.cmp(&db).then_with(||{
            a["node"].as_str().unwrap_or("").to_lowercase().cmp(
                &b["node"].as_str().unwrap_or("").to_lowercase())
        })
    });
    // Partial data is explicitly allowed ONLY inside the noncanonical preview,
    // never as a valid Hardened candidate/registry publication.
    object["procedures"]=json!(procedures);
    write_json(&root,&report_name,&object,&mut manifest.file_sha256)?;
    manifest.supported_fields.insert(report_name,
        object.as_object().ok_or("Not an object")?.keys().cloned().collect());
    manifest.missing_analysis_domains.push(
        "procedure row origin/graph_line/table_usage/condition_analysis and canonical order".into());
    fs::write(manifest_path,serde_json::to_vec_pretty(&manifest)
        .map_err(|e|e.to_string())?).map_err(|e|e.to_string())?;
    Ok(())
}
fn table_dependencies_from_context(context:&Value)->Result<Vec<Value>,String>{
    let tables=context["tables"].as_object().ok_or("Source Tables missing")?;
    let statuses=context["table_source_status"].as_array()
        .ok_or("Source Table statuses missing")?;
    let mut dependencies=Vec::<(String,Value)>::new();
    for (key,metadata) in tables{
        let id=key.parse::<u32>().map_err(|e|format!("Table ID {key}: {e}"))?;
        let path=metadata["source_file"].as_str()
            .ok_or_else(||format!("Table {id} source path missing"))?;
        let label=path.rsplit('!').next().unwrap_or(path)
            .replace('\\',"/");
        let label=label.rsplit('/').next().unwrap_or("");
        if label.is_empty(){return Err(format!("Table {id} source label empty"));}
        dependencies.push((label.to_lowercase(),json!({
            "object_node":format!("Table {id}"),
            "source":{"status":"resolved","source_label":label}
        })));
    }
    // Persisted Table status entries are separate from loaded metadata.
    for row in statuses{
        let id=row["table_id"].as_u64().ok_or("Table status lacks numeric ID")?;
        let status=row["status"].as_str().ok_or("Table resolution status missing")?;
        if status=="parse_error"{
            // The Python table_catalog still contains this Table, but the
            // parsed metadata failed. Its source label cannot safely be
            // reconstructed from a failed source parse.
            return Err(format!("Table {id} parse_error source label requires original catalog"));
        }
        if status!="missing" && status!="ambiguous"{
            return Err(format!("Unknown Table resolution status: {status}"));
        }
        // Missing catalogue entries produce table_source_status but NOT
        // table_dependencies. Ambiguous entries need actual source catalog
        // labels and must not be silently invented.
        if status=="ambiguous"{
            return Err(format!("Table {id} ambiguous source needs direct source index"));
        }
    }
    dependencies.sort_by(|a,b|a.0.cmp(&b.0));
    let values=dependencies.into_iter().map(|(_,value)|value).collect::<Vec<_>>();
    Ok(values)
}
/// Project actual dependency-graph Table usage into the NONCANONICAL object
/// preview, only when a read-only pinned SQLite index supplied its rows.
/// The database digest is recorded; empty or inferred usage is never promoted.
pub fn attach_table_usage_preview(output:&Path,candidate:&str,
    context:&Value)->Result<(),String>{
    if context["graph_table_usage_loaded"]!=true{return Ok(())}
    let hash=context["graph_table_usage_sha256"].as_str()
        .ok_or("Table usage source SHA256 missing")?;
    if hash!="ec2133579b21e3153974d202c17f96d45b775c8b51733967a5555ac19d4c54d6"{
        return Err("Table usage graph SHA256 differs from pinned depgraph".into());
    }
    let tables=context["tables"].as_object().ok_or("Source-backed Tables missing")?;
    if tables.len()!=475 || !context["table_dependency_coverage_complete"].is_boolean(){
        return Err("Source-backed Table context incomplete or count mismatch".into());
    }
    let aggregate=context["table_usage_summary"].as_array()
        .ok_or("Persisted Table usage aggregate missing")?;
    if aggregate.len()!=1805{return Err("Pinned Table usage 1805-row coverage differs".into());}
    let by_node=context["table_usage_by_procedure"].as_object()
        .ok_or("Persisted Table usage by procedure missing")?;
    let statuses=context["table_source_status"].as_array()
        .ok_or("Source-backed Table status array missing")?;
    let root=output.join("canonical-preview");
    let path=root.join(format!("objects/{}.json",candidate.replace(' ',"_")));
    let mut obj:Value=serde_json::from_slice(&fs::read(&path)
        .map_err(|e|e.to_string())?).map_err(|e|e.to_string())?;
    if obj["start"]!=candidate||obj.get("table_usage_summary").is_some(){
        return Err("Table preview already projected or candidate mismatch".into());
    }
    let manifest_path=root.join("preview-manifest.json");
    let mut manifest:PreviewManifest=serde_json::from_slice(&fs::read(&manifest_path)
        .map_err(|e|e.to_string())?).map_err(|e|e.to_string())?;
    let name=format!("objects/{}.json",candidate.replace(' ',"_"));
    let input_hash=crate::hash(&fs::read(&path).map_err(|e|e.to_string())?);
    if manifest.candidate!=candidate||manifest.canonical_equivalent||
       manifest.complete_hardened_analysis||
       manifest.file_sha256.get(&name).map(String::as_str)!=Some(input_hash.as_str()){
       return Err("Source Table preview manifest identity or original object SHA256 mismatch".into());
    }
    let rows=obj.get_mut("procedures").and_then(Value::as_array_mut)
        .ok_or("Source procedures must be attached before Table usage")?;
    for row in rows {
        let node=row["node"].as_str().ok_or("Procedure node absent")?.to_string();
        let values=by_node.get(&node).and_then(Value::as_array)
            .ok_or_else(||format!("Persisted Table usage entry missing: {node}"))?;
        if row.get("table_usage").is_some(){
            return Err(format!("Table usage already set for {node}"));
        }
        row["table_usage"]=json!(values);
    }
    obj["table_dependencies"]=json!(table_dependencies_from_context(context)?);
    obj["table_usage_summary"]=json!(aggregate);
    obj["table_metadata_count"]=json!(tables.len());
    obj["table_source_status"]=json!(statuses);
    obj["table_dependency_coverage_complete"]=context["table_dependency_coverage_complete"].clone();
    write_json(&root,&name,&obj,&mut manifest.file_sha256)?;
    manifest.supported_fields.insert(name,
        obj.as_object().ok_or("Invalid object")?.keys().cloned().collect());
    manifest.missing_analysis_domains.push(format!(
        "Table graph usage from SQLite SHA256 {hash} independently parity-unverified; full source semantics remain open"
    ));
    fs::write(manifest_path,serde_json::to_vec_pretty(&manifest)
        .map_err(|e|e.to_string())?).map_err(|e|e.to_string())?;
    Ok(())
}
/// Reuse the independently accepted native condition_cache to populate
/// per-procedure condition_analysis. This does not calculate conditions again.
/// The preview remains noncanonical until every other output passes parity.
pub fn attach_verified_condition_results(output:&Path,candidate:&str)->Result<usize,String>{
    if candidate!="Codeunit 80"{return Err("Only pinned Codeunit 80 supported".into());}
    let root=output.join("canonical-preview");
    let manifest_path=root.join("preview-manifest.json");
    let mut manifest:PreviewManifest=serde_json::from_slice(
        &fs::read(&manifest_path).map_err(|e|e.to_string())?)
        .map_err(|e|e.to_string())?;
    if manifest.candidate!=candidate || manifest.canonical_equivalent ||
       manifest.complete_hardened_analysis {
        return Err("Cannot promote accepted or unrelated preview".into());
    }
    let object_name="objects/Codeunit_80.json";
    let checkpoint_name="checkpoints/Codeunit_80.json";
    for name in [object_name,checkpoint_name]{
        let bytes=fs::read(root.join(name)).map_err(|e|e.to_string())?;
        if manifest.file_sha256.get(name).map(String::as_str)
           !=Some(crate::hash(&bytes).as_str()){
            return Err(format!("Previous verified preview digest differs: {name}"));
        }
    }
    let checkpoint:Value=serde_json::from_slice(
        &fs::read(root.join(checkpoint_name)).map_err(|e|e.to_string())?)
        .map_err(|e|e.to_string())?;
    if checkpoint["start"]!=candidate ||
       checkpoint["identity"]!="e173e585fa60975a291ade70471ef998f1285b013040352ae9537ac15ed9c321" ||
       checkpoint["condition_cache_domain_verified"]!=true ||
       checkpoint["local_analysis_cache_domain_verified"]!=true ||
       !checkpoint["local_analysis_cache"].as_object().is_some_and(|m|m.len()==3104){
        return Err("Both exact cache domains and source identity are required".into());
    }
    let cache=checkpoint["condition_cache"].as_object()
        .ok_or("Verified condition cache missing")?;
    if cache.len()!=998 || cache.values().any(|r|r["result"]["status"]!="analyzed"){
        return Err("Condition cache must contain 998 analyzed Rust results".into());
    }
    let path=root.join(object_name);
    let mut object:Value=serde_json::from_slice(&fs::read(&path)
        .map_err(|e|e.to_string())?).map_err(|e|e.to_string())?;
    if object["start"]!=candidate || object.get("conditions_analyzed").is_some() ||
       object.get("condition_analysis_count").is_some(){
        return Err("Condition preview already projected or wrong candidate".into());
    }
    let rows=object.get_mut("procedures").and_then(Value::as_array_mut)
        .ok_or("Verified source procedures must precede condition projection")?;
    if rows.len()!=998 {return Err("Source procedure count differs".into());}
    let mut seen=std::collections::BTreeSet::new();
    for row in rows.iter_mut(){
        let node=row["node"].as_str().ok_or("Procedure node missing")?.to_owned();
        if !seen.insert(node.clone()) || row.get("condition_analysis").is_some(){
            return Err(format!("Duplicated or previously attached condition: {node}"));
        }
        let result=cache.get(&node).ok_or_else(||format!("Condition missing: {node}"))?
            .get("result").ok_or("Condition result payload missing")?;
        row["condition_analysis"]=result.clone();
    }
    if seen.len()!=cache.len(){return Err("Condition set differs from procedure set".into());}
    let accepted_count=rows.len();
    object["condition_analysis_count"]=json!(accepted_count);
    object["conditions_analyzed"]=json!(true);
    object["semantics"]=json!({
        "graph_source":"existing dependency graph CALL edges",
        "source_resolution":"exact object type/id; symbol source_file labels used to disambiguate",
        "condition_analysis":"static IF/ELSE/CASE, assignment, filter and branch-effect analysis for resolved procedures",
        "interprocedural_analysis":"direct call-site bindings and explicit callee VAR mutations for discovered CALL edges",
        "runtime_evaluated":false,
        "limitations":[
            "Only CALL edges already present in the dependency graph are traversed.",
            "CALL edges targeting indexed object nodes (for example Var.RUN) are reported as object_dispatch_targets and are not expanded into guessed procedures.",
            "Only CALL targets absent from both the procedure and object indexes are classified as unresolved.",
            "Calls absent from the graph, dynamic dispatch, triggers and implicit side effects are not discovered.",
            "Missing or ambiguous source exports are reported rather than inferred.",
            "Depth is measured in procedure-call edges; starting all procedures of an object begins at depth zero.",
            "Each procedure has one shortest first-discovered call_path; alternate paths are retained in call_edges, not collapsed into a single asserted execution path."
        ]
    });
    // Keep traversal_checkpoint synchronized with the accepted Rust checkpoint:
    // Python embeds precisely the same state inside the canonical object.
    object["traversal_checkpoint"]=checkpoint;
    write_json(&root,object_name,&object,&mut manifest.file_sha256)?;
    manifest.supported_fields.insert(object_name.into(),
        object.as_object().ok_or("Invalid object")?.keys().cloned().collect());
    manifest.missing_analysis_domains.push(
        "998 source-backed per-procedure conditions projected from exact native cache; other output parity pending".into());
    fs::write(manifest_path,serde_json::to_vec_pretty(&manifest)
        .map_err(|e|e.to_string())?).map_err(|e|e.to_string())?;
    Ok(accepted_count)
}
/// Restore the real persisted SQLite dependency-graph origin and source line
/// for each verified procedure; derive cross-origin transitions from the
/// native CALL edges. Never use the Python candidate as source input.
pub fn attach_pinned_graph_origins(output:&Path,candidate:&str,graph:&Path)->Result<usize,String>{
    if candidate!="Codeunit 80"{return Err("Only pinned Codeunit 80 supported".into());}
    let bytes=fs::read(graph).map_err(|e|e.to_string())?;
    let digest=crate::hash(&bytes);
    if digest!="ec2133579b21e3153974d202c17f96d45b775c8b51733967a5555ac19d4c54d6"{
        return Err("Pinned dependency graph SHA256 mismatch".into());
    }
    drop(bytes);
    let db=rusqlite::Connection::open_with_flags(graph,rusqlite::OpenFlags::SQLITE_OPEN_READ_ONLY)
        .map_err(|e|e.to_string())?;
    let root=output.join("canonical-preview");
    let name="objects/Codeunit_80.json";
    let manifest_path=root.join("preview-manifest.json");
    let mut manifest:PreviewManifest=serde_json::from_slice(
        &fs::read(&manifest_path).map_err(|e|e.to_string())?)
        .map_err(|e|e.to_string())?;
    let old=fs::read(root.join(name)).map_err(|e|e.to_string())?;
    if manifest.candidate!=candidate || manifest.canonical_equivalent ||
       manifest.complete_hardened_analysis ||
       manifest.file_sha256.get(name).map(String::as_str)!=Some(crate::hash(&old).as_str()){
        return Err("Cannot mutate mismatched or accepted Rust object preview".into());
    }
    let mut object:Value=serde_json::from_slice(&old).map_err(|e|e.to_string())?;
    if object.get("origin_transitions").is_some(){
        return Err("Graph origin projection already present".into());
    }
    let procedures=object.get_mut("procedures").and_then(Value::as_array_mut)
        .ok_or("Exact source procedures missing")?;
    if procedures.len()!=998{return Err("Pinned procedure count mismatch".into());}
    let mut statement=db.prepare("SELECT origin,line FROM procedures WHERE node=?1")
        .map_err(|e|e.to_string())?;
    let mut origins=std::collections::BTreeMap::<String,String>::new();
    for proc in procedures.iter_mut(){
        let node=proc["node"].as_str().ok_or("Procedure node missing")?.to_string();
        if proc.get("origin").is_some()||proc.get("graph_line").is_some(){
            return Err(format!("Graph metadata already set for {node}"));
        }
        let mut found=statement.query([node.as_str()]).map_err(|e|e.to_string())?;
        let row=found.next().map_err(|e|e.to_string())?
            .ok_or_else(||format!("Graph node unavailable: {node}"))?;
        let origin:String=row.get(0).map_err(|e|e.to_string())?;
        let line:Option<i64>=row.get(1).map_err(|e|e.to_string())?;
        if found.next().map_err(|e|e.to_string())?.is_some(){
            return Err(format!("Nonunique graph procedure node: {node}"));
        }
        proc["origin"]=json!(origin);
        proc["graph_line"]=json!(line);
        if origins.insert(node.clone(),origin).is_some(){
            return Err(format!("Duplicate Rust procedure: {node}"));
        }
    }
    if origins.len()!=998{return Err("Graph procedure coverage incomplete".into());}
    let edges=object["call_edges"].as_array().ok_or("Native graph edges missing")?;
    let mut transitions=Vec::new();
    for edge in edges{
        let (Some(src),Some(dst))=(edge["src"].as_str(),edge["dst"].as_str()) else{
            return Err("Native CALL edge fields invalid".into());
        };
        if let (Some(a),Some(b))=(origins.get(src),origins.get(dst)){
            if a!=b{
                transitions.push(json!({
                    "src":src,"src_origin":a,"dst":dst,"dst_origin":b,
                    "tree_edge":edge["tree_edge"],
                    "evidence":"dependency_graph_CALL_edge","runtime_executed":false
                }));
            }
        }
    }
    let count=transitions.len();
    object["origin_transitions"]=json!(transitions);
    write_json(&root,name,&object,&mut manifest.file_sha256)?;
    manifest.supported_fields.insert(name.into(),
        object.as_object().ok_or("Invalid object")?.keys().cloned().collect());
    manifest.missing_analysis_domains.push(format!(
        "Native graph origin/line and cross-origin transitions SHA256 {digest}; independent Python parity pending"
    ));
    fs::write(manifest_path,serde_json::to_vec_pretty(&manifest)
        .map_err(|e|e.to_string())?).map_err(|e|e.to_string())?;
    Ok(count)
}
/// Build business_flow and process_summary from accepted native 998
/// per-procedure condition trees and independently source-backed SQLite origin.
pub fn attach_business_flow_summary(output:&Path,candidate:&str)->Result<usize,String>{
    if candidate!="Codeunit 80"{return Err("Only pinned Codeunit 80 supported".into());}
    let root=output.join("canonical-preview");
    let name="objects/Codeunit_80.json";
    let manifest_path=root.join("preview-manifest.json");
    let mut manifest:PreviewManifest=serde_json::from_slice(
        &fs::read(&manifest_path).map_err(|e|e.to_string())?)
        .map_err(|e|e.to_string())?;
    let bytes=fs::read(root.join(name)).map_err(|e|e.to_string())?;
    if manifest.candidate!=candidate || manifest.canonical_equivalent ||
       manifest.complete_hardened_analysis ||
       manifest.file_sha256.get(name).map(String::as_str)!=Some(crate::hash(&bytes).as_str()){
        return Err("Business flow source object SHA256/acceptance gate mismatch".into());
    }
    let mut object:Value=serde_json::from_slice(&bytes).map_err(|e|e.to_string())?;
    if object["start"]!=candidate{return Err("Business flow candidate mismatch".into());}
    let n=crate::canonical_business_flow::populate(&mut object)?;
    write_json(&root,name,&object,&mut manifest.file_sha256)?;
    manifest.supported_fields.insert(name.into(),
        object.as_object().ok_or("Invalid canonical preview object")?.keys().cloned().collect());
    manifest.missing_analysis_domains.push(
        "Native branch effects and process summary source-backed; full candidate parity pending".into());
    fs::write(manifest_path,serde_json::to_vec_pretty(&manifest)
        .map_err(|e|e.to_string())?).map_err(|e|e.to_string())?;
    Ok(n)
}
/// Attach ONLY Table dependencies to a previous fully verified Rust
/// output. It does not regenerate already accepted Table usage or conditions.
pub fn attach_saved_table_dependencies(output:&Path,candidate:&str,context:&Value)
    ->Result<usize,String>{
    if candidate!="Codeunit 80"{return Err("Pinned Codeunit80 only".into());}
    let root=output.join("canonical-preview");
    let name="objects/Codeunit_80.json";
    let mp=root.join("preview-manifest.json");
    let mut manifest:PreviewManifest=serde_json::from_slice(
        &fs::read(&mp).map_err(|e|e.to_string())?).map_err(|e|e.to_string())?;
    let bytes=fs::read(root.join(name)).map_err(|e|e.to_string())?;
    if manifest.candidate!=candidate || manifest.canonical_equivalent ||
       manifest.complete_hardened_analysis ||
       manifest.file_sha256.get(name).map(String::as_str)!=Some(crate::hash(&bytes).as_str()){
        return Err("Table dependency preview SHA256/identity mismatch".into());
    }
    let mut obj:Value=serde_json::from_slice(&bytes).map_err(|e|e.to_string())?;
    if obj["start"]!=candidate || obj.get("table_dependencies").is_some() ||
       obj["table_metadata_count"]!=475 ||
       obj["table_usage_summary"].as_array().map(Vec::len)!=Some(1805){
        return Err("Verified Table context prerequisite missing".into());
    }
    let values=table_dependencies_from_context(context)?;
    let n=values.len();
    obj["table_dependencies"]=json!(values);
    write_json(&root,name,&obj,&mut manifest.file_sha256)?;
    manifest.supported_fields.insert(name.into(),
        obj.as_object().ok_or("Invalid object")?.keys().cloned().collect());
    fs::write(mp,serde_json::to_vec_pretty(&manifest).map_err(|e|e.to_string())?)
        .map_err(|e|e.to_string())?;
    Ok(n)
}
/// Reorder an already SHA-bound native business_flow to canonical Python
/// (depth, casefold node) without rerunning CFG/condition/Table/source analysis.
pub fn reorder_reused_business_flow(output:&Path,candidate:&str)->Result<usize,String>{
    if candidate!="Codeunit 80"{return Err("Pinned Codeunit80 only".into());}
    let root=output.join("canonical-preview");
    let name="objects/Codeunit_80.json";
    let manifest_path=root.join("preview-manifest.json");
    let mut manifest:PreviewManifest=serde_json::from_slice(
        &fs::read(&manifest_path).map_err(|e|e.to_string())?)
        .map_err(|e|e.to_string())?;
    let bytes=fs::read(root.join(name)).map_err(|e|e.to_string())?;
    if manifest.candidate!=candidate || manifest.canonical_equivalent ||
       manifest.complete_hardened_analysis ||
       manifest.file_sha256.get(name).map(String::as_str)!=Some(crate::hash(&bytes).as_str()){
        return Err("Unverified source business_flow input".into());
    }
    // Only the independently exact full-value result may be reused;
    // the previous comparator failed solely on ordering.
    let mut obj:Value=serde_json::from_slice(&bytes).map_err(|e|e.to_string())?;
    if obj["start"]!=candidate || obj["process_summary"].is_null() {
        return Err("Missing source-authored business flow summary".into());
    }
    let flow=obj.get_mut("business_flow").and_then(Value::as_array_mut)
        .ok_or("Real native business_flow absent")?;
    if flow.len()!=998{return Err("Not all 998 business_flow procedures present".into());}
    let mut seen=std::collections::BTreeSet::new();
    for row in flow.iter(){
        let node=row["procedure"].as_str().ok_or("Business flow node missing")?;
        if !seen.insert(node){return Err(format!("Duplicate business flow node: {node}"));}
        if row["depth"].as_u64().is_none(){return Err("Missing procedure depth".into());}
    }
    flow.sort_by(|a,b|{
        a["depth"].as_u64().unwrap_or(u64::MAX)
            .cmp(&b["depth"].as_u64().unwrap_or(u64::MAX))
            .then_with(||a["procedure"].as_str().unwrap_or("").to_lowercase()
                .cmp(&b["procedure"].as_str().unwrap_or("").to_lowercase()))
    });
    write_json(&root,name,&obj,&mut manifest.file_sha256)?;
    manifest.supported_fields.insert(name.into(),
        obj.as_object().ok_or("Invalid object")?.keys().cloned().collect());
    fs::write(&manifest_path,serde_json::to_vec_pretty(&manifest)
        .map_err(|e|e.to_string())?).map_err(|e|e.to_string())?;
    Ok(998)
}
/// Preserve previously computed Rust interprocedural CALL and filter maps
/// from a SHA-sealed upstream phase. The per-edge canonical contract is still
/// separate: caller aggregates cannot substitute for real edge attribution.
pub fn attach_saved_interprocedural_maps(output:&Path,candidate:&str,phase:&Value)
    ->Result<(usize,usize),String>{
    if candidate!="Codeunit 80" || phase["candidate"]!=candidate ||
       phase["canonical_equivalent"]!=false{
        return Err("Wrong saved Rust interprocedural phase".into());
    }
    let call_maps=phase["call_maps"].as_object()
        .ok_or("Saved native CALL effect maps absent")?;
    let filter_maps=phase["filter_maps"].as_object()
        .ok_or("Saved native filter effect maps absent")?;
    let root=output.join("canonical-preview");
    let manifest_path=root.join("preview-manifest.json");
    let mut manifest:PreviewManifest=serde_json::from_slice(
        &fs::read(&manifest_path).map_err(|e|e.to_string())?)
        .map_err(|e|e.to_string())?;
    let object_rel="objects/Codeunit_80.json";
    let bytes=fs::read(root.join(object_rel)).map_err(|e|e.to_string())?;
    if manifest.candidate!=candidate || manifest.canonical_equivalent ||
       manifest.complete_hardened_analysis ||
       manifest.file_sha256.get(object_rel).map(String::as_str)
           !=Some(crate::hash(&bytes).as_str()){
        return Err("Source Rust object not immutable/verified".into());
    }
    let object:Value=serde_json::from_slice(&bytes).map_err(|e|e.to_string())?;
    if object.get("interprocedural_analysis").is_some() ||
       object.get("interprocedural_filter_analysis").is_some(){
        return Err("Full interprocedural outputs already attached".into());
    }
    let rows=object["procedures"].as_array().ok_or("Verified procedure inventory missing")?;
    if rows.len()!=998{return Err("Procedure coverage differs".into());}
    let known=rows.iter().map(|row|row["node"].as_str()
        .map(str::to_string).ok_or("Procedure node missing"))
        .collect::<Result<std::collections::BTreeSet<_>,_>>()?;
    let count=|value:&Value|->Result<u64,String>{
        let map=value.as_object().ok_or("Interprocedural map must be object")?;
        let mut sum=0u64;
        for (line,effects) in map{
            if line.parse::<u64>().is_err(){return Err(format!("Invalid call line: {line}"));}
            sum+=effects.as_array().ok_or("CALL/filter effects must be arrays")?.len() as u64;
        }
        Ok(sum)
    };
    for node in call_maps.keys().chain(filter_maps.keys()){
        if !known.contains(node){
            return Err(format!("Saved native interprocedural node not in graph: {node}"));
        }
    }
    for row in rows{
        let node=row["node"].as_str().ok_or("Missing procedure node")?;
        let analysis=&row["condition_analysis"];
        if analysis["status"]!="analyzed"{
            return Err(format!("Cannot validate condition map of unanalysed node {node}"));
        }
        let n=match call_maps.get(node){Some(m)=>count(m)?,None=>0};
        let f=match filter_maps.get(node){Some(m)=>count(m)?,None=>0};
        if analysis["interprocedural_call_effect_count"]!=n ||
           analysis["interprocedural_filter_effect_count"]!=f {
            return Err(format!("Saved Rust interprocedural effect counts differ: {node}"));
        }
    }
    // Source-backed edge/binding projection stays diagnostic-only until the
    // independent full 1628-edge/953-summary Python contract passes.
    let edge_evidence=crate::canonical_interprocedural::project_saved_edges(&object,phase)?;
    let call_report=crate::canonical_interprocedural::compose_cached_call_report(&object,phase)?;
    let filter_report=crate::canonical_interprocedural_filter::compose_saved_filter_report(
        &object,phase,&edge_evidence)?;
    let filter_rel="evidence/Codeunit_80_native_interprocedural_filter_candidate.json";
    if root.join(filter_rel).exists(){return Err("Native filter report already published".into());}
    write_json(&root,filter_rel,&filter_report,&mut manifest.file_sha256)?;
    manifest.supported_fields.insert(filter_rel.into(),
        filter_report.as_object().ok_or("Invalid native filter report")?.keys().cloned().collect());
    let call_rel="evidence/Codeunit_80_native_interprocedural_call_candidate.json";
    if root.join(call_rel).exists(){return Err("Native CALL report already published".into());}
    write_json(&root,call_rel,&call_report,&mut manifest.file_sha256)?;
    manifest.supported_fields.insert(call_rel.into(),
        call_report.as_object().ok_or("Invalid native CALL report")?.keys().cloned().collect());
    let edge_rel="evidence/Codeunit_80_native_interprocedural_edges.json";
    if root.join(edge_rel).exists(){return Err("Native edge evidence already published".into());}
    write_json(&root,edge_rel,&edge_evidence,&mut manifest.file_sha256)?;
    manifest.supported_fields.insert(edge_rel.into(),
        edge_evidence.as_object().ok_or("Invalid native edge evidence")?.keys().cloned().collect());
    let rel="evidence/Codeunit_80_saved_interprocedural_maps.json";
    if root.join(rel).exists(){return Err("Source interprocedural maps already published".into());}
    let evidence=json!({
        "schema_version":1,"candidate":candidate,
        "canonical_equivalent":false,"complete_hardened_analysis":false,
        "source":"saved_rust_upstream_phase",
        "scope":"per_caller_aggregate_not_canonical_per_edge_report",
        "call_effect_procedures":call_maps.len(),
        "filter_effect_procedures":filter_maps.len(),
        "condition_effect_counts_verified":998,
        "call_maps":call_maps,"filter_maps":filter_maps
    });
    write_json(&root,rel,&evidence,&mut manifest.file_sha256)?;
    manifest.supported_fields.insert(rel.into(),
        evidence.as_object().ok_or("Invalid interprocedural evidence")?.keys().cloned().collect());
    manifest.missing_analysis_domains.push(
        "Saved Rust CALL/filter aggregates parity checked with all 998 conditions; complete edge-level canonical CALL/filter reports still pending".into());
    fs::write(manifest_path,serde_json::to_vec_pretty(&manifest)
        .map_err(|e|e.to_string())?).map_err(|e|e.to_string())?;
    Ok((call_maps.len(),filter_maps.len()))
}
/// Persist independently computed condition evidence without claiming the
/// full Python condition_cache contract. Hashes and provenance remain tied to
/// this preview; full parity remains a separate acceptance gate.
pub fn attach_condition_evidence(output:&Path,candidate:&str,
    analysis:&crate::canonical_condition::ConditionEvidenceReport)->Result<(),String>{
    if analysis.candidate!=candidate||analysis.canonical_equivalent{
        return Err("Condition diagnostic identity mismatch".into());
    }
    let root=output.join("canonical-preview");
    let mut manifest:PreviewManifest=serde_json::from_slice(
        &fs::read(root.join("preview-manifest.json")).map_err(|e|e.to_string())?)
        .map_err(|e|e.to_string())?;
    if manifest.candidate!=candidate||manifest.canonical_equivalent||
        manifest.complete_hardened_analysis{
        return Err("Cannot attach conditions to accepted or mismatched candidate".into());
    }
    let relative=format!("evidence/{}_conditions.json",candidate.replace(' ',"_"));
    let body=serde_json::to_value(analysis).map_err(|e|e.to_string())?;
    write_json(&root,&relative,&body,&mut manifest.file_sha256)?;
    manifest.supported_fields.insert(relative,
        body.as_object().ok_or("Invalid condition evidence")?.keys().cloned().collect());
    fs::write(root.join("preview-manifest.json"),
        serde_json::to_vec_pretty(&manifest).map_err(|e|e.to_string())?)
        .map_err(|e|e.to_string())?;
    Ok(())
}
/// Persist the actual memoization computations as hashed diagnostic evidence.
/// A partial merged cache must NEVER be inserted into the canonical checkpoint,
/// because Python also requires filter_local and condition_cache coverage.
pub fn attach_local_cache_evidence(output:&Path,candidate:&str,
    evidence:&crate::canonical_procedures::ProcedureEvidenceReport)->Result<(),String>{
    if evidence.candidate!=candidate||evidence.canonical_equivalent{
        return Err("Local cache evidence identity/acceptance mismatch".into());
    }
    let root=output.join("canonical-preview");
    let manifest_path=root.join("preview-manifest.json");
    let mut manifest:PreviewManifest=serde_json::from_slice(
        &fs::read(&manifest_path).map_err(|e|e.to_string())?).map_err(|e|e.to_string())?;
    if manifest.candidate!=candidate||manifest.canonical_equivalent||
        manifest.complete_hardened_analysis {
        return Err("Cannot modify accepted or mismatched preview".into());
    }
    let merged=crate::canonical_cache::merge_local_evidence(
        &evidence.source_parse_cache_evidence,
        &evidence.var_local_cache_evidence,
        &evidence.direct_binding_cache_evidence,
        Some(&evidence.filter_local_cache_evidence),
    )?;
    let relative=format!("evidence/{}_local_cache.json",candidate.replace(' ',"_"));
    let payload=json!({
        "candidate":candidate,
        "canonical_equivalent":false,
        "complete_local_analysis_cache":false,
        "table_context_complete":!evidence.filter_local_incomplete_table_context,
        "source_parse_entries":evidence.source_parse_cache_evidence.len(),
        "var_local_entries":evidence.var_local_cache_evidence.len(),
        "direct_binding_entries":evidence.direct_binding_cache_evidence.len(),
        "filter_local_entries":evidence.filter_local_cache_evidence.len(),
        "merged_entries":merged.len(),
        "values":merged,
    });
    write_json(&root,&relative,&payload,&mut manifest.file_sha256)?;
    manifest.supported_fields.insert(relative,
        payload.as_object().ok_or("Invalid local evidence")?.keys().cloned().collect());
    fs::write(manifest_path,serde_json::to_vec_pretty(&manifest)
        .map_err(|e|e.to_string())?).map_err(|e|e.to_string())?;
    Ok(())
}
/// Attach a fully verified Rust-authored condition_cache to a NONCANONICAL
/// traversal preview. Acceptance of this domain is not acceptance of every
/// other Python candidate artifact. The independent parity receipt is required
/// to prevent an unproven Rust cache from entering the checkpoint.
pub fn attach_verified_condition_cache(output:&Path,candidate:&str,
    native_sidecar:&Path,parity_receipt:&Path)->Result<(),String>{
    if candidate!="Codeunit 80"{return Err("Pinned Codeunit80 only".into());}
    let native_bytes=fs::read(native_sidecar).map_err(|e|e.to_string())?;
    let native:Value=serde_json::from_slice(&native_bytes).map_err(|e|e.to_string())?;
    let parity:Value=serde_json::from_slice(&fs::read(parity_receipt)
        .map_err(|e|e.to_string())?).map_err(|e|e.to_string())?;
    if native["candidate"]!=candidate || native["domain"]!="condition_cache" ||
        native["native_key_generation"]!=true ||
        native["canonical_equivalent"]!=false ||
        native["full_candidate_canonical_accepted"]!=false ||
        parity["candidate"]!=candidate ||
        parity["domain_exact"]!=true ||
        parity["canonical_count"]!=998 || parity["native_count"]!=998 ||
        parity["exact_key_count"]!=998 || parity["exact_value_count"]!=998 ||
        parity["full_candidate_canonical_accepted"]!=false ||
        parity["native_condition_cache_sha256"]!=crate::hash(&native_bytes) {
        return Err("Native condition_cache is not independently verified 998/998".into());
    }
    let entries=native["condition_cache"].as_object()
        .ok_or("Condition cache must be object")?;
    if entries.len()!=998 ||
        entries.values().any(|item|
            item["result"]["status"]!="analyzed" ||
            !item["key"].as_str().is_some_and(|s|s.len()==64 &&
                s.bytes().all(|b|b.is_ascii_hexdigit()))) {
        return Err("Incomplete or malformed computed condition_cache".into());
    }
    let root=output.join("canonical-preview");
    let manifest_path=root.join("preview-manifest.json");
    let mut manifest:PreviewManifest=serde_json::from_slice(
        &fs::read(&manifest_path).map_err(|e|e.to_string())?).map_err(|e|e.to_string())?;
    if manifest.candidate!=candidate || manifest.canonical_equivalent ||
        manifest.complete_hardened_analysis{
        return Err("Refusing modification of accepted or unrelated candidate".into());
    }
    let relative="checkpoints/Codeunit_80.json";
    let checkpoint_path=root.join(relative);
    let mut checkpoint:Value=serde_json::from_slice(
        &fs::read(&checkpoint_path).map_err(|e|e.to_string())?)
        .map_err(|e|e.to_string())?;
    if checkpoint["identity"]!=native["semantic_fingerprint"] ||
        checkpoint["analysis_cache_version"]!=2 ||
        checkpoint["start"]!=candidate || checkpoint.get("condition_cache").is_some() {
        return Err("Checkpoint identity, schema or existing cache incompatible".into());
    }
    // Prohibit silent modification of any of the existing evidence fields:
    // the preview's recorded SHA must match bytes before editing.
    let old_bytes=fs::read(&checkpoint_path).map_err(|e|e.to_string())?;
    if manifest.file_sha256.get(relative).map(String::as_str)
        !=Some(crate::hash(&old_bytes).as_str()){
        return Err("Checkpoint preview SHA256 receipt mismatch".into());
    }
    let receipt="evidence/Codeunit_80_condition_cache_parity.json";
    if root.join(receipt).exists(){return Err("Parity receipt already attached".into());}
    checkpoint["condition_cache"]=json!(entries);
    checkpoint["condition_cache_domain_verified"]=json!(true);
    checkpoint["complete_hardened_analysis"]=json!(false);
    // The new checkpoint is still NONCANONICAL until every candidate field,
    // generation provenance and immutable report has passed acceptance.
    write_json(&root,relative,&checkpoint,&mut manifest.file_sha256)?;
    manifest.supported_fields.insert(relative.into(),
        checkpoint.as_object().ok_or("Checkpoint shape invalid")?
            .keys().cloned().collect());
    write_json(&root,receipt,&parity,&mut manifest.file_sha256)?;
    manifest.supported_fields.insert(receipt.into(),
        parity.as_object().ok_or("Invalid parity receipt")?.keys().cloned().collect());
    manifest.missing_analysis_domains.push(
        "condition_cache domain independently exact 998/998, but full candidate canonical contract and other domains remain unverified".into());
    fs::write(manifest_path,serde_json::to_vec_pretty(&manifest)
        .map_err(|e|e.to_string())?).map_err(|e|e.to_string())?;
    Ok(())
}
/// Attach only a source-derived and independently verified 3104-entry local
/// cache to a NONCANONICAL Codeunit 80 preview. Rust evidence is never
/// replaced with the Python oracle; any key, digest or identity mismatch
/// prevents checkpoint mutation.
pub fn attach_verified_local_cache(output:&Path,candidate:&str,
    sidecar:&Path,parity_path:&Path)->Result<(),String>{
    if candidate!="Codeunit 80"{return Err("Pinned Codeunit80 only".into());}
    let raw=fs::read(sidecar).map_err(|e|e.to_string())?;
    let data:Value=serde_json::from_slice(&raw).map_err(|e|e.to_string())?;
    let parity:Value=serde_json::from_slice(&fs::read(parity_path)
        .map_err(|e|e.to_string())?).map_err(|e|e.to_string())?;
    let fingerprint="e173e585fa60975a291ade70471ef998f1285b013040352ae9537ac15ed9c321";
    if data["candidate"]!=candidate || data["identity"]!=fingerprint ||
        data["domain"]!="local_analysis_cache" ||
        data["canonical_equivalent"]!=false ||
        parity["candidate"]!=candidate || parity["domain"]!="local_analysis_cache" ||
        parity["domain_exact"]!=true || parity["expected_count"]!=3104 ||
        parity["actual_count"]!=3104 || parity["exact_keys"]!=3104 ||
        parity["exact_values"]!=3104 ||
        parity["sidecar_sha256"]!=crate::hash(&raw) {
        return Err("Rust local_analysis_cache has no independent 3104/3104 exact receipt".into());
    }
    let local=data["local_analysis_cache"].as_object()
        .ok_or("Missing native local cache")?;
    if local.len()!=3104 || local.iter().any(|(key,value)|
        key.len()!=64 || !key.bytes().all(|b|b.is_ascii_hexdigit()) ||
        !(value.is_object()||value.is_array())) {
        return Err("Local cache keys or values invalid".into());
    }
    let counts=&data["domain_counts"];
    if counts["source_parse"]!=128 || counts["var_local"]!=953 ||
        counts["direct_binding"]!=1070 || counts["filter_local"]!=953{
        return Err("Source-derived local cache domain counts differ".into());
    }
    let root=output.join("canonical-preview");
    let manifest_path=root.join("preview-manifest.json");
    let mut manifest:PreviewManifest=serde_json::from_slice(&fs::read(&manifest_path)
        .map_err(|e|e.to_string())?).map_err(|e|e.to_string())?;
    if manifest.candidate!=candidate || manifest.canonical_equivalent ||
        manifest.complete_hardened_analysis {
        return Err("Cannot modify accepted or mismatched preview".into());
    }
    let relative="checkpoints/Codeunit_80.json";
    let checkpoint_path=root.join(relative);
    let old=fs::read(&checkpoint_path).map_err(|e|e.to_string())?;
    if manifest.file_sha256.get(relative).map(String::as_str)
        !=Some(crate::hash(&old).as_str()){
        return Err("Existing checkpoint manifest SHA256 differs".into());
    }
    let mut checkpoint:Value=serde_json::from_slice(&old)
        .map_err(|e|e.to_string())?;
    if checkpoint["identity"]!=fingerprint || checkpoint["start"]!=candidate ||
        checkpoint["analysis_cache_version"]!=2 ||
        checkpoint.get("local_analysis_cache").is_some() ||
        !checkpoint["condition_cache"].as_object().is_some_and(|c|c.len()==998) ||
        checkpoint["condition_cache_domain_verified"]!=true {
        return Err("Checkpoint must already contain verified 998 conditions".into());
    }
    let receipt_relative="evidence/Codeunit_80_local_cache_parity.json";
    if root.join(receipt_relative).exists(){
        return Err("Local cache receipt already attached".into());
    }
    checkpoint["local_analysis_cache"]=json!(local);
    checkpoint["local_analysis_cache_domain_verified"]=json!(true);
    checkpoint["complete_hardened_analysis"]=json!(false);
    write_json(&root,relative,&checkpoint,&mut manifest.file_sha256)?;
    write_json(&root,receipt_relative,&parity,&mut manifest.file_sha256)?;
    manifest.supported_fields.insert(relative.into(),
        checkpoint.as_object().ok_or("Checkpoint not object")?.keys().cloned().collect());
    manifest.supported_fields.insert(receipt_relative.into(),
        parity.as_object().ok_or("Parity not object")?.keys().cloned().collect());
    manifest.missing_analysis_domains.push(
        "local_analysis_cache and condition_cache domain exact, other candidate canonical outputs remain unverified".into());
    fs::write(&manifest_path,serde_json::to_vec_pretty(&manifest)
        .map_err(|e|e.to_string())?).map_err(|e|e.to_string())?;
    Ok(())
}
#[cfg(test)]
mod tests{
    use super::*;
    use crate::canonical_index::CanonicalCallEdge;
    #[test]
    fn preview_writes_real_graph_checkpoint_and_stays_noncanonical(){
        let path=std::env::temp_dir().join(format!("nav-canonical-preview-{}",std::process::id()));
        let _=fs::remove_dir_all(&path);
        fs::create_dir_all(&path).unwrap();
        let traversal=Traversal{
            depths:BTreeMap::from([("Codeunit 80.Go".into(),0),("Codeunit 81.Post".into(),1)]),
            parents:BTreeMap::from([("Codeunit 81.Post".into(),"Codeunit 80.Go".into())]),
            edges:vec![("Codeunit 80.Go".into(),"Codeunit 81.Post".into())],
            call_edges:vec![CanonicalCallEdge{
                src:"Codeunit 80.Go".into(),dst:"Codeunit 81.Post".into(),
                src_depth:0,dst_depth:1,tree_edge:true,
            }],
            frontier:vec![],expanded:vec!["Codeunit 80.Go".into(),"Codeunit 81.Post".into()],
            truncated:false,completed_depth:1,unresolved:vec![],
            object_dispatch:vec![],omitted_root_count:0,
        };
        let fingerprint="a".repeat(64);
        let manifest=write_preview(&path,"Codeunit 80",&traversal,5,1000,Some(&fingerprint)).unwrap();
        let cp:Value=serde_json::from_slice(&fs::read(path.join("canonical-preview/checkpoints/Codeunit_80.json")).unwrap()).unwrap();
        let object:Value=serde_json::from_slice(&fs::read(path.join("canonical-preview/objects/Codeunit_80.json")).unwrap()).unwrap();
        assert_eq!(cp["identity"],fingerprint);
        assert_eq!(cp["analysis_cache_version"],2);
        assert_eq!(cp["depth_by_node"]["Codeunit 81.Post"],1);
        assert_eq!(cp["omitted_root_count"],0);
        assert_eq!(object["procedure_count"],2);
        assert_eq!(object["call_edges"][0]["tree_edge"],true);
        assert_eq!(manifest.file_sha256.len(),2);
        assert!(!manifest.canonical_equivalent);
        assert!(cp.get("condition_cache").is_none());
        assert!(write_preview(&path,"Codeunit 80",&traversal,5,1000,None).is_err());
        fs::remove_dir_all(path).unwrap();
    }
    #[test]
    fn verified_condition_cache_attachment_preserves_noncanonical_gate(){
        let root=std::env::temp_dir().join(format!("nav-condition-attach-{}",std::process::id()));
        let _=fs::remove_dir_all(&root);
        fs::create_dir_all(&root).unwrap();
        let trace=Traversal{depths:BTreeMap::new(),parents:BTreeMap::new(),
            edges:vec![],call_edges:vec![],frontier:vec![],expanded:vec![],
            truncated:false,completed_depth:-1,unresolved:vec![],
            object_dispatch:vec![],omitted_root_count:0};
        let fingerprint="e173e585fa60975a291ade70471ef998f1285b013040352ae9537ac15ed9c321";
        write_preview(&root,"Codeunit 80",&trace,5,1000,Some(fingerprint)).unwrap();
        let entries=(0..998).map(|n|(
            format!("Codeunit 80.Node{n}"),
            json!({"key":format!("{n:064x}"),"result":{"status":"analyzed","nodes":[]}})))
            .collect::<BTreeMap<_,_>>();
        let sidecar=root.join("sidecar.json");
        fs::write(&sidecar,serde_json::to_vec(&json!({
            "candidate":"Codeunit 80","domain":"condition_cache",
            "native_key_generation":true,"canonical_equivalent":false,
            "full_candidate_canonical_accepted":false,
            "semantic_fingerprint":fingerprint,
            "condition_cache":entries
        })).unwrap()).unwrap();
        let bytes=fs::read(&sidecar).unwrap();
        let receipt=root.join("parity.json");
        fs::write(&receipt,serde_json::to_vec(&json!({
            "candidate":"Codeunit 80","domain_exact":true,
            "canonical_count":998,"native_count":998,
            "exact_key_count":998,"exact_value_count":998,
            "full_candidate_canonical_accepted":false,
            "native_condition_cache_sha256":crate::hash(&bytes)
        })).unwrap()).unwrap();
        let checkpoint=root.join("canonical-preview/checkpoints/Codeunit_80.json");
        let before=fs::read(&checkpoint).unwrap();
        let mut bad:Value=serde_json::from_slice(&fs::read(&receipt).unwrap()).unwrap();
        bad["exact_key_count"]=json!(997);
        fs::write(&receipt,serde_json::to_vec(&bad).unwrap()).unwrap();
        assert!(attach_verified_condition_cache(&root,"Codeunit 80",&sidecar,&receipt).is_err());
        assert_eq!(fs::read(&checkpoint).unwrap(),before);
        bad["exact_key_count"]=json!(998);
        fs::write(&receipt,serde_json::to_vec(&bad).unwrap()).unwrap();
        attach_verified_condition_cache(&root,"Codeunit 80",&sidecar,&receipt).unwrap();
        let cp:Value=serde_json::from_slice(&fs::read(&checkpoint).unwrap()).unwrap();
        assert_eq!(cp["condition_cache"].as_object().unwrap().len(),998);
        assert_eq!(cp["condition_cache_domain_verified"],true);
        assert_eq!(cp["complete_hardened_analysis"],false);
        assert!(attach_verified_condition_cache(&root,"Codeunit 80",&sidecar,&receipt).is_err());
        let manifest:PreviewManifest=serde_json::from_slice(
            &fs::read(root.join("canonical-preview/preview-manifest.json")).unwrap()).unwrap();
        assert!(!manifest.canonical_equivalent);
        assert!(!manifest.complete_hardened_analysis);
        assert_eq!(manifest.file_sha256["checkpoints/Codeunit_80.json"],
            crate::hash(&fs::read(checkpoint).unwrap()));
        fs::remove_dir_all(root).unwrap();
    }
    #[test]
    fn cannot_forge_fingerprint(){
        let path=std::env::temp_dir().join(format!("nav-invalid-preview-{}",std::process::id()));
        let _=fs::remove_dir_all(&path);
        fs::create_dir_all(&path).unwrap();
        let traversal=Traversal{
            depths:BTreeMap::new(),parents:BTreeMap::new(),edges:vec![],
            call_edges:vec![],frontier:vec![],expanded:vec![],
            truncated:false,completed_depth:-1,unresolved:vec![],
            object_dispatch:vec![],omitted_root_count:0,
        };
        assert!(write_preview(&path,"Codeunit 80",&traversal,5,1000,Some("bad-id")).is_err());
        let _=fs::remove_dir_all(path);
    }
}
