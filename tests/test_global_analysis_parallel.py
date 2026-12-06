import sqlite3
import zipfile

from nav_ai.analysis.global_analysis_parallel import build_parallel_entrypoint_evidence


def test_global_analysis_reads_archive_once_and_uses_six_workers(tmp_path):
    archive = tmp_path / "objects.zip"
    objects = []
    for object_id in range(50000, 50006):
        objects.append(
            f"OBJECT Codeunit {object_id} Demo{object_id}\n"
            "  CODE\n"
            "    OnRun()\n"
            "    BEGIN\n"
            "    END;\n"
        )
    with zipfile.ZipFile(archive, "w") as source:
        source.writestr("combined.txt", "\n".join(objects))

    graph_path = tmp_path / "depgraph.db"
    with sqlite3.connect(graph_path) as graph:
        graph.executescript(
            """
            CREATE TABLE objects (id INTEGER, node TEXT, type TEXT, name TEXT);
            CREATE TABLE procedures (node TEXT, object_node TEXT, name TEXT);
            CREATE TABLE edges (src TEXT, dst TEXT, kind TEXT);
            """
        )
        graph.executemany(
            "INSERT INTO objects (id, node, type, name) VALUES (?, ?, ?, ?)",
            [
                (object_id, f"Codeunit {object_id}", "Codeunit", f"Demo{object_id}")
                for object_id in range(50000, 50006)
            ],
        )

    with sqlite3.connect(graph_path) as graph:
        graph.row_factory = sqlite3.Row
        entrypoints, bodies, extended, execution = build_parallel_entrypoint_evidence(
            graph, [str(archive)], progress=lambda _message: None
        )

    assert execution["archive_read_once"] is True
    assert execution["source_txt_members_read"] == 1
    assert execution["source_objects_split"] == 6
    assert execution["worker_count"] == 6
    assert execution["worker_shard_object_counts"] == [1, 1, 1, 1, 1, 1]
    assert entrypoints["entrypoint_count"] == 6
    assert bodies["entry_body_count"] == 6
    assert extended["counts"]["event_subscribers"] == 0
