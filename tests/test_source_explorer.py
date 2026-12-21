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


def test_find_context_returns_match_and_neighbor_lines_in_one_call(tmp_path):
    archive = tmp_path / "input/datascrip/datascrip.zip"
    archive.parent.mkdir(parents=True)
    member = "codeunit/Codeunit88777.txt"
    raw = (
        "OBJECT Codeunit 88777 Arbitrary\n"
        "PROCEDURE CheckSomething()\n"
        "  Rec.SETRANGE(Status,Status::Open);\n"
        "  Rec.SETFILTER(Code,'<>A&<>B');\n"
        "  IF Rec.FINDFIRST THEN\n"
        "    EXIT(TRUE);\n"
        "PROCEDURE Other()\n"
        "  Rec.SETFILTER(Code,'<>C&<>D');\n"
        "  EXIT(FALSE);\n"
    ).encode()
    with ZipFile(archive, "w") as zf:
        zf.writestr(member, raw)
    result = explore_source_member(
        member, data_dir=str(tmp_path), mode="find_context",
        query="SETFILTER", limit=1, context_before=2, context_after=2)
    assert result["status"] == "success"
    assert result["source_member_sha256"] == hashlib.sha256(raw).hexdigest()
    assert result["has_more"] is True
    assert result["next_start_line"] == 5
    assert result["matched_count"] == 1
    assert [row["line"] for row in result["results"]] == [2, 3, 4, 5, 6]
    assert [row["kind"] for row in result["results"]] == [
        "context", "context", "match", "context", "context"
    ]
    continued = explore_source_member(
        member, data_dir=str(tmp_path), mode="find_context",
        query="SETFILTER", start_line=result["next_start_line"],
        expected_sha256=result["source_member_sha256"],
        limit=1, context_before=1, context_after=1,
    )
    assert [row["line"] for row in continued["results"]] == [7, 8, 9]
    assert not continued["has_more"]
    assert explore_source_member(member, data_dir=str(tmp_path),
                                 mode="find_context", query="SETFILTER",
                                 context_after=13)["status"] == "invalid_context"
