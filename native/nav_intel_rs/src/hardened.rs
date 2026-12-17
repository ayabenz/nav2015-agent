//! Pure Rust candidate workload. No Python runtime, subprocess or PyO3 dependency.
//! This is a native-only benchmark/prototype, not canonical Hardened acceptance.
use crate::conditions::{evaluate_simple, Truth};
use crate::scanner::scan_receiver_calls;
use crate::hash;
use regex::Regex;
use serde::{Deserialize, Serialize};
use std::collections::{BTreeMap, BTreeSet};
use std::fs;
use std::io::Read;
use std::path::Path;
use std::time::Instant;

#[derive(Debug, Deserialize)]
struct CandidateCatalog { candidates: Vec<Candidate> }
#[derive(Debug, Deserialize)]
struct Candidate {
    object: String,
    #[serde(rename="type")] object_type: String,
    object_id: u32,
}

#[derive(Debug, Serialize, Deserialize)]
pub struct NativeCandidate {
    schema_version: u32,
    engine: String,
    object: String,
    source_sha256: String,
    receiver_calls: usize,
    calls_with_arguments: usize,
    call_actual_argument_count: usize,
    conditions_scanned: usize,
    conditions_unknown: usize,
    /// Conservatively parsed C/AL conditions; opaque nodes do not imply execution outcome.
    condition_asts: Vec<crate::condition_ast::ConditionAst>,
    /// Receiver without an independently verified symbol binding is NOT resolved.
    receiver_bindings_unresolved: usize,
    /// Static receiver table resolution and filter effects; not branch/lineage complete.
    record_analysis: Option<crate::record_semantics::NativeRecordAnalysis>,
    record_analysis_unavailable: Option<String>,
    /// Per-procedure typed receiver evidence; unresolved does not imply absent.
    scoped_receiver_analysis: crate::procedure_scopes::ScopedAnalysis,
    /// Static VAR/branch/field evidence; never a canonical completeness receipt.
    semantic_lineage: Option<crate::semantic_lineage::SemanticEvidence>,
    semantic_lineage_unavailable: Option<String>,
    /// Typed NAV object receiver dispatch, not yet verified against target procedures.
    object_receiver_analysis: Option<crate::cross_object::ObjectReceiverEvidence>,
    object_receiver_analysis_unavailable: Option<String>,
    /// Directly observed but not path-proven cross-object VAR side effects.
    cross_object_effects: Option<crate::cross_object_effects::CrossObjectEffectsEvidence>,
    /// Single-candidate source-verified graph for canonical parity investigation.
    /// Canonical CALL-index topology when available; native scanner otherwise.
    /// Index-only CALLs carry null source offsets, never guessed positions.
    procedure_trace:Option<serde_json::Value>,
    /// Independent scanner evidence, including unresolved typed CALLs and
    /// genuine source byte offsets. Must remain available for diagnosing gaps.
    #[serde(skip_serializing_if="Option::is_none")]
    source_scan_trace:Option<crate::canonical_trace::TraceReport>,
    /// Independent full-source CALL index; comparator must keep its own parity gate.
    indexed_trace:Option<crate::canonical_index::Traversal>,
    indexed_source_object_count:Option<usize>,
    call_scan_errors: Vec<String>,
    /// NOT a canonical candidate artifact or proof of semantic completeness.
    canonical_equivalent: bool,
}

#[derive(Debug, Serialize, Deserialize)]
pub struct NativeCheckpoint {
    pub schema_version:u32,
    pub object:String,
    pub source_block_sha256:String,
    pub candidate_result_sha256:String,
    pub result_state:String,
    pub canonical_equivalent:bool,
}
#[derive(Debug, Serialize, Deserialize)]
pub struct NativeManifest {
    pub checkpoint_files:BTreeMap<String,String>,
    pub schema_version: u32,
    pub engine: String,
    pub source_sha256: String,
    pub candidate_catalog_sha256: String,
    pub candidate_count: usize,
    pub candidate_files: BTreeMap<String,String>,
    pub receiver_calls: usize,
    pub calls_with_arguments: usize,
    pub conditions_scanned: usize,
    pub conditions_unknown: usize,
    pub unresolved_receiver_bindings: usize,
    pub typed_cross_object_calls:usize,
    pub cross_object_evidence_unavailable_candidates:usize,
    pub cross_object_verified_var_bindings:usize,
    pub cross_object_direct_may_var_effects:usize,
    pub cross_object_intraobject_propagated_var_effects:usize,
    pub cross_object_transitive_propagated_var_effects:usize,
    pub cross_object_unresolved_call_effects:usize,
    pub cross_object_unresolved_by_category:BTreeMap<String,usize>,
    pub cross_object_missing_procedures:BTreeMap<String,usize>,
    pub cfg_procedures: usize,
    pub cfg_nodes: usize,
    pub cfg_unmodeled_procedures: usize,
    pub cfg_unmodeled_by_reason:BTreeMap<String,usize>,
    pub cfg_canonical_complete_procedures:usize,
    pub semantic_evidence_unavailable_candidates: usize,
    pub record_evidence_unavailable_candidates: usize,
    pub semantic_errors: BTreeMap<String,String>,
    pub semantic_partial_errors: BTreeMap<String,Vec<String>>,
    pub call_scan_errors: BTreeMap<String,Vec<String>>,
    pub record_errors: BTreeMap<String,String>,
    pub canonical_equivalent: bool,
    pub complete_hardened_analysis: bool,
    pub rust_only_execution: bool,
    pub elapsed_ms: u128,
}

fn source_blocks(path: &Path, wanted: &BTreeSet<(String,u32)>)
    -> Result<BTreeMap<(String,u32),String>,String>
{
    let header=Regex::new(r"(?mi)^OBJECT\s+(Table|Page|Codeunit|Report|XMLport|MenuSuite|Form|Dataport|Query)\s+(\d+)\s+.+?$")
        .map_err(|e|e.to_string())?;
    let mut blocks=BTreeMap::new();
    let mut append=|raw:&[u8]| -> Result<(),String> {
        let text=String::from_utf8_lossy(raw.strip_prefix(&[0xef,0xbb,0xbf]).unwrap_or(raw));
        let normalized=text.replace("\r\n","\n").replace('\r',"\n");
        let heads=header.captures_iter(&normalized).filter_map(|m|{
            Some((m.get(0)?.start(),m.get(1)?.as_str().to_ascii_lowercase(),
                m.get(2)?.as_str().parse::<u32>().ok()?))
        }).collect::<Vec<_>>();
        for (i,(start,kind,id)) in heads.iter().enumerate(){
            let key=(kind.clone(),*id);
            if wanted.contains(&key) {
                let end=heads.get(i+1).map_or(normalized.len(),|h|h.0);
                let body=normalized[*start..end].to_string();
                if blocks.insert(key.clone(),body).is_some() {
                    return Err(format!("Duplicate source object {} {}",kind,id));
                }
            }
        }
        Ok(())
    };
    if path.extension().is_some_and(|ext|ext.eq_ignore_ascii_case("zip")){
        let file=fs::File::open(path).map_err(|e|e.to_string())?;
        let mut archive=zip::ZipArchive::new(file).map_err(|e|e.to_string())?;
        let mut names=(0..archive.len()).filter_map(|idx|
            archive.by_index(idx).ok().map(|file|file.name().to_string()))
            .filter(|name|name.to_ascii_lowercase().ends_with(".txt"))
            .collect::<Vec<_>>();
        names.sort();
        for name in names{
            let mut content=Vec::new();
            archive.by_name(&name).map_err(|e|e.to_string())?
                .read_to_end(&mut content).map_err(|e|e.to_string())?;
            append(&content)?;
        }
    }else if path.is_dir(){
        return Err("Native Hardened source directory input not supported: use one immutable ZIP".into());
    }else{
        append(&fs::read(path).map_err(|e|e.to_string())?)?;
    }
    for (kind,id) in wanted {
        if !blocks.contains_key(&(kind.clone(),*id)){
            return Err(format!("Source missing candidate object {} {}",kind,id));
        }
    }
    Ok(blocks)
}

/// Read only available dependency objects from the same immutable ZIP.
/// Unlike candidate objects, external target references may be absent.
pub(crate) fn source_blocks_optional(path:&Path,targets:&BTreeSet<(String,u32)>)
    ->Result<BTreeMap<(String,u32),String>,String>
{
    if targets.is_empty(){return Ok(BTreeMap::new());}
    // Keep the strict candidate loader's invariant for each available target:
    // discover which referenced objects actually exist before requiring them.
    let header=Regex::new(r"(?mi)^OBJECT\s+(Table|Page|Codeunit|Report|XMLport|MenuSuite|Form|Dataport|Query)\s+(\d+)\s+.+?$")
        .map_err(|e|e.to_string())?;
    let mut found=BTreeSet::new();
    let mut scan=|raw:&[u8]|{
        let text=String::from_utf8_lossy(raw);
        for caps in header.captures_iter(&text){
            if let (Some(kind),Some(id))=(caps.get(1),caps.get(2)){
                if let Ok(id)=id.as_str().parse::<u32>(){
                    let key=(kind.as_str().to_ascii_lowercase(),id);
                    if targets.contains(&key){found.insert(key);}
                }
            }
        }
    };
    if path.extension().is_some_and(|ext|ext.eq_ignore_ascii_case("zip")){
        let mut archive=zip::ZipArchive::new(fs::File::open(path).map_err(|e|e.to_string())?)
            .map_err(|e|e.to_string())?;
        for i in 0..archive.len(){
            let mut file=archive.by_index(i).map_err(|e|e.to_string())?;
            if !file.name().to_ascii_lowercase().ends_with(".txt"){continue;}
            let mut bytes=Vec::new();
            file.read_to_end(&mut bytes).map_err(|e|e.to_string())?;
            scan(&bytes);
        }
    }else{scan(&fs::read(path).map_err(|e|e.to_string())?);}
    source_blocks(path,&found)
}

/// Parse JSON catalog or a pinned, reviewable type:comma-separated-ID input file.
fn parse_catalog(bytes:&[u8])->Result<CandidateCatalog,String>{
    if bytes.iter().copied().find(|byte|!byte.is_ascii_whitespace())==Some(b'{'){
        return serde_json::from_slice(bytes).map_err(|e|e.to_string());
    }
    let text=std::str::from_utf8(bytes).map_err(|e|e.to_string())?;
    let mut candidates=Vec::new();
    for (idx,line) in text.lines().enumerate(){
        let line=line.trim();
        if line.is_empty()||line.starts_with('#'){continue;}
        let (kind,ids)=line.split_once(':')
            .ok_or_else(||format!("Invalid pinned catalog line {}",idx+1))?;
        if !["Codeunit","Table","Page","Report","XMLport","Query","Menusuite"].contains(&kind) {
            return Err(format!("Unsupported NAV type on pinned line {}: {}",idx+1,kind));
        }
        for id in ids.split(','){
            let id=id.trim().parse::<u32>()
                .map_err(|e|format!("Invalid object ID line {}: {}",idx+1,e))?;
            candidates.push(Candidate{
                object:format!("{} {}",kind,id), object_type:kind.to_string(),object_id:id,
            });
        }
    }
    if candidates.is_empty(){return Err("Pinned candidate catalog is empty".into());}
    Ok(CandidateCatalog{candidates})
}

/// Run an explicitly bounded candidate workload without any Python execution.
/// Native-only outputs MUST NOT be promoted to canonical candidate artifacts.
pub fn run_native(source:&Path, catalog:&Path, output:&Path, expected_count:usize)
    -> Result<NativeManifest,String>
{
    let begin=Instant::now();
    if output.exists(){return Err(format!("Refusing overwrite of native output {}",output.display()));}
    if expected_count==0{return Err("Expected candidate count must be positive".into());}
    let catalog_bytes=fs::read(catalog).map_err(|e|e.to_string())?;
    let parsed=parse_catalog(&catalog_bytes)?;
    if parsed.candidates.len()!=expected_count{
        return Err(format!("Candidate count mismatch: expected {}, got {}",expected_count,parsed.candidates.len()));
    }
    let mut wanted=BTreeSet::new();
    for candidate in &parsed.candidates {
        let key=(candidate.object_type.to_ascii_lowercase(),candidate.object_id);
        if candidate.object!=format!("{} {}",candidate.object_type,candidate.object_id){
            return Err(format!("Candidate identity mismatch: {}",candidate.object));
        }
        if !wanted.insert(key){return Err(format!("Duplicate candidate {}",candidate.object));}
    }
    // The candidate catalog is a workload boundary, NOT the complete NAV
    // dependency universe. Load only explicitly declared object targets in a
    // second pinned-source pass; never invent a missing callee signature.
    let candidate_blocks=source_blocks(source,&wanted)?;
    let object_ref=Regex::new(r"(?i)\b(Codeunit|Page|Report|XMLport|Query|Record)\s+(\d+)\b")
        .map_err(|e|e.to_string())?;
    // Expand dependencies to a fixed point. A first-hop-only snapshot silently
    // loses A -> B -> C effects when C is not itself a candidate.
    let mut blocks=candidate_blocks;
    let mut frontier_blocks=blocks.clone();
    let mut attempted=wanted.clone();
    loop {
        let mut references=BTreeSet::new();
        // Process only newly discovered source blocks. Rewalking all prior
        // dependency objects at each BFS depth creates quadratic rescans.
        for body in frontier_blocks.values(){
            for caps in object_ref.captures_iter(body){
                if let (Some(kind),Some(id))=(caps.get(1),caps.get(2)){
                    if let Ok(id)=id.as_str().parse::<u32>(){
                        let mut kind=kind.as_str().to_ascii_lowercase();
                        if kind=="record"{
                            // Table receiver procedures are relevant to precise
                            // single-candidate graph parity, not the bulk benchmark.
                            if expected_count!=1 {continue;}
                            kind="table".into();
                        }
                        let key=(kind,id);
                        if !attempted.contains(&key){references.insert(key);}
                    }
                }
            }
        }
        if references.is_empty(){break;}
        attempted.extend(references.iter().cloned());
        let discovered=source_blocks_optional(source,&references)?;
        frontier_blocks=discovered.clone();
        blocks.extend(discovered);
    }
    let source_bytes=fs::read(source).map_err(|e|e.to_string())?;
    let temp=output.with_extension(format!("native-staging-{}",std::process::id()));
    if temp.exists(){return Err(format!("Staging path exists {}",temp.display()));}
    fs::create_dir_all(&temp).map_err(|e|e.to_string())?;
    let result=(|| -> Result<NativeManifest,String> {
        let mut files=BTreeMap::new();
        let mut target_effect_cache=crate::cross_object_effects::TargetEffectsCache::default();
        let mut checkpoints=BTreeMap::new();
        let (mut calls,mut actual_calls,mut scanned,mut unknown,mut unresolved)=(0,0,0,0,0);
        let (mut semantic_unavailable,mut record_unavailable)=(0usize,0usize);
        let (mut cfg_procedures,mut cfg_nodes,mut cfg_unmodeled,mut cfg_canonical_complete)=(0usize,0usize,0usize,0usize);
        let mut cfg_unmodeled_by_reason=BTreeMap::<String,usize>::new();
        let (mut typed_cross_object_calls,mut cross_object_unavailable)=(0usize,0usize);
        let (mut cross_var_verified,mut cross_var_effects,mut cross_var_unresolved)=(0usize,0usize,0usize);
        let mut cross_var_intraobject=0usize;
        let mut cross_var_transitive=0usize;
        let mut cross_var_categories=BTreeMap::<String,usize>::new();
        let mut cross_var_missing_procedures=BTreeMap::<String,usize>::new();
        let (mut semantic_errors,mut record_errors)=(BTreeMap::new(),BTreeMap::new());
        let mut semantic_partial_errors=BTreeMap::new();
        let mut call_scan_errors=BTreeMap::new();
        // Build global CALL indexing only for the focused Codeunit80 acceptance
        // workflow. The 785-candidate native benchmark remains unchanged.
        let indexed_graph=if expected_count==1 {
            let original=std::env::var_os("NAV_NATIVE_ORIGINAL_SOURCE").map(std::path::PathBuf::from);
            Some(crate::canonical_index::build_with_baseline(source,original.as_deref())?)
        }else{None};
        for candidate in &parsed.candidates {
            let key=(candidate.object_type.to_ascii_lowercase(),candidate.object_id);
            let block=blocks.get(&key).ok_or("Missing source despite prevalidation")?;
            let receiver=scan_receiver_calls(block);
            let recovered=crate::call_recovery::extract(block)?;
            let actuals=recovered.calls;
            let scoped_scan_errors=recovered.incomplete_procedures;
            if !scoped_scan_errors.is_empty(){
                call_scan_errors.insert(candidate.object.clone(),scoped_scan_errors.clone());
            }
            let scoped_receiver_analysis=crate::procedure_scopes::analyze(block,&actuals)?;
            let record_result=crate::scoped_record_analysis::analyze(block,&actuals,&scoped_receiver_analysis);
            let scoped_unresolved=scoped_receiver_analysis.unresolved;
            let (object_receiver_analysis,object_receiver_analysis_unavailable)=
                match crate::cross_object::analyze(block,&actuals,&scoped_receiver_analysis){
                    Ok(evidence)=>(Some(evidence),None),
                    Err(error)=>(None,Some(error)),
                };
            if let Some(evidence)=&object_receiver_analysis{
                typed_cross_object_calls+=evidence.typed_receiver_sites;
            }
            if object_receiver_analysis_unavailable.is_some(){cross_object_unavailable+=1;}
            let cross_object_effects=object_receiver_analysis.as_ref().map(|typed|
                crate::cross_object_effects::analyze(typed,&scoped_receiver_analysis,block,&blocks,&mut target_effect_cache));
            if let Some(effects)=&cross_object_effects{
                cross_var_verified+=effects.verified_parameter_bindings;
                cross_var_effects+=effects.directly_observed_var_effects;
                cross_var_intraobject+=effects.intraobject_propagated_var_effects;
                cross_var_transitive+=effects.cross_object_propagated_var_effects;
                cross_var_unresolved+=effects.unresolved_calls;
                for (category,count) in &effects.unresolved_by_category{
                    *cross_var_categories.entry(category.clone()).or_default()+=count;
                }
                for (name,count) in &effects.missing_procedure_by_target{
                    *cross_var_missing_procedures.entry(name.clone()).or_default()+=count;
                }
            }
            let (semantic_lineage,semantic_lineage_unavailable)=match crate::semantic_lineage::analyze(block,&actuals,&scoped_receiver_analysis){
                Ok(report)=>(Some(report),None),
                Err(error)=>(None,Some(error)),
            };
            let (record_analysis,record_analysis_unavailable)=match record_result {
                Ok(analysis)=>(Some(analysis),None),
                Err(reason)=>(None,Some(reason)),
            };
            if let Some(report)=&semantic_lineage {
                cfg_procedures+=report.control_flow.len();
                for graph in &report.control_flow {
                    cfg_nodes+=graph.nodes.len();
                    if graph.canonical_complete{cfg_canonical_complete+=1;}
                    if !graph.unmodeled.is_empty() {
                        cfg_unmodeled+=1;
                        for reason in &graph.unmodeled {
                            // Normalize dynamic offsets to stable categories for profiling.
                            let category=reason.split(" at ").next().unwrap_or(reason).to_owned();
                            *cfg_unmodeled_by_reason.entry(category).or_default()+=1;
                        }
                    }
                }
                if !report.bare_scan_errors.is_empty() {
                    semantic_partial_errors.insert(candidate.object.clone(),report.bare_scan_errors.clone());
                }
            }
            if let Some(error)=&semantic_lineage_unavailable{
                semantic_unavailable+=1;
                semantic_errors.insert(candidate.object.clone(),error.clone());
            }
            if let Some(error)=&record_analysis_unavailable{
                record_unavailable+=1;
                record_errors.insert(candidate.object.clone(),error.clone());
            }
            // Deliberately conservative: no fabricated typed receiver resolution.
            // Full Hardened CALL effects/condition record lineage still require migration.
            let condition_re=Regex::new(r"(?i)\bIF\s+([^\r\n;]+?)\s+THEN\b").map_err(|e|e.to_string())?;
            let mut cond_count=0;
            let mut cond_unknown=0;
            let mut condition_asts=Vec::new();
            for found in condition_re.captures_iter(block) {
                if let Some(expr)=found.get(1) {
                    cond_count+=1;
                    condition_asts.push(crate::condition_ast::normalize_condition(expr.as_str()));
                    if evaluate_simple(expr.as_str(),&BTreeMap::new())==Truth::Unknown {
                        cond_unknown+=1;
                    }
                }
            }
            let procedure_trace=if expected_count==1 {
                let max_depth=std::env::var("NAV_NATIVE_TRACE_MAX_DEPTH")
                    .unwrap_or_else(|_|"2".into()).parse::<usize>()
                    .map_err(|e|format!("Invalid native trace max-depth: {e}"))?;
                let max_nodes=std::env::var("NAV_NATIVE_TRACE_MAX_NODES")
                    .unwrap_or_else(|_|"500".into()).parse::<usize>()
                    .map_err(|e|format!("Invalid native trace max-nodes: {e}"))?;
                if max_depth>32||max_nodes==0||max_nodes>10_000 {
                    return Err("Native trace policy outside safe bounds".into());
                }
                Some(crate::canonical_trace::analyze(&key,&blocks,max_depth,max_nodes)?)
            }else{None};
            let indexed_trace=if let Some(index)=&indexed_graph {
                let depth=std::env::var("NAV_NATIVE_TRACE_MAX_DEPTH").unwrap_or_else(|_|"2".into())
                    .parse::<usize>().map_err(|e|format!("Invalid index depth: {e}"))?;
                let nodes=std::env::var("NAV_NATIVE_TRACE_MAX_NODES").unwrap_or_else(|_|"500".into())
                    .parse::<usize>().map_err(|e|format!("Invalid index node cap: {e}"))?;
                Some(crate::canonical_index::traverse(index,&candidate.object,depth,nodes)?)
            }else{None};
            let source_scan_trace=procedure_trace.clone();
            let procedure_trace=match (&indexed_trace,&source_scan_trace){
                (Some(index),Some(scan))=>Some(
                    crate::canonical_trace::project_indexed_candidate_graph(
                        &candidate.object,index,scan,max_depth_for_trace(),max_nodes_for_trace()
                    )
                ),
                (_,Some(scan))=>Some(serde_json::to_value(scan).map_err(|e|e.to_string())?),
                _=>None,
            };
            let filename=format!("candidates/{}_{}.json",candidate.object_type,candidate.object_id);
            let item=NativeCandidate {
                schema_version:1, engine:"nav-intel-rs/native-only-v1".into(),
                object:candidate.object.clone(), source_sha256:hash(block.as_bytes()),
                receiver_calls:receiver.len(),calls_with_arguments:actuals.len(),
                call_actual_argument_count:actuals.iter().map(|call|call.arguments.len()).sum(),
                conditions_scanned:cond_count,conditions_unknown:cond_unknown,condition_asts,
                receiver_bindings_unresolved:scoped_unresolved,record_analysis,record_analysis_unavailable,
                scoped_receiver_analysis,semantic_lineage,semantic_lineage_unavailable,
                object_receiver_analysis,object_receiver_analysis_unavailable,cross_object_effects,
                procedure_trace,source_scan_trace,indexed_trace,
                indexed_source_object_count:indexed_graph.as_ref().map(|index|index.source_object_count),
                call_scan_errors:scoped_scan_errors,
                canonical_equivalent:false,
            };
            let bytes=serde_json::to_vec(&item).map_err(|e|e.to_string())?;
            let target=temp.join(&filename);
            if let Some(parent)=target.parent(){fs::create_dir_all(parent).map_err(|e|e.to_string())?;}
            fs::write(target,&bytes).map_err(|e|e.to_string())?;
            let result_digest=hash(&bytes);
            let checkpoint=NativeCheckpoint{
                schema_version:1,object:candidate.object.clone(),
                source_block_sha256:hash(block.as_bytes()),
                candidate_result_sha256:result_digest.clone(),
                result_state:"native_evidence_only".into(),
                canonical_equivalent:false,
            };
            let checkpoint_name=format!("checkpoints/{}_{}.json",candidate.object_type,candidate.object_id);
            let checkpoint_bytes=serde_json::to_vec(&checkpoint).map_err(|e|e.to_string())?;
            let checkpoint_target=temp.join(&checkpoint_name);
            if let Some(parent)=checkpoint_target.parent(){fs::create_dir_all(parent).map_err(|e|e.to_string())?;}
            fs::write(checkpoint_target,&checkpoint_bytes).map_err(|e|e.to_string())?;
            checkpoints.insert(checkpoint_name,hash(&checkpoint_bytes));
            if let Some(trace)=&item.indexed_trace {
                let depth=std::env::var("NAV_NATIVE_TRACE_MAX_DEPTH").unwrap_or_else(|_|"2".into())
                    .parse::<usize>().map_err(|e|format!("Invalid preview depth: {e}"))?;
                let nodes=std::env::var("NAV_NATIVE_TRACE_MAX_NODES").unwrap_or_else(|_|"500".into())
                    .parse::<usize>().map_err(|e|format!("Invalid preview budget: {e}"))?;
                let identity=std::env::var("NAV_NATIVE_SEMANTIC_FINGERPRINT").ok();
                crate::canonical_output::write_preview(
                    &temp,&candidate.object,trace,depth,nodes,identity.as_deref()
                )?;
                // Independent native source evidence is diagnostic only.
                // It is NOT one of the eight canonical Hardened outputs.
                let mut procedures=crate::canonical_procedures::analyze(&candidate.object,trace,&blocks);
                // Resolve every provenance path from immutable ZIP members;
                // block SHA equality is mandatory before memoization.
                let mut source_origins=crate::canonical_source::resolve(source,&blocks)?;
                // Python Canonical sources are files in the versioned
                // nav-source-objects snapshot, not ZIP member aliases.
                // Materialize byte-exact reached objects under that layout.
                // Only the independent pinned source may populate these paths.
                crate::canonical_source::materialize_snapshot(
                    &mut source_origins,&std::path::PathBuf::from(".cache/nav-source-objects"),&blocks)?;
                crate::canonical_procedures::attach_source_provenance(
                    &mut procedures,&blocks,&source_origins,identity.as_deref())?;
                crate::canonical_procedures::attach_no_var_local_cache(
                    &mut procedures,trace,&blocks,identity.as_deref())?;
                crate::canonical_procedures::attach_direct_bindings(
                    &mut procedures,trace,&blocks,identity.as_deref())?;
                // Filter-local analyzer is under independent full Python
                // parity validation. Keep diagnostics opt-in until its
                // table/context and field-lineage equality is established.
                if std::env::var("NAV_NATIVE_EXPERIMENTAL_FILTER_LOCAL")
                    .ok().as_deref()==Some("1"){
                    crate::canonical_procedures::attach_filter_local_cache(
                        &mut procedures,trace,&blocks,&source_origins,identity.as_deref())?;
                }
                if let Some(effects)=&item.cross_object_effects {
                    crate::canonical_procedures::attach_call_effects(
                        &mut procedures,&candidate.object,effects);
                }
                crate::canonical_output::attach_source_procedure_preview(
                    &temp,&candidate.object,&procedures)?;
                if let Some(context)=procedures.table_context_evidence.as_ref(){
                    crate::canonical_output::attach_table_usage_preview(
                        &temp,&candidate.object,context)?;
                }
                crate::canonical_output::attach_local_cache_evidence(
                    &temp,&candidate.object,&procedures)?;
                // Condition results are source-backed but not yet the Python
                // interprocedural/semantic-enriched cache. Keep this optional
                // and out of the canonical checkpoint until full value parity.
                if std::env::var("NAV_NATIVE_EXPERIMENTAL_CONDITION_CACHE")
                    .ok().as_deref()==Some("1"){
                    let table_context=match &procedures.table_context_evidence{
                        Some(value)=>value.clone(),
                        None=>{
                            let reached=procedures.procedures.iter()
                                .map(|row|row.object_node.clone())
                                .collect::<std::collections::BTreeSet<_>>();
                            crate::canonical_table::reached_source_table_context(
                                &blocks,&source_origins,&reached)?
                        },
                    };
                    let fingerprint=identity.as_deref().ok_or(
                        "Condition effect composition requires pinned semantic fingerprint")?;
                    if procedures.filter_local_cache_evidence.is_empty(){
                        return Err("Condition effect composition requires native filter_local evidence; enable NAV_NATIVE_EXPERIMENTAL_FILTER_LOCAL".into());
                    }
                    let interprocedural_depth=std::env::var("NAV_NATIVE_INTERPROCEDURAL_DEPTH")
                        .unwrap_or_else(|_|"2".into()).parse::<usize>()
                        .map_err(|e|format!("Invalid interprocedural depth: {e}"))?;
                    if interprocedural_depth>32{return Err("Interprocedural depth exceeds diagnostic safety limit".into());}
                    let call_maps=crate::canonical_procedures::compose_var_effects(
                        &procedures,trace,&blocks,fingerprint,interprocedural_depth)?;
                    let filter_maps=crate::canonical_procedures::compose_filter_effects(
                        &procedures,trace,&blocks,fingerprint,&table_context["tables"],interprocedural_depth)?;
                    let conditions=crate::canonical_condition::analyze_with_effects(
                        &procedures,&blocks,&table_context,&call_maps,&filter_maps)?;
                    crate::canonical_output::attach_condition_evidence(
                        &temp,&candidate.object,&conditions)?;
                }
                let evidence_dir=temp.join("native-evidence");
                fs::create_dir_all(&evidence_dir).map_err(|e|e.to_string())?;
                let evidence_path=evidence_dir.join(format!("{}_procedures.json",
                    candidate.object.replace(' ',"_")));
                let procedure_bytes=serde_json::to_vec_pretty(&procedures)
                    .map_err(|e|e.to_string())?;
                fs::write(&evidence_path,&procedure_bytes)
                    .map_err(|e|format!("{}: {e}",evidence_path.display()))?;
                // Cross-object effects are static typed source evidence. Preserve
                // precise unresolved categories; never treat absence as purity.
                let effects=serde_json::json!({
                    "schema_version":1,
                    "candidate":candidate.object,
                    "canonical_equivalent":false,
                    "cross_object_effects":item.cross_object_effects,
                    "semantic_lineage":item.semantic_lineage,
                    "record_analysis":item.record_analysis,
                    "limitations":[
                        "Static native evidence only; does not prove executed runtime paths",
                        "Not equal to Python interprocedural CALL/filter or CFG analysis"
                    ],
                });
                let effects_path=evidence_dir.join(format!("{}_effects.json",
                    candidate.object.replace(' ',"_")));
                let effects_bytes=serde_json::to_vec_pretty(&effects)
                    .map_err(|e|e.to_string())?;
                fs::write(&effects_path,&effects_bytes)
                    .map_err(|e|format!("{}: {e}",effects_path.display()))?;
                let mut evidence_hashes=BTreeMap::new();
                evidence_hashes.insert(evidence_path.file_name()
                    .ok_or("Evidence filename missing")?.to_string_lossy().to_string(),
                    hash(&procedure_bytes));
                evidence_hashes.insert(effects_path.file_name()
                    .ok_or("Effects filename missing")?.to_string_lossy().to_string(),
                    hash(&effects_bytes));
                let evidence_manifest=serde_json::json!({
                    "schema_version":1,"candidate":candidate.object,
                    "source_sha256":hash(block.as_bytes()),
                    "canonical_equivalent":false,"complete_hardened_analysis":false,
                    "source_procedure_resolved_count":procedures.resolved_count,
                    "source_procedure_missing_count":procedures.missing_source_count,
                    "source_analysis_error_count":procedures.analysis_error_count,
                    "file_sha256":evidence_hashes
                });
                fs::write(evidence_dir.join("manifest.json"),
                    serde_json::to_vec_pretty(&evidence_manifest).map_err(|e|e.to_string())?)
                    .map_err(|e|format!("Evidence manifest: {e}"))?;
            }
            files.insert(filename,result_digest);
            calls+=receiver.len();
            unresolved+=scoped_unresolved;
            actual_calls+=actuals.len();
            scanned+=cond_count;
            unknown+=cond_unknown;
        }
        let manifest=NativeManifest{
            schema_version:1,engine:"nav-intel-rs/native-only-v1".into(),
            source_sha256:hash(&source_bytes),candidate_catalog_sha256:hash(&catalog_bytes),
            candidate_count:files.len(),candidate_files:files,checkpoint_files:checkpoints,
            receiver_calls:calls,calls_with_arguments:actual_calls,
            conditions_scanned:scanned,conditions_unknown:unknown,
            unresolved_receiver_bindings:unresolved,
            typed_cross_object_calls,
            cross_object_evidence_unavailable_candidates:cross_object_unavailable,
            cross_object_verified_var_bindings:cross_var_verified,
            cross_object_direct_may_var_effects:cross_var_effects,
            cross_object_intraobject_propagated_var_effects:cross_var_intraobject,
            cross_object_transitive_propagated_var_effects:cross_var_transitive,
            cross_object_unresolved_call_effects:cross_var_unresolved,
            cross_object_unresolved_by_category:cross_var_categories,
            cross_object_missing_procedures:cross_var_missing_procedures,
            cfg_procedures,cfg_nodes,cfg_unmodeled_procedures:cfg_unmodeled,
            cfg_unmodeled_by_reason,cfg_canonical_complete_procedures:cfg_canonical_complete,
            semantic_evidence_unavailable_candidates:semantic_unavailable,
            record_evidence_unavailable_candidates:record_unavailable,
            semantic_errors,semantic_partial_errors,call_scan_errors,record_errors,
            canonical_equivalent:false,complete_hardened_analysis:false,
            rust_only_execution:true,elapsed_ms:begin.elapsed().as_millis(),
        };
        fs::write(temp.join("manifest.json"),serde_json::to_vec_pretty(&manifest).map_err(|e|e.to_string())?)
            .map_err(|e|e.to_string())?;
        Ok(manifest)
    })();
    match result{
        Ok(manifest)=>{
            fs::rename(&temp,output).map_err(|e|e.to_string())?;
            Ok(manifest)
        }
        Err(error)=>{let _=fs::remove_dir_all(&temp);Err(error)}
    }
}

/// Verify all native result files and their manifest digests without Python.
/// This does not imply canonical Hardened equivalence.
pub fn verify_native(output:&Path,expected_count:usize)->Result<NativeManifest,String>{
    let manifest_path=output.join("manifest.json");
    let raw=fs::read(&manifest_path).map_err(|e|e.to_string())?;
    let manifest:NativeManifest=serde_json::from_slice(&raw).map_err(|e|e.to_string())?;
    if manifest.engine!="nav-intel-rs/native-only-v1"
       || manifest.candidate_count!=expected_count
       || manifest.candidate_files.len()!=expected_count
       || manifest.checkpoint_files.len()!=expected_count
       || !manifest.rust_only_execution
       || manifest.canonical_equivalent || manifest.complete_hardened_analysis {
        return Err("Native manifest identity/coverage/acceptance flags invalid".into());
    }
    if manifest.candidate_files.keys().any(|name|
        !name.starts_with("candidates/")
        || !name.ends_with(".json")
        || name.contains("..") || name.contains('\\')) {
        return Err("Unsafe candidate result path".into());
    }
    let (mut semantic_unavailable,mut record_unavailable,mut unresolved)=(0usize,0usize,0usize);
    let (mut typed_cross_object_calls,mut cross_object_unavailable)=(0usize,0usize);
    let (mut cross_var_verified,mut cross_var_effects,mut cross_var_unresolved)=(0usize,0usize,0usize);
    let mut cross_var_intraobject=0usize;
    let mut cross_var_categories=BTreeMap::<String,usize>::new();
    let mut cross_var_missing_procedures=BTreeMap::<String,usize>::new();
    let (mut semantic_errors,mut record_errors)=(BTreeMap::new(),BTreeMap::new());
    let mut semantic_partial_errors=BTreeMap::new();
    let mut call_scan_errors=BTreeMap::new();
    for (name,expected_hash) in &manifest.candidate_files{
        let bytes=fs::read(output.join(name)).map_err(|e|format!("{name}: {e}"))?;
        if hash(&bytes)!=*expected_hash {
            return Err(format!("Candidate SHA-256 mismatch: {name}"));
        }
        let record:NativeCandidate=serde_json::from_slice(&bytes)
            .map_err(|e|format!("Native candidate {name}: {e}"))?;
        if !record.call_scan_errors.is_empty(){
            call_scan_errors.insert(record.object.clone(),record.call_scan_errors.clone());
        }
        if let Some(report)=&record.semantic_lineage {
            if !report.bare_scan_errors.is_empty(){
                semantic_partial_errors.insert(record.object.clone(),report.bare_scan_errors.clone());
            }
        }
        if let Some(evidence)=&record.object_receiver_analysis{
            typed_cross_object_calls+=evidence.typed_receiver_sites;
            if evidence.typed_receiver_sites!=evidence.calls.len(){
                return Err(format!("Object CALL evidence count mismatch: {name}"));
            }
        }
        if record.object_receiver_analysis_unavailable.is_some(){cross_object_unavailable+=1;}
        if let Some(effects)=&record.cross_object_effects{
            cross_var_verified+=effects.verified_parameter_bindings;
            cross_var_effects+=effects.directly_observed_var_effects;
            cross_var_intraobject+=effects.intraobject_propagated_var_effects;
            cross_var_unresolved+=effects.unresolved_calls;
            for (category,count) in &effects.unresolved_by_category{
                *cross_var_categories.entry(category.clone()).or_default()+=count;
            }
            for (name,count) in &effects.missing_procedure_by_target{
                *cross_var_missing_procedures.entry(name.clone()).or_default()+=count;
            }
            if effects.calls.len()!=effects.verified_parameter_bindings+effects.unresolved_calls{
                return Err(format!("Cross-object effect coverage mismatch: {name}"));
            }
        }
        if let Some(error)=&record.semantic_lineage_unavailable{
            semantic_unavailable+=1;
            semantic_errors.insert(record.object.clone(),error.clone());
        }
        if let Some(error)=&record.record_analysis_unavailable{
            record_unavailable+=1;
            record_errors.insert(record.object.clone(),error.clone());
        }
        unresolved+=record.receiver_bindings_unresolved;
        if record.receiver_bindings_unresolved!=record.scoped_receiver_analysis.unresolved
            || record.scoped_receiver_analysis.receivers.len()!=record.calls_with_arguments {
            return Err(format!("Inconsistent scoped CALL evidence: {name}"));
        }
        let identity=record.object.replace(' ',"_");
        if !name.ends_with(&format!("{identity}.json"))
           || record.engine!=manifest.engine
           || record.canonical_equivalent {
            // Even resolved Record-variable syntax does not certify full lineage.
            return Err(format!("Candidate identity mismatch: {name}"));
        }
    }
    if semantic_unavailable!=manifest.semantic_evidence_unavailable_candidates
       || record_unavailable!=manifest.record_evidence_unavailable_candidates
       || unresolved!=manifest.unresolved_receiver_bindings
       || typed_cross_object_calls!=manifest.typed_cross_object_calls
       || cross_object_unavailable!=manifest.cross_object_evidence_unavailable_candidates
       || cross_var_verified!=manifest.cross_object_verified_var_bindings
       || cross_var_effects!=manifest.cross_object_direct_may_var_effects
       || cross_var_intraobject!=manifest.cross_object_intraobject_propagated_var_effects
       || cross_var_unresolved!=manifest.cross_object_unresolved_call_effects
       || cross_var_categories!=manifest.cross_object_unresolved_by_category
       || cross_var_missing_procedures!=manifest.cross_object_missing_procedures
       || semantic_errors!=manifest.semantic_errors
       || semantic_partial_errors!=manifest.semantic_partial_errors
       || call_scan_errors!=manifest.call_scan_errors
       || record_errors!=manifest.record_errors {
        return Err("Native semantic coverage manifest mismatch".into());
    }
    for (name,expected_hash) in &manifest.checkpoint_files {
        if !name.starts_with("checkpoints/")||!name.ends_with(".json")
            ||name.contains("..")||name.contains('\\'){
            return Err("Unsafe checkpoint path".into());
        }
        let bytes=fs::read(output.join(name)).map_err(|e|format!("{name}: {e}"))?;
        if hash(&bytes)!=*expected_hash {return Err(format!("Checkpoint digest mismatch: {name}"));}
        let checkpoint:NativeCheckpoint=serde_json::from_slice(&bytes).map_err(|e|e.to_string())?;
        let corresponding=name.replacen("checkpoints/","candidates/",1);
        let result_hash=manifest.candidate_files.get(&corresponding)
            .ok_or_else(||format!("Orphan checkpoint: {name}"))?;
        let result_bytes=fs::read(output.join(&corresponding)).map_err(|e|e.to_string())?;
        let result:NativeCandidate=serde_json::from_slice(&result_bytes).map_err(|e|e.to_string())?;
        if checkpoint.source_block_sha256!=result.source_sha256
           || checkpoint.object!=result.object
           || &checkpoint.candidate_result_sha256!=result_hash || checkpoint.canonical_equivalent
           || checkpoint.result_state!="native_evidence_only" || checkpoint.schema_version!=1
           || !name.ends_with(&format!("{}.json",checkpoint.object.replace(' ',"_"))) {
            return Err(format!("Invalid checkpoint provenance: {name}"));
        }
    }
    // The optional one-candidate canonical-preview is accompanied by native
    // diagnostics. Validate its SHA256 receipts whenever it is present.
    // Never accept a preview as canonical merely because hashes match.
    if output.join("canonical-preview").is_dir() {
        if expected_count!=1 {
            return Err("Canonical preview unexpectedly present for batch run".into());
        }
        let evidence_dir=output.join("native-evidence");
        let bytes=fs::read(evidence_dir.join("manifest.json"))
            .map_err(|e|format!("Missing native evidence receipt: {e}"))?;
        let evidence:serde_json::Value=serde_json::from_slice(&bytes)
            .map_err(|e|format!("Invalid native evidence receipt: {e}"))?;
        if evidence.get("schema_version").and_then(|v|v.as_u64())!=Some(1)
            || evidence.get("canonical_equivalent").and_then(|v|v.as_bool())!=Some(false)
            || evidence.get("complete_hardened_analysis").and_then(|v|v.as_bool())!=Some(false) {
            return Err("Native evidence cannot claim canonical acceptance".into());
        }
        let identity=manifest.candidate_files.keys().next()
            .ok_or("Missing candidate key")?
            .trim_start_matches("candidates/")
            .trim_end_matches(".json");
        if evidence.get("candidate").and_then(|v|v.as_str())
            .map(|s|s.replace(' ',"_"))!=Some(identity.to_string()) {
            return Err("Native evidence candidate identity mismatch".into());
        }
        let files=evidence.get("file_sha256").and_then(|v|v.as_object())
            .ok_or("Missing native evidence SHA256 map")?;
        if files.len()!=2 {
            return Err("Native evidence must contain both procedure and effect receipts".into());
        }
        for suffix in ["procedures.json","effects.json"] {
            let name=format!("{identity}_{suffix}");
            let digest=files.get(&name).and_then(|v|v.as_str())
                .ok_or_else(||format!("Missing native evidence digest: {name}"))?;
            let bytes=fs::read(evidence_dir.join(&name))
                .map_err(|e|format!("Missing native evidence {name}: {e}"))?;
            if hash(&bytes)!=digest {
                return Err(format!("Native evidence SHA256 mismatch: {name}"));
            }
        }
    }
    Ok(manifest)
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn native_pipeline_is_explicitly_noncanonical() {
        let temp=std::env::temp_dir().join(format!("nav-full-native-test-{}",std::process::id()));
        let _=fs::remove_dir_all(&temp);
        fs::create_dir_all(&temp).unwrap();
        let source=temp.join("test.txt");
        fs::write(&source,"OBJECT Codeunit 80 Sales-Post\n CODE\n {\n PROCEDURE Post@1();\n BEGIN\n CU.Process(Header);\n IF Flag THEN\n   Rec.MODIFY;\n END;\n }\n").unwrap();
        let catalog=temp.join("catalog.json");
        fs::write(&catalog,r#"{"candidates":[{"object":"Codeunit 80","type":"Codeunit","object_id":80}]}"#).unwrap();
        let output=temp.join("output");
        let report=run_native(&source,&catalog,&output,1).unwrap();
        assert_eq!(report.candidate_count,1);
        assert!(report.receiver_calls>=1);
        assert!(!report.canonical_equivalent);
        assert!(!report.complete_hardened_analysis);
        assert!(report.rust_only_execution);
        assert_eq!(verify_native(&output,1).unwrap().candidate_count,1);
        assert_eq!(report.checkpoint_files.len(),1);
        fs::write(output.join("candidates/Codeunit_80.json"),b"tampered").unwrap();
        assert!(verify_native(&output,1).is_err());
        assert!(run_native(&source,&catalog,&output,1).is_err());
        let _=fs::remove_dir_all(&temp);
    }
    #[test]
    fn forged_checkpoint_rejected_even_when_digest_rewritten(){
        let temp=std::env::temp_dir().join(format!("nav-native-forged-checkpoint-{}",std::process::id()));
        let _=fs::remove_dir_all(&temp);
        fs::create_dir_all(&temp).unwrap();
        let source=temp.join("s.txt");
        fs::write(&source,"OBJECT Codeunit 80 Test\n CODE\n {\n PROCEDURE Go@1();\n BEGIN\n END;\n }").unwrap();
        let catalog=temp.join("c.txt");
        fs::write(&catalog,"Codeunit:80").unwrap();
        let output=temp.join("out");
        let report=run_native(&source,&catalog,&output,1).unwrap();
        let name=report.checkpoint_files.keys().next().unwrap();
        let mut forged:NativeCheckpoint=serde_json::from_slice(&fs::read(output.join(name)).unwrap()).unwrap();
        forged.source_block_sha256="deadbeef".into();
        let bytes=serde_json::to_vec(&forged).unwrap();
        fs::write(output.join(name),&bytes).unwrap();
        let manifest_path=output.join("manifest.json");
        let mut updated:NativeManifest=serde_json::from_slice(&fs::read(&manifest_path).unwrap()).unwrap();
        updated.checkpoint_files.insert(name.clone(),hash(&bytes));
        fs::write(&manifest_path,serde_json::to_vec(&updated).unwrap()).unwrap();
        assert!(verify_native(&output,1).is_err());
        let _=fs::remove_dir_all(&temp);
    }
    #[test]
    fn pinned_catalog_parses_without_json_or_python(){
        let catalog=parse_catalog(b"# Provenance pinned\nCodeunit:80,90\nPage:46\n").unwrap();
        assert_eq!(catalog.candidates.len(),3);
        assert_eq!(catalog.candidates[0].object,"Codeunit 80");
        assert!(parse_catalog(b"Page:46,xxx").is_err());
    }
    #[test]
    fn rejects_unverified_candidate_identities(){
        let temp=std::env::temp_dir().join(format!("nav-native-bad-{}",std::process::id()));
        let _=fs::remove_dir_all(&temp);
        fs::create_dir_all(&temp).unwrap();
        let source=temp.join("source.txt");
        fs::write(&source,"OBJECT Codeunit 80 Sales-Post\n").unwrap();
        let catalog=temp.join("catalog.json");
        fs::write(&catalog,r#"{"candidates":[{"object":"Codeunit 81","type":"Codeunit","object_id":80}]}"#).unwrap();
        assert!(run_native(&source,&catalog,&temp.join("result"),1).is_err());
        let _=fs::remove_dir_all(&temp);
    }
}

fn max_depth_for_trace()->usize{
    std::env::var("NAV_NATIVE_TRACE_MAX_DEPTH").ok().and_then(|s|s.parse().ok()).unwrap_or(2)
}
fn max_nodes_for_trace()->usize{
    std::env::var("NAV_NATIVE_TRACE_MAX_NODES").ok().and_then(|s|s.parse().ok()).unwrap_or(500)
}
