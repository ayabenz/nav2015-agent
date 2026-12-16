use pyo3::prelude::*;
use regex::Regex;
use std::sync::OnceLock;

/// Return receiver, method and UTF-8 byte offset for NAV typed calls.
/// The Python adapter converts offsets to Unicode character positions.
#[pyfunction]
fn receiver_calls(source: &str) -> Vec<(String, String, usize)> {
    static RE: OnceLock<Regex> = OnceLock::new();
    let re = RE.get_or_init(|| Regex::new(r"(?i)\b([A-Za-z_][\w]*)\s*\.\s*([A-Za-z_][\w]*)\s*(?:\(|;)").unwrap());
    re.captures_iter(source)
        .map(|c| (c[1].to_string(), c[2].to_string(), c.get(0).unwrap().start()))
        .collect()
}

#[pymodule]
fn _nav_entrypoint_scan(m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_function(wrap_pyfunction!(receiver_calls, m)?)?;
    Ok(())
}
