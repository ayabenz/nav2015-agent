use pyo3::prelude::*;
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
fn tokenize_cal_ascii(source: &str) -> PyResult<Vec<(String, String, String, usize, usize, usize)>> {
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

#[pymodule]
fn _nav_entrypoint_scan(m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_function(wrap_pyfunction!(receiver_calls, m)?)?;
    m.add_function(wrap_pyfunction!(tokenize_cal_ascii, m)?)?;
    Ok(())
}
