"""Source graph is traversed from arbitrary verified objects, without BPR."""
from zipfile import ZipFile
from nav_ai.source_graph_walk import walk_original_source_graph


def _archive(tmp_path):
    path = tmp_path / "input/datascrip/datascrip.zip"
    path.parent.mkdir(parents=True)
    with ZipFile(path, "w") as zipped:
        zipped.writestr("codeunit/Codeunit901.txt",
            "OBJECT Codeunit 901 Test\n"
            "VAR\n"
            "  Upstream : Codeunit 902;\n"
            "BEGIN\n"
            "  Upstream.Process;\n"
            "END;\n")
        zipped.writestr("codeunit/Codeunit902.txt",
            "OBJECT Codeunit 902 Test\n"
            "PROCEDURE Process()\n"
            "VAR\n"
            "  Detail : Record 903;\n"
            "BEGIN\n"
            "  Detail.VALIDATE(Status);\n"
            "END;\n")
        zipped.writestr("table/Table903.txt",
            "OBJECT Table 903 Test\nBEGIN\n  Status := 1;\nEND;\n")
    return path


def test_two_hop_original_source_traversal(tmp_path):
    _archive(tmp_path)
    result = walk_original_source_graph(
        ["codeunit/Codeunit901.txt"], data_dir=str(tmp_path),
        source_archive_sha256="a" * 64, max_depth=2)
    assert set(result["visited_objects"]) == {
        "codeunit/Codeunit901.txt", "codeunit/Codeunit902.txt",
        "table/Table903.txt"}
    assert {item["target_object"] for item in result["edges"]} >= {
        "Codeunit902", "Table903"}
    assert all(item["citation"].startswith("datascrip.zip!/")
               for item in result["edges"])
    assert all(item["call_path_verified"] is False for item in result["edges"])
    declared = [e for e in result["edges"]
                if e["target_object"] == "Codeunit902"
                and e["method"] == "Process"]
    assert len(declared) == 1
    assert declared[0]["target_method_resolution"] == "declared_in_target_source"
    assert declared[0]["target_method_citation"].endswith(":2")
    assert all(not e["runtime_verified"] for e in result["edges"])
    assert result["cfg_branch_feasibility_verified"] is False


def test_graph_budget_limits_and_missing_sources(tmp_path):
    _archive(tmp_path)
    bounded = walk_original_source_graph(["codeunit/Codeunit901.txt"],
                                          data_dir=str(tmp_path), max_depth=0)
    assert bounded["visited_objects"] == ["codeunit/Codeunit901.txt"]
    assert all(x["hop"] == 0 for x in bounded["edges"])
    assert walk_original_source_graph(["../credentials.env"], data_dir=str(tmp_path)
                                      )["status"] == "no_verified_seed"
    assert walk_original_source_graph(["codeunit/Codeunit901.txt"],
                                     data_dir="nonexistent")["status"] == "source_unavailable"


def test_same_traversal_handles_other_untouched_domain(tmp_path):
    path = tmp_path / "input/datascrip/datascrip.zip"
    path.parent.mkdir(parents=True)
    with ZipFile(path, "w") as zipped:
        zipped.writestr("report/Report918.txt",
            "OBJECT Report 918 Test\nVAR\n  Journal : Codeunit 919;\n"
            "BEGIN\n  Journal.Check;\nEND;\n")
        zipped.writestr("codeunit/Codeunit919.txt", "OBJECT Codeunit 919 Test\n")
    result = walk_original_source_graph(["report/Report918.txt"],
                                        data_dir=str(tmp_path), max_depth=1)
    assert "codeunit/Codeunit919.txt" in result["visited_objects"]


def test_late_cross_object_call_survives_large_record_reference_fanout(tmp_path):
    path = tmp_path / "input/datascrip/datascrip.zip"
    path.parent.mkdir(parents=True)
    with ZipFile(path, "w") as zipped:
        declarations = "".join(f"  Line{n} : Record {970+n};\n" for n in range(25))
        accesses = "".join(f"  Line{n}.MODIFY;\n" for n in range(25))
        zipped.writestr("codeunit/Codeunit960.txt",
            "OBJECT Codeunit 960\nVAR\n" + declarations +
            "  LastWorker : Codeunit 961;\nPROCEDURE Run()\nBEGIN\n" +
            accesses + "  LastWorker.Recalculate;\nEND;\n")
        zipped.writestr("codeunit/Codeunit961.txt",
            "OBJECT Codeunit 961\nPROCEDURE Recalculate()\nBEGIN\nEND;\n")
    graph = walk_original_source_graph(
        ["codeunit/Codeunit960.txt"], data_dir=str(tmp_path),
        max_depth=1, max_objects=6, max_edges=12)
    assert "codeunit/Codeunit961.txt" in graph["visited_objects"]
    assert any(e["target_object"] == "Codeunit961" and
               e["target_method_resolution"] == "declared_in_target_source"
               for e in graph["edges"])
    assert graph["source_archive_hash_independently_verified"] is False


def test_many_initial_seeds_leave_budget_for_unseen_graph_targets(tmp_path):
    archive = tmp_path / "input/datascrip/datascrip.zip"
    archive.parent.mkdir(parents=True)
    with ZipFile(archive, "w") as zipped:
        for number in range(970, 978):
            target = number + 20
            zipped.writestr(f"codeunit/Codeunit{number}.txt",
                f"OBJECT Codeunit {number}\nVAR\n  Worker : Codeunit {target};\n"
                "PROCEDURE Run()\nBEGIN\n  Worker.Invoke;\nEND;\n")
            zipped.writestr(f"codeunit/Codeunit{target}.txt",
                f"OBJECT Codeunit {target}\nPROCEDURE Invoke()\nBEGIN\nEND;\n")
    graph = walk_original_source_graph(
        [f"codeunit/Codeunit{n}.txt" for n in range(970, 978)],
        data_dir=str(tmp_path), max_depth=1, max_objects=9, max_edges=45)
    assert graph["seed_budget"] == 3
    assert any(path.startswith("codeunit/Codeunit99")
               for path in graph["visited_objects"])
    assert len(graph["visited_objects"]) >= 6
