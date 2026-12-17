//! Isolated Codeunit 80 filter-local comparison workload.
//!
//! Uses pinned Rust source index and read-only Python depgraph Table usage.
//! Does not run hardened-native, CALL effects, full CFG condition analysis,
//! lineage, inventory, or immutable candidate publication.
use regex::Regex;
use serde_json::{json,Value};
use std::collections::{BTreeMap,BTreeSet};
use std::fs;
use std::path::Path;

type Key=(String,u32);

fn node_key(label:&str)->Result<Key,String>{
    let (kind,id)=label.rsplit_once(' ').ok_or("Invalid graph object node")?;
    let id=id.parse::<u32>().map_err(|e|e.to_string())?;
    Ok((kind.to_ascii_lowercase(),id))
}
fn roots_from_trace(trace:&crate::canonical_index::Traversal)->Result<BTreeSet<Key>,String>{
    trace.depths.keys().filter_map(|n|n.split_once('.').map(|(obj,_)|obj))
        .map(node_key).collect()
}
fn block_table_ids(
    blocks:&BTreeMap<Key,String>,
    from_graph:&BTreeSet<u32>,
)->Result<BTreeSet<u32>,String>{
    let mut required=from_graph.clone();
    // This initial scan is deliberately a conservative *superset*. Final
    // table metadata is selected by parser-backed reached object declarations
    // and pinned depgraph table_usage, not by regex matching executable text.
    let reference=Regex::new(
        r"(?i)\b(?:TEMPORARY\s+)?Record\s+(\d+)\b|\b(?:SourceTable\s*=\s*Table|TableNo\s*=|RunObject\s*=\s*Table)\s*(\d+)"
    ).map_err(|e|e.to_string())?;
    for raw in blocks.values(){
        for captures in reference.captures_iter(raw){
            let id=captures.get(1).or_else(||captures.get(2))
                .ok_or("Incomplete Record/Table declaration")?
                .as_str().parse::<u32>().map_err(|e|e.to_string())?;
            required.insert(id);
        }
        let parsed=crate::canonical_parser::parse_nav_text(raw,"<source-discovery>")?;
        for dependency in parsed["dependencies"].as_array().into_iter().flatten(){
            if dependency["object_type"].as_str().is_some_and(
                |kind|kind.eq_ignore_ascii_case("Table")){
                let id=dependency["object_id"].as_u64()
                    .and_then(|value|u32::try_from(value).ok())
                    .ok_or("Unrepresentable Table dependency ID")?;
                required.insert(id);
            }
        }
    }
    Ok(required)
}
fn fetch_from_roots(
    company:&Path,
    baseline:&Path,
    wanted:&BTreeSet<Key>,
)->Result<(BTreeMap<Key,String>,BTreeMap<Key,String>),String>{
    let company_blocks=crate::hardened::source_blocks_optional(company,wanted)?;
    let unavailable=wanted.iter().filter(|key|!company_blocks.contains_key(*key))
        .cloned().collect::<BTreeSet<_>>();
    let original_blocks=crate::hardened::source_blocks_optional(baseline,&unavailable)?;
    Ok((company_blocks,original_blocks))
}
fn sha_ok(actual:&str,expected:&str)->bool{
    expected.len()==64&&expected.bytes().all(|b|b.is_ascii_hexdigit())&&
        actual.eq_ignore_ascii_case(expected)
}
/// Load the exact pinned 953-entry Rust filter cache only from the
/// immutable parity-passing GitHub artifact. All hashes/identities are checked;
/// incomplete or mismatched receipts fail closed instead of recomputing silently.
fn load_verified_filter(
    folder:&Path,source_sha:&str,graph_sha:&str,identity:&str,
    visited_nodes:usize,call_edges:usize,context:Value,
)->Result<crate::canonical_filter_local::FilterCacheEvidence,String>{
    // This pinned, non-expired artifact contains two files: the strict
    // Python-vs-Rust parity receipt and partial cache. It does not publish
    // the original standalone summary, so reconstruct Table context from
    // the same source+graph rather than silently relying on a missing file.
    let receipt:Value=serde_json::from_slice(&fs::read(
        folder.join("codeunit80-filter-local-parity.json")).map_err(|e|e.to_string())?)
        .map_err(|e|format!("Invalid pinned filter parity receipt: {e}"))?;
    let partial_bytes=fs::read(folder.join("Codeunit_80.filter-local.partial-checkpoint.json"))
        .map_err(|e|format!("Pinned filter checkpoint missing: {e}"))?;
    let partial:Value=serde_json::from_slice(&partial_bytes)
        .map_err(|e|format!("Invalid pinned filter checkpoint: {e}"))?;
    let digest=crate::hash(&partial_bytes);
    // Source and dependency graph are pinned by the focused workflow. The
    // original parity artifact was produced from the same immutable digests.
    if source_sha!="d448bdcbd167f8fbd906f1e4823d2ed7cf6ee42757f75b18be7f186f82005e86"||
        visited_nodes!=1000||call_edges!=1628||
        receipt["candidate"]!="Codeunit 80"||receipt["mode"]!="filter-local-only"||
        receipt["filter_local_exact"]!=true||receipt["partial_local_analysis_cache_verified"]!=true||
        receipt["exact_values"]!=953||receipt["rust_filter_cache_entries"]!=953||
        receipt["value_mismatch_count"]!=0||receipt["unexpected_keys"]!=0||
        receipt["partial_checkpoint_sha256"]!=digest||
        receipt["graph_source_sha256"]!=graph_sha||
        receipt["canonical_equivalent"]!=false||
        receipt["rust_table_metadata_count"]!=475||
        receipt["rust_table_usage_rows"]!=1805||
        partial["identity"]!=identity||partial["depgraph_sha256"]!=graph_sha||
        partial["start"]!="Codeunit 80"||partial["canonical_equivalent"]!=false||
        partial["complete_local_analysis_cache"]!=false||
        partial["condition_cache_complete"]!=false||
        partial["cache_domains"]["filter_local"]["entry_count"]!=953||
        context["tables"].as_object().map(|t|t.len())!=Some(475){
        return Err("Pinned filter cache identity, Table context, digest or exact parity receipt mismatch".into());
    }
    let local=partial["local_analysis_cache"].as_object()
        .ok_or("Pinned local cache absent")?;
    if local.len()!=953{return Err("Pinned filter cache must have exactly 953 entries".into());}
    Ok(crate::canonical_filter_local::FilterCacheEvidence{
        values:local.iter().map(|(k,v)|(k.clone(),v.clone())).collect(),
        analyzed_procedures:953,
        missing_sources:Vec::new(),
        incomplete_table_context:context["table_dependency_coverage_complete"]!=true,
        table_context:context,
    })
}
pub fn run(company:&Path,baseline:&Path,graph:&Path,graph_sha:&str,
    identity:&str,max_depth:usize,max_nodes:usize,output:&Path)->Result<Value,String>{
    run_impl(company,baseline,graph,graph_sha,identity,max_depth,max_nodes,output,false,None)
}
/// Pinned condition diagnostics only. This reuses a single immutable source
/// snapshot and graph traversal without invoking the full Hardened lifecycle.
pub fn run_conditions(company:&Path,baseline:&Path,graph:&Path,graph_sha:&str,
    identity:&str,max_depth:usize,max_nodes:usize,output:&Path,
    reuse_filter_dir:Option<&Path>)->Result<Value,String>{
    run_impl(company,baseline,graph,graph_sha,identity,max_depth,max_nodes,output,true,reuse_filter_dir)
}
fn run_impl(
    company:&Path,
    baseline:&Path,
    graph:&Path,
    graph_sha:&str,
    identity:&str,
    max_depth:usize,
    max_nodes:usize,
    output:&Path,
    analyze_conditions:bool,
    reuse_filter_dir:Option<&Path>,
)->Result<Value,String>{
    let total_start=std::time::Instant::now();
    if !sha_ok(&crate::hash(&fs::read(graph).map_err(|e|e.to_string())?),graph_sha){
        return Err("Pinned SQLite table_usage fingerprint mismatch".into());
    }
    if identity.len()!=64||!identity.bytes().all(|b|b.is_ascii_hexdigit()){
        return Err("Missing pinned canonical semantic fingerprint".into());
    }
    if max_depth>32||max_nodes==0||max_nodes>10000{
        return Err("Unsafe pinned Codeunit80 traversal policy".into());
    }
    // Reuse exactly the tested Codeunit 80 indexed traversal contract.
    let index=crate::canonical_index::build_with_baseline(company,Some(baseline))?;
    let trace=crate::canonical_index::traverse(&index,"Codeunit 80",max_depth,max_nodes)?;
    let reached=roots_from_trace(&trace)?;
    let (mut company_blocks,mut original_blocks)=fetch_from_roots(
        company,baseline,&reached)?;
    let reached_blocks=company_blocks.iter().chain(original_blocks.iter())
        .map(|(k,v)|(k.clone(),v.clone())).collect::<BTreeMap<_,_>>();
    for key in &reached{
        if !reached_blocks.contains_key(key){
            return Err(format!("Reachable procedure object source unavailable: {key:?}"));
        }
    }
    let reached_names=reached.iter().map(|(kind,id)|{
        let name=match kind.as_str(){
            "codeunit"=>"Codeunit","page"=>"Page","table"=>"Table",
            "report"=>"Report","xmlport"=>"XMLport","query"=>"Query",
            "menusuite"=>"MenuSuite","form"=>"Form","dataport"=>"Dataport",
            _=>"Unknown",
        };
        format!("{name} {id}")
    }).collect::<BTreeSet<_>>();
    let procedure_nodes=trace.depths.keys().filter(|n|n.contains('.'))
        .cloned().collect::<BTreeSet<_>>();
    let usage=crate::canonical_table::read_persisted_table_usage(
        graph,&reached_names,&procedure_nodes)?;
    if usage.unknown_table_nodes.len()>0{
        return Err(format!("Unindexed Table graph identifiers: {:?}",usage.unknown_table_nodes));
    }
    let table_ids=block_table_ids(&reached_blocks,&usage.required_table_ids)?;
    let table_keys=table_ids.iter().map(|id|("table".to_string(),*id))
        .collect::<BTreeSet<_>>();
    let (more_company,more_original)=fetch_from_roots(
        company,baseline,&table_keys)?;
    company_blocks.extend(more_company);
    original_blocks.extend(more_original);
    // The source locator only accepts blocks whose content exactly matches
    // an immutable TXT member, refusing duplicates or ambiguous provenance.
    let mut company_origins=crate::canonical_source::resolve(company,&company_blocks)?;
    let mut baseline_origins=crate::canonical_source::resolve(baseline,&original_blocks)?;
    if !company_origins.missing.is_empty()||!company_origins.ambiguous.is_empty()||
        !baseline_origins.missing.is_empty()||!baseline_origins.ambiguous.is_empty(){
        return Err(format!("Filter source ambiguity company=({:?},{:?}) baseline=({:?},{:?})",
            company_origins.missing,company_origins.ambiguous,
            baseline_origins.missing,baseline_origins.ambiguous));
    }
    let snapshot=Path::new(".cache/nav-source-objects");
    crate::canonical_source::materialize_snapshot(
        &mut company_origins,snapshot,&company_blocks)?;
    crate::canonical_source::materialize_snapshot(
        &mut baseline_origins,snapshot,&original_blocks)?;
    let mut origins=company_origins;
    for (key,value) in baseline_origins.origins{
        if origins.origins.insert(key.clone(),value).is_some(){
            return Err(format!("Conflicting source origins: {key}"));
        }
    }
    let mut blocks=original_blocks;
    blocks.extend(company_blocks);
    // The standalone filter-local contract is intentionally source-only and
    // cannot claim candidate, condition, or full cache equivalence.
    std::env::set_var("NAV_NATIVE_DEPGRAPH_SQLITE",graph);
    std::env::set_var("NAV_NATIVE_DEPGRAPH_SHA256",graph_sha);
    eprintln!("NAV_CONDITION_PHASE source_prepare_ms={}",total_start.elapsed().as_millis());
    let filter_start=std::time::Instant::now();
    let evidence=if let Some(folder)=reuse_filter_dir{
        if !analyze_conditions{
            return Err("Verified filter reuse is only allowed in condition diagnostics".into());
        }
        let source_digest=crate::hash(&fs::read(company).map_err(|e|e.to_string())?);
        let context=crate::canonical_table::reached_source_table_context_with_usage(
            &blocks,&origins,&reached_names,Some(&usage))?;
        load_verified_filter(folder,&source_digest,graph_sha,identity,
            trace.depths.len(),trace.call_edges.len(),context)?
    }else{
        crate::canonical_filter_local::analyze_from_snapshot(
            &trace,&blocks,&origins,identity)?
    };
    let filter_ms=filter_start.elapsed().as_millis();
    eprintln!("NAV_CONDITION_PHASE filter_local_ms={filter_ms} cache_reused={}",reuse_filter_dir.is_some());
    let condition_summary=if analyze_conditions{
        let condition_start=std::time::Instant::now();
        // Downstream condition/semantic edits can reuse an independently
        // checksum-verified prepared procedure and CALL/filter effect snapshot.
        // The workflow fingerprints every upstream Rust module and immutable
        // source/filter/graph input; only these two downstream modules are excluded.
        let phase_key=std::env::var("NAV_CONDITION_UPSTREAM_PHASE_KEY").ok();
        let phase_dir=Path::new(".cache/nav-condition-phases");
        let phase_file=phase_dir.join("phase.json");
        let existing_phase=if let (Some(digest),true)=(phase_key.as_deref(),phase_file.exists()){
            let value:Value=serde_json::from_slice(&fs::read(&phase_file)
                .map_err(|e|e.to_string())?).map_err(|e|e.to_string())?;
            if value["phase_key"]!=digest || value["schema_version"]!=1 ||
                value["semantic_fingerprint"]!=identity ||
                value["canonical_equivalent"]!=false ||
                value["candidate"]!="Codeunit 80" {
                return Err("Incompatible upstream phase cache identity".into());
            }
            Some(value)
        }else{None};
        let mut procedures=if let Some(ref phase)=existing_phase{
            serde_json::from_value::<crate::canonical_procedures::ProcedureEvidenceReport>(
                phase["procedures"].clone()).map_err(|e|e.to_string())?
        }else{
            crate::canonical_procedures::analyze_for_conditions("Codeunit 80",&trace,&blocks)
        };
        eprintln!("NAV_CONDITION_PHASE shallow_procedure_ms={} phase_reused={}",condition_start.elapsed().as_millis(),existing_phase.is_some());
        if existing_phase.is_none(){
        let provenance_start=std::time::Instant::now();
        crate::canonical_procedures::attach_source_provenance(
            &mut procedures,&blocks,&origins,Some(identity))?;
        eprintln!("NAV_CONDITION_PHASE provenance_ms={}",provenance_start.elapsed().as_millis());
        let var_seed_start=std::time::Instant::now();
        crate::canonical_procedures::attach_no_var_local_cache(
            &mut procedures,&trace,&blocks,Some(identity))?;
        eprintln!("NAV_CONDITION_PHASE var_seed_ms={}",var_seed_start.elapsed().as_millis());
        let binding_start=std::time::Instant::now();
        crate::canonical_procedures::attach_direct_bindings(
            &mut procedures,&trace,&blocks,Some(identity))?;
        eprintln!("NAV_CONDITION_PHASE direct_bindings_ms={}",binding_start.elapsed().as_millis());
        procedures.filter_local_cache_evidence=evidence.values.clone();
        procedures.table_context_evidence=Some(evidence.table_context.clone());
        procedures.filter_local_incomplete_table_context=evidence.incomplete_table_context;
        }
        let prep_ms=condition_start.elapsed().as_millis();
        eprintln!("NAV_CONDITION_PHASE procedure_prepare_ms={prep_ms} phase_reused={}",existing_phase.is_some());
        let var_start=std::time::Instant::now();
        let call_maps=if let Some(ref phase)=existing_phase{
            serde_json::from_value(phase["call_maps"].clone()).map_err(|e|e.to_string())?
        }else{
            crate::canonical_procedures::compose_var_effects(
                &procedures,&trace,&blocks,identity,2)?
        };
        eprintln!("NAV_CONDITION_PHASE compose_var_ms={} phase_reused={}",var_start.elapsed().as_millis(),existing_phase.is_some());
        let filter_effect_start=std::time::Instant::now();
        let filter_maps=if let Some(ref phase)=existing_phase{
            serde_json::from_value(phase["filter_maps"].clone()).map_err(|e|e.to_string())?
        }else{
            crate::canonical_procedures::compose_filter_effects(
                &procedures,&trace,&blocks,identity,&evidence.table_context["tables"],2)?
        };
        eprintln!("NAV_CONDITION_PHASE compose_filter_ms={} phase_reused={}",filter_effect_start.elapsed().as_millis(),existing_phase.is_some());
        if existing_phase.is_none(){
            if let Some(ref digest)=phase_key{
                if phase_file.exists(){return Err("Refusing to overwrite upstream phase checkpoint".into());}
                fs::create_dir_all(phase_dir).map_err(|e|e.to_string())?;
                let value=json!({
                    "schema_version":1,"candidate":"Codeunit 80",
                    "semantic_fingerprint":identity,"phase_key":digest,
                    "canonical_equivalent":false,
                    "procedures":&procedures,"call_maps":&call_maps,
                    "filter_maps":&filter_maps,
                });
                fs::write(&phase_file,serde_json::to_vec(&value).map_err(|e|e.to_string())?)
                    .map_err(|e|e.to_string())?;
                eprintln!("NAV_CONDITION_PHASE upstream_checkpoint_written=true");
            }
        }
        let analyze_start=std::time::Instant::now();
        let conditions=crate::canonical_condition::analyze_with_effects(
            &procedures,&blocks,&evidence.table_context,&call_maps,&filter_maps)?;
        eprintln!("NAV_CONDITION_PHASE condition_analyze_ms={}",analyze_start.elapsed().as_millis());
        let diagnostic=output.with_file_name("Codeunit_80.condition-diagnostics.json");
        if diagnostic.exists(){return Err("Refusing to overwrite condition diagnostics".into());}
        let payload=serde_json::json!({
            "candidate":"Codeunit 80",
            "semantic_fingerprint":identity,
            "canonical_equivalent":false,
            "source":"rust-native-condition-diagnostic",
            "condition_analysis":conditions,
            "call_effect_procedures":call_maps.len(),
            "filter_effect_procedures":filter_maps.len(),
            "local_cache_counts":{
                "source_parse":procedures.source_parse_cache_evidence.len(),
                "var_local":procedures.var_local_cache_evidence.len(),
                "direct_binding":procedures.direct_binding_cache_evidence.len(),
                "filter_local":procedures.filter_local_cache_evidence.len()
            }
        });
        fs::write(&diagnostic,serde_json::to_vec(&payload).map_err(|e|e.to_string())?)
            .map_err(|e|e.to_string())?;
        eprintln!("NAV_CONDITION_PHASE condition_total_ms={}",condition_start.elapsed().as_millis());
        Some(json!({"diagnostic_file":"Codeunit_80.condition-diagnostics.json",
            "computed":conditions.computed_procedures,
            "unavailable":conditions.incomplete_procedures,
            "call_effect_procedures":call_maps.len(),
            "filter_effect_procedures":filter_maps.len()}))
    }else{None};
    let table_count=evidence.table_context["tables"].as_object()
        .ok_or("Table context unavailable")?.len();
    // Keep the local cache data in ONE digest-addressed partial checkpoint,
    // not duplicated in the diagnostic summary. The independent Python
    // comparator will verify full SHA256 and 953 key/value parity.
    let partial=crate::canonical_cache::partial_filter_local_checkpoint(
        identity,"Codeunit 80",&evidence.values,&usage.graph_sha256)?;
    let partial_name="Codeunit_80.filter-local.partial-checkpoint.json";
    let partial_path=output.with_file_name(partial_name);
    if partial_path.exists()||output.exists(){
        return Err("Refusing to overwrite filter-only evidence".into());
    }
    if let Some(parent)=output.parent(){
        fs::create_dir_all(parent).map_err(|e|e.to_string())?;
    }
    let partial_bytes=serde_json::to_vec(&partial).map_err(|e|e.to_string())?;
    let partial_digest=crate::hash(&partial_bytes);
    fs::write(&partial_path,&partial_bytes).map_err(|e|e.to_string())?;
    let values=json!({
        "candidate":"Codeunit 80",
        "mode":"filter-local-only",
        "canonical_equivalent":false,
        "complete_hardened_analysis":false,
        "source_sha256":crate::hash(&fs::read(company).map_err(|e|e.to_string())?),
        "depgraph_sha256":usage.graph_sha256,
        "semantic_fingerprint":identity,
        "visited_nodes":trace.depths.len(),
        "call_edges":trace.call_edges.len(),
        "analyzed_procedures":evidence.analyzed_procedures,
        "missing_source_procedures":evidence.missing_sources,
        "table_metadata_count":table_count,
        "table_usage_rows":usage.aggregate.len(),
        "table_missing_source_ids":evidence.table_context["missing_source_declaration_ids"],
        "table_context_complete":!evidence.incomplete_table_context,
        "table_context_evidence":evidence.table_context,
        "filter_cache_entry_count":evidence.values.len(),
        "condition_diagnostics":condition_summary,
        "reused_verified_filter":reuse_filter_dir.is_some(),
        "filter_phase_ms":filter_ms,
        "partial_checkpoint_file":partial_name,
        "partial_checkpoint_sha256":partial_digest,
        "partial_checkpoint_canonical_equivalent":false,
    });
    fs::write(output,serde_json::to_vec(&values).map_err(|e|e.to_string())?)
        .map_err(|e|e.to_string())?;
    eprintln!("NAV_CONDITION_PHASE total_ms={}",total_start.elapsed().as_millis());
    Ok(values)
}
#[cfg(test)]
mod tests{
    use super::*;
    #[test]
    fn graph_node_ids_keep_exact_codeunit_and_page_types(){
        assert_eq!(node_key("Codeunit 80").unwrap(),("codeunit".into(),80));
        assert_eq!(node_key("Page 42").unwrap(),("page".into(),42));
        assert!(node_key("Codeunit Eighty").is_err());
    }
    #[test]
    fn table_id_preloader_includes_record_declaration_and_graph_references(){
        let blocks=BTreeMap::from([(("codeunit".into(),80),
            "OBJECT Codeunit 80 A\n  CODE\n  {\n    PROCEDURE Post@1(VAR Header@2 : Record 36);\n    BEGIN\n    END;\n  }".to_string())]);
        let ids=block_table_ids(&blocks,&BTreeSet::from([18])).unwrap();
        assert!(ids.contains(&36));
        assert!(ids.contains(&18));
    }
}
