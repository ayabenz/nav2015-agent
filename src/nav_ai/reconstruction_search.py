"""Conservative business-language routing to verified persisted Datascrip artifacts."""
from __future__ import annotations

import re
from pathlib import Path

from .reconstruction_registry import list_reconstructions

_PATTERNS = {
    "sales_order": (r"sales order", r"sales posting", r"posting order", r"post order", r"sales post", r"pesanan penjualan"),
    "purchase_order": (r"purchase order", r"purchasing order", r"pesanan pembelian"),
    "warehouse": (r"warehouse", r"gudang", r"wms", r"pick(?:ing)?", r"put away"),
    "sales_return": (r"sales return", r"retur penjualan", r"return sales"),
    "purchase_return": (r"purchase return", r"retur pembelian", r"return purchase"),
    "general_journal": (r"general journal", r"gen journal", r"jurnal umum"),
    "p2b": (r"p2b", r"purchase to bill"),
    "cross_cutting": (r"cross cutting", r"lintas proses"),
}


def _catalog_patterns(results_dir):
    """Read canonical catalog aliases only for registered process keys."""
    patterns = {key: list(values) for key, values in _PATTERNS.items()}
    try:
        catalog = (Path(results_dir) / "PROCESS_REGISTRY.md").read_text(encoding="utf-8")
    except (OSError, UnicodeError):
        return patterns
    for line in catalog.splitlines():
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) != 6 or cells[0] not in patterns:
            continue
        for alias in cells[5].split(";"):
            normalized = re.sub(r"[^\w]+", " ", alias.casefold()).strip()
            if normalized:
                pattern = re.escape(normalized)
                if pattern not in patterns[cells[0]] and normalized not in patterns[cells[0]]:
                    patterns[cells[0]].append(pattern)
    return patterns


def search_reconstructions(query: str, results_dir: str = "reports/datascrip/business_process",
                           limit: int = 8) -> dict:
    if not isinstance(query, str) or not query.strip() or len(query) > 1000:
        return {"status": "invalid_query"}
    if type(limit) is not int or not 1 <= limit <= 8:
        return {"status": "invalid_limit"}
    normalized = re.sub(r"[^\w]+", " ", query.casefold()).strip()
    matches = []
    for process, phrases in _catalog_patterns(results_dir).items():
        hits = [phrase for phrase in phrases if re.search(r"(?<!\w)(?:" + phrase + r")(?!\w)", normalized)]
        if hits:
            matches.append((process, hits))
    registry = {item["process"]: item for item in list_reconstructions(results_dir)["artifacts"]}
    ranked = sorted(matches, key=lambda x: (-len(x[1]), x[0]))
    results = []
    for process, hits in ranked[:limit]:
        item = registry[process]
        results.append({"artifact_id": item["artifact_id"], "process": process,
                        "matched_terms": hits, "status": item["status"],
                        "digest_sha256": item.get("digest_sha256"),
                        "coverage_status": item.get("coverage_status"),
                        "freshness": item.get("freshness"),
                        "next_tool": "get_reconstruction_artifact" if item["status"] == "success" else None})
    related_paths = {"sales_order", "warehouse"} <= {process for process, _ in matches}
    return {"status": "success", "query": query, "results": results,
            "ambiguous": len(matches) > 1,
            "related_paths": ["sales_order", "warehouse"] if related_paths else [],
            "trace_required": not any(x["status"] == "success" for x in results),
            "evidence_policy": "persisted_static_source_only",
            "guidance": "Read the verified artifact before tracing; distinguish alternate posting paths and unresolved coverage."}




def ranked_sections_for_query(query: str, sections) -> list:
    """Prioritize relevant verified section content without losing report order for generic queries.

    Ranking only affects which sections enter a bounded answer; citation line
    positions and source verification remain attached to the original report.
    """
    stop = {"jelaskan", "alur", "proses", "posting", "order", "di", "datascrip",
            "sales", "purchase", "business", "process", "bagaimana", "how",
            "does", "flow", "warehouse", "gudang", "wms", "return", "journal",
            "retur", "penjualan", "pembelian", "untuk", "the", "dan"}
    terms = [term for term in re.findall(r"\w+", str(query).casefold())
             if len(term) >= 3 and term not in stop]
    # Posting questions need evidence from several source-object families, not
    # eight consecutive Page42/metadata sections. Round-robin stable families;
    # retain every section for stateless cursor pagination.
    sales_posting = (re.search(r"(?i)\b(?:posting|post)\b", query)
                     and re.search(r"(?i)\b(?:sales|order|pesanan)\b", query)
                     and not re.search(r"(?i)\b(?:warehouse|purchase|pembelian)\b", query))
    if sales_posting:
        families = ("Page42", "Codeunit50081", "Codeunit80", "Codeunit82",
                    "Codeunit22", "Codeunit12")
        buckets = {key: [] for key in families}
        others = []
        for index, section in enumerate(sections):
            heading = str(section.get("heading", ""))
            match = re.search(r"(?i)\b(page|codeunit)\s*(\d+)\b", heading)
            family = (match.group(1).capitalize() + str(int(match.group(2)))
                      if match else None)
            if (family not in buckets or
                    section.get("section_kind") in ("structural", "history") or
                    "object scope" in heading.casefold()):
                others.append((index, section))
            else:
                buckets[family].append((index, section))
        ordered = []
        while any(buckets.values()):
            for family in families:
                if buckets[family]:
                    ordered.append(buckets[family].pop(0)[1])
        return ordered + [section for _, section in others]
    if not terms:
        return list(sections)
    def weight(section):
        heading = section["heading"].casefold()
        body = section["body"].casefold()
        return sum(5 if term in heading else 1 if term in body else 0 for term in terms)
    # Retain stable report order for tied scores; never drop unmatched sections.
    return [section for _, section in sorted(enumerate(sections),
             key=lambda pair: (-weight(pair[1]), pair[0]))]

def search_reconstruction_sections(
    query: str, artifact_id: str = "datascrip:bpr:sales_order",
    results_dir: str = "reports/datascrip/business_process", limit: int = 8,
    max_chars: int = 2400,
) -> dict:
    """Search heading-anchored excerpts after verifying the complete artifact digest."""
    if not isinstance(query, str) or not query.strip() or len(query) > 1000:
        return {"status": "invalid_query"}
    if type(limit) is not int or not 1 <= limit <= 20:
        return {"status": "invalid_limit"}
    if type(max_chars) is not int or not 1000 <= max_chars <= 10000:
        return {"status": "invalid_limit"}
    from .reconstruction_index import indexed_sections
    indexed = indexed_sections(artifact_id, results_dir)
    if indexed["status"] != "success":
        return indexed
    tokens = [x for x in re.findall(r"\w+", query.casefold()) if len(x) >= 3]
    if not tokens:
        return {"status": "invalid_query"}
    sections = []
    for section in indexed["sections"]:
        heading = section["heading"]
        body = section["body"]
        score = sum(3 if token in heading.casefold() else 1 if token in body.casefold() else 0 for token in tokens)
        if any(ref.casefold() in query.casefold() for ref in section["object_references"]):
            score += 6
        if any(ref.casefold() in query.casefold() for ref in section["procedure_references"]):
            score += 6
        if score:
            sections.append((score, section["line_start"], section["line_end"], heading, body, section["object_references"], section["procedure_references"], section["source_object_paths"], section["candidate_paths"]))
    sections.sort(key=lambda item: (-item[0], item[1]))
    results = []
    for score, start, end, heading, body, references, procedures, source_paths, candidate_paths in sections[:limit]:
        # Preserve exact report line positions for a bounded, match-centered excerpt.
        lines = body.splitlines(keepends=True)
        match_line = next((i for i, line in enumerate(lines)
                           if i > 0 and any(token in line.casefold() for token in tokens)), 0)
        snippet_start = max(0, match_line - 1)
        snippet = ""
        snippet_end = snippet_start
        for i in range(snippet_start, len(lines)):
            if len(snippet) + len(lines[i]) > max_chars:
                if not snippet:
                    snippet = lines[i][:max_chars]
                    snippet_end = i
                break
            snippet += lines[i]
            snippet_end = i
        results.append({"heading": heading, "line_start": start, "line_end": end,
                        "excerpt_line_start": start + snippet_start,
                        "excerpt_line_end": start + snippet_end,
                        "score": score, "excerpt": snippet,
                        "truncated": snippet_start > 0 or snippet_end < len(lines) - 1
                                     or len(snippet) < len(lines[snippet_end]),
                        "object_references": references,
                        "procedure_references": procedures,
                        "source_object_paths": source_paths,
                        "candidate_paths": candidate_paths,
                        "source_line_verified": False,
                        "citation_type": "reconstruction_report_line_not_source_line"})
    return {"status": "success", "artifact_id": artifact_id,
            "artifact_sha256": indexed["artifact_sha256"],
            "source_sha": indexed["source_sha"], "cache_hit": indexed["cache_hit"],
            "runtime_verified": False,
            "results": results, "total_matches": len(sections)}
