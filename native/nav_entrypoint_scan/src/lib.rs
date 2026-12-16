use pyo3::prelude::*;
mod condition_normalizer;

#[pyfunction]
fn normalize_condition_ascii(source: &str) -> PyResult<String> {
    condition_normalizer::normalize_condition_ascii(source)
        .map_err(pyo3::exceptions::PyValueError::new_err)
}

use regex::Regex;
use std::sync::OnceLock;

/// Return receiver, method and UTF-8 byte offset for NAV typed calls.
#[pyfunction]
fn receiver_calls(source: &str) -> Vec<(String, String, usize)> {
    static RE: OnceLock<Regex> = OnceLock::new();
    let re = RE.get_or_init(|| Regex::new(r"(?i)\b([A-Za-z_][\w]*)\s*\.\s*([A-Za-z_][\w]*)\s*(?:\(|;)").unwrap());
    re.captures_iter(source)
        .map(|c| (c[1].to_string(), c[2].to_string(), c.get(0).unwrap().start()))
        .collect()
}

/// Regex semantics match control_flow._TOKEN for ASCII C/AL source.
/// UTF-8 positions are bytes; Python adapter explicitly falls back for non-ASCII.
#[pyfunction]
pub(crate) fn tokenize_cal_ascii(source: &str) -> PyResult<Vec<(String, String, String, usize, usize, usize)>> {
    if !source.is_ascii() {
        return Err(pyo3::exceptions::PyValueError::new_err("tokenize_cal_ascii requires ASCII source"));
    }
    static RE: OnceLock<Regex> = OnceLock::new();
    let re = RE.get_or_init(|| Regex::new(concat!(
        r"(?s)(?P<WS>\s+)|(?P<LINE>//[^\r\n]*)|(?P<BLOCK>\{(?:[^{}]|\{[^{}]*\})*\})|",
        r#"(?P<SQ>'(?:''|[^'])*')|(?P<DQ>"(?:""|[^"])*")|"#,
        r"(?P<OP><=|>=|<>|:=|::|\.\.|[=<>+\-*/])|",
        r"(?P<WORD>[A-Za-z_][A-Za-z0-9_@]*)|(?P<NUM>\d+(?:\.\d+)?)|",
        r"(?P<PUNC>\(|\)|\[|\]|\.|,|:|;)|(?P<OTHER>.)"
    )).expect("valid NAV token pattern"));
    let mut output = Vec::new();
    let mut line = 1usize;
    let mut previous_end = 0usize;
    for capture in re.captures_iter(source) {
        let whole = capture.get(0).expect("token has full span");
        line += source.as_bytes()[previous_end..whole.start()].iter().filter(|&&b| b == b'\n').count();
        let start_line = line;
        line += whole.as_str().as_bytes().iter().filter(|&&b| b == b'\n').count();
        previous_end = whole.end();
        let kind = ["WS", "LINE", "BLOCK", "SQ", "DQ", "OP", "WORD", "NUM", "PUNC", "OTHER"]
            .into_iter().find(|kind| capture.name(kind).is_some()).unwrap();
        if matches!(kind, "WS" | "LINE" | "BLOCK") { continue; }
        let value = whole.as_str().to_string();
        let upper = if kind == "WORD" { value.to_ascii_uppercase() } else { value.clone() };
        output.push((value, upper, kind.to_string(), whole.start(), whole.end(), start_line));
    }
    Ok(output)
}


/// Match Python source_discovery.trace_call_graph's bounded traversal kernel.
/// Python retains source resolution, checkpoint identity validation and artifact schema.
#[pyfunction]
#[pyo3(signature = (adjacency, procedure_nodes, known_object_nodes, frontier, depth_by_node, parent_by_node, expanded_nodes, truncated, max_depth, max_nodes))]
fn traverse_candidate_call_graph(
    adjacency: std::collections::HashMap<String, Vec<String>>,
    procedure_nodes: std::collections::HashSet<String>,
    known_object_nodes: std::collections::HashSet<String>,
    frontier: Vec<String>,
    mut depth_by_node: std::collections::HashMap<String, usize>,
    mut parent_by_node: std::collections::HashMap<String, String>,
    expanded_nodes: std::collections::HashSet<String>,
    mut truncated: bool,
    max_depth: usize,
    max_nodes: usize,
) -> (
    std::collections::HashMap<String, usize>,
    std::collections::HashMap<String, String>,
    Vec<String>,
    Vec<String>,
    bool,
    Vec<(String, String)>,
    Vec<(String, String)>,
    Vec<(String, String, String)>,
) {
    use std::collections::{HashSet, VecDeque};
    let mut expanded = expanded_nodes;
    let mut queue: VecDeque<String> = frontier.into();
    let mut deferred = VecDeque::new();
    let mut unresolved: HashSet<(String, String)> = HashSet::new();
    let mut dispatch: HashSet<(String, String)> = HashSet::new();
    let mut logs: Vec<(String, String, String)> = Vec::new();
    while !queue.is_empty() && !truncated {
        let node = queue.pop_front().expect("nonempty frontier");
        let depth = *depth_by_node.get(&node).expect("frontier node must have depth");
        let object = node.rsplit_once('.').map_or(node.as_str(), |(prefix, _)| prefix);
        logs.push(("object".into(), object.into(), format!("CALL depth {depth}")));
        if depth >= max_depth {
            let all_done = adjacency.get(&node).is_none_or(|targets| {
                targets.iter().all(|target| procedure_nodes.contains(target) && depth_by_node.contains_key(target))
            });
            if all_done { expanded.insert(node); } else { deferred.push_back(node); }
            continue;
        }
        if let Some(targets) = adjacency.get(&node) {
            for target in targets {
                if !procedure_nodes.contains(target) {
                    let pair=(node.clone(),target.clone());
                    if known_object_nodes.contains(target) { dispatch.insert(pair); }
                    else { unresolved.insert(pair); }
                    continue;
                }
                if depth_by_node.contains_key(target) { continue; }
                if depth_by_node.len() >= max_nodes {
                    truncated=true;
                    queue.push_front(node.clone());
                    break;
                }
                depth_by_node.insert(target.clone(),depth+1);
                parent_by_node.insert(target.clone(),node.clone());
                let obj=target.rsplit_once('.').map_or(target.as_str(), |(prefix,_)| prefix);
                logs.push(("object".into(),obj.into(),format!("CALL from {node}")));
                logs.push(("procedure".into(),target.clone(),format!("PROCEDURE REACHED: {target} (depth={}; caller={node})",depth+1)));
                queue.push_back(target.clone());
            }
        }
        if truncated { break; }
        expanded.insert(node);
    }
    for node in deferred.into_iter().rev() { queue.push_front(node); }
    let mut expanded: Vec<_> = expanded.into_iter().collect();
    expanded.sort();
    let mut unresolved: Vec<_> = unresolved.into_iter().collect();
    unresolved.sort();
    let mut dispatch: Vec<_> = dispatch.into_iter().collect();
    dispatch.sort();
    (depth_by_node, parent_by_node, expanded, queue.into_iter().collect(), truncated, unresolved, dispatch, logs)
}

#[pymodule]
fn _nav_entrypoint_scan(m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_function(wrap_pyfunction!(receiver_calls, m)?)?;
    m.add_function(wrap_pyfunction!(traverse_candidate_call_graph, m)?)?;
    m.add_function(wrap_pyfunction!(tokenize_cal_ascii, m)?)?;
    m.add_function(wrap_pyfunction!(normalize_condition_ascii, m)?)?;
    Ok(())
}
