"""Search exact original-source identifiers independently of the symbol index.

Matches every original C/AL object member, including local procedures, field
names, and references not represented in the symbol database. Generic text
search; does not encode any NAV business terms or preferred objects.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile

from nav_ai.universal_retrieval import _OBJECT


def search_original_source(term: str, archive_path: str, max_matches: int = 100) -> dict:
    if not isinstance(term, str) or len(term.strip()) < 2 or len(term) > 180:
        return {"status": "invalid_term", "matches": []}
    if not isinstance(max_matches, int) or not 1 <= max_matches <= 1000:
        return {"status": "invalid_limit", "matches": []}
    archive = Path(archive_path)
    if not archive.is_file():
        return {"status": "unavailable", "matches": []}
    term_folded = term.casefold()
    results = []
    members_searched = 0
    with ZipFile(archive) as z:
        for member in sorted(z.namelist()):
            if not _OBJECT.fullmatch(member):
                continue
            members_searched += 1
            with z.open(member) as stream:
                digest = hashlib.sha256()
                lines_seen = 0
                candidate_lines = []
                for lines_seen, raw in enumerate(stream, 1):
                    digest.update(raw)
                    if term_folded in raw.decode("utf-8-sig", "replace").casefold():
                        candidate_lines.append(lines_seen)
                source_sha = digest.hexdigest()
            for line in candidate_lines:
                if len(results) >= max_matches:
                    break
                results.append({
                    "path": member, "line": line,
                    "source_citation": f"datascrip.zip!/{member}:{line}",
                    "source_member_sha256": source_sha,
                })
            if len(results) >= max_matches:
                break
    return {
        "status": "success", "query": term, "matches": results,
        "members_searched": members_searched,
        "truncated": len(results) >= max_matches,
        "runtime_verified": False,
    }


def main():
    p = argparse.ArgumentParser()
    p.add_argument("term")
    p.add_argument("--archive", default="data/input/datascrip/datascrip.zip")
    p.add_argument("--limit", type=int, default=100)
    args = p.parse_args()
    result = search_original_source(args.term, args.archive, args.limit)
    # Metadata only. No source text in public CI logs.
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
