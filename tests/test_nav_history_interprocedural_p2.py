"""Independent historical CALL effects with stable receiver and changing arguments.

No domain-specific object IDs or question mappings in production code.
"""
import io
import os
import sqlite3
import zipfile
from pathlib import Path
from unittest import mock

from src.nav_history.zip_history import init_db, ingest_snapshot
from src.nav_history.historical_call_impact import trace_historical_call_impact


def _zip(items):
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w") as f:
        for number, source in enumerate(items):
            f.writestr(f"object-{number}.txt", source)
    return out.getvalue()


def _callee(body="MESSAGE('same');"):
    return (
        "OBJECT Codeunit 1860 Service\n{\n"
        "  OBJECT-PROPERTIES\n  {\n   Date=01/01/27;\n  }\n"
        "  CODE\n  {\n"
        " PROCEDURE Apply(Value@1 : Integer);\n"
        " BEGIN\n" + body + "\n END;\n"
        "  }\n}\n"
    )


def _caller(body):
    return (
        "OBJECT Codeunit 1861 Gateway\n{\n"
        "  OBJECT-PROPERTIES\n  {\n   Date=01/01/27;\n  }\n"
        "  CODE\n  {\n"
        " VAR\n  Worker@1000 : Codeunit 1860;\n"
        " PROCEDURE Process();\n"
        " BEGIN\n" + body + "\n END;\n"
        "  }\n}\n"
    )


def _trace(tmp_path, old_caller, new_caller, old_callee=None, new_callee=None):
    db = tmp_path / "history.sqlite"
    first, second = "a"*40, "b"*40
    with sqlite3.connect(db) as conn:
        init_db(conn)
        ingest_snapshot(conn, first, None, "blob-1",
                        _zip([old_callee or _callee(), old_caller]),
                        "2027-01-01", "test", "baseline")
        ingest_snapshot(conn, second, first, "blob-2",
                        _zip([new_callee or _callee(), new_caller]),
                        "2027-01-02", "test", "modified")
    with mock.patch.dict(os.environ, {"NAV_HISTORY_DATABASE": str(db)}):
        return trace_historical_call_impact(first, second, "Codeunit1860", "Apply",
                                            max_depth=1, max_candidates=40)


def test_same_static_edge_changing_parameter_is_detected(tmp_path):
    result = _trace(tmp_path, _caller("Worker.Apply(FirstAmount);"),
                    _caller("Worker.Apply(SecondAmount);"))
    assert result["status"] == "success", result
    assert result["added_call_paths"] == []
    assert result["removed_call_paths"] == []
    changed = result["retained_callsite_changes"]
    assert len(changed) == 1, result
    assert changed[0]["argument_binding_changed"]
    assert changed[0]["before"]["argument_bindings"][0]["argument"] == "FirstAmount"
    assert changed[0]["after"]["argument_bindings"][0]["argument"] == "SecondAmount"
    assert not changed[0]["runtime_effect_verified"]


def test_callee_change_is_not_confused_with_caller_execution(tmp_path):
    result = _trace(tmp_path, _caller("Worker.Apply(Qty);"),
                    _caller("Worker.Apply(Qty);"),
                    old_callee=_callee("MESSAGE('old');"),
                    new_callee=_callee("MESSAGE('new');"))
    assert result["status"] == "success", result
    assert len(result["retained_callsite_changes"]) == 1
    record = result["retained_callsite_changes"][0]
    assert record["callee_source_changed"]
    assert not record["argument_binding_changed"]
    assert not record["runtime_effect_verified"]


def test_same_procedure_multiple_calls_do_not_pair_arbitrarily(tmp_path):
    result = _trace(tmp_path,
                    _caller("Worker.Apply(First);\n Worker.Apply(Second);"),
                    _caller("Worker.Apply(Third);\n Worker.Apply(Fourth);"))
    assert result["status"] == "success", result
    assert result["partial"]
    assert result["ambiguous_duplicate_callsite_identity"]
    assert result["retained_callsite_changes"] == []
    assert not result["dependency_effect_verified"]
