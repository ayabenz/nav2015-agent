//! Source-level NAV receiver CALL scanning without Python or PyO3.
use regex::Regex;
use serde::{Deserialize, Serialize};
use std::fs;
use std::io::Read;
use std::path::Path;
use std::sync::OnceLock;

#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize)]
pub struct ReceiverCall {
    pub receiver: String,
    pub method: String,
    pub byte_offset: usize,
}

#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize)]
pub struct ScanReport {
    pub object_type: String,
    pub object_id: u32,
    pub calls: Vec<ReceiverCall>,
}

pub fn scan_receiver_calls(source: &str) -> Vec<ReceiverCall> {
    static CALL_RE: OnceLock<Regex> = OnceLock::new();
    let re = CALL_RE.get_or_init(|| Regex::new(r"(?i)\b([A-Za-z_][\w]*)\s*\.\s*([A-Za-z_][\w]*)\s*(?:\(|;)").unwrap());
    re.captures_iter(source)
        .filter_map(|match_| {
            let whole = match_.get(0)?;
            Some(ReceiverCall {
                receiver: match_.get(1)?.as_str().to_string(),
                method: match_.get(2)?.as_str().to_string(),
                byte_offset: whole.start(),
            })
        })
        .collect()
}

/// Find exactly one requested NAV OBJECT block inside the original source ZIP or TXT.
/// Reject ambiguous duplicates rather than silently selecting an arbitrary source.
pub fn object_block(path: &Path, wanted_type: &str, wanted_id: u32) -> Result<String, String> {
    let mut matches = Vec::new();
    let mut consume = |raw: &[u8]| -> Result<(), String> {
        let text=String::from_utf8_lossy(raw.strip_prefix(&[0xef,0xbb,0xbf]).unwrap_or(raw));
        let normalized=text.replace("\r\n","\n").replace('\r',"\n");
        let header=Regex::new(r"(?mi)^OBJECT\s+(Table|Page|Codeunit|Report|XMLport|MenuSuite|Form|Dataport|Query)\s+(\d+)\s+(.+?)\s*$").map_err(|e|e.to_string())?;
        let starts: Vec<_> = header.captures_iter(&normalized).filter_map(|c| {
            let whole = c.get(0)?;
            let object_type = c.get(1)?.as_str().to_owned();
            let object_id = c.get(2)?.as_str().parse::<u32>().ok()?;
            Some((whole.start(),object_type,object_id))
        }).collect();
        for (i, (start,kind,id)) in starts.iter().enumerate() {
            if kind.eq_ignore_ascii_case(wanted_type) && *id==wanted_id {
                let stop=starts.get(i+1).map_or(normalized.len(),|v|v.0);
                matches.push(normalized[*start..stop].to_string());
            }
        }
        Ok(())
    };
    if path.extension().is_some_and(|ext|ext.eq_ignore_ascii_case("zip")) {
        let file=fs::File::open(path).map_err(|e|e.to_string())?;
        let mut archive=zip::ZipArchive::new(file).map_err(|e|e.to_string())?;
        let mut names=(0..archive.len()).filter_map(|i|archive.by_index(i).ok().map(|v|v.name().to_owned()))
            .filter(|v|v.to_ascii_lowercase().ends_with(".txt")).collect::<Vec<_>>();
        names.sort();
        for name in names {
            let mut data=Vec::new();
            archive.by_name(&name).map_err(|e|e.to_string())?.read_to_end(&mut data).map_err(|e|e.to_string())?;
            consume(&data)?;
        }
    } else {
        consume(&fs::read(path).map_err(|e|e.to_string())?)?;
    }
    match matches.len() {
        1 => Ok(matches.remove(0)),
        0 => Err(format!("Missing NAV {wanted_type} {wanted_id} in {}",path.display())),
        n => Err(format!("Ambiguous NAV {wanted_type} {wanted_id}: {n} source blocks")),
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn receiver_calls_keep_original_byte_offsets() {
        let text="Msg := 'abc';\nRec.GET(1);\nMyCU.RUN;\nOther.RecordMethod();";
        let calls=scan_receiver_calls(text);
        assert_eq!(calls.len(),3);
        assert_eq!(calls[0].receiver,"Rec");
        assert_eq!(calls[1].method,"RUN");
        assert!(calls[0].byte_offset<calls[1].byte_offset);
    }
}
