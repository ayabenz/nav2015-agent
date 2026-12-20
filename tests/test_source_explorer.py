"""Independent, domain-neutral source explorer controls."""
from __future__ import annotations

import hashlib
from zipfile import ZipFile

from nav_ai.source_explorer import explore_source_member


def test_progressive_navigation_of_large_custom_source_without_full_output(tmp_path):
    data = tmp_path / "data"
    archive = data / "input/datascrip/datascrip.zip"
    archive.parent.mkdir(parents=True)
    path = "codeunit/Codeunit71234.txt"
    lines = ["OBJECT Codeunit 71234 Custom Engine", "CODE",
             "  PROCEDURE ProcessCustom()", "  BEGIN"]
    lines += [f"    MyRecord.Status := '{index}';" for index in range(400)]
    lines += ["  END;", "  PROCEDURE ValidateCustom()", "  BEGIN",
              "    ERROR('Custom validation failed');", "  END;"]
    raw = ("\n".join(lines) + "\n").encode()
    with ZipFile(archive, "w") as zf:
        zf.writestr(path, raw)
    digest = hashlib.sha256(raw).hexdigest()
    overview = explore_source_member(path, data_dir=str(data), mode="outline", limit=2)
    assert overview["status"] == "success"
    assert overview["source_member_sha256"] == digest
    assert overview["has_more"]
    assert len(overview["results"]) == 2
    continued = explore_source_member(
        path, data_dir=str(data), mode="outline",
        start_line=overview["next_start_line"], limit=4, expected_sha256=digest,
    )
    assert any("ValidateCustom" in v["text"] for v in continued["results"])
    found = explore_source_member(path, data_dir=str(data), mode="find",
                                  query="Custom validation failed", limit=5)
    assert len(found["results"]) == 1
    at = found["results"][0]["line"]
    excerpt = explore_source_member(path, data_dir=str(data), mode="read",
                                    start_line=at, limit=1)
    assert "ERROR(" in excerpt["results"][0]["text"]
    assert excerpt["results"][0]["citation"] == f"datascrip.zip!/{path}:{at}"
    assert excerpt["returned"] == 1
    assert len(str(excerpt)) < 1000
    assert explore_source_member(path, data_dir=str(data),
                                 expected_sha256="f" * 64)["status"] == "source_sha_mismatch"


def test_source_explorer_fail_closed_on_unsafe_paths_and_missing_evidence(tmp_path):
    for path in ("../credentials", "codeunit/../../etc/passwd", "not_an_object",
                 "codeunit/CodeunitX.txt"):
        result = explore_source_member(path, data_dir=str(tmp_path))
        assert result["status"] == "invalid_source_path"
    assert explore_source_member("table/Table70001.txt", data_dir=str(tmp_path))["status"] == "source_unavailable"
    assert explore_source_member("table/Table70001.txt", data_dir=str(tmp_path),
                                 mode="find", query="")["status"] == "invalid_query"
    assert explore_source_member("table/Table70001.txt", data_dir=str(tmp_path),
                                 limit=0)["status"] == "invalid_limit"
