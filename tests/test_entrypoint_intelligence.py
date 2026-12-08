from nav_ai.analysis.entrypoint_intelligence import discover_source_entrypoints


def test_discovers_trigger_action_and_runobject_declarations(tmp_path):
    source = tmp_path / "page.txt"
    source.write_text(
        """OBJECT Page 50000 Demo Page
  PROPERTIES
    RunObject=Page 42;
  ACTIONS
    { 1 ;    ;ActionContainer;
    }
    { 2 ;1   ;Action;
      OnAction=BEGIN
        CODEUNIT.RUN(CODEUNIT::\"Demo\");
      END;
    }
  CODE
    OnOpenPage()
    BEGIN
    END;

    PROCEDURE DoWork()
    BEGIN
    END;
""",
        encoding="utf-8",
    )

    result = discover_source_entrypoints([str(source)])

    kinds = [item["entry_kind"] for item in result["entries"]]
    assert "object_launch_property" in kinds
    assert "page_action_trigger" in kinds
    assert "object_or_dataitem_trigger" in kinds
    assert result["semantics"]["runtime_invoked"] is False


def test_entrypoint_scan_supports_zip_and_reports_source_location(tmp_path):
    import zipfile

    archive_path = tmp_path / "objects.zip"
    with zipfile.ZipFile(archive_path, "w") as archive:
        archive.writestr(
            "report.txt",
            """OBJECT Report 50001 Demo Report
  CODE
    OnPreReport()
    BEGIN
    END;
""",
        )

    result = discover_source_entrypoints([str(archive_path)])
    assert result["entrypoint_count"] == 1
    entry = result["entries"][0]
    assert entry["object"] == "Report 50001"
    assert entry["trigger"] == "OnPreReport"
    assert entry["line"] == 3
    assert entry["runtime_invoked"] is False

def test_reports_absolute_line_numbers_for_multiple_objects_in_one_file(tmp_path):
    source = tmp_path / "combined.txt"
    source.write_text(
        "OBJECT Page 50010 First\n  CODE\n    OnOpenPage()\n"
        "    BEGIN\n    END;\n\n"
        "OBJECT Codeunit 50011 Second\n  CODE\n    OnRun()\n"
        "    BEGIN\n    END;\n",
        encoding="utf-8",
    )

    result = discover_source_entrypoints([str(source)])
    by_object = {item["object"]: item["line"] for item in result["entries"]}
    assert by_object["Page 50010"] == 3
    assert by_object["Codeunit 50011"] == 9


def test_reports_absolute_lines_for_runobject_and_onaction_in_combined_export(tmp_path):
    source = tmp_path / "combined_actions.txt"
    source.write_text(
        "OBJECT Page 50020 First\\n  CODE\\n    OnOpenPage()\\n"
        "    BEGIN\\n    END;\\n\\n"
        "OBJECT Page 50021 Second\\n  PROPERTIES\\n"
        "    RunObject=Page 42;\\n  ACTIONS\\n"
        "    { 7 ;    ;Action;\\n      OnAction=BEGIN\\n"
        "        MESSAGE('x');\\n      END;\\n    }\\n",
        encoding="utf-8",
    )

    result = discover_source_entrypoints([str(source)])
    second = [item for item in result["entries"] if item["object"] == "Page 50021"]
    by_kind = {item["entry_kind"]: item["line"] for item in second}
    assert by_kind["object_launch_property"] == 9
    assert by_kind["page_action_trigger"] == 12
