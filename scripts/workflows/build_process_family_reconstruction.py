#!/usr/bin/env python3
"""Build a fingerprint-checked Datascrip process-family map from Global Analysis."""
import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path


def load(path):
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"Expected JSON object: {path}")
    return value


def build(global_dir, candidate_summary_path):
    manifest = load(global_dir / "manifest.json")
    if manifest.get("complete") is not True:
        raise ValueError("Global Analysis artifact is incomplete")
    required = ("candidate_catalog.json", "invocation_coverage.json", "object_entrypoint_coverage.json")
    for name in required:
        path = global_dir / name
        expected = manifest.get("files", {}).get(name)
        if not path.is_file() or not expected:
            raise ValueError(f"Missing artifact/checksum: {name}")
        if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
            raise ValueError(f"Checksum mismatch: {name}")

    summary = load(candidate_summary_path)
    source_sha = manifest.get("source_commit_sha") or manifest.get("source_sha")
    if summary.get("source_sha") != source_sha:
        raise ValueError("Candidate inventory source SHA mismatch")
    if summary.get("global_analysis_fingerprint") != manifest.get("global_analysis_fingerprint"):
        raise ValueError("Global Analysis fingerprint mismatch")
    count = int(manifest.get("summary", {}).get("candidate_count", 0))
    if summary.get("total_candidate_count") != count or summary.get("completed_candidate_count") != count or summary.get("remaining_candidate_count") != 0:
        raise ValueError("Candidate inventory incomplete or count mismatch")

    catalog = load(global_dir / "candidate_catalog.json")
    candidates = catalog.get("candidates", [])
    if len(candidates) != count:
        raise ValueError("Candidate catalog count mismatch")
    groups = {}
    for item in candidates:
        domain = (item.get("domain_classification") or {}).get("primary_domain") or "unclassified"
        groups.setdefault(domain, []).append(item)

    families = []
    for domain, members in groups.items():
        roles = Counter((x.get("domain_classification") or {}).get("operational_profile", {}).get("role_hint", "undetermined") for x in members)
        confidence = Counter((x.get("domain_classification") or {}).get("confidence", "unknown") for x in members)
        tables, names = Counter(), {}
        for item in members:
            for table in item.get("tables", []):
                key = str(table.get("table") or "")
                if key:
                    tables[key] += 1
                    names[key] = table.get("name") or key

        def rank(item):
            cls = item.get("domain_classification") or {}
            role = cls.get("operational_profile", {}).get("role_hint")
            conf = cls.get("confidence")
            return (
                {"posting_or_transaction_candidate": 4, "data_exchange_candidate": 3, "data_maintenance_candidate": 2, "setup_or_configuration_candidate": 1, "read_or_inquiry_candidate": 0}.get(role, -1),
                {"moderate_heuristic": 2, "low": 1}.get(conf, 0),
                int(item.get("reachable_procedure_count", 0)),
                int(item.get("score", 0)),
            )
        anchors = []
        for item in sorted(members, key=rank, reverse=True)[:10]:
            cls = item.get("domain_classification") or {}
            anchors.append({
                "object": item.get("object"), "name": item.get("name"),
                "role_hint": cls.get("operational_profile", {}).get("role_hint"),
                "confidence": cls.get("confidence"),
                "reachable_procedure_count": item.get("reachable_procedure_count", 0),
                "table_ids": item.get("table_ids", []),
                "runtime_executed": False,
            })
        families.append({
            "domain": domain, "candidate_count": len(members),
            "role_counts": dict(sorted(roles.items())),
            "confidence_counts": dict(sorted(confidence.items())),
            "common_tables": [{"id": k, "name": names[k], "candidate_count": v} for k, v in tables.most_common(10)],
            "candidate_anchors": anchors,
            "meaning": "heuristic investigation family, not a confirmed business process",
        })
    families.sort(key=lambda x: (-x["candidate_count"], x["domain"]))
    invocation = load(global_dir / "invocation_coverage.json")
    objects = load(global_dir / "object_entrypoint_coverage.json")
    return {
        "schema_version": 1,
        "analysis": "datascrip_static_process_family_reconstruction",
        "source_sha": source_sha,
        "global_analysis_fingerprint": manifest.get("global_analysis_fingerprint"),
        "analysis_fingerprint": summary.get("analysis_fingerprint"),
        "candidate_count": count,
        "completed_candidate_count": summary.get("completed_candidate_count"),
        "analysis_kind_counts": summary.get("analysis_kind_counts", {}),
        "evidence_class_counts": summary.get("evidence_class_counts", {}),
        "invocation_coverage": {
            "root_count": invocation.get("root_count"),
            "traversed_root_count": int(invocation.get("root_count", 0)) - int(invocation.get("untraversed_root_count", 0)),
            "untraversed_root_count": invocation.get("untraversed_root_count"),
            "edge_count": invocation.get("edge_count"),
            "unresolved_count": invocation.get("unresolved_count"),
            "runtime_invoked": False,
            "execution_order_proven": False,
        },
        "object_entrypoint_coverage": {
            "object_count": objects.get("object_count"),
            "objects_with_entrypoint_evidence": objects.get("objects_with_entrypoint_evidence"),
            "objects_without_indexed_entrypoint_evidence": objects.get("objects_without_indexed_entrypoint_evidence"),
            "coverage_ratio": objects.get("coverage_ratio"),
        },
        "families": families,
        "runtime_evaluated": False,
        "limitations": [
            "Domain families are heuristic investigation groups, not validated workflows.",
            "Untraversed invocation roots remain unknown.",
            "Static CALL/RUN/trigger/UI declarations do not prove runtime invocation or execution order.",
            "Shared master Tables can connect unrelated processes; no transaction sequence or business outcome is inferred.",
        ],
    }


def render(report):
    cov, obj = report["invocation_coverage"], report["object_entrypoint_coverage"]
    lines = [
        "# Datascrip — Static Process-Family Reconstruction", "",
        "> Evidence-led investigation map. Domain families and candidate anchors are heuristic; this report does not confirm runtime execution or end-to-end business processes.", "",
        "## Provenance", "",
        f"- Source commit: {report['source_sha']}",
        f"- Global Analysis fingerprint: {report['global_analysis_fingerprint']}",
        f"- Analysis fingerprint: {report['analysis_fingerprint']}",
        f"- Candidate traces completed: {report['completed_candidate_count']}/{report['candidate_count']}", "",
        "## Coverage boundaries", "",
        f"- Indexed objects with static entry-point evidence: {obj['objects_with_entrypoint_evidence']}/{obj['object_count']} ({obj['coverage_ratio']:.1%})",
        f"- Invocation roots: {cov['root_count']}; traversed: {cov['traversed_root_count']}; not traversed: {cov['untraversed_root_count']}",
        f"- Static invocation edges: {cov['edge_count']}; unresolved references: {cov['unresolved_count']}", "",
        "## Domain families", "",
        "| Domain | Candidates | Posting/transaction | Data exchange | Read/inquiry | Moderate confidence |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for family in report["families"]:
        roles, conf = family["role_counts"], family["confidence_counts"]
        lines.append(f"| {family['domain']} | {family['candidate_count']} | {roles.get('posting_or_transaction_candidate', 0)} | {roles.get('data_exchange_candidate', 0)} | {roles.get('read_or_inquiry_candidate', 0)} | {conf.get('moderate_heuristic', 0)} |")
    for family in report["families"]:
        lines += ["", f"### {family['domain']} ({family['candidate_count']} candidates)", "", "**Shared Tables**", "", "| Table | Name | Candidates |", "|---|---|---:|"]
        lines += [f"| {t['id']} | {t['name']} | {t['candidate_count']} |" for t in family["common_tables"][:5]]
        lines += ["", "**Candidate anchors**", "", "| Object | Name | Role | Confidence | Reachable procedures |", "|---|---|---|---|---:|"]
        lines += [f"| {a['object']} | {a['name']} | {a['role_hint']} | {a['confidence']} | {a['reachable_procedure_count']} |" for a in family["candidate_anchors"][:5]]
    lines += ["", "## Interpretation", "",
        "- Candidate anchors are starting points; reconstruct exact source-level CALL/RUN/trigger evidence, document lifecycle tables and branch conditions before asserting a workflow.",
        "- Do not merge candidates solely because they share a master Table.",
        "- Validate proposed paths against runtime logs, configured Job Queue entries, user actions and transaction snapshots.", "",
        "## Limitations", ""]
    lines += [f"- {item}" for item in report["limitations"]]
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--global-analysis-dir", type=Path, required=True)
    parser.add_argument("--candidate-summary", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()
    report = build(args.global_analysis_dir, args.candidate_summary)
    args.output_dir.mkdir(parents=True, exist_ok=True)
    (args.output_dir / "process_family_reconstruction.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (args.output_dir / "process_family_reconstruction.md").write_text(render(report), encoding="utf-8")
    print(json.dumps({"candidate_count": report["candidate_count"], "family_count": len(report["families"]), "source_sha": report["source_sha"]}))


if __name__ == "__main__":
    main()
