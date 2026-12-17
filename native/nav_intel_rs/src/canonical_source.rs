//! Exact source paths for Python trace_call_graph source_parse cache keys.
//! An object name/ID alone is never sufficient to establish its source path.
use regex::Regex;
use serde::{Deserialize,Serialize};
use std::collections::{BTreeMap,BTreeSet};
use std::fs;
use std::io::Read;
use std::path::Path;
type ObjectKey=(String,u32);

#[derive(Debug,Clone,Serialize,Deserialize)]
pub struct SourceOrigin {
    pub source_path:String,
    pub source_label:String,
    pub object_line_offset:usize,
    pub raw_block_sha256:String,
    pub member_sha256:String,
}
#[derive(Debug,Clone,Serialize,Deserialize)]
pub struct SourceIndex {
    pub schema_version:u32,
    pub source_zip:String,
    pub origins:BTreeMap<String,SourceOrigin>,
    pub missing:Vec<String>,
    pub ambiguous:Vec<String>,
    pub canonical_equivalent:bool,
}
fn name(key:&ObjectKey)->String{
    let mut kind=key.0.clone();
    if let Some(first)=kind.get_mut(0..1){first.make_ascii_uppercase();}
    format!("{} {}",kind,key.1)
}
/// Resolve source provenance for concrete blocks already loaded by the
/// hardened engine. Multiple matching source exports are ambiguous until a
/// symbol-labelled source resolution policy selects one; never pick first.
pub fn resolve(source_zip:&Path,blocks:&BTreeMap<ObjectKey,String>)->Result<SourceIndex,String>{
    if !source_zip.is_file(){return Err("Provenance requires an existing immutable source file".into());}
    let headers=Regex::new(r"(?mi)^OBJECT\s+(Table|Page|Codeunit|Report|XMLport|MenuSuite|Form|Dataport|Query)\s+(\d+)\s+.+?$")
        .map_err(|e|e.to_string())?;
    let mut matches:BTreeMap<ObjectKey,Vec<SourceOrigin>>=BTreeMap::new();
    let mut read_text=|label:&str,raw:&[u8]|->Result<(),String>{
        let text=String::from_utf8_lossy(raw.strip_prefix(&[0xef,0xbb,0xbf]).unwrap_or(raw));
        let normalized=text.replace("\r\n","\n").replace('\r',"\n");
        let spans=headers.captures_iter(&normalized).filter_map(|cap|
            Some((cap.get(0)?.start(),cap.get(1)?.as_str().to_ascii_lowercase(),
                cap.get(2)?.as_str().parse::<u32>().ok()?))).collect::<Vec<_>>();
        for (index,(start,kind,id)) in spans.iter().enumerate(){
            let key=(kind.clone(),*id);
            let Some(expected)=blocks.get(&key) else{continue};
            let end=spans.get(index+1).map_or(normalized.len(),|next|next.0);
            let body=&normalized[*start..end];
            // Missing or diverging body must never share a parser-cache key.
            if body!=expected{continue;}
            let path=if source_zip.extension().is_some_and(|ext|ext.eq_ignore_ascii_case("zip")){
                format!("{}!{}",source_zip.display(),label)
            }else{source_zip.display().to_string()};
            matches.entry(key).or_default().push(SourceOrigin{
                source_path:path,
                source_label:label.to_string(),
                object_line_offset:normalized[..*start].bytes().filter(|b|*b==b'\n').count(),
                raw_block_sha256:crate::hash(body.as_bytes()),
                member_sha256:crate::hash(raw),
            });
        }
        Ok(())
    };
    if source_zip.extension().is_some_and(|ext|ext.eq_ignore_ascii_case("zip")){
        let mut archive=zip::ZipArchive::new(fs::File::open(source_zip).map_err(|e|e.to_string())?)
            .map_err(|e|e.to_string())?;
        let mut names=(0..archive.len()).filter_map(|i|
            archive.by_index(i).ok().map(|file|file.name().to_string()))
            .filter(|name|name.to_ascii_lowercase().ends_with(".txt"))
            .collect::<Vec<_>>();
        names.sort();
        for name in names{
            let mut raw=Vec::new();
            archive.by_name(&name).map_err(|e|e.to_string())?
                .read_to_end(&mut raw).map_err(|e|e.to_string())?;
            read_text(&name,&raw)?;
        }
    }else{
        let raw=fs::read(source_zip).map_err(|e|e.to_string())?;
        let label=source_zip.file_name().and_then(|n|n.to_str())
            .ok_or("Invalid source filename")?;
        read_text(label,&raw)?;
    }
    let mut origins=BTreeMap::new();
    let mut missing=Vec::new();
    let mut ambiguous=Vec::new();
    for key in blocks.keys(){
        match matches.remove(key).unwrap_or_default().as_slice(){
            []=>missing.push(name(key)),
            [origin]=>{origins.insert(name(key),origin.clone());},
            _=>ambiguous.push(name(key)),
        }
    }
    Ok(SourceIndex{
        schema_version:1,source_zip:source_zip.display().to_string(),
        origins,missing,ambiguous,canonical_equivalent:false,
    })
}
#[cfg(test)]
mod tests{
    use super::*;
    #[test]
    fn source_paths_are_exact_and_line_offsets_are_real(){
        let path=std::env::temp_dir().join(format!("nav-origin-{}.txt",std::process::id()));
        let original="OBJECT Codeunit 80 Test\n  CODE\n  {\n  }\nOBJECT Codeunit 81 Else\n  CODE\n  {\n  }";
        fs::write(&path,original).unwrap();
        let blocks=BTreeMap::from([
            (("codeunit".into(),80),"OBJECT Codeunit 80 Test\n  CODE\n  {\n  }\n".into()),
            (("codeunit".into(),81),"OBJECT Codeunit 81 Else\n  CODE\n  {\n  }".into())
        ]);
        let index=resolve(&path,&blocks).unwrap();
        assert!(index.missing.is_empty());
        assert!(index.ambiguous.is_empty());
        assert_eq!(index.origins["Codeunit 81"].object_line_offset,4);
        assert!(index.origins["Codeunit 80"].source_path.ends_with(".txt"));
        let _=fs::remove_file(path);
    }
    #[test]
    fn source_hash_mismatch_is_not_provenance(){
        let path=std::env::temp_dir().join(format!("nav-origin-missing-{}.txt",std::process::id()));
        fs::write(&path,"OBJECT Codeunit 80 Test\n").unwrap();
        let blocks=BTreeMap::from([(("codeunit".into(),80),"OBJECT Codeunit 80 Other\n".into())]);
        let index=resolve(&path,&blocks).unwrap();
        assert_eq!(index.missing,vec!["Codeunit 80"]);
        assert!(index.origins.is_empty());
        let _=fs::remove_file(path);
    }
}
