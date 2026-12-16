//! Conservative NAV C/AL formal-parameter parser. No Python runtime dependency.
use regex::Regex;
use serde::{Deserialize, Serialize};

#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize)]
pub struct FormalParameter {
    pub name: String,
    pub by_ref: bool,
    pub type_name: String,
}

#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize)]
pub struct ProcedureSignature {
    pub name: String,
    pub parameters: Vec<FormalParameter>,
}

fn split_outside_quotes(input: &str, delimiter: char) -> Vec<&str> {
    let mut pieces = Vec::new();
    let mut quoted = false;
    let mut start = 0;
    let mut chars = input.char_indices().peekable();
    while let Some((index, c)) = chars.next() {
        if c == '"' {
            if quoted && chars.peek().is_some_and(|(_, next)| *next == '"') {
                chars.next();
            } else {
                quoted = !quoted;
            }
        } else if c == delimiter && !quoted {
            pieces.push(&input[start..index]);
            start = index + c.len_utf8();
        }
    }
    pieces.push(&input[start..]);
    pieces
}

pub fn parse_formals(input: &str) -> Result<Vec<FormalParameter>, String> {
    let mut parameters = Vec::new();
    for group in split_outside_quotes(input, ';') {
        let group = group.trim();
        if group.is_empty() { continue; }
        let (names, type_name) = group.split_once(':')
            .ok_or_else(|| format!("Missing parameter type: {group}"))?;
        let names = names.trim();
        let (by_ref, names) = if names.get(..4).is_some_and(|prefix| prefix.eq_ignore_ascii_case("VAR ")) {
            (true, names[4..].trim())
        } else { (false, names) };
        if type_name.trim().is_empty() { return Err(format!("Empty parameter type: {group}")); }
        for name in split_outside_quotes(names, ',') {
            let name = name.trim();
            if name.is_empty() { return Err(format!("Empty parameter name: {group}")); }
            let normalized=name.trim_matches('"').replace("\"\"","\"");
            // NAV text export annotates parameter symbols with @<numeric-ID>.
            // The ID is not part of the C/AL variable name used by CALL sites.
            let normalized=normalized.rsplit_once('@')
                .filter(|(_,suffix)|!suffix.is_empty()&&suffix.bytes().all(|c|c.is_ascii_digit()))
                .map_or(normalized.as_str(),|(head,_)|head).to_string();
            parameters.push(FormalParameter {
                name: normalized,
                by_ref,
                type_name: type_name.trim().to_string(),
            });
        }
    }
    Ok(parameters)
}

pub fn procedure_signatures(source: &str) -> Result<Vec<ProcedureSignature>, String> {
    let header = Regex::new(r#"(?mi)^\s*(?:LOCAL\s+)?PROCEDURE\s+("(?:[^"]|"")+"|[A-Za-z_@][\w.]*)\s*(?:@\d+)?\s*\("#)
        .map_err(|e| e.to_string())?;
    let mut signatures = Vec::new();
    for capture in header.captures_iter(source) {
        let whole = capture.get(0).ok_or("Missing procedure header")?;
        let mut quoted = false;
        let mut end = None;
        let tail = &source[whole.end()..];
        let mut chars = tail.char_indices().peekable();
        while let Some((index, c)) = chars.next() {
            if c == '"' {
                if quoted && chars.peek().is_some_and(|(_, next)| *next == '"') { chars.next(); }
                else { quoted = !quoted; }
            } else if c == ')' && !quoted { end = Some(index); break; }
        }
        let end = end.ok_or_else(|| format!("Unterminated parameters at offset {}",whole.start()))?;
        let name = capture.get(1).ok_or("Missing procedure name")?.as_str().trim_matches('"').replace("\"\"", "\"");
        signatures.push(ProcedureSignature { name, parameters: parse_formals(&tail[..end])? });
    }
    Ok(signatures)
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn parses_var_and_grouped_formals() {
        let values = parse_formals("VAR SalesHeader : Record 36; Quantity, Amount : Decimal; Message : Text[50]").unwrap();
        assert_eq!(values.len(), 4);
        assert!(values[0].by_ref);
        assert_eq!(values[0].type_name, "Record 36");
        assert!(!values[1].by_ref);
    }
    #[test]
    fn parses_nav_procedure_headers() {
        let source = "OBJECT Codeunit 80 Sales-Post\n  PROCEDURE Post@1(VAR SalesHeader : Record 36; Preview : Boolean);\n  LOCAL PROCEDURE \"My Method\"@2();";
        let result = procedure_signatures(source).unwrap();
        assert_eq!(result.len(), 2);
        assert_eq!(result[0].parameters.len(), 2);
        assert_eq!(result[1].name, "My Method");
    }
    #[test]
    fn nav_numeric_parameter_ids_are_not_part_of_binding_name() {
        let values=parse_formals("VAR H@1000 : Record 36; P@2 : Boolean").unwrap();
        assert_eq!(values[0].name,"H");
        assert_eq!(values[1].name,"P");
        assert!(values[0].by_ref);
    }
    #[test]
    fn rejects_malformed_parameters() {
        assert!(parse_formals("VAR Header").is_err());
    }
}
