from __future__ import annotations

import argparse
import hashlib
import json
import re
import sqlite3
import zipfile
from pathlib import Path
from typing import Any

OBJECT_HEADER_RE = re.compile(
    r"(?im)^\s*OBJECT\s+([A-Z][A-Z0-9]*)\s+(\d+)\b[^\r\n]*"
)
PROCEDURE_RE = re.compile(
    r"(?im)^\s*(?:LOCAL\s+)?PROCEDURE\s+([A-Za-z_][A-Za-z0-9_]*)\s*(?:@\s*\d+)?\s*\("
)


def _object_from_archive(
    archive_path: str | Path, object_type: str, object_id: int
) -> dict[str, Any]:
    archive_path = Path(archive_path)
    if archive_path.is_dir():
        manifest = json.loads((archive_path.parent / "manifest.json").read_text(encoding="utf-8"))
        for record in manifest.get("objects", []):
            if str(record.get("type", "")).casefold() != object_type.casefold() or int(record.get("id", -1)) != object_id:
                continue
            member = str(record["source_member"])
            block = (archive_path.parent / record["path"]).read_text(encoding="utf-8")
            header_match = OBJECT_HEADER_RE.search(block)
            code_match = re.search(r"(?im)^\\s*CODE\\s*$", block)
            code = block[code_match.end():] if code_match else block
            procedures = list(dict.fromkeys(PROCEDURE_RE.findall(code)))
            return {
                "found": True, "archive": str(archive_path), "archive_member": member,
                "header": header_match.group(0).strip() if header_match else None,
                "sha256": hashlib.sha256(block.encode("utf-8")).hexdigest(),
                "procedure_count": len(procedures), "procedures": procedures,
            }
        return {
            "found": False, "archive": str(archive_path), "archive_member": None,
            "header": None, "sha256": None, "procedure_count": 0, "procedures": [],
        }
    with zipfile.ZipFile(archive_path) as archive:
        members = [
            name for name in archive.namelist()
            if not name.endswith("/") and name.lower().endswith(".txt")
        ]
        for member in sorted(members):
            raw = archive.read(member)
            text = raw.decode("utf-8-sig", errors="replace")
            matches = list(OBJECT_HEADER_RE.finditer(text))
            for index, match in enumerate(matches):
                found_type = match.group(1).casefold()
                found_id = int(match.group(2))
                if found_type != object_type.casefold() or found_id != object_id:
                    continue
                end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
                block = text[match.start():end]
                code_match = re.search(r"(?im)^\s*CODE\s*$", block)
                code = block[code_match.end():] if code_match else block
                procedures = list(dict.fromkeys(
                    name for name in PROCEDURE_RE.findall(code)
                ))
                return {
                    "found": True,
                    "archive": str(archive_path),
                    "archive_member": member,
                    "header": match.group(0).strip(),
                    "sha256": hashlib.sha256(block.encode("utf-8")).hexdigest(),
                    "procedure_count": len(procedures),
                    "procedures": procedures,
                }
    return {
        "found": False,
        "archive": str(archive_path),
        "archive_member": None,
        "header": None,
        "sha256": None,
        "procedure_count": 0,
        "procedures": [],
    }


def _graph_procedures(graph_db: str | Path, object_node: str) -> list[dict[str, Any]]:
    with sqlite3.connect(str(graph_db)) as connection:
        columns = {
            row[1] for row in connection.execute("PRAGMA table_info(procedures)")
        }
        required = {"node", "object_node", "name"}
        if not required.issubset(columns):
            raise ValueError(
                "Dependency graph procedures table is missing required columns: "
                + ", ".join(sorted(required - columns))
            )
        optional = ["line", "is_local", "origin"]
        selected = ["node", "name"] + [name for name in optional if name in columns]
        sql = (
            "SELECT " + ", ".join(selected)
            + " FROM procedures WHERE object_node = ? OR lower(object_node) LIKE ? "
            + "ORDER BY name, node"
        )
        rows = connection.execute(sql, (object_node, object_node.casefold() + "%")).fetchall()
    result = []
    for row in rows:
        item = dict(zip(selected, row))
        result.append(item)
    return result


def audit_codeunit_9180(
    datascrip_archive: str | Path,
    original_archive: str | Path,
    graph_db: str | Path,
) -> dict[str, Any]:
    object_type, object_id = "Codeunit", 9180
    object_node = f"{object_type} {object_id}"
    datascrip = _object_from_archive(datascrip_archive, object_type, object_id)
    original = _object_from_archive(original_archive, object_type, object_id)
    graph_procedures = _graph_procedures(graph_db, object_node)

    normalize = lambda values: {str(value).casefold() for value in values}
    datascrip_names = normalize(datascrip["procedures"])
    original_names = normalize(original["procedures"])
    graph_names = normalize(item["name"] for item in graph_procedures)

    source_not_indexed = sorted(datascrip_names - graph_names)
    graph_not_in_source = sorted(graph_names - datascrip_names)
    return {
        "object": object_node,
        "datascrip_source": datascrip,
        "original_source": original,
        "graph": {
            "procedure_count": len(graph_procedures),
            "procedures": graph_procedures,
        },
        "comparison": {
            "datascrip_vs_original": {
                "datascrip_only": sorted(datascrip_names - original_names),
                "original_only": sorted(original_names - datascrip_names),
            },
            "datascrip_vs_graph": {
                "source_not_indexed": source_not_indexed,
                "graph_not_in_source": graph_not_in_source,
            },
        },
        "graph_matches_source": not source_not_indexed and not graph_not_in_source,
        "runtime_invoked": False,
        "execution_order_proven": False,
    }


def render_codeunit_9180_markdown(result: dict[str, Any]) -> str:
    lines = [
        "# Codeunit 9180 — Source and Procedure-Index Audit",
        "",
        "This is a static comparison of the Datascrip export, original NAV export, and dependency-graph procedure index.",
        "",
        f"- Datascrip source found: {result['datascrip_source']['found']}",
        f"- Original source found: {result['original_source']['found']}",
        f"- Datascrip procedure declarations: {result['datascrip_source']['procedure_count']}",
        f"- Original procedure declarations: {result['original_source']['procedure_count']}",
        f"- Dependency-graph procedures: {result['graph']['procedure_count']}",
        "",
        "## Source archive comparison",
        "",
        f"- Datascrip-only declarations: {', '.join(result['comparison']['datascrip_vs_original']['datascrip_only']) or 'None'}",
        f"- Original-only declarations: {', '.join(result['comparison']['datascrip_vs_original']['original_only']) or 'None'}",
        "",
        "## Datascrip source versus dependency graph",
        "",
        f"- Source declarations not indexed: {', '.join(result['comparison']['datascrip_vs_graph']['source_not_indexed']) or 'None'}",
        f"- Graph procedures absent from Datascrip source: {', '.join(result['comparison']['datascrip_vs_graph']['graph_not_in_source']) or 'None'}",
        "",
        "## Datascrip procedure declarations",
        "",
    ]
    lines.extend(f"- {name}" for name in result["datascrip_source"]["procedures"])
    lines.extend(["", "## Dependency-graph procedure entries", ""])
    lines.extend(
        f"- {item['name']} ({item['node']})"
        for item in result["graph"]["procedures"]
    )
    lines.extend([
        "",
        "## Evidence boundary",
        "",
        "Procedure declarations and graph entries are static evidence only. They do not prove runtime invocation or execution order.",
        "",
    ])
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Compare NAV Codeunit 9180 procedure declarations with original source and depgraph."
    )
    parser.add_argument("--datascrip-archive", required=True, help="Verified source-object cache directory (or legacy ZIP)")
    parser.add_argument("--original-archive", required=True)
    parser.add_argument("--graph-db", required=True)
    parser.add_argument("--output-dir", required=True)
    args = parser.parse_args()

    result = audit_codeunit_9180(
        args.datascrip_archive, args.original_archive, args.graph_db
    )
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    json_path = output_dir / "codeunit_9180_source_audit.json"
    markdown_path = output_dir / "codeunit_9180_source_audit.md"
    json_path.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    markdown_path.write_text(render_codeunit_9180_markdown(result), encoding="utf-8")
    print(
        f"Codeunit 9180: Datascrip={result['datascrip_source']['procedure_count']}, "
        f"Original={result['original_source']['procedure_count']}, "
        f"Graph={result['graph']['procedure_count']}"
    )
    print(f"Wrote {json_path} and {markdown_path}")
    if not result["graph_matches_source"]:
        missing = result["comparison"]["datascrip_vs_graph"]["source_not_indexed"]
        extra = result["comparison"]["datascrip_vs_graph"]["graph_not_in_source"]
        print(f"Procedure-index mismatch: source_not_indexed={len(missing)}, graph_not_in_source={len(extra)}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
