//! Standalone NAV object/procedure catalog, independent from Python/PyO3.
//! This crate deliberately implements only the first migration boundary.
//! It is NOT a drop-in replacement for the existing nav-intel tracing engine.

pub mod bindings;
pub mod call_effects;
pub mod call_sites;
pub mod call_recovery;
pub mod conditions;
pub mod graph;
pub mod hardened;
pub mod scanner;
pub mod record_semantics;
pub mod scoped_record_analysis;
pub mod condition_ast;
pub mod procedure_scopes;
pub mod cross_object;
pub mod cross_object_effects;
pub mod procedure_body;
pub mod semantic_lineage;
pub mod control_flow;
pub mod canonical_trace;
pub mod canonical_index;
pub mod canonical_output;
pub mod canonical_cache;
pub mod canonical_condition_publisher;
pub mod canonical_parser;
pub mod canonical_source;
pub mod canonical_var_local;
pub mod canonical_cfg;
pub mod canonical_direct_binding;
pub mod canonical_assignment;
pub mod canonical_table;
pub mod canonical_filter;
pub mod canonical_filter_local;
pub mod canonical_filter_workload;
pub mod canonical_condition;
pub mod canonical_semantic;
pub mod canonical_record_lookup;
pub mod canonical_filter_values;
pub mod canonical_branch_effects;
pub mod canonical_procedures;
pub mod path_filters;
pub mod local_invocations;
pub mod bare_calls;

use regex::Regex;
use serde::{Deserialize, Serialize};
use sha2::{Digest, Sha256};
use std::collections::BTreeMap;
use std::fs;
use std::io::Read;
use std::path::Path;

#[derive(Clone, Debug, PartialEq, Eq, Serialize, Deserialize)]
pub struct Procedure {
    pub name: String,
    pub local: bool,
}

#[derive(Clone, Debug, PartialEq, Eq, Serialize, Deserialize)]
pub struct NavObject {
    pub object_type: String,
    pub object_id: u32,
    pub object_name: String,
    pub source_member: String,
    pub source_sha256: String,
    pub procedures: Vec<Procedure>,
}

#[derive(Clone, Debug, PartialEq, Eq, Serialize, Deserialize)]
pub struct Inventory {
    pub schema_version: u32,
    pub engine: String,
    pub objects: Vec<NavObject>,
}

pub fn hash(data: &[u8]) -> String {
    format!("{:x}", Sha256::digest(data))
}

pub fn split_source(text: &str, member: &str) -> Result<Vec<NavObject>, String> {
    let normalized = text.replace("\r\n", "\n").replace('\r', "\n");
    let header = Regex::new(r"(?mi)^OBJECT\s+(Table|Page|Codeunit|Report|XMLport|MenuSuite|Form|Dataport|Query)\s+(\d+)\s+(.+?)\s*$")
        .map_err(|e| e.to_string())?;
    let procedure = Regex::new(r#"(?mi)^\s*(?:(LOCAL)\s+)?PROCEDURE\s+("(?:[^"]|"")+"|[A-Za-z_@][\w.]*)\s*(?:@\d+)?\s*\("#)
        .map_err(|e| e.to_string())?;
    let headers: Vec<_> = header.captures_iter(&normalized)
        .filter_map(|m| m.get(0).map(|whole| (m, whole.start())))
        .collect();
    let mut found = Vec::with_capacity(headers.len());
    for (idx, (capture, offset)) in headers.iter().enumerate() {
        let stop = headers.get(idx + 1).map_or(normalized.len(), |(_, pos)| *pos);
        let block = &normalized[*offset..stop];
        let name = capture.get(3).ok_or("object name missing")?.as_str().trim().to_string();
        let id: u32 = capture.get(2).ok_or("object ID missing")?.as_str().parse()
            .map_err(|e| format!("Invalid object ID: {e}"))?;
        let procedures = procedure.captures_iter(block).filter_map(|m| {
            let name = m.get(2)?.as_str().trim_matches('"').replace("\"\"", "\"");
            Some(Procedure { name, local: m.get(1).is_some() })
        }).collect();
        let object_type = capture.get(1).ok_or("object type missing")?.as_str();
        // Python parse_nav_text uses str.title(), including XMLport -> Xmlport.
        let mut chars = object_type.chars();
        let title = match chars.next() {
            Some(first) => first.to_uppercase().collect::<String>() + &chars.as_str().to_lowercase(),
            None => String::new(),
        };
        found.push(NavObject {
            object_type: title,
            object_id: id,
            object_name: name,
            source_member: member.to_string(),
            source_sha256: hash(block.as_bytes()),
            procedures,
        });
    }
    Ok(found)
}

pub fn catalog_path(path: &Path) -> Result<Inventory, String> {
    let mut objects = Vec::new();
    if path.is_dir() {
        let mut files = Vec::new();
        collect_txt(path, &mut files)?;
        files.sort();
        for filename in files {
            let bytes = fs::read(&filename).map_err(|e| e.to_string())?;
            let text = String::from_utf8_lossy(bytes.strip_prefix(&[0xef,0xbb,0xbf]).unwrap_or(&bytes));
            objects.extend(split_source(&text, &filename.to_string_lossy())?);
        }
    } else if path.extension().is_some_and(|ext| ext.eq_ignore_ascii_case("zip")) {
        let file = fs::File::open(path).map_err(|e| e.to_string())?;
        let mut archive = zip::ZipArchive::new(file).map_err(|e| e.to_string())?;
        let mut names = (0..archive.len()).filter_map(|index| {
            archive.by_index(index).ok().map(|member| member.name().to_owned())
        }).filter(|name| name.to_ascii_lowercase().ends_with(".txt")).collect::<Vec<_>>();
        names.sort();
        for name in names {
            let mut reader = archive.by_name(&name).map_err(|e| e.to_string())?;
            let mut bytes = Vec::new();
            reader.read_to_end(&mut bytes).map_err(|e| e.to_string())?;
            let text = String::from_utf8_lossy(bytes.strip_prefix(&[0xef,0xbb,0xbf]).unwrap_or(&bytes));
            objects.extend(split_source(&text, &name)?);
        }
    } else {
        let bytes = fs::read(path).map_err(|e| e.to_string())?;
        let text = String::from_utf8_lossy(bytes.strip_prefix(&[0xef,0xbb,0xbf]).unwrap_or(&bytes));
        objects.extend(split_source(&text, &path.to_string_lossy())?);
    }
    Ok(Inventory { schema_version: 1, engine: "nav-intel-rs/source-catalog".to_string(), objects })
}

fn collect_txt(dir: &Path, result: &mut Vec<std::path::PathBuf>) -> Result<(), String> {
    for entry in fs::read_dir(dir).map_err(|e| e.to_string())? {
        let entry = entry.map_err(|e| e.to_string())?;
        let p = entry.path();
        if p.is_dir() {
            collect_txt(&p, result)?;
        } else if p.extension().is_some_and(|ext| ext.eq_ignore_ascii_case("txt")) {
            result.push(p);
        }
    }
    Ok(())
}

pub fn summarize(inventory: &Inventory) -> BTreeMap<String, usize> {
    let mut counts = BTreeMap::new();
    for item in &inventory.objects {
        *counts.entry(item.object_type.clone()).or_insert(0) += 1;
    }
    counts
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn source_splitting_and_procedure_names() {
        let content = "OBJECT Codeunit 80 Sales-Post\r\n  CODE\r\n  {\r\n    PROCEDURE Post@1();\r\n    LOCAL PROCEDURE \"Quoted Name\"@2();\r\n  }\r\nOBJECT Table 18 Customer\r\n  FIELDS\r\n  { }";
        let result = split_source(content, "test.txt").unwrap();
        assert_eq!(result.len(), 2);
        assert_eq!(result[0].object_name, "Sales-Post");
        assert_eq!(result[0].procedures.len(), 2);
        assert_eq!(result[0].procedures[1].name, "Quoted Name");
        assert!(result[0].procedures[1].local);
        assert_eq!(result[1].object_type, "Table");
    }

    #[test]
    fn empty_and_non_nav_text_is_empty() {
        assert!(split_source("garbage\nother lines", "unknown").unwrap().is_empty());
    }
}

pub mod canonical_business_flow;

pub mod canonical_interprocedural;

pub mod canonical_interprocedural_filter;
