"""Build deterministic, source-verified coverage gaps without retracing candidates."""
from __future__ import annotations
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import zipfile

ROOT = Path(__file__).resolve().parents[1]


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def classify_target(expression):
    if re.fullmatch(r'(?:[A-Za-z_]\w*\.)?"[^"\n]+"', expression):
        return 'record_configuration_value_required'
    if '(' in expression or '.' in expression:
        return 'function_or_expression_context_required'
    return 'variable_value_required'


def build_audit(validation, root=ROOT):
    validation, root = Path(validation), Path(root)
    source = root / 'data/input/datascrip/datascrip.zip'
    graph = root / 'data/depgraph/datascrip/depgraph.db'
    graph_manifest = json.loads((graph.parent / 'depgraph_manifest.json').read_text())
    summary = json.loads((validation / 'runtime_validation_summary.json').read_text())
    parity = json.loads((validation / 'procedure_index_validation.json').read_text())
    assert summary['source_sha256'] == sha(source) == graph_manifest['source_zip_sha256']
    assert sha(graph) == graph_manifest['graph_sha256']
    assert parity['passed'] and not parity['missing_procedure_count'] and not parity['extra_procedure_count']
    data = json.loads((validation / 'extended_entrypoints.json').read_text())
    with zipfile.ZipFile(source) as archive:
        lines = {n: archive.read(n).decode('utf-8-sig', errors='replace').splitlines()
                 for n in archive.namelist() if n.lower().endswith('.txt')}
    mismatches = []
    unresolved = []
    typed_unknown = []
    verified = 0
    for kind in ('dynamic_run_targets', 'typed_variable_calls'):
        for row in data[kind]:
            member = row['source'].split('!', 1)[-1]
            number = row['line']
            text = lines[member][number - 1] if member in lines and 0 < number <= len(lines[member]) else ''
            pattern = (r'(?i)\b(?:CODEUNIT|PAGE|REPORT|XMLPORT)\s*\.\s*RUN(?:MODAL)?\s*\('
                       if kind == 'dynamic_run_targets' else
                       re.escape(row['receiver']) + r'\s*\.\s*' + re.escape(row['method']) + r'\b')
            valid = bool(re.search(pattern, text, re.I))
            if valid: verified += 1
            else: mismatches.append({'kind':kind,'source':member,'line':number,'text':text.strip(),
                                      'expression':row.get('expression',row.get('method'))})
            record = {**row, 'source':member, 'source_line_verified':valid, 'excerpt':text.strip()}
            if kind == 'dynamic_run_targets' and row.get('resolved_target') is None:
                record['review_class'] = classify_target(row['expression'])
                record['resolution_status'] = 'target_not_unique_from_source'
                unresolved.append(record)
            if kind == 'typed_variable_calls' and row.get('resolution') == 'typed_query_member_unverified':
                record['review_class'] = 'query_member_requires_explicit_or_platform_name_evidence'
                typed_unknown.append(record)
    base = root / 'reports/datascrip/business_process'
    inventory = json.loads((base / 'candidate_inventory_summary.json').read_text())
    manifest = json.loads((base / 'candidate_manifest.json').read_text())
    assert manifest['analysis_fingerprint'] == inventory['analysis_fingerprint']
    candidates = inventory['candidates']
    rows = candidates if isinstance(candidates,list) else list(candidates.values())
    source_calls = Counter(r['caller_object'] for k in ('typed_variable_calls', 'dynamic_run_targets') for r in data[k])
    report_hashes = {}
    missing_reports = []
    report_digest_mismatches = []
    nonterminal_candidates = []
    for candidate in rows:
        path = base / candidate['report']
        if path.is_file(): report_hashes[candidate['object']] = sha(path)
        else: missing_reports.append(candidate['object'])
        record = manifest['candidates'].get(candidate['object'], {})
        if record.get('status') not in ('completed', 'completed_with_gaps'):
            nonterminal_candidates.append(candidate['object'])
        if record.get('report_sha256') and record['report_sha256'] != report_hashes.get(candidate['object']):
            report_digest_mismatches.append(candidate['object'])
    return {
        'schema_version':1, 'source_zip_sha256':sha(source), 'graph_sha256':sha(graph),
        'extended_evidence_sha256':sha(validation / 'extended_entrypoints.json'),
        'procedure_parity':parity, 'features':summary['features'],
        'source_callsite_checks':{'verified':verified,'mismatch_count':len(mismatches),'mismatches':mismatches},
        'dynamic_gaps':sorted(unresolved,key=lambda r:(r['source'],r['line'],r['expression'])),
        'dynamic_gap_classes':dict(sorted(Counter(r['review_class'] for r in unresolved).items())),
        'query_member_gaps':typed_unknown,
        'candidate_review':{
            'total':len(rows), 'completed':inventory['completed_candidate_count'],
            'source_sha':inventory['source_sha'], 'analysis_fingerprint':inventory['analysis_fingerprint'],
            'global_analysis_fingerprint':inventory['global_analysis_fingerprint'],
            'scope':'historical_inventory_not_current_analyzer_retrace',
            'quality':inventory['quality'], 'evidence_class_counts':inventory['evidence_class_counts'],
            'domain_hint_counts':inventory['domain_hint_counts'],
            'missing_reports':missing_reports, 'report_digest_mismatches':report_digest_mismatches,
            'nonterminal_candidates':nonterminal_candidates, 'report_sha256':dict(sorted(report_hashes.items())),
            'needs_procedure_review':[{'object':r['object'], 'analysis_kind':r['analysis_kind'],
                'evidence_class':r['evidence_class'], 'source_callsite_count':source_calls[r['object']],
                'current_source_calls':[{k:v for k,v in call.items() if k in ('source','line','caller_scope','resolved_target','target_object','target_procedure','method','expression','resolution','resolution_evidence')}
                    for kind in ('typed_variable_calls','dynamic_run_targets') for call in data[kind] if call['caller_object']==r['object']],
                'classification':'source_calls_outside_indexed_procedure_trace' if source_calls[r['object']] else 'no_explicit_call_observed_not_no_business_logic'}
                for r in rows if not r['reachable_procedure_count']],
        },
        'runtime_verified':False, 'complete_process_coverage':False,
    }


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--validation-dir',type=Path,required=True)
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    audit=build_audit(args.validation_dir)
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(audit,indent=2,sort_keys=True)+'\n')
    checks=audit['source_callsite_checks']
    print(json.dumps({'verified':checks['verified'],'mismatches':checks['mismatch_count'],
                      'dynamic_gaps':len(audit['dynamic_gaps']),'query_gaps':len(audit['query_member_gaps']),
                      'candidates':audit['candidate_review']['total']}))
    if checks['mismatch_count'] or any(audit['candidate_review'][k] for k in ('missing_reports', 'report_digest_mismatches', 'nonterminal_candidates')):
        raise SystemExit('Source citation/report integrity verification failed; see audit diagnostics')


if __name__ == '__main__': main()
