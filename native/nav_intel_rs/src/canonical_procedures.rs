//! Source-backed native procedure evidence for the canonical migration.
//! This diagnostic output is intentionally separate from the canonical object
//! until all source, CFG, filter, and lineage structures match Python exactly.
use crate::canonical_index::Traversal;
use serde::{Deserialize, Serialize};
use std::collections::BTreeMap;

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct ProcedureEvidence {
    pub node:String,
    pub object_node:String,
    pub procedure:String,
    pub depth:usize,
    pub call_path:Vec<String>,
    pub source_status:String,
    pub source_sha256:Option<String>,
    pub source_line_start:Option<usize>,
    pub source_line_end:Option<usize>,
    pub source_signature:Option<String>,
    pub source_parameters:Option<serde_json::Value>,
    pub source_local:Option<bool>,
    pub source_path:Option<String>,
    pub source_label:Option<String>,
    pub object_line_offset:Option<usize>,
    pub source_parse_cache_key:Option<String>,
    pub source_public:Option<serde_json::Value>,
    pub cfg_nodes:Option<usize>,
    pub cfg:Option<crate::control_flow::ProcedureGraph>,
    pub field_lineage:Vec<crate::semantic_lineage::FieldLineage>,
    pub filter_snapshots:Vec<crate::semantic_lineage::FilterSnapshot>,
    pub condition_lineage:Vec<crate::semantic_lineage::ConditionEvidence>,
    pub cfg_canonical_complete:Option<bool>,
    pub cfg_unmodeled:Vec<String>,
    pub condition_guards:Vec<String>,
    pub field_lineage_count:Option<usize>,
    pub filter_snapshot_count:Option<usize>,
    pub cross_object_call_effects:Vec<crate::cross_object_effects::CrossObjectVarEffect>,
    pub analysis_error:Option<String>,
}
#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct ProcedureEvidenceReport {
    pub schema_version:u32,
    pub candidate:String,
    pub canonical_equivalent:bool,
    pub procedures:Vec<ProcedureEvidence>,
    pub resolved_count:usize,
    pub missing_source_count:usize,
    pub analysis_error_count:usize,
    pub provenance_resolved_count:usize,
    pub provenance_unresolved_objects:Vec<String>,
    pub source_parse_cache_evidence: BTreeMap<String,serde_json::Value>,
    pub var_local_cache_evidence:BTreeMap<String,serde_json::Value>,
    pub var_local_unsupported_var_formals:usize,
    pub direct_binding_cache_evidence:BTreeMap<String,serde_json::Value>,
    pub direct_binding_unresolved_count:usize,
    pub filter_local_cache_evidence:BTreeMap<String,serde_json::Value>,
    pub filter_local_incomplete_table_context:bool,
    pub filter_local_missing_sources:Vec<String>,
    pub table_context_evidence:Option<serde_json::Value>,
}
#[derive(Default)]
struct SourceSummary {
    hash:String,
    ranges:BTreeMap<String,(usize,usize)>,
    parsed_procedures:BTreeMap<String,serde_json::Value>,
    graphs:BTreeMap<String,crate::control_flow::ProcedureGraph>,
    lineage:BTreeMap<String,Vec<crate::semantic_lineage::FieldLineage>>,
    filters:BTreeMap<String,Vec<crate::semantic_lineage::FilterSnapshot>>,
    conditions:BTreeMap<String,Vec<crate::semantic_lineage::ConditionEvidence>>,
    errors:Vec<String>,
}
fn node_parts(node:&str)->Option<(String,String,(String,u32))>{
    let (object,procedure)=node.split_once('.')?;
    let (kind,id)=object.rsplit_once(' ')?;
    let id=id.parse::<u32>().ok()?;
    if procedure.is_empty(){return None;}
    Some((object.into(),procedure.into(),(kind.to_ascii_lowercase(),id)))
}
fn summarize(source:&str)->SourceSummary{
    let mut result=SourceSummary{hash:crate::hash(source.as_bytes()),..SourceSummary::default()};
    // Reuse the Python 0.3.1-compatible source parser, validated separately
    // against real Codeunit 80/Table 36/Table 37 content and JSON byte order.
    // The source label is deliberately unverified here and is never promoted
    // into checkpoint provenance without a real ZIP member/source index.
    match crate::canonical_parser::parse_nav_text(source,"<native-source-path-unverified>"){
        Ok(parsed)=>{
            if let Some(rows)=parsed["procedures"].as_array(){
                for row in rows{
                    let Some(name)=row["name"].as_str() else{continue};
                    let Some(start)=row["line_start"].as_u64() else{continue};
                    let Some(end)=row["line_end"].as_u64() else{continue};
                    let key=name.to_ascii_lowercase();
                    if result.ranges.insert(key.clone(),(start as usize,end as usize)).is_some(){
                        result.errors.push(format!("Duplicate parsed procedure {name}"));
                    }
                    result.parsed_procedures.insert(key,row.clone());
                }
            }
        },
        Err(error)=>result.errors.push(format!("Source parser: {error}")),
    }
    match crate::bindings::procedure_signatures(source){
        Ok(signatures)=>{
            // Procedure boundaries come from the source parser, not a guessed
            // graph depth. An ambiguous source name is never silently promoted.
            let all=crate::call_recovery::extract(source);
            match all.and_then(|calls|crate::procedure_scopes::analyze(source,&calls.calls)
                .map(|scopes|(calls,scopes))){
                Ok((calls,scopes))=>{
                    for scope in &scopes.procedures {
                        let name=scope.procedure.to_ascii_lowercase();
                        let start=source[..scope.start].bytes().filter(|&b|b==b'\n').count()+1;
                        let end=source[..scope.end.min(source.len())].bytes().filter(|&b|b==b'\n').count()+1;
                        // If parser 0.3.1 failed, retain scope-derived evidence
                        // but never claim its line bounds are canonical.
                        result.ranges.entry(name).or_insert((start,end));
                    }
                    match crate::control_flow::analyze(source,&scopes){
                        Ok(graphs)=>for graph in graphs{
                            result.graphs.insert(graph.procedure.to_ascii_lowercase(),graph);
                        },
                        Err(error)=>result.errors.push(format!("CFG: {error}")),
                    }
                    match crate::semantic_lineage::analyze(source,&calls.calls,&scopes){
                        Ok(evidence)=>{
                            for field in evidence.field_lineage{
                                if let Some(name)=&field.procedure{
                                    result.lineage.entry(name.to_ascii_lowercase()).or_default().push(field);
                                }
                            }
                            for filter in evidence.filter_snapshots{
                                if let Some(name)=&filter.procedure{
                                    result.filters.entry(name.to_ascii_lowercase()).or_default().push(filter);
                                }
                            }
                            for condition in evidence.condition_lineage{
                                if let Some(name)=&condition.procedure{
                                    result.conditions.entry(name.to_ascii_lowercase()).or_default().push(condition);
                                }
                            }
                        },
                        Err(error)=>result.errors.push(format!("Lineage: {error}")),
                    }
                },
                Err(error)=>result.errors.push(format!("Scope: {error}")),
            }
            for signature in signatures{
                if !result.ranges.contains_key(&signature.name.to_ascii_lowercase()){
                    result.errors.push(format!("Missing source scope: {}",signature.name));
                }
            }
        },
        Err(error)=>result.errors.push(format!("Signatures: {error}")),
    }
    result
}
/// Condition-only projection avoids expensive legacy CFG and lineage analysis.
fn summarize_for_conditions(source:&str)->SourceSummary{
    let mut result=SourceSummary{hash:crate::hash(source.as_bytes()),..SourceSummary::default()};
    match crate::canonical_parser::parse_nav_text(source,"<native-source-path-unverified>"){
        Ok(parsed)=>{
            if let Some(procedures)=parsed["procedures"].as_array(){
                for row in procedures{
                    let (Some(name),Some(start),Some(end))=(
                        row["name"].as_str(),row["line_start"].as_u64(),row["line_end"].as_u64()
                    ) else{continue};
                    let key=name.to_ascii_lowercase();
                    if result.ranges.insert(key.clone(),(start as usize,end as usize)).is_some(){
                        result.errors.push(format!("Duplicate parsed procedure {name}"));
                    }
                    result.parsed_procedures.insert(key,row.clone());
                }
            }
        },
        Err(error)=>result.errors.push(format!("Source parser: {error}")),
    }
    result
}
/// Projection used only by pinned diagnostics; never changes Hardened analysis.
pub fn analyze_for_conditions(candidate:&str,trace:&Traversal,
    sources:&BTreeMap<(String,u32),String>)->ProcedureEvidenceReport{
    analyze_with_summary(candidate,trace,sources,summarize_for_conditions)
}
pub fn analyze(candidate:&str,trace:&Traversal,
    sources:&BTreeMap<(String,u32),String>)->ProcedureEvidenceReport{
    analyze_with_summary(candidate,trace,sources,summarize)
}
fn analyze_with_summary(candidate:&str,trace:&Traversal,
    sources:&BTreeMap<(String,u32),String>,summarizer:fn(&str)->SourceSummary)->ProcedureEvidenceReport{
    let mut summaries:BTreeMap<(String,u32),SourceSummary>=BTreeMap::new();
    let mut rows=Vec::new();
    for (node,depth) in &trace.depths{
        let Some((object,procedure,key))=node_parts(node) else{continue};
        if !summaries.contains_key(&key){
            if let Some(source)=sources.get(&key){
                summaries.insert(key.clone(),summarizer(source));
            }
        }
        let mut path=vec![node.clone()];
        let mut parent=trace.parents.get(node);
        let mut seen=std::collections::BTreeSet::new();
        while let Some(next)=parent{
            if !seen.insert(next.clone()){break;}
            path.push(next.clone());
            parent=trace.parents.get(next);
        }
        path.reverse();
        let summary=summaries.get(&key);
        let name=procedure.to_ascii_lowercase();
        let range=summary.and_then(|s|s.ranges.get(&name).copied());
        let parsed=summary.and_then(|s|s.parsed_procedures.get(&name));
        let graph=summary.and_then(|s|s.graphs.get(&name));
        let status=if summary.is_none(){"source_not_loaded"}
            else if range.is_none(){"procedure_not_found"}
            else{"resolved"};
        let errors=summary.map(|s|s.errors.join("; ")).filter(|s|!s.is_empty());
        rows.push(ProcedureEvidence{
            node:node.clone(),object_node:object,procedure,depth:*depth,
            call_path:path,source_status:status.into(),
            source_sha256:summary.map(|s|s.hash.clone()),
            source_line_start:range.map(|r|r.0),
            source_line_end:range.map(|r|r.1),
            source_signature:parsed.and_then(|v|v["signature"].as_str()).map(str::to_string),
            source_parameters:parsed.and_then(|v|v.get("parameters")).cloned(),
            source_local:parsed.and_then(|v|v["local"].as_bool()),
            source_path:None,
            source_label:None,
            object_line_offset:None,
            source_parse_cache_key:None,
            source_public:None,
            cfg_nodes:graph.map(|g|g.nodes.len()),
            cfg:graph.cloned(),
            field_lineage:summary.and_then(|s|s.lineage.get(&name).cloned()).unwrap_or_default(),
            filter_snapshots:summary.and_then(|s|s.filters.get(&name).cloned()).unwrap_or_default(),
            condition_lineage:summary.and_then(|s|s.conditions.get(&name).cloned()).unwrap_or_default(),
            cfg_canonical_complete:graph.map(|g|g.canonical_complete),
            cfg_unmodeled:graph.map(|g|g.unmodeled.clone()).unwrap_or_default(),
            condition_guards:graph.map(|g|g.nodes.iter()
                .flat_map(|n|n.required_path_predicates.clone()).collect()).unwrap_or_default(),
            field_lineage_count:summary.and_then(|s|s.lineage.get(&name).map(Vec::len)),
            filter_snapshot_count:summary.and_then(|s|s.filters.get(&name).map(Vec::len)),
            cross_object_call_effects:Vec::new(),
            analysis_error:errors,
        });
    }
    let resolved_count=rows.iter().filter(|r|r.source_status=="resolved").count();
    let missing_source_count=rows.iter().filter(|r|r.source_status!="resolved").count();
    let analysis_error_count=rows.iter().filter(|r|r.analysis_error.is_some()).count();
    ProcedureEvidenceReport{
        schema_version:1,candidate:candidate.into(),canonical_equivalent:false,
        procedures:rows,resolved_count,missing_source_count,analysis_error_count,
        provenance_resolved_count:0,provenance_unresolved_objects:Vec::new(),
        source_parse_cache_evidence:BTreeMap::new(),
        var_local_cache_evidence:BTreeMap::new(),var_local_unsupported_var_formals:0,
        direct_binding_cache_evidence:BTreeMap::new(),direct_binding_unresolved_count:0,
        filter_local_cache_evidence:BTreeMap::new(),filter_local_incomplete_table_context:true,
        filter_local_missing_sources:Vec::new(),
        table_context_evidence:None,
    }
}
/// Attach provenance for only byte-exact single-source object origins. The
/// resulting source_parse cache entries are real Python 0.3.1 values, but this
/// report does NOT assert they constitute the full Python local_analysis_cache:
/// Python memoizes only during specific analysis paths and has additional kinds.
pub fn attach_source_provenance(report:&mut ProcedureEvidenceReport,
    blocks:&BTreeMap<(String,u32),String>,
    sources:&crate::canonical_source::SourceIndex,
    identity:Option<&str>)->Result<(),String>{
    let mut cache=identity.map(crate::canonical_cache::VerifiedCaches::new).transpose()?;
    let mut seen=std::collections::BTreeSet::new();
    let mut unresolved=std::collections::BTreeSet::new();
    let mut source_public_cache:BTreeMap<String,serde_json::Value>=BTreeMap::new();
    for row in &mut report.procedures{
        let Some((_,_,key))=node_parts(&row.node) else{continue};
        let Some(origin)=sources.origins.get(&row.object_node) else{
            unresolved.insert(row.object_node.clone());continue;
        };
        let Some(raw)=blocks.get(&key) else{
            unresolved.insert(row.object_node.clone());continue;
        };
        if crate::hash(raw.as_bytes())!=origin.raw_block_sha256{
            return Err(format!("Source origin digest mismatch: {}",row.object_node));
        }
        if !source_public_cache.contains_key(&row.object_node){
            let parsed=crate::canonical_parser::parse_nav_text(raw,&origin.source_path)?;
            let mut procedure_map=serde_json::Map::new();
            for entry in parsed["procedures"].as_array().ok_or("Parsed NAV procedures unavailable")?{
                let name=entry["name"].as_str().ok_or("NAV procedure name missing")?;
                let start=entry["line_start"].as_u64().ok_or("NAV procedure start missing")?;
                let end=entry["line_end"].as_u64().ok_or("NAV procedure end missing")?;
                procedure_map.insert(name.to_ascii_lowercase(),serde_json::json!({
                    "name":name,"line_start":start+origin.object_line_offset as u64,
                    "line_end":end+origin.object_line_offset as u64
                }));
            }
            source_public_cache.insert(row.object_node.clone(),serde_json::json!({
                "status":"resolved",
                "source_path":&origin.source_path,
                "source_label":&origin.source_label,
                "object_name":parsed["object"]["name"],
                "object_line_offset":origin.object_line_offset,
                "procedures":serde_json::Value::Object(procedure_map),
            }));
        }
        row.source_line_start=row.source_line_start.map(|line|line+origin.object_line_offset);
        row.source_line_end=row.source_line_end.map(|line|line+origin.object_line_offset);
        row.source_public=source_public_cache.get(&row.object_node).cloned();
        row.source_path=Some(origin.source_path.clone());
        row.source_label=Some(origin.source_label.clone());
        row.object_line_offset=Some(origin.object_line_offset);
        if let Some(value)=identity{
            row.source_parse_cache_key=Some(crate::canonical_cache::local_cache_key(
                value,"source_parse",&serde_json::json!([raw,&origin.source_path]))?);
        }
        seen.insert(row.object_node.clone());
    }
    if let Some(cache)=&mut cache{
        for object_node in &seen{
            let Some((kind,id))=object_node.rsplit_once(' ') else{continue};
            let id=id.parse::<u32>().map_err(|e|e.to_string())?;
            let key=(kind.to_ascii_lowercase(),id);
            let raw=blocks.get(&key).ok_or("Provenance object source missing")?;
            let origin=sources.origins.get(object_node).ok_or("Origin index missing")?;
            cache.insert_source_parse(raw,&origin.source_path)?;
        }
        report.source_parse_cache_evidence=cache.source_parse_evidence();
    }
    report.provenance_resolved_count=report.procedures.iter().filter(|p|p.source_path.is_some()).count();
    report.provenance_unresolved_objects=unresolved.into_iter().collect();
    Ok(())
}
/// Materialize only the var_local edge summary that can be proven EXACT
/// without Python's assignment-flow engine: the no-VAR formal case.
/// Required Python cache keys use the full source dictionary (including
/// raw_block) and the destination/source node's exact procedure casing.
pub fn attach_no_var_local_cache(report:&mut ProcedureEvidenceReport,
    trace:&Traversal,blocks:&BTreeMap<(String,u32),String>,
    identity:Option<&str>)->Result<(),String>{
    let Some(identity)=identity else{return Ok(())};
    let mut affected=std::collections::BTreeSet::new();
    for edge in &trace.call_edges{
        if node_parts(&edge.src).is_some()&&node_parts(&edge.dst).is_some(){
            affected.insert(edge.src.clone());
            affected.insert(edge.dst.clone());
        }
    }
    let mut parsed_cache=BTreeMap::new();
    let mut count_unimplemented=0usize;
    for row in &report.procedures{
        if !affected.contains(&row.node)||row.source_status!="resolved"{continue;}
        let Some(source_public)=&row.source_public else{continue};
        let Some((_,_,key))=node_parts(&row.node) else{continue};
        let Some(raw)=blocks.get(&key) else{continue};
        let parsed=if let Some(value)=parsed_cache.get(&key){value}else{
            parsed_cache.insert(key.clone(),
                crate::canonical_parser::parse_nav_text(raw,row.source_path.as_deref()
                    .ok_or("Missing canonical source path")?)?);
            parsed_cache.get(&key).ok_or("Parsed source lost")?
        };
        let source=crate::canonical_var_local::resolved_source_descriptor(source_public,raw)?;
        match crate::canonical_var_local::cache_entry(identity,&source,parsed,&row.procedure)?{
            Some((cache_key,value))=>{
                if let Some(old)=report.var_local_cache_evidence.insert(cache_key,value.clone()){
                    if old!=value{return Err("Conflicting var_local cache results".into());}
                }
            },
            None=>count_unimplemented+=1,
        }
    }
    report.var_local_unsupported_var_formals=count_unimplemented;
    Ok(())
}
/// Compute direct_binding memoization from real source, caller/callee
/// descriptors and the Python positional cache key. Do not replace Python
/// computed values with the typed Rust CALL effects sidecar: those analyses
/// have different schemas. An unresolved edge remains explicitly unverified.
pub fn attach_direct_bindings(report:&mut ProcedureEvidenceReport,
    trace:&Traversal,blocks:&BTreeMap<(String,u32),String>,
    identity:Option<&str>)->Result<(),String>{
    let Some(identity)=identity else{return Ok(())};
    let by_node=report.procedures.iter()
        .map(|row|(row.node.clone(),row)).collect::<BTreeMap<_,_>>();
    let mut unresolved=0usize;
    let mut prepared=BTreeMap::new();
    for edge in &trace.call_edges{
        let (Some(src),Some(dst))=(by_node.get(&edge.src),by_node.get(&edge.dst)) else{continue};
        let (Some(src_info),Some(dst_info))=
            (src.source_public.as_ref(),dst.source_public.as_ref()) else{
            unresolved+=1;continue;
        };
        let (Some((_,_,src_key)),Some((_,_,dst_key)))=
            (node_parts(&src.node),node_parts(&dst.node)) else{continue};
        let (Some(caller),Some(callee))=(blocks.get(&src_key),blocks.get(&dst_key)) else{
            unresolved+=1;continue;
        };
        let src_descriptor=crate::canonical_var_local::resolved_source_descriptor(src_info,caller)?;
        let dst_descriptor=crate::canonical_var_local::resolved_source_descriptor(dst_info,callee)?;
        let inputs=serde_json::json!([src_descriptor,dst_descriptor,&dst.procedure]);
        let cache_key=crate::canonical_cache::local_cache_key(identity,"direct_binding",&inputs)?;
        if report.direct_binding_cache_evidence.contains_key(&cache_key){continue;}
        let (Some(caller_file),Some(callee_file))=
            (src.source_path.as_deref(),dst.source_path.as_deref()) else{
            unresolved+=1;continue;
        };
        // Parsing source blocks, extracting receiver types and scanning all
        // qualified CALLs once per object prevents O(edges * object size) work.
        if !prepared.contains_key(&src_key){
            match crate::canonical_direct_binding::prepare_binding_source(caller,caller_file){
                Ok(value)=>{prepared.insert(src_key.clone(),value);},
                Err(_)=>{unresolved+=1;continue;}
            }
        }
        if !prepared.contains_key(&dst_key){
            match crate::canonical_direct_binding::prepare_binding_source(callee,callee_file){
                Ok(value)=>{prepared.insert(dst_key.clone(),value);},
                Err(_)=>{unresolved+=1;continue;}
            }
        }
        let result=match crate::canonical_direct_binding::analyze_prepared(
            prepared.get(&src_key).ok_or("Caller preparation missing")?,
            prepared.get(&dst_key).ok_or("Callee preparation missing")?,
            &dst.procedure,caller_file){
            Ok(result)=>result,
            Err(_)=>{unresolved+=1;continue;}
        };
        report.direct_binding_cache_evidence.insert(cache_key,result);
    }
    report.direct_binding_unresolved_count=unresolved;
    Ok(())
}
/// Compose the same bounded, synchronous VAR summary rounds as Python.
/// All seeds and direct bindings are derived from the independently computed
/// local memoization domains. Preserve edge order and per-line effect order.
pub fn compose_var_effects(report:&ProcedureEvidenceReport,trace:&Traversal,
    blocks:&BTreeMap<(String,u32),String>,identity:&str,max_depth:usize)
    ->Result<BTreeMap<String,serde_json::Value>,String>{
    use serde_json::{json,Value,Map};
    let by_node=report.procedures.iter().map(|r|(r.node.as_str(),r))
        .collect::<BTreeMap<_,_>>();
    let mut descriptors=BTreeMap::new();
    let mut parsed=BTreeMap::new();
    let mut summaries=BTreeMap::<String,Value>::new();
    for row in &report.procedures{
        let (Some(public),Some((_,_,key)))=(row.source_public.as_ref(),node_parts(&row.node)) else{continue};
        let Some(raw)=blocks.get(&key) else{continue};
        let source=crate::canonical_var_local::resolved_source_descriptor(public,raw)?;
        let cache_key=crate::canonical_cache::local_cache_key(identity,"var_local",
            &json!([&source,&row.procedure]))?;
        if let Some(seed)=report.var_local_cache_evidence.get(&cache_key){
            summaries.insert(row.node.clone(),seed.clone());
        }
        if !parsed.contains_key(&key){
            parsed.insert(key.clone(),crate::canonical_parser::parse_nav_text(raw,
                row.source_path.as_deref().ok_or("Missing source path")?)?);
        }
        descriptors.insert(row.node.clone(),source);
    }
    let mut edges=Vec::new();
    for edge in &trace.call_edges{
        let (Some(src),Some(dst),Some(row))=(descriptors.get(&edge.src),
            descriptors.get(&edge.dst),by_node.get(edge.dst.as_str())) else{continue};
        let key=crate::canonical_cache::local_cache_key(identity,"direct_binding",
            &json!([src,dst,&row.procedure]))?;
        if let Some(binding)=report.direct_binding_cache_evidence.get(&key){
            edges.push((&edge.src,&edge.dst,binding));
        }
    }
    let collect=|summaries:&BTreeMap<String,Value>|->Result<BTreeMap<String,Value>,String>{
        let mut maps=BTreeMap::<String,Value>::new();
        for &(src,dst,binding) in &edges{
            let Some(summary)=summaries.get(dst) else{continue};
            let enriched=crate::canonical_var_local::binding_with_summary(binding,summary)?;
            let effects=crate::canonical_var_local::map_call_effects(&enriched);
            let lines=effects.as_object().ok_or("Invalid mapped effects")?;
            if lines.is_empty(){continue;}
            let map=maps.entry(src.to_string()).or_insert_with(||Value::Object(Map::new()));
            for (line,items) in lines{
                let target=map.as_object_mut().ok_or("Invalid caller map")?
                    .entry(line.clone()).or_insert_with(||json!([]));
                target.as_array_mut().ok_or("Invalid effect list")?
                    .extend(items.as_array().ok_or("Invalid mapped effect list")?.iter().cloned());
            }
        }
        Ok(maps)
    };
    let mut previous_effect_maps=BTreeMap::new();
    for _ in 0..max_depth{
        let maps=collect(&summaries)?;
        let mut updated=BTreeMap::new();
        for (node,effects) in &maps{
            if previous_effect_maps.get(node)==Some(effects){continue;}
            let Some(row)=by_node.get(node.as_str()) else{continue};
            let Some((_,_,key))=node_parts(&node) else{continue};
            let Some(source)=parsed.get(&key) else{continue};
            if let Some(summary)=crate::canonical_var_local::analyze_procedure_with_effects(
                source,&row.procedure,row.source_path.as_deref().ok_or("Missing source path")?,&effects)?{
                updated.insert(node.clone(),summary);
            }
        }
        if updated.is_empty(){break;}
        previous_effect_maps=maps;
        summaries.extend(updated);
    }
    // Python condition analysis consumes absolute export lines, whereas
    // mutation summaries consume object-relative lines.
    let mut absolute=BTreeMap::new();
    for (node,effects) in collect(&summaries)?{
        let offset=by_node.get(node.as_str()).and_then(|r|r.object_line_offset)
            .ok_or("Missing caller object offset")?;
        let mut lines=Map::new();
        for (line,items) in effects.as_object().ok_or("Invalid caller effects")?{
            let line=line.parse::<usize>().map_err(|e|e.to_string())?;
            lines.insert(line.checked_add(offset).ok_or("Line overflow")?.to_string(),items.clone());
        }
        absolute.insert(node,Value::Object(lines));
    }
    Ok(absolute)
}
/// Bounded synchronous Record-filter composition, seeded by exact local cache.
pub fn compose_filter_effects(report:&ProcedureEvidenceReport,trace:&Traversal,
    blocks:&BTreeMap<(String,u32),String>,identity:&str,tables:&serde_json::Value,max_depth:usize)
    ->Result<BTreeMap<String,serde_json::Value>,String>{
    use serde_json::{json,Value,Map};
    let mut contexts=BTreeMap::new();
    let mut parsed=BTreeMap::new();
    let mut descriptors=BTreeMap::new();
    let mut summaries=BTreeMap::new();
    for row in &report.procedures{
        let (Some(public),Some(path),Some((_,_,key)))=
            (row.source_public.as_ref(),row.source_path.as_deref(),node_parts(&row.node)) else{continue};
        let Some(raw)=blocks.get(&key) else{continue};
        if !parsed.contains_key(&key){
            parsed.insert(key.clone(),crate::canonical_parser::parse_nav_text(raw,path)?);
        }
        let object=parsed.get(&key).ok_or("Missing parsed object")?;
        let Some(proc)=object["procedures"].as_array().into_iter().flatten()
            .find(|p|p["name"].as_str().is_some_and(|n|n.eq_ignore_ascii_case(&row.procedure))) else{continue};
        let raw_proc=proc["raw"].as_str().ok_or("Missing procedure source")?;
        let lines=raw_proc.lines().collect::<Vec<_>>();
        let Some(begin)=lines.iter().position(|s|s.trim().eq_ignore_ascii_case("BEGIN")) else{continue};
        let offset=proc["line_start"].as_u64().ok_or("Missing procedure line")? as usize+begin-1;
        let tree=crate::canonical_cfg::analyze(&lines[begin..].join("\n"),
            object["object"]["type"].as_str(),object["object"]["id"].as_u64().and_then(|v|u32::try_from(v).ok()),
            object["object"]["name"].as_str(),proc["name"].as_str(),path,offset)?;
        let declaration=object["variables"].as_array().into_iter().flatten()
            .filter_map(|v|v["raw"].as_str()).collect::<Vec<_>>().join("\n")+"\n"+raw_proc;
        let vars=crate::canonical_table::parse_record_variables(&declaration)?;
        let cache_key=crate::canonical_cache::local_cache_key(identity,"filter_local",&json!([&tree,&vars,tables,path]))?;
        if let Some(seed)=report.filter_local_cache_evidence.get(&cache_key){
            summaries.insert(row.node.clone(),seed.clone());
        }
        descriptors.insert(row.node.clone(),crate::canonical_var_local::resolved_source_descriptor(public,raw)?);
        contexts.insert(row.node.clone(),(row,proc.clone(),tree,vars));
    }
    let mut edges=Vec::new();
    for edge in &trace.call_edges{
        let (Some(src),Some(dst),Some((row,_,_,_)))=
            (descriptors.get(&edge.src),descriptors.get(&edge.dst),contexts.get(&edge.dst)) else{continue};
        let key=crate::canonical_cache::local_cache_key(identity,"direct_binding",&json!([src,dst,&row.procedure]))?;
        if let Some(binding)=report.direct_binding_cache_evidence.get(&key){
            edges.push((&edge.src,&edge.dst,binding));
        }
    }
    let collect=|summaries:&BTreeMap<String,Value>|->Result<BTreeMap<String,Value>,String>{
        let mut maps=BTreeMap::<String,Value>::new();
        for &(src,dst,binding) in &edges{
            let (Some(summary),Some((row,proc,_,_)))=(summaries.get(dst),contexts.get(dst)) else{continue};
            let effects=crate::canonical_filter_local::map_filter_summary(binding,proc,summary,
                row.source_path.as_deref().ok_or("Missing callee path")?)?;
            let lines=effects.as_object().ok_or("Invalid mapped filters")?;
            if lines.is_empty(){continue;}
            let map=maps.entry(src.to_string()).or_insert_with(||Value::Object(Map::new()));
            for (line,items) in lines{
                map.as_object_mut().ok_or("Invalid caller filter map")?.entry(line.clone())
                    .or_insert_with(||json!([])).as_array_mut().ok_or("Invalid filter list")?
                    .extend(items.as_array().ok_or("Invalid mapped filter list")?.iter().cloned());
            }
        }
        Ok(maps)
    };
    let mut previous_filter_maps=BTreeMap::new();
    for _ in 0..max_depth{
        let maps=collect(&summaries)?;
        let mut updated=BTreeMap::new();
        for (node,effects) in &maps{
            if previous_filter_maps.get(node)==Some(effects){continue;}
            let Some((row,_,tree,vars))=contexts.get(node) else{continue};
            let result=crate::canonical_filter::analyze(&tree["nodes"],vars,tables,
                row.source_path.as_deref().ok_or("Missing caller path")?,&effects,128)?;
            updated.insert(node.clone(),result);
        }
        if updated.is_empty(){break;}
        previous_filter_maps=maps;
        summaries.extend(updated);
    }
    let mut absolute=BTreeMap::new();
    for (node,effects) in collect(&summaries)?{
        let offset=contexts.get(&node).and_then(|(r,_,_,_)|r.object_line_offset)
            .ok_or("Missing caller object offset")?;
        let mut lines=Map::new();
        for (line,items) in effects.as_object().ok_or("Invalid mapped filters")?{
            let line=line.parse::<usize>().map_err(|e|e.to_string())?;
            lines.insert(line.checked_add(offset).ok_or("Line overflow")?.to_string(),items.clone());
        }
        absolute.insert(node,Value::Object(lines));
    }
    Ok(absolute)
}
/// Populate diagnostic-only filter_local computations. Partial table graph
/// coverage prevents any canonical cache promotion.
pub fn attach_filter_local_cache(report:&mut ProcedureEvidenceReport,
    trace:&Traversal,blocks:&BTreeMap<(String,u32),String>,
    origins:&crate::canonical_source::SourceIndex,
    identity:Option<&str>)->Result<(),String>{
    let Some(identity)=identity else{return Ok(())};
    let values=crate::canonical_filter_local::analyze(report,trace,blocks,origins,identity)?;
    report.filter_local_cache_evidence=values.values;
    report.filter_local_incomplete_table_context=values.incomplete_table_context;
    report.filter_local_missing_sources=values.missing_sources;
    report.table_context_evidence=Some(values.table_context);
    Ok(())
}
/// Link verified typed CALL/VAR evidence only to its actual caller procedure.
/// Calls with no unambiguous source procedure stay in the original effects
/// sidecar and must not be assigned to an invented caller.
pub fn attach_call_effects(report:&mut ProcedureEvidenceReport,root:&str,
    effects:&crate::cross_object_effects::CrossObjectEffectsEvidence){
    for call in &effects.calls{
        let Some(procedure)=call.caller_procedure.as_ref() else{continue};
        let caller=format!("{root}.{procedure}");
        if let Some(row)=report.procedures.iter_mut().find(|r|r.node.eq_ignore_ascii_case(&caller)){
            row.cross_object_call_effects.push(call.clone());
        }
    }
}
#[cfg(test)]
mod tests{
    use super::*;
    #[test]
    fn emits_resolved_procedure_and_missing_dependency_without_inventing_source(){
        let source="OBJECT Codeunit 80 Test\n  CODE\n  {\n    PROCEDURE Run@1();\n    BEGIN\n      IF TRUE THEN BEGIN\n        Work();\n      END;\n    END;\n  }";
        let trace=Traversal{
            depths:BTreeMap::from([("Codeunit 80.Run".into(),0),("Codeunit 81.Other".into(),1)]),
            parents:BTreeMap::from([("Codeunit 81.Other".into(),"Codeunit 80.Run".into())]),
            edges:vec![],call_edges:vec![],frontier:vec![],expanded:vec![],
            truncated:false,completed_depth:1,unresolved:vec![],object_dispatch:vec![],
            omitted_root_count:0,
        };
        let sources=BTreeMap::from([(("codeunit".into(),80),source.into())]);
        let report=analyze("Codeunit 80",&trace,&sources);
        assert_eq!(report.procedures.len(),2);
        assert_eq!(report.missing_source_count,1);
        assert!(report.procedures.iter().any(|r|r.node=="Codeunit 81.Other"&&r.source_status=="source_not_loaded"));
        let run=report.procedures.iter().find(|r|r.node=="Codeunit 80.Run").unwrap();
        assert_eq!(run.source_line_start,Some(4));
        assert_eq!(run.source_line_end,Some(9));
        assert_eq!(run.source_signature.as_deref(),Some("Run@1()"));
        assert_eq!(run.source_local,Some(false));
        assert_eq!(run.source_parameters.as_ref().and_then(|v|v.as_array()).map(Vec::len),Some(0));
        assert!(!report.canonical_equivalent);
    }
}
