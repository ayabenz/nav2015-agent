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
    let kind=match key.0.as_str(){
        "codeunit"=>"Codeunit","table"=>"Table","page"=>"Page","report"=>"Report",
        "xmlport"=>"XMLport","menusuite"=>"MenuSuite","query"=>"Query",
        "form"=>"Form","dataport"=>"Dataport",_=>"Unknown",
    };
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
/// Reconstruct only the reached source-object files under the exact Python
/// source snapshot layout. Every path is based on a previously byte-verified
/// immutable ZIP member and is checked after writing; existing cache entries
/// with a different digest fail closed. This does not claim a complete cache
/// manifest or whole-candidate canonical equivalence.
pub fn materialize_snapshot(index:&mut SourceIndex,root:&Path,
    blocks:&BTreeMap<ObjectKey,String>)->Result<(),String>{
    for (object_node,origin) in &mut index.origins{
        let (kind,id)=object_node.rsplit_once(' ')
            .ok_or("Invalid source object identity")?;
        let id=id.parse::<u32>().map_err(|e|e.to_string())?;
        let key=(kind.to_ascii_lowercase(),id);
        let raw=blocks.get(&key).ok_or("Source block absent from pinned ZIP")?;
        if crate::hash(raw.as_bytes())!=origin.raw_block_sha256{
            return Err(format!("Source digest differs for {object_node}"));
        }
        let safe_type=match kind{
            "Codeunit"|"Table"|"Page"|"Report"|"XMLport"|"Query"|
            "MenuSuite"|"Form"|"Dataport"=>kind,
            _=>return Err(format!("Unsafe snapshot object kind: {kind}")),
        };
        let basename=Path::new(&origin.source_label).file_name()
            .and_then(|s|s.to_str()).ok_or("Invalid source member filename")?;
        if basename=="."||basename==".."||!basename.to_ascii_lowercase().ends_with(".txt"){
            return Err("Unsafe source member basename".into());
        }
        let target=root.join("objects").join(safe_type).join(id.to_string()).join(basename);
        if let Some(parent)=target.parent(){
            fs::create_dir_all(parent).map_err(|e|e.to_string())?;
        }
        if target.exists(){
            let current=fs::read(&target).map_err(|e|e.to_string())?;
            if crate::hash(&current)!=origin.raw_block_sha256{
                return Err(format!("Existing source snapshot digest mismatch: {}",target.display()));
            }
        }else{
            use std::io::Write;
            let mut file=fs::OpenOptions::new().write(true).create_new(true)
                .open(&target).map_err(|e|e.to_string())?;
            file.write_all(raw.as_bytes()).map_err(|e|e.to_string())?;
        }
        let persisted=fs::read(&target).map_err(|e|e.to_string())?;
        if crate::hash(&persisted)!=origin.raw_block_sha256{
            return Err("Persisted snapshot source digest mismatch".into());
        }
        origin.source_path=target.canonicalize().map_err(|e|e.to_string())?
            .to_string_lossy().to_string();
        // Source catalog labels on a materialized file are the basename,
        // whereas ZIP mode labels the original member path.
        origin.source_label=basename.to_string();
        // Python snapshot stores each object as its own standalone TXT file.
        // Source coordinates therefore start at the object header (line 1),
        // even when the original ZIP member contained several objects.
        origin.object_line_offset=0;
    }
    Ok(())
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
    fn snapshot_path_follows_python_object_layout_and_preserves_digest(){
        let root=std::env::temp_dir().join(format!("nav-source-snapshot-{}",std::process::id()));
        let _=fs::remove_dir_all(&root);
        let zip_text=root.join("input.txt");
        fs::create_dir_all(&root).unwrap();
        let original="OBJECT Codeunit 80 Test\n  CODE\n  {\n  }";
        fs::write(&zip_text,original).unwrap();
        let blocks=BTreeMap::from([(("codeunit".into(),80),original.into())]);
        let mut index=resolve(&zip_text,&blocks).unwrap();
        materialize_snapshot(&mut index,&root.join("cache"),&blocks).unwrap();
        let origin=&index.origins["Codeunit 80"];
        assert!(origin.source_path.ends_with("objects/Codeunit/80/input.txt"));
        assert_eq!(fs::read(&origin.source_path).unwrap(),original.as_bytes());
        materialize_snapshot(&mut index,&root.join("cache"),&blocks).unwrap();
        fs::remove_dir_all(root).unwrap();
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
