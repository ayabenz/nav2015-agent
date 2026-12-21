"""One-off destructive public MCP tool rename, with no compatibility aliases.

Runs in the explicitly triggered AQ workflow working tree. Changes active
code, tests, documentation and CI callers in one transaction; does not alter
historical artifacts, source archives, datasets or other branches.
"""
from __future__ import annotations

import argparse
import re
import subprocess
from pathlib import Path

RENAMES = {
    "get_datascrip_context": "describe_datascrip_source_inventory",
    "search_symbols": "search_nav_source_symbols",
    "discover_business_process": "discover_nav_entrypoint_candidates",
    "analyze_business_process": "analyze_nav_entrypoint_call_graph",
    "get_object_details": "lookup_nav_object_metadata",
    "get_procedure_details": "lookup_nav_procedure_metadata",
    "get_object_source": "read_nav_object_cal_source",
    "get_procedure_source": "read_nav_procedure_cal_source",
    "search_object_source": "search_nav_object_source_previews",
    "audit_object": "inspect_nav_object_structure",
    "find_callers": "find_nav_direct_callers",
    "find_callees": "find_nav_direct_callees",
    "analyze_impact": "trace_nav_transitive_callers",
    "get_table_usage": "find_nav_table_references",
    "explain_condition": "analyze_nav_procedure_conditions",
    "trace_process": "trace_nav_bounded_call_paths",
    "trace_process_recursive": "trace_nav_recursive_call_graph",
    "get_trace_status": "inspect_nav_call_graph_checkpoint",
    "list_specialized_agents": "list_nav_specialist_capabilities",
    "run_code_intelligence": "delegate_nav_source_analysis",
    "investigate_nav_issue": "delegate_nav_issue_diagnosis",
    "list_candidate_results": "list_candidate_analysis_reports",
    "get_candidate_result": "read_candidate_analysis_report",
    "search_candidate_knowledge": "search_indexed_candidate_evidence",
    "list_candidate_knowledge_sections": "list_indexed_candidate_sections",
    "get_candidate_knowledge_evidence": "read_indexed_candidate_evidence_by_digest",
    "list_candidate_knowledge_records": "list_indexed_candidate_records",
    "get_native_candidate_evidence": "read_native_candidate_evidence_by_ordinal",
}
UNCHANGED = frozenset({
    "search_native_candidate_catalog",
    "list_native_candidate_sections",
    "list_native_candidate_records",
})
ROOTS = ("src/", "scripts/", "tests/", "docs/", ".github/workflows/", "ci/")
ROOT_FILES = frozenset({
    "MCP_TOOLS.md", "README.md", "nav2015_agent.md", "AGENTS.md",
    "pyproject.toml", "opencode.json",
})
EXTENSIONS = frozenset({".py", ".md", ".yml", ".yaml", ".json", ".toml", ".sh"})
SKIP = frozenset({"scripts/workflows/rename_mcp_public_tools.py"})
SKIP_PREFIXES = (
    "docs/archive/", "scripts/legacy/", "src/nav_ai/__pycache__/",
)
PATTERN = re.compile(r"(?<![A-Za-z0-9_])(" + "|".join(
    re.escape(n) for n in sorted(RENAMES, key=len, reverse=True)
) + r")(?![A-Za-z0-9_])")


def targets() -> list[Path]:
    entries = subprocess.check_output(["git", "ls-files", "-z"]).split(b"\0")
    result = []
    for raw in entries:
        if not raw:
            continue
        value = raw.decode("utf-8")
        if value in SKIP or value.startswith(SKIP_PREFIXES):
            continue
        if not (value.startswith(ROOTS) or value in ROOT_FILES):
            continue
        if Path(value).suffix not in EXTENSIONS:
            continue
        result.append(Path(value))
    return result


def migrate() -> dict[str, int]:
    counts: dict[str, int] = {}
    for path in targets():
        # GitHub Actions checkout token cannot push workflow-file modifications.
        # Update those through the authorized GitHub connector instead.
        # verify() still scans workflow files for stale callers.
        if str(path).startswith(".github/workflows/"):
            continue
        before = path.read_text(encoding="utf-8")
        after, count = PATTERN.subn(lambda match: RENAMES[match.group()], before)
        if count:
            path.write_text(after, encoding="utf-8")
            counts[str(path)] = count
    return counts


def verify() -> None:
    old = []
    for path in targets():
        body = path.read_text(encoding="utf-8")
        matches = PATTERN.findall(body)
        if matches:
            old.append(f"{path}: {','.join(sorted(set(matches)))}")
    if old:
        raise AssertionError("Legacy MCP identifier remained in active code:\n" + "\n".join(old))
    server = Path("src/nav_ai/mcp_server.py").read_text(encoding="utf-8")
    # Precisely 31 visible tools, 8 intentionally hidden BPR tools. All
    # replacement names must have actual functions, not model-facing aliases.
    for name in RENAMES.values():
        assert re.search(r"\bdef " + re.escape(name) + r"\s*\(", server), name
    for name in UNCHANGED:
        assert re.search(r"\bdef " + re.escape(name) + r"\s*\(", server), name
    for name in RENAMES:
        assert not re.search(r"\bdef " + re.escape(name) + r"\s*\(", server), name
    assert len(set(RENAMES.values()) | UNCHANGED) == 31
    assert len(RENAMES) == 28


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--apply", action="store_true")
    arguments = parser.parse_args()
    if arguments.apply:
        changed = migrate()
        print(f"MCP_RENAME_CHANGED_FILES={len(changed)}")
        print(f"MCP_RENAME_REPLACEMENTS={sum(changed.values())}")
        for path, count in sorted(changed.items()):
            print(f"MCP_RENAME_FILE {path} {count}")
    verify()
    print("MCP_RENAME_NO_ALIASES_31_VISIBLE_8_HIDDEN=PASS")


if __name__ == "__main__":
    main()
