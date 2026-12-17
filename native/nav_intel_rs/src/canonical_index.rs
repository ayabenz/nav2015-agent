//! Global source-derived CALL adjacency for Rust Codeunit 80 parity.
//! Reproduces the canonical depgraph's lexical CALL index separately from
//! typed argument/VAR analysis. No Python process or prior result files.
use crate::bindings::procedure_signatures;
use regex::Regex;
use std::collections::{BTreeMap,BTreeSet,VecDeque};
use std::fs;
use std::io::Read;
use std::path::Path;
use serde::{Deserialize,Serialize};

type Key=(String,u32);
fn label(key:&Key)->String {
    let kind=match key.0.as_str(){"xmlport"=>"XMLport","menusuite"=>"MenuSuite",
        "codeunit"=>"Codeunit","table"=>"Table","report"=>"Report","page"=>"Page",
        "query"=>"Query",_=>"Unknown"};
    format!("{kind} {}",key.1)
}
#[derive(Debug,Clone,Serialize,Deserialize)]
pub struct Index {
    pub adjacency:BTreeMap<String,Vec<String>>,
    pub procedure_nodes:BTreeSet<String>,
    pub object_nodes:BTreeSet<String>,
    pub source_object_count:usize,
}
fn visit_objects(path:&Path,mut callback:impl FnMut(Key,&str)->Result<(),String>)->Result<(),String>{
    let headers=Regex::new(r"(?mi)^OBJECT\s+(Table|Page|Codeunit|Report|XMLport|MenuSuite|Form|Dataport|Query)\s+(\d+)\s+.+?$")
        .map_err(|e|e.to_string())?;
    let mut scan=|raw:&[u8]|->Result<(),String>{
        let input=String::from_utf8_lossy(raw.strip_prefix(&[0xef,0xbb,0xbf]).unwrap_or(raw));
        let input=input.replace("\r\n","\n").replace('\r',"\n");
        let positions=headers.captures_iter(&input).filter_map(|m|Some((
            m.get(0)?.start(),
            (m.get(1)?.as_str().to_ascii_lowercase(),m.get(2)?.as_str().parse::<u32>().ok()?),
        ))).collect::<Vec<_>>();
        for (i,(start,key)) in positions.iter().enumerate(){
            let end=positions.get(i+1).map_or(input.len(),|x|x.0);
            callback(key.clone(),&input[*start..end])?;
        }
        Ok(())
    };
    if path.extension().is_some_and(|ext|ext.eq_ignore_ascii_case("zip")){
        let f=fs::File::open(path).map_err(|e|e.to_string())?;
        let mut archive=zip::ZipArchive::new(f).map_err(|e|e.to_string())?;
        let mut names=(0..archive.len()).filter_map(|i|
            archive.by_index(i).ok().map(|file|file.name().to_string()))
            .filter(|n|n.to_ascii_lowercase().ends_with(".txt")).collect::<Vec<_>>();
        names.sort();
        for name in names{
            let mut bytes=Vec::new();
            archive.by_name(&name).map_err(|e|e.to_string())?
                .read_to_end(&mut bytes).map_err(|e|e.to_string())?;
            scan(&bytes)?;
        }
    }else{scan(&fs::read(path).map_err(|e|e.to_string())?)?;}
    Ok(())
}
// The depgraph retains identifier literals but masks single-quoted C/AL
// string values, and ignores commented executable text.
fn executable(source:&str)->String{
    let input=source.as_bytes();
    let mut output=input.to_vec();
    let (mut i,mut state)=(0usize,0u8);
    while i<input.len(){
        let (c,n)=(input[i],input.get(i+1).copied());
        let mut width=1usize;
        match state{
            0=>{
                if c==b'\'' {state=1;}
                else if c==b'/'&&n==Some(b'/'){state=2;width=2;}
                // NAV OBJECT/CODE sections use structural braces; masking
                // them as C/AL comments would erase every procedure.
                else if c==b'('&&n==Some(b'*'){state=4;width=2;}
                else{i+=1;continue;}
            }
            1=>{if c==b'\''{if n==Some(b'\''){width=2;}else{state=0;}}}
            2=>{if c==b'\n'{state=0;}}
            4=>{if c==b'*'&&n==Some(b')'){width=2;state=0;}}
            _=>{}
        }
        for byte in &mut output[i..(i+width).min(input.len())]{
            if *byte!=b'\n'&&*byte!=b'\r'{*byte=b' ';}
        }
        i+=width;
    }
    String::from_utf8(output).unwrap_or_default()
}
fn regex(pattern:&str)->Result<Regex,String>{Regex::new(pattern).map_err(|e|e.to_string())}
pub fn build(path:&Path)->Result<Index,String>{build_with_baseline(path,None)}
pub fn build_with_baseline(path:&Path,baseline:Option<&Path>)->Result<Index,String>{
    let mut procedures=BTreeMap::<Key,BTreeMap<String,String>>::new();
    let mut company_keys=BTreeSet::<Key>::new();
    // Match Python's Index({**original, **company}): the company export
    // replaces an object atomically, not by merging stale procedure names.
    let mut register=|key:Key,source:&str|->Result<(),String>{
        let mut methods=BTreeMap::new();
        for sig in procedure_signatures(source)?{
            methods.insert(sig.name.to_ascii_lowercase(),sig.name);
        }
        procedures.insert(key,methods);
        Ok(())
    };
    if let Some(original)=baseline{visit_objects(original,&mut register)?;}
    visit_objects(path,|key,source|{
        company_keys.insert(key.clone());
        register(key,source)
    })?;
    let mut object_nodes=BTreeSet::new();
    let mut procedure_nodes=BTreeSet::new();
    for (key,methods) in &procedures{
        let me=label(key);
        object_nodes.insert(me.clone());
        for name in methods.values(){
            procedure_nodes.insert(format!("{me}.{name}"));
        }
    }
    let var_re=regex(r#"(?i)("[^"]+"|\w+)@\d+\s*:\s*(Record|Codeunit|Page|Report|XMLport|Query)\s+(\d+)"#)?;
    let call_re=regex(r#"(?i)("[^"]+"|[A-Za-z_][A-Za-z0-9_]*)\.([A-Za-z_][A-Za-z0-9_]*)"#)?;
    let proc_re=regex(r#"(?mi)^[ \t]*(?:LOCAL[ \t]+)?PROCEDURE[ \t]+(?:"[^"]+"|[A-Za-z_][A-Za-z0-9_]*)(?:@\d+)?[ \t]*\("#)?;
    let own_re=regex(r"(?i)\b(?:SourceTable\s*=\s*Table|TableNo\s*=\s*)(\d+)")?;
    // Python depgraph masks balanced one-level C/AL brace comments in executable scopes.
    let brace_comment=regex(r"(?s)\{[^{}]*\}")?;
    let mut adjacency=BTreeMap::<String,BTreeSet<String>>::new();
    let mut scan=|key:Key,source:&str|->Result<(),String>{
        let me=label(&key);
        let methods=procedures.get(&key).ok_or("missing indexed object")?;
        let masked=executable(source);
        let mut types=BTreeMap::<String,BTreeSet<Key>>::new();
        for cap in var_re.captures_iter(source){
            let name=cap.get(1).unwrap().as_str().trim_matches('"').to_ascii_lowercase();
            let mut kind=cap.get(2).unwrap().as_str().to_ascii_lowercase();
            if kind=="record"{kind="table".into();}
            let id=cap.get(3).unwrap().as_str().parse::<u32>().map_err(|e|e.to_string())?;
            types.entry(name).or_default().insert((kind,id));
        }
        if key.0=="table"{
            for name in ["rec","xrec"]{types.entry(name.into()).or_default().insert(key.clone());}
        }else if key.0=="page"||key.0=="codeunit"{
            if let Some(id)=own_re.captures(source).and_then(|m|m.get(1))
                .and_then(|x|x.as_str().parse::<u32>().ok()){
                for name in ["rec","xrec"]{
                    types.entry(name.into()).or_default().insert(("table".into(),id));
                }
            }
        }
        let markers=proc_re.find_iter(source).collect::<Vec<_>>();
        let code_start=source.find("\n  CODE").unwrap_or(0);
        let trigger_end=markers.first().map_or(source.len(),|m|m.start());
        let mut scopes=Vec::<(String,usize,usize)>::new();
        // Canonical depgraph separately scans trigger and object scope.
        scopes.push((me.clone(),0,code_start));
        scopes.push((format!("{me} TRIGGERS"),code_start,trigger_end));
        for (index,m) in markers.iter().enumerate(){
            let end=markers.get(index+1).map_or(source.len(),|other|other.start());
            let fragment=&source[m.start()..end];
            let name=procedure_signatures(fragment)?.first().map(|p|p.name.clone());
            if let Some(name)=name{scopes.push((format!("{me}.{name}"),m.start(),end));}
        }
        let self_names=methods.values().map(|n|regex::escape(n)).collect::<Vec<_>>();
        let self_re=if self_names.is_empty(){None}else{
            let mut names=self_names;
            names.sort_by_key(|s|std::cmp::Reverse(s.len()));
            Some(regex(&format!(r#"(?i)(?:^|[^\w."])({})"#,names.join("|")))?)
        };
        for (src,start,end) in scopes{
            if start>end||end>source.len(){continue;}
            let segment=if src==me{
                std::borrow::Cow::Borrowed(&masked[start..end])
            }else{
                brace_comment.replace_all(&masked[start..end]," ")
            };
            for call in call_re.captures_iter(segment.as_ref()){
                let receiver=call.get(1).unwrap().as_str().trim_matches('"').to_ascii_lowercase();
                let method=call.get(2).unwrap().as_str().to_ascii_lowercase();
                let Some(keys)=types.get(&receiver) else{continue};
                for target in keys{
                    if let Some(name)=procedures.get(target).and_then(|methods|methods.get(&method)){
                        let dst=format!("{}.{}",label(target),name);
                        if src!=dst&&procedure_nodes.contains(&dst){
                            adjacency.entry(src.clone()).or_default().insert(dst);
                        }
                    }else if method=="run"&&target.0!="table"{
                        // Canonical depgraph indexes typed CU.RUN as an object CALL
                        // when there is no procedure named RUN. Traversal records
                        // this as an object dispatch, not a discovered procedure.
                        let dst=label(target);
                        if src!=dst&&object_nodes.contains(&dst){
                            adjacency.entry(src.clone()).or_default().insert(dst);
                        }
                    }
                }
            }
            // Canonical self-reference regex discovers both parenthesized
            // and unparenthesized local symbols; leave source lexer blind
            // spots explicitly subject to parity gate.
            if let Some(pattern)=&self_re{
                for cap in pattern.captures_iter(segment.as_ref()){
                    let Some(symbol)=cap.get(1) else{continue};
                    // Python depgraph excludes identifiers immediately followed
                    // by a word character, a quote, or NAV's @<symbol-ID>.
                    // A simple \\b incorrectly counts declarations Foo@123
                    // as executable Foo calls.
                    if segment[symbol.end()..].chars().next().is_some_and(|c|
                        c.is_alphanumeric()||c=='_'||c=='"'||c=='@'){continue;}
                    let matched=symbol.as_str();
                    if let Some(name)=methods.get(&matched.to_ascii_lowercase()){
                        let dst=format!("{me}.{name}");
                        if dst!=src{adjacency.entry(src.clone()).or_default().insert(dst);}
                    }
                }
            }
        }
        Ok(())
    };
    if let Some(original)=baseline{
        visit_objects(original,|key,source|{
            if company_keys.contains(&key){return Ok(());}
            scan(key,source)
        })?;
    }
    visit_objects(path,&mut scan)?;
    Ok(Index{
        adjacency:adjacency.into_iter().map(|(k,v)|(k,v.into_iter().collect())).collect(),
        procedure_nodes,object_nodes,source_object_count:procedures.len(),
    })
}
#[derive(Debug,Clone,Serialize,Deserialize,PartialEq,Eq)]
pub struct CanonicalCallEdge {
    pub src:String,pub dst:String,
    pub src_depth:usize,pub dst_depth:usize,pub tree_edge:bool,
}
#[derive(Debug,Clone,Serialize,Deserialize)]
pub struct Traversal{
    pub depths:BTreeMap<String,usize>,pub parents:BTreeMap<String,String>,
    pub edges:Vec<(String,String)>,pub call_edges:Vec<CanonicalCallEdge>,
    pub frontier:Vec<String>,pub expanded:Vec<String>,
    pub truncated:bool,pub completed_depth:i32,pub unresolved:Vec<(String,String)>,
    pub object_dispatch:Vec<(String,String)>,
    pub omitted_root_count:usize,
}
pub fn traverse(index:&Index,root:&str,max_depth:usize,max_nodes:usize)->Result<Traversal,String>{
    if max_nodes==0{return Err("Zero node budget".into());}
    let starts=index.procedure_nodes.iter().filter(|p|p.starts_with(&format!("{root}.")))
        .cloned().chain([root.to_string(),format!("{root} TRIGGERS")]).collect::<Vec<_>>();
    if starts.len()==2&&!index.object_nodes.contains(root){return Err("Unknown root object".into());}
    let mut depths=BTreeMap::new();
    let mut parents=BTreeMap::new();
    let mut queue=VecDeque::new();
    let mut expanded=BTreeSet::new();
    for start in &starts{
        if depths.len()>=max_nodes{break;}
        if depths.insert(start.clone(),0).is_none(){queue.push_back(start.clone());}
    }
    let mut truncated=starts.iter().any(|x|!depths.contains_key(x));
    let mut deferred=VecDeque::new();
    let mut unresolved=BTreeSet::new();
    let mut object_dispatch=BTreeSet::new();
    while !queue.is_empty()&&!truncated{
        let src=queue.pop_front().unwrap();
        let depth=depths[&src];
        let next=index.adjacency.get(&src).map(Vec::as_slice).unwrap_or(&[]);
        if depth>=max_depth {
            if next.iter().all(|n|index.procedure_nodes.contains(n)&&depths.contains_key(n)){
                expanded.insert(src);
            }else{deferred.push_back(src);}
            continue;
        }
        let mut exhausted=false;
        for dst in next{
            if !index.procedure_nodes.contains(dst){
                if index.object_nodes.contains(dst){
                    object_dispatch.insert((src.clone(),dst.clone()));
                }else{
                    unresolved.insert((src.clone(),dst.clone()));
                }
                continue;
            }
            if depths.contains_key(dst){continue;}
            if depths.len()>=max_nodes{
                truncated=true;
                queue.push_front(src.clone());
                exhausted=true;
                break;
            }
            depths.insert(dst.clone(),depth+1);
            parents.insert(dst.clone(),src.clone());
            queue.push_back(dst.clone());
        }
        if !exhausted{expanded.insert(src);}
    }
    if !deferred.is_empty(){
        for item in deferred.into_iter().rev(){queue.push_front(item);}
    }
    let mut completed_depth=-1;
    for layer in 0..=max_depth{
        let nodes=depths.iter().filter(|(_,d)|**d==layer).map(|(node,_)|node);
        let nodes=nodes.collect::<Vec<_>>();
        if !nodes.is_empty()&&nodes.iter().all(|n|expanded.contains(*n)){
            completed_depth=layer as i32;
        }else{break;}
    }
    let edges:Vec<(String,String)>=index.adjacency.iter().filter(|(src,_)|depths.contains_key(*src))
        .flat_map(|(src,dests)|dests.iter().filter(|dst|depths.contains_key(*dst))
            .map(move |dst|(src.clone(),dst.clone()))).collect();
    let call_edges=edges.iter().map(|(src,dst)|CanonicalCallEdge {
        src:src.clone(),dst:dst.clone(),
        src_depth:depths[src],dst_depth:depths[dst],
        tree_edge:parents.get(dst)==Some(src),
    }).collect();
    let omitted_root_count=starts.iter().filter(|node|!depths.contains_key(*node)).count();
    Ok(Traversal{
        depths,parents,edges,call_edges,frontier:queue.into_iter().collect(),
        expanded:expanded.into_iter().collect(),truncated,completed_depth,
        unresolved:unresolved.into_iter().collect(),
        object_dispatch:object_dispatch.into_iter().collect(),omitted_root_count,
    })
}
#[cfg(test)]
mod tests{
    use super::*;
    #[test]
    fn reports_indexed_object_run_dispatch_without_expanding_it(){
        let index=Index{
            adjacency:BTreeMap::from([("Codeunit 81.Post".into(),vec!["Codeunit 80".into()])]),
            procedure_nodes:BTreeSet::from(["Codeunit 81.Post".into()]),
            object_nodes:BTreeSet::from(["Codeunit 80".into(),"Codeunit 81".into()]),
            source_object_count:2,
        };
        let state=traverse(&index,"Codeunit 81",2,100).unwrap();
        assert_eq!(state.object_dispatch,vec![("Codeunit 81.Post".into(),"Codeunit 80".into())]);
        assert!(state.unresolved.is_empty());
        assert_eq!(state.omitted_root_count,0);
    }
    #[test]
    fn indexes_typed_run_object_and_ignores_braced_comment_calls(){
        let folder=std::env::temp_dir().join(format!("rust-index-cal-comment-{}",std::process::id()));
        fs::create_dir_all(&folder).unwrap();
        let source=folder.join("cal.txt");
        fs::write(&source,r#"OBJECT Codeunit 80 Target
PROCEDURE Helper@1();
BEGIN
END;
OBJECT Codeunit 81 Caller
PROCEDURE Post@1();
VAR
CU@1 : Codeunit 80;
BEGIN
CU.RUN();
{ Helper(); }
END;
"#).unwrap();
        let idx=build(&source).unwrap();
        assert!(idx.adjacency["Codeunit 81.Post"].contains(&"Codeunit 80".to_string()));
        assert!(!idx.adjacency["Codeunit 81.Post"].contains(&"Codeunit 80.Helper".to_string()));
        let trace=traverse(&idx,"Codeunit 80",2,30).unwrap();
        assert!(trace.depths.contains_key("Codeunit 80"));
        let _=fs::remove_file(source);
    }
    #[test]
    fn symbol_id_declarations_do_not_create_false_self_calls(){
        let folder=std::env::temp_dir().join(format!("rust-index-symid-{}",std::process::id()));
        fs::create_dir_all(&folder).unwrap();
        let source=folder.join("symid.txt");
        fs::write(&source,"OBJECT Codeunit 80 Test\nPROCEDURE Main@1();\nVAR\nHelper@42 : Integer;\nBEGIN\nMESSAGE('done');\nEND;\nPROCEDURE Helper@2();\nBEGIN\nEND;\n").unwrap();
        let index=build(&source).unwrap();
        assert!(!index.adjacency.get("Codeunit 80.Main").is_some_and(|v|v.contains(&"Codeunit 80.Helper".to_string())));
        let _=fs::remove_file(&source);
    }
    #[test]
    fn company_object_replaces_original_procedure_names(){
        let folder=std::env::temp_dir().join(format!("rust-index-override-{}",std::process::id()));
        fs::create_dir_all(&folder).unwrap();
        let old=folder.join("original.txt");
        let new=folder.join("company.txt");
        fs::write(&old,"OBJECT Codeunit 80 Original\nPROCEDURE Old@1();\nBEGIN\nEND;\nOBJECT Codeunit 81 Shared\nPROCEDURE Post@1();\nBEGIN\nEND;\n").unwrap();
        fs::write(&new,"OBJECT Codeunit 80 Company\nPROCEDURE New@1();\nVAR\nB@1 : Codeunit 81;\nBEGIN\nB.Post();\nEND;\n").unwrap();
        let idx=build_with_baseline(&new,Some(&old)).unwrap();
        assert!(!idx.procedure_nodes.contains("Codeunit 80.Old"));
        assert!(idx.procedure_nodes.contains("Codeunit 80.New"));
        assert!(idx.procedure_nodes.contains("Codeunit 81.Post"));
        assert!(idx.adjacency["Codeunit 80.New"].contains(&"Codeunit 81.Post".to_string()));
        let _=fs::remove_file(old);let _=fs::remove_file(new);
    }
    #[test]
    fn finds_cross_object_and_implicit_local_edges(){
        let folder=std::env::temp_dir().join(format!("rust-index-test-{}",std::process::id()));
        fs::create_dir_all(&folder).unwrap();
        let source=folder.join("sample.txt");
        fs::write(&source,"OBJECT Codeunit 80 First\n  CODE\n  {\n  VAR\n  Target@1 : Codeunit 81;\nPROCEDURE Go@1();\nBEGIN\nTarget.Post();\nLocal;\nEND;\nPROCEDURE Local@2();\nBEGIN\nEND;\n}\nOBJECT Codeunit 81 Second\n  CODE\n  {\nPROCEDURE Post@1();\nBEGIN\nEND;\n}\n").unwrap();
        let index=build(&source).unwrap();
        assert!(index.adjacency["Codeunit 80.Go"].contains(&"Codeunit 81.Post".to_string()));
        assert!(index.adjacency["Codeunit 80.Go"].contains(&"Codeunit 80.Local".to_string()));
        let trace=traverse(&index,"Codeunit 80",3,100).unwrap();
        assert!(trace.edges.contains(&("Codeunit 80.Go".into(),"Codeunit 81.Post".into())));
        assert!(trace.call_edges.iter().any(|e|
            e.src=="Codeunit 80.Go"&&e.dst=="Codeunit 81.Post"&&
            e.src_depth==0&&e.dst_depth==1&&e.tree_edge));
        let _=fs::remove_file(&source);
    }
}
