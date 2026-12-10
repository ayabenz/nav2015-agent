"""Conservative business-language routing to verified persisted Datascrip artifacts."""
from __future__ import annotations

import re

from .reconstruction_registry import list_reconstructions

_PATTERNS = {
    "sales_order": (r"sales order", r"sales posting", r"posting order", r"post order", r"sales post", r"pesanan penjualan"),
    "purchase_order": (r"purchase order", r"purchasing order", r"pesanan pembelian"),
    "warehouse": (r"warehouse", r"gudang", r"wms", r"pick(?:ing)?", r"put away"),
    "sales_return": (r"sales return", r"retur penjualan", r"return sales"),
    "purchase_return": (r"purchase return", r"retur pembelian", r"return purchase"),
    "general_journal": (r"general journal", r"gen journal", r"jurnal umum"),
    "p2b": (r"p2b", r"purchase.to.bill"),
    "cross_cutting": (r"cross.cutting", r"lintas proses"),
}


def search_reconstructions(query: str, results_dir: str = "reports/datascrip/business_process",
                           limit: int = 8) -> dict:
    if not isinstance(query, str) or not query.strip() or len(query) > 1000:
        return {"status": "invalid_query"}
    if type(limit) is not int or not 1 <= limit <= 8:
        return {"status": "invalid_limit"}
    normalized = re.sub(r"[^\w]+", " ", query.casefold()).strip()
    matches = []
    for process, phrases in _PATTERNS.items():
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
    return {"status": "success", "query": query, "results": results,
            "ambiguous": len(matches) > 1,
            "trace_required": not any(x["status"] == "success" for x in results),
            "evidence_policy": "persisted_static_source_only",
            "guidance": "Read the verified artifact before tracing; distinguish alternate posting paths and unresolved coverage."}


def search_reconstruction_sections(
    query: str, artifact_id: str = "datascrip:bpr:sales_order",
    results_dir: str = "reports/datascrip/business_process", limit: int = 8,
    max_chars: int = 2400,
) -> dict:
    """Search heading-anchored excerpts after verifying the complete artifact digest."""
    from .reconstruction_registry import get_reconstruction_artifact
    if not isinstance(query, str) or not query.strip() or len(query) > 1000:
        return {"status": "invalid_query"}
    if type(limit) is not int or not 1 <= limit <= 20:
        return {"status": "invalid_limit"}
    if type(max_chars) is not int or not 1000 <= max_chars <= 10000:
        return {"status": "invalid_limit"}
    verified = get_reconstruction_artifact(artifact_id, results_dir, 1000)
    if verified["status"] != "success":
        return verified
    import hashlib
    from pathlib import Path
    path = Path(results_dir) / "reconstructed" / (verified["process"] + ".md")
    try:
        data = path.read_bytes()
        if hashlib.sha256(data).hexdigest() != verified["artifact_sha256"]:
            return {"status": "artifact_invalid", "reason": "checksum_mismatch"}
        content = data.decode("utf-8")
    except (OSError, UnicodeError):
        return {"status": "artifact_invalid", "reason": "read_failed"}
    tokens = [x for x in re.findall(r"\w+", query.casefold()) if len(x) >= 3]
    if not tokens:
        return {"status": "invalid_query"}
    lines = content.splitlines(keepends=True)
    headings = [(i, line.strip()) for i, line in enumerate(lines) if re.match(r"^#{1,6} ", line)]
    sections = []
    for n, (start, heading) in enumerate(headings):
        end = headings[n + 1][0] if n + 1 < len(headings) else len(lines)
        body = "".join(lines[start:end])
        score = sum(3 if token in heading.casefold() else 1 if token in body.casefold() else 0 for token in tokens)
        if score:
            sections.append((score, start, end, heading, body))
    sections.sort(key=lambda item: (-item[0], item[1]))
    results = [{"heading": heading, "line_start": start + 1, "line_end": end,
                "score": score, "excerpt": body[:max_chars],
                "truncated": len(body) > max_chars}
               for score, start, end, heading, body in sections[:limit]]
    return {"status": "success", "artifact_id": artifact_id,
            "artifact_sha256": verified["artifact_sha256"],
            "source_sha": verified["source_sha"], "runtime_verified": False,
            "results": results, "total_matches": len(sections)}
