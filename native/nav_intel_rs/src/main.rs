use nav_intel_rs::scanner::{object_block, scan_receiver_calls, ScanReport};
use nav_intel_rs::graph::{load_call_adjacency, traverse};
use std::{env, fs, path::PathBuf, process::ExitCode};

fn main() -> ExitCode {
    let args: Vec<String> = env::args().collect();
    if args.len()==6 && args[1]=="publish-condition-cache" && args[4]=="--output" {
        return match nav_intel_rs::canonical_condition_publisher::run(
            std::path::Path::new(&args[2]),std::path::Path::new(&args[3]),
            std::path::Path::new(&args[5])){
            Ok(count)=>{eprintln!("RUST_NATIVE_CONDITION_CACHE entries={count} canonical_candidate=false");ExitCode::SUCCESS},
            Err(e)=>{eprintln!("Rust condition_cache publication refused: {e}");ExitCode::FAILURE}
        };
    }
    if args.len()==6 && args[1]=="attach-verified-condition-cache" && args[4]=="--output" {
        return match nav_intel_rs::canonical_output::attach_verified_condition_cache(
            std::path::Path::new(&args[5]),"Codeunit 80",
            std::path::Path::new(&args[2]),std::path::Path::new(&args[3])){
            Ok(())=>{eprintln!("RUST_NATIVE_CONDITION_CACHE_PREVIEW domain=verified_998 checkpoint_canonical=false");ExitCode::SUCCESS},
            Err(e)=>{eprintln!("Rust preview attachment refused: {e}");ExitCode::FAILURE}
        };
    }
    // Materialize a NONCANONICAL preview from an independently verified Rust
    // traversal artifact. Never recompute condition analysis here.
    if args.len()==6 && args[1]=="materialize-graph-preview" && args[4]=="--output" {
        let result=(||->Result<(),String>{
            let raw=fs::read(&args[2]).map_err(|e|e.to_string())?;
            let graph:serde_json::Value=serde_json::from_slice(&raw).map_err(|e|e.to_string())?;
            if graph["schema_version"]!=1 || graph["mode"]!="graph-only" ||
                graph["start"]!="Codeunit 80" || graph["canonical_equivalent"]!=false ||
                graph["requested_max_depth"]!=5 || graph["node_budget"]!=1000 {
                return Err("Pinned Rust traversal identity or policy differs".into());
            }
            let trace:nav_intel_rs::canonical_index::Traversal=
                serde_json::from_value(graph["trace"].clone()).map_err(|e|e.to_string())?;
            if trace.depths.len()!=1000 || trace.call_edges.len()!=1628 {
                return Err("Rust traversal coverage differs from pinned Codeunit80".into());
            }
            nav_intel_rs::canonical_output::write_preview(
                std::path::Path::new(&args[5]),"Codeunit 80",&trace,5,1000,
                Some(&args[3]))?;
            Ok(())
        })();
        return match result {
            Ok(())=>{eprintln!("Materialized pinned graph-only Rust preview; canonical=false");ExitCode::SUCCESS},
            Err(e)=>{eprintln!("Graph preview refused: {e}");ExitCode::FAILURE}
        };
    }
    if args.len()==6 && args[1]=="attach-verified-local-cache" && args[4]=="--output" {
        return match nav_intel_rs::canonical_output::attach_verified_local_cache(
            std::path::Path::new(&args[5]),"Codeunit 80",
            std::path::Path::new(&args[2]),std::path::Path::new(&args[3])) {
            Ok(())=>{eprintln!("RUST_NATIVE_LOCAL_CACHE_PREVIEW entries=3104 checkpoint_canonical=false");ExitCode::SUCCESS},
            Err(e)=>{eprintln!("Rust local cache attachment refused: {e}");ExitCode::FAILURE}
        };
    }
    // Reuse SHA-sealed Rust upstream phase to project *source-backed*
    // procedure evidence. No condition/CALL/filter analysis is executed.
    if args.len()==6 && args[1]=="attach-source-procedures" && args[4]=="--output" {
        let result=(||->Result<usize,String>{
            let bytes=fs::read(&args[2]).map_err(|e|e.to_string())?;
            let phase:serde_json::Value=serde_json::from_slice(&bytes)
                .map_err(|e|e.to_string())?;
            let receipt:serde_json::Value=serde_json::from_slice(
                &fs::read(&args[3]).map_err(|e|e.to_string())?)
                .map_err(|e|e.to_string())?;
            let identity="e173e585fa60975a291ade70471ef998f1285b013040352ae9537ac15ed9c321";
            if phase["schema_version"]!=1 || phase["candidate"]!="Codeunit 80" ||
                phase["semantic_fingerprint"]!=identity ||
                phase["canonical_equivalent"]!=false ||
                receipt["schema_version"]!=1 ||
                receipt["canonical_equivalent"]!=false ||
                receipt["phase_key"]!=phase["phase_key"] ||
                receipt["data_sha256"]!=nav_intel_rs::hash(&bytes) {
                return Err("Rust source phase identity/receipt SHA256 mismatch".into());
            }
            let evidence:nav_intel_rs::canonical_procedures::ProcedureEvidenceReport=
                serde_json::from_value(phase["procedures"].clone())
                .map_err(|e|e.to_string())?;
            if evidence.candidate!="Codeunit 80" || evidence.canonical_equivalent ||
                evidence.procedures.len()!=998 {
                return Err("Pinned 998 Rust procedure evidence entries unavailable".into());
            }
            let count=evidence.procedures.iter().filter(|row|
                row.source_public.is_some() &&
                row.source_line_start.is_some() &&
                row.source_line_end.is_some() &&
                row.source_local.is_some()).count();
            nav_intel_rs::canonical_output::attach_source_procedure_preview(
                std::path::Path::new(&args[5]),"Codeunit 80",&evidence)?;
            Ok(count)
        })();
        return match result{
            Ok(count)=>{eprintln!("RUST_SOURCE_PROCEDURES_PREVIEW backed_rows={count}/998 canonical=false");ExitCode::SUCCESS},
            Err(e)=>{eprintln!("Rust source procedure preview refused: {e}");ExitCode::FAILURE}
        };
    }
    // Attach actual source-resolved Table context and pinned SQLite usage from
    // sealed Rust upstream phase; never rerun analysis or copy Python values.
    if args.len()==6 && args[1]=="attach-saved-table-context" && args[4]=="--output" {
        let result=(||->Result<(),String>{
            let bytes=fs::read(&args[2]).map_err(|e|e.to_string())?;
            let phase:serde_json::Value=serde_json::from_slice(&bytes)
                .map_err(|e|e.to_string())?;
            let receipt:serde_json::Value=serde_json::from_slice(
                &fs::read(&args[3]).map_err(|e|e.to_string())?)
                .map_err(|e|e.to_string())?;
            if phase["schema_version"]!=1 || phase["candidate"]!="Codeunit 80" ||
                phase["semantic_fingerprint"]!="e173e585fa60975a291ade70471ef998f1285b013040352ae9537ac15ed9c321" ||
                phase["canonical_equivalent"]!=false ||
                receipt["schema_version"]!=1 || receipt["phase_key"]!=phase["phase_key"] ||
                receipt["data_sha256"]!=nav_intel_rs::hash(&bytes) ||
                receipt["canonical_equivalent"]!=false {
                return Err("Saved Table phase checksum/identity mismatch".into());
            }
            let context=&phase["procedures"]["table_context_evidence"];
            if !context.is_object(){return Err("Source Table evidence absent in upstream phase".into());}
            nav_intel_rs::canonical_output::attach_table_usage_preview(
                std::path::Path::new(&args[5]),"Codeunit 80",context)
        })();
        return match result{
            Ok(())=>{eprintln!("RUST_TABLE_CONTEXT_PREVIEW source_derived=true canonical=false");ExitCode::SUCCESS},
            Err(e)=>{eprintln!("Rust Table context attachment refused: {e}");ExitCode::FAILURE}
        };
    }
    // Project already verified native 998 condition results into each source
    // procedure, preserving the accepted 3104-entry local cache unchanged.
    if args.len()==4 && args[1]=="attach-verified-condition-results" && args[2]=="--output" {
        return match nav_intel_rs::canonical_output::attach_verified_condition_results(
            std::path::Path::new(&args[3]),"Codeunit 80"){
            Ok(count)=>{eprintln!("RUST_VERIFIED_CONDITION_RESULTS projected={count}/998 canonical=false");ExitCode::SUCCESS},
            Err(e)=>{eprintln!("Rust object condition projection refused: {e}");ExitCode::FAILURE}
        };
    }
    // Attach source-backed graph origin and graph_line (no graph traversal).
    if args.len()==6 && args[1]=="attach-pinned-graph-origins" &&
        args[4]=="--output" && args[2]=="Codeunit 80" {
        return match nav_intel_rs::canonical_output::attach_pinned_graph_origins(
            std::path::Path::new(&args[5]),"Codeunit 80",std::path::Path::new(&args[3])){
            Ok(n)=>{eprintln!("RUST_GRAPH_ORIGINS source=sqlite transitions={n} canonical=false");ExitCode::SUCCESS},
            Err(e)=>{eprintln!("Rust graph origin attachment refused: {e}");ExitCode::FAILURE}
        };
    }
    // Project business flow and process summary entirely from verified native
    // per-procedure condition analysis + pinned SQLite graph origins.
    if args.len()==4 && args[1]=="attach-native-business-flow" && args[2]=="--output" {
        return match nav_intel_rs::canonical_output::attach_business_flow_summary(
            std::path::Path::new(&args[3]),"Codeunit 80"){
            Ok(n)=>{eprintln!("RUST_BUSINESS_FLOW projected={n}/998 canonical=false");ExitCode::SUCCESS},
            Err(e)=>{eprintln!("Rust business flow projection refused: {e}");ExitCode::FAILURE}
        };
    }
    // Reuse the exact source-backed prior output and fix ONLY business flow
    // ordering. All input SHA256 checks happen in the native preview writer.
    if args.len()==4 && args[1]=="reorder-reused-business-flow" &&
        args[2]=="--output" {
        return match nav_intel_rs::canonical_output::reorder_reused_business_flow(
            std::path::Path::new(&args[3]),"Codeunit 80"){
            Ok(n)=>{eprintln!("RUST_REUSED_FLOW_ORDER count={n} canonical=false");ExitCode::SUCCESS},
            Err(e)=>{eprintln!("Rust reused-flow reorder refused: {e}");ExitCode::FAILURE}
        };
    }
    // Restore ONLY the missing Table dependency list from sealed Rust source
    // metadata, without redoing any previously accepted Table analysis.
    if args.len()==6 && args[1]=="attach-saved-table-dependencies" && args[4]=="--output" {
        let result=(||->Result<usize,String>{
            let bytes=fs::read(&args[2]).map_err(|e|e.to_string())?;
            let phase:serde_json::Value=serde_json::from_slice(&bytes)
                .map_err(|e|e.to_string())?;
            let receipt:serde_json::Value=serde_json::from_slice(
                &fs::read(&args[3]).map_err(|e|e.to_string())?)
                .map_err(|e|e.to_string())?;
            if phase["schema_version"]!=1 || phase["candidate"]!="Codeunit 80" ||
               phase["semantic_fingerprint"]!="e173e585fa60975a291ade70471ef998f1285b013040352ae9537ac15ed9c321" ||
               phase["canonical_equivalent"]!=false || receipt["schema_version"]!=1 ||
               receipt["phase_key"]!=phase["phase_key"] ||
               receipt["data_sha256"]!=nav_intel_rs::hash(&bytes) ||
               receipt["canonical_equivalent"]!=false {
                return Err("Unverified upstream source Table phase".into());
            }
            nav_intel_rs::canonical_output::attach_saved_table_dependencies(
                std::path::Path::new(&args[5]),"Codeunit 80",
                &phase["procedures"]["table_context_evidence"])
        })();
        return match result{
            Ok(n)=>{eprintln!("RUST_REUSED_TABLE_DEPENDENCIES count={n} canonical=false");ExitCode::SUCCESS},
            Err(e)=>{eprintln!("Rust Table dependency attachment refused: {e}");ExitCode::FAILURE}
        };
    }
    // Reuse only native CALL/filter effect aggregates sealed in the Rust upstream
    // phase. Confirm source fingerprint, phase receipt and all 998 condition
    // effect counts; never substitute an aggregate for a per-edge analysis.
    if args.len()==6 && args[1]=="attach-saved-interprocedural-maps" &&
       args[4]=="--output" {
        let result=(||->Result<(usize,usize),String>{
            let bytes=fs::read(&args[2]).map_err(|e|e.to_string())?;
            let phase:serde_json::Value=serde_json::from_slice(&bytes)
                .map_err(|e|e.to_string())?;
            let receipt:serde_json::Value=serde_json::from_slice(
                &fs::read(&args[3]).map_err(|e|e.to_string())?)
                .map_err(|e|e.to_string())?;
            if phase["schema_version"]!=1 ||
               phase["candidate"]!="Codeunit 80" ||
               phase["semantic_fingerprint"]!="e173e585fa60975a291ade70471ef998f1285b013040352ae9537ac15ed9c321" ||
               phase["canonical_equivalent"]!=false ||
               receipt["schema_version"]!=1 ||
               receipt["canonical_equivalent"]!=false ||
               receipt["phase_key"]!=phase["phase_key"] ||
               receipt["data_sha256"]!=nav_intel_rs::hash(&bytes) {
                return Err("Native interprocedural upstream SHA/fingerprint mismatch".into());
            }
            nav_intel_rs::canonical_output::attach_saved_interprocedural_maps(
                std::path::Path::new(&args[5]),"Codeunit 80",&phase)
        })();
        return match result {
            Ok((calls,filters))=>{
                eprintln!("RUST_SAVED_INTERPROCEDURAL_EFFECTS calls={calls} filters={filters} edge_exact=false");
                ExitCode::SUCCESS
            },
            Err(e)=>{
                eprintln!("Native saved interprocedural effects refused: {e}");
                ExitCode::FAILURE
            }
        };
    }
    // Graph-only Codeunit 80 acceptance path. This deliberately bypasses
    // hardened-native dependency expansion, CFG/lineage, provenance and caches.
    // Standalone filter-local memoization: no hardened-native candidate run.
    if (args.len()==12 || (args.len()==14 && args[1]=="canonical-condition-only"
            && args[12]=="--reuse-filter-dir")) &&
        (args[1]=="canonical-filter-local-only" ||
        args[1]=="canonical-condition-only") &&
        args[6]=="--max-depth" && args[8]=="--max-nodes" &&
        args[10]=="--output" {
        let result=(||->Result<(usize,usize),String>{
            let max_depth=args[7].parse::<usize>().map_err(|e|e.to_string())?;
            let max_nodes=args[9].parse::<usize>().map_err(|e|e.to_string())?;
            let graph_sha=std::env::var("NAV_NATIVE_DEPGRAPH_SHA256")
                .map_err(|_|"Pinned dependency graph SHA256 required")?;
            let expected_source=std::env::var("NAV_NATIVE_COMPANY_SOURCE_SHA256")
                .map_err(|_|"Pinned company source ZIP SHA256 required")?;
            let company=PathBuf::from(&args[2]);
            let original=PathBuf::from(&args[3]);
            let actual_source=nav_intel_rs::hash(&fs::read(&company)
                .map_err(|e|e.to_string())?);
            if !actual_source.eq_ignore_ascii_case(&expected_source){
                return Err("Company source ZIP SHA256 differs from pinned manifest".into());
            }
            let result=if args[1]=="canonical-condition-only"{
                nav_intel_rs::canonical_filter_workload::run_conditions(
                    &company,&original,&PathBuf::from(&args[4]),&graph_sha,
                    &args[5],max_depth,max_nodes,&PathBuf::from(&args[11]),
                    if args.len()==14{Some(std::path::Path::new(&args[13]))}else{None})?
            }else{
                nav_intel_rs::canonical_filter_workload::run(
                    &company,&original,&PathBuf::from(&args[4]),&graph_sha,
                    &args[5],max_depth,max_nodes,&PathBuf::from(&args[11]))?
            };
            let procedures=result["analyzed_procedures"].as_u64().unwrap_or(0) as usize;
            let tables=result["table_metadata_count"].as_u64().unwrap_or(0) as usize;
            Ok((procedures,tables))
        })();
        return match result{
            Ok((procedures,tables))=>{
                eprintln!("Rust standalone filter_local: {procedures} analyzed procedures, {tables} tables; complete canonical parity NOT established");
                ExitCode::SUCCESS
            },
            Err(error)=>{
                eprintln!("Rust standalone filter_local failed closed: {error}");
                ExitCode::FAILURE
            },
        };
    }
    if args.len()==11 && args[1]=="canonical-graph-only" &&
        args[5]=="--max-depth" && args[7]=="--max-nodes" && args[9]=="--output" {
        let result=(||->Result<(usize,usize,usize),String>{
            let root=&args[4];
            let max_depth=args[6].parse::<usize>().map_err(|e|format!("Invalid depth: {e}"))?;
            let max_nodes=args[8].parse::<usize>().map_err(|e|format!("Invalid node budget: {e}"))?;
            if max_depth>32||max_nodes==0||max_nodes>10_000 {
                return Err("Graph-only traversal policy exceeds safe limits".into());
            }
            let source=PathBuf::from(&args[2]);
            let baseline=PathBuf::from(&args[3]);
            let index=nav_intel_rs::canonical_index::build_with_baseline(&source,Some(&baseline))?;
            let trace=nav_intel_rs::canonical_index::traverse(&index,root,max_depth,max_nodes)?;
            let output=PathBuf::from(&args[10]);
            if let Some(parent)=output.parent(){
                fs::create_dir_all(parent).map_err(|e|e.to_string())?;
            }
            let result=serde_json::json!({
                "schema_version":1,
                "mode":"graph-only",
                "canonical_equivalent":false,
                "start":root,
                "requested_max_depth":max_depth,
                "node_budget":max_nodes,
                "source_object_count":index.source_object_count,
                "trace":trace,
            });
            let encoded=serde_json::to_vec(&result).map_err(|e|e.to_string())?;
            fs::write(&output,encoded).map_err(|e|e.to_string())?;
            Ok((index.source_object_count,trace.depths.len(),trace.call_edges.len()))
        })();
        return match result {
            Ok((objects,nodes,edges))=>{
                eprintln!("Graph-only: {objects} indexed objects, {nodes} visited nodes, {edges} edges; NOT complete canonical acceptance");
                ExitCode::SUCCESS
            },
            Err(e)=>{eprintln!("Graph-only verification input failed: {e}");ExitCode::FAILURE},
        };
    }
    if args.len()==5 && args[1]=="analyze-record-filter" && args[3]=="--output" {
        let output=(||->Result<Vec<u8>,String>{
            let raw=fs::read(&args[2]).map_err(|e|e.to_string())?;
            let input:serde_json::Value=serde_json::from_slice(&raw).map_err(|e|e.to_string())?;
            let file=input["source_file"].as_str().ok_or("Missing filter source path")?;
            let tree=nav_intel_rs::canonical_cfg::analyze(
                input["source"].as_str().ok_or("Missing C/AL source")?,
                input["object_type"].as_str(),
                input["object_id"].as_u64().and_then(|v|u32::try_from(v).ok()),
                input["object_name"].as_str(),input["procedure"].as_str(),
                file,input["line_offset"].as_u64().unwrap_or(0) as usize)?;
            let filters=nav_intel_rs::canonical_filter::analyze(
                &tree["nodes"],&input["variables"],&input["tables"],file,
                input.get("filter_effects").unwrap_or(&serde_json::Value::Null),
                input["max_path_states"].as_u64().unwrap_or(128) as usize)?;
            serde_json::to_vec(&serde_json::json!({"tree":tree,"filters":filters}))
                .map_err(|e|e.to_string())
        })();
        return match output.and_then(|bytes|fs::write(&args[4],bytes).map_err(|e|e.to_string())){
            Ok(())=>ExitCode::SUCCESS,
            Err(error)=>{eprintln!("Native Record filter: {error}");ExitCode::FAILURE}
        };
    }
    if args.len()==5 && args[1]=="parse-table-metadata" && args[3]=="--output" {
        let output=(||->Result<Vec<u8>,String>{
            let data=fs::read(&args[2]).map_err(|e|e.to_string())?;
            let value:serde_json::Value=serde_json::from_slice(&data).map_err(|e|e.to_string())?;
            let source=value["source"].as_str().ok_or("Missing Table source")?;
            let path=value["source_file"].as_str().ok_or("Missing Table provenance")?;
            let result=nav_intel_rs::canonical_table::parse_table_metadata(source,path)?;
            serde_json::to_vec(&result).map_err(|e|e.to_string())
        })();
        return match output.and_then(|bytes|fs::write(&args[4],bytes).map_err(|e|e.to_string())){
            Ok(())=>ExitCode::SUCCESS,
            Err(error)=>{eprintln!("Native Table metadata: {error}");ExitCode::FAILURE}
        };
    }
    if args.len()==5 && args[1]=="analyze-assignment-flow" && args[3]=="--output" {
        let result=(||->Result<serde_json::Value,String>{
            let bytes=fs::read(&args[2]).map_err(|e|e.to_string())?;
            let input:serde_json::Value=serde_json::from_slice(&bytes).map_err(|e|e.to_string())?;
            let source=input["source"].as_str().ok_or("Missing source")?;
            let path=input["source_file"].as_str().unwrap_or("<memory>");
            let offset=input["line_offset"].as_u64().unwrap_or(0) as usize;
            let mut tree=nav_intel_rs::canonical_cfg::analyze(source,
                input["object_type"].as_str(),
                input["object_id"].as_u64().and_then(|v|u32::try_from(v).ok()),
                input["object_name"].as_str(),input["procedure"].as_str(),path,offset)?;
            let effects=input.get("call_effects").cloned()
                .unwrap_or_else(||serde_json::json!({}));
            let flow=nav_intel_rs::canonical_assignment::analyze(
                &mut tree["nodes"],path,&effects,
                input["max_path_states"].as_u64().unwrap_or(128) as usize)?;
            Ok(serde_json::json!({"tree":tree,"flow":flow}))
        })();
        return match result.and_then(|value|serde_json::to_vec(&value)
            .map_err(|e|e.to_string()))
            .and_then(|bytes|fs::write(&args[4],bytes).map_err(|e|e.to_string())){
            Ok(())=>ExitCode::SUCCESS,
            Err(error)=>{eprintln!("Native assignment flow: {error}");ExitCode::FAILURE}
        };
    }
    if args.len()==5 && args[1]=="analyze-direct-binding" && args[3]=="--output" {
        let input=match fs::read(&args[2]).map_err(|e|e.to_string())
            .and_then(|raw|serde_json::from_slice::<serde_json::Value>(&raw)
                .map_err(|e|e.to_string())){
            Ok(data)=>data,
            Err(error)=>{eprintln!("Binding input: {error}");return ExitCode::FAILURE;}
        };
        let required=|name:&str|input.get(name).and_then(|v|v.as_str())
            .ok_or_else(||format!("Missing CALL binding {name}"));
        let output=(||->Result<Vec<u8>,String>{
            let result=nav_intel_rs::canonical_direct_binding::analyze(
                required("caller_source")?,required("callee_source")?,
                required("callee_procedure")?,required("caller_file")?,
                required("callee_file")?)?;
            serde_json::to_vec(&result).map_err(|e|e.to_string())
        })();
        return match output.and_then(|bytes|fs::write(&args[4],bytes).map_err(|e|e.to_string())){
            Ok(())=>ExitCode::SUCCESS,
            Err(error)=>{eprintln!("Direct CALL binding: {error}");ExitCode::FAILURE}
        };
    }
    if args.len()==5 && args[1]=="analyze-nav-cfg" && args[3]=="--output" {
        let input=match fs::read(&args[2]).map_err(|e|e.to_string())
            .and_then(|raw|serde_json::from_slice::<serde_json::Value>(&raw)
                .map_err(|e|e.to_string())){
            Ok(data)=>data,
            Err(error)=>{eprintln!("Native CFG input: {error}");return ExitCode::FAILURE;}
        };
        let source=match input["source"].as_str(){
            Some(src)=>src,None=>{eprintln!("Missing C/AL source");return ExitCode::FAILURE;}
        };
        let result=nav_intel_rs::canonical_cfg::analyze(source,
            input["object_type"].as_str(),
            input["object_id"].as_u64().and_then(|id|u32::try_from(id).ok()),
            input["object_name"].as_str(),input["procedure"].as_str(),
            input["source_file"].as_str().unwrap_or("<memory>"),
            input["line_offset"].as_u64().unwrap_or(0) as usize);
        return match result.and_then(|value|serde_json::to_vec(&value)
            .map_err(|e|e.to_string()))
            .and_then(|bytes|fs::write(&args[4],bytes).map_err(|e|e.to_string())){
            Ok(())=>ExitCode::SUCCESS,
            Err(error)=>{eprintln!("Native CFG: {error}");ExitCode::FAILURE}
        };
    }
    if args.len()==5 && args[1]=="python-json-value" && args[3]=="--output" {
        let input=PathBuf::from(&args[2]);
        let output=PathBuf::from(&args[4]);
        let serialized=fs::read(&input).map_err(|e|e.to_string())
            .and_then(|bytes|serde_json::from_slice::<serde_json::Value>(&bytes)
                .map_err(|e|e.to_string()))
            .and_then(|value|nav_intel_rs::canonical_cache::python_json(&value));
        return match serialized.and_then(|text|
            fs::write(&output,text.as_bytes()).map_err(|e|e.to_string())){
            Ok(())=>ExitCode::SUCCESS,
            Err(error)=>{eprintln!("Python-equivalent JSON serialization failed: {error}");ExitCode::FAILURE}
        };
    }
    if args.len()==6 && args[1]=="parse-nav-source" && args[4]=="--output" {
        let source=PathBuf::from(&args[2]);
        let label=&args[3];
        let output=PathBuf::from(&args[5]);
        let value=match fs::read_to_string(&source).map_err(|e|e.to_string())
            .and_then(|text|nav_intel_rs::canonical_parser::parse_nav_text(&text,label)){
            Ok(parsed)=>parsed,
            Err(error)=>{eprintln!("Rust NAV parser: {error}");return ExitCode::FAILURE;}
        };
        if let Some(parent)=output.parent(){
            if let Err(e)=fs::create_dir_all(parent){
                eprintln!("Create parser output: {e}");return ExitCode::FAILURE;
            }
        }
        let data=match serde_json::to_vec(&value){
            Ok(data)=>data,
            Err(e)=>{eprintln!("Serialize parser output: {e}");return ExitCode::FAILURE;}
        };
        if let Err(e)=fs::write(output,data){
            eprintln!("Write parser output: {e}");return ExitCode::FAILURE;
        }
        return ExitCode::SUCCESS;
    }
    if args.len()==5 && args[1]=="verify-native" && args[3]=="--expect-candidates" {
        let expected=match args[4].parse::<usize>(){
            Ok(value) if value>0=>value,
            _=>return ExitCode::from(2)
        };
        return match nav_intel_rs::hardened::verify_native(&PathBuf::from(&args[2]),expected){
            Ok(manifest)=>{
                eprintln!("Native Rust SHA256 verification: {} candidate results, all digest-matched; canonical_equivalent={}",
                    manifest.candidate_count,manifest.canonical_equivalent);
                ExitCode::SUCCESS
            }
            Err(error)=>{eprintln!("Native verification failed: {error}");ExitCode::FAILURE}
        };
    }
    if args.len()==8 && args[1]=="hardened-native" && args[4]=="--expect-candidates" && args[6]=="--output" {
        let expected=match args[5].parse::<usize>(){
            Ok(value) if value>0=>value,
            _=>{eprintln!("Expected candidate count must be positive");return ExitCode::from(2);}
        };
        let source=PathBuf::from(&args[2]);
        let catalog=PathBuf::from(&args[3]);
        let output=PathBuf::from(&args[7]);
        return match nav_intel_rs::hardened::run_native(&source,&catalog,&output,expected){
            Ok(report)=>{
                eprintln!("Native Rust workload: {} candidates; {} receiver CALL sites; {} conditions; {} ms; canonical_equivalent={}",
                    report.candidate_count,report.receiver_calls,report.conditions_scanned,
                    report.elapsed_ms,report.canonical_equivalent);
                ExitCode::SUCCESS
            },
            Err(error)=>{eprintln!("Native Hardened run failed closed: {error}");ExitCode::FAILURE}
        }
    } else
    if args.len()==7 && args[1]=="scan-call-arguments" && args[5]=="--output" {
        let source=PathBuf::from(&args[2]);
        let object_type=&args[3];
        let object_id=match args[4].parse::<u32>() {Ok(v)=>v,Err(_)=>return ExitCode::from(2)};
        let output=PathBuf::from(&args[6]);
        let block=match object_block(&source,object_type,object_id){
            Ok(v)=>v,Err(e)=>{eprintln!("NAV source read: {e}");return ExitCode::FAILURE;}
        };
        let sites=match nav_intel_rs::call_sites::extract_call_sites(&block){
            Ok(v)=>v,Err(e)=>{eprintln!("CALL argument extraction: {e}");return ExitCode::FAILURE;}
        };
        if let Some(parent)=output.parent(){
            if let Err(e)=fs::create_dir_all(parent){eprintln!("Create output: {e}");return ExitCode::FAILURE;}
        }
        let bytes=match serde_json::to_vec(&sites){
            Ok(v)=>v,Err(e)=>{eprintln!("JSON encoding: {e}");return ExitCode::FAILURE;}
        };
        if let Err(e)=fs::write(&output,bytes){eprintln!("Write CALL report: {e}");return ExitCode::FAILURE;}
        eprintln!("Rust receiver CALL argument sites: {}",sites.len());
        return ExitCode::SUCCESS;
    }
    if args.len() == 9 && args[1] == "graph-call-reachability" && args[4] == "--max-depth" && args[6] == "--max-nodes" {
        let graph_path = PathBuf::from(&args[2]);
        let start = args[3].as_str();
        let depth = match args[5].parse::<usize>() { Ok(v)=>v, Err(_)=>return ExitCode::from(2) };
        let nodes = match args[7].parse::<usize>() { Ok(v)=>v, Err(_)=>return ExitCode::from(2) };
        let output = PathBuf::from(&args[8]);
        let graph = match load_call_adjacency(&graph_path) {
            Ok(v)=>v, Err(e)=>{eprintln!("Read-only graph error: {e}");return ExitCode::FAILURE;}
        };
        let result = match traverse(&graph, start, depth, nodes) {
            Ok(v)=>v, Err(e)=>{eprintln!("Traversal error: {e}");return ExitCode::FAILURE;}
        };
        if let Some(parent)=output.parent() {
            if let Err(e)=fs::create_dir_all(parent) {eprintln!("Create output: {e}");return ExitCode::FAILURE;}
        }
        let bytes=match serde_json::to_vec(&result) {
            Ok(v)=>v, Err(e)=>{eprintln!("JSON encoding: {e}");return ExitCode::FAILURE;}
        };
        if let Err(e)=fs::write(&output,bytes) {eprintln!("Write graph report: {e}");return ExitCode::FAILURE;}
        eprintln!("Rust CALL reachability: {} visited nodes",result.nodes.len());
        return ExitCode::SUCCESS;
    }
    if args.len() == 7 && args[1] == "scan-object" && args[5] == "--output" {
        let source=PathBuf::from(&args[2]);
        let object_type=&args[3];
        let object_id=match args[4].parse::<u32>() { Ok(v)=>v,Err(_)=>return ExitCode::from(2) };
        let output=PathBuf::from(&args[6]);
        let block=match object_block(&source,object_type,object_id) {
            Ok(v)=>v,Err(e)=>{eprintln!("NAV source read: {e}");return ExitCode::FAILURE;}
        };
        let report=ScanReport { object_type:object_type.clone(), object_id, calls:scan_receiver_calls(&block) };
        let bytes=match serde_json::to_vec(&report) {
            Ok(v)=>v,Err(e)=>{eprintln!("JSON encoding: {e}");return ExitCode::FAILURE;}
        };
        if let Some(parent)=output.parent() {
            if let Err(e)=fs::create_dir_all(parent) {eprintln!("Create output: {e}");return ExitCode::FAILURE;}
        }
        if let Err(e)=fs::write(&output,bytes) {eprintln!("Write scan report: {e}");return ExitCode::FAILURE;}
        eprintln!("Rust source receiver CALL sites: {}",report.calls.len());
        return ExitCode::SUCCESS;
    }
    if args.len() != 5 || args[1] != "catalog" || args[3] != "--output" {
        eprintln!("Usage: nav-intel-rs catalog SOURCE_TXT_DIR_OR_ZIP --output CATALOG_JSON");
        return ExitCode::from(2);
    }
    let source = PathBuf::from(&args[2]);
    let output = PathBuf::from(&args[4]);
    match nav_intel_rs::catalog_path(&source) {
        Ok(inventory) => {
            let content = match serde_json::to_vec(&inventory) {
                Ok(data) => data,
                Err(error) => { eprintln!("Serialization error: {error}"); return ExitCode::FAILURE; }
            };
            if let Some(parent) = output.parent() {
                if let Err(error) = fs::create_dir_all(parent) {
                    eprintln!("Cannot create output directory: {error}");
                    return ExitCode::FAILURE;
                }
            }
            if let Err(error) = fs::write(&output, content) {
                eprintln!("Cannot write {}: {error}", output.display());
                return ExitCode::FAILURE;
            }
            eprintln!("Rust source catalog: {} objects, types={:?}", inventory.objects.len(), nav_intel_rs::summarize(&inventory));
            ExitCode::SUCCESS
        }
        Err(error) => { eprintln!("Source catalog failed: {error}"); ExitCode::FAILURE }
    }
}
