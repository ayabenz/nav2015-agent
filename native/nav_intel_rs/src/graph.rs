//! Deterministic CALL-graph traversal from the immutable SQLite graph.
use rusqlite::{Connection, Result as SqlResult};
use serde::{Deserialize, Serialize};
use std::collections::{BTreeMap, BTreeSet, VecDeque};
use std::path::Path;

#[derive(Clone, Debug, PartialEq, Eq, Serialize, Deserialize)]
pub struct Reachable {
    pub start: String,
    pub max_depth: usize,
    pub max_nodes: usize,
    pub nodes: Vec<String>,
    pub depths: BTreeMap<String, usize>,
    pub edges: Vec<[String; 2]>,
    pub truncated: bool,
}

pub fn load_call_adjacency(path: &Path) -> SqlResult<BTreeMap<String, Vec<String>>> {
    let connection = Connection::open_with_flags(path, rusqlite::OpenFlags::SQLITE_OPEN_READ_ONLY)?;
    let mut query = connection.prepare("SELECT src, dst FROM edges WHERE kind='CALL' ORDER BY src, dst")?;
    let mut rows = query.query([])?;
    let mut graph = BTreeMap::new();
    while let Some(row) = rows.next()? {
        let src: String = row.get(0)?;
        let dst: String = row.get(1)?;
        graph.entry(src).or_insert_with(Vec::new).push(dst);
    }
    Ok(graph)
}

pub fn traverse(graph: &BTreeMap<String, Vec<String>>, start: &str, max_depth: usize, max_nodes: usize) -> Result<Reachable, String> {
    if max_nodes == 0 { return Err("max_nodes must be positive".into()); }
    let mut queue = VecDeque::from([(start.to_owned(), 0usize)]);
    let mut seen = BTreeSet::new();
    let mut nodes = Vec::new();
    let mut depths = BTreeMap::new();
    let mut edges = Vec::new();
    let mut truncated = false;
    while let Some((node, depth)) = queue.pop_front() {
        if !seen.insert(node.clone()) { continue; }
        if nodes.len() >= max_nodes {
            truncated = true;
            break;
        }
        depths.insert(node.clone(), depth);
        nodes.push(node.clone());
        if depth < max_depth {
            if let Some(children) = graph.get(&node) {
                for child in children {
                    edges.push([node.clone(), child.clone()]);
                    if !seen.contains(child) {
                        queue.push_back((child.clone(), depth + 1));
                    }
                }
            }
        }
    }
    Ok(Reachable { start: start.to_owned(), max_depth, max_nodes, nodes, depths, edges, truncated })
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn cycle_and_depth_limit() {
        let graph = BTreeMap::from([
            ("A".into(),vec!["B".into(),"C".into()]),
            ("B".into(),vec!["A".into()]),
            ("C".into(),vec!["D".into()])
        ]);
        let out=traverse(&graph,"A",2,4).unwrap();
        assert_eq!(out.nodes,vec!["A","B","C","D"]);
        assert_eq!(out.edges.len(),4);
        assert_eq!(out.depths["D"],2);
        assert!(!out.truncated);
        assert!(traverse(&graph,"A",2,0).is_err());
    }
}
