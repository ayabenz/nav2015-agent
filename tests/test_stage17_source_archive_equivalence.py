from __future__ import annotations

import zipfile

from scripts.verify_candidate_canonical_source import verify_archives


def _archive(path, files):
    with zipfile.ZipFile(path, "w") as archive:
        for name, value in files.items():
            archive.writestr(name, value)


def test_stage17_3_source_archive_equivalence_is_not_fusion_permission(tmp_path):
    a, b = tmp_path / "candidate.zip", tmp_path / "canonical.zip"
    _archive(a, {"codeunit/Codeunit80.txt": "same", "page/Page42.txt": "same"})
    _archive(b, {"codeunit/Codeunit80.txt": "same", "page/Page42.txt": "same"})
    result = verify_archives(a, b)
    assert result["equivalent"] is True
    assert result["status"] == "archive_members_identical"
    assert result["fusion_allowed"] is False


def test_stage17_3_source_archive_difference_and_missing_evidence_fail_closed(tmp_path):
    a, b = tmp_path / "candidate.zip", tmp_path / "canonical.zip"
    _archive(a, {"codeunit/Codeunit80.txt": "before"})
    _archive(b, {"codeunit/Codeunit80.txt": "after", "page/Page42.txt": "new"})
    result = verify_archives(a, b)
    assert result["equivalent"] is False
    assert result["changed_members"] == ["codeunit/Codeunit80.txt"]
    assert result["missing_candidate_members"] == ["page/Page42.txt"]
    assert result["fusion_allowed"] is False
    b.unlink()
    assert verify_archives(a, b)["status"] == "unproved"


def test_stage17_3_source_archive_rejects_duplicate_members(tmp_path):
    a, b = tmp_path / "candidate.zip", tmp_path / "canonical.zip"
    with zipfile.ZipFile(a, "w") as archive:
        archive.writestr("Codeunit80.txt", "one")
        archive.writestr("Codeunit80.txt", "two")
    _archive(b, {"Codeunit80.txt": "one"})
    result = verify_archives(a, b)
    assert result["status"] == "unproved"
    assert result["fusion_allowed"] is False
