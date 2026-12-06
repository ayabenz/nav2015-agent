from nav_ai.analysis.trace_filters import analyze_trace_filter_edges


def _source(text, path):
    from nav_ai.analysis.parser import parse_nav_text

    parsed = parse_nav_text(text, path)
    return {
        "status": "resolved",
        "source_path": path,
        "source_label": path,
        "object_name": parsed["object"]["name"],
        "raw_block": text,
        "procedures": {
            item["name"].casefold(): {"name": item["name"]}
            for item in parsed.get("procedures", [])
        },
    }


def test_object_to_entry_procedure_edge_is_classified_not_failed():
    result = analyze_trace_filter_edges(
        [{"src": "Codeunit 50020", "dst": "Codeunit 50020.Run"}],
        {},
    )
    assert result["edge_count"] == 1
    assert result["edges"][0]["status"] == "object_entrypoint"
    assert result["analyzed_edge_count"] == 0
    assert result["runtime_evaluated"] is False


def test_same_object_unqualified_call_propagates_record_filter_and_lookup():
    source = """OBJECT Codeunit 50020 Local Filter Calls
    {
      CODE
      {
        VAR
          Header@1 : Record 36;

        PROCEDURE Run@2();
        BEGIN
          MutateHeader(Header);
        END;

        PROCEDURE MutateHeader@3(VAR SalesHeader@4 : Record 36);
        BEGIN
          SalesHeader.SETRANGE("No.", '1000');
          SalesHeader.FINDFIRST;
        END;
      }
    }"""
    catalog = {
        ("codeunit", 50020): [_source(source, "local-filter.txt")],
    }
    result = analyze_trace_filter_edges(
        [{"src": "Codeunit 50020.Run", "dst": "Codeunit 50020.MutateHeader"}],
        catalog,
    )
    edge = result["edges"][0]
    assert edge["status"] == "analyzed"
    assert edge["call_binding"]["call_sites"][0]["evidence"] == "same_object_unqualified_call_syntax"
    assert edge["caller_filter_effect_map"]
    propagated = next(iter(edge["caller_filter_effect_map"].values()))[0]
    assert propagated["record_variable"] == "Header"
    assert propagated["operation"] == "SETRANGE"
    assert edge["caller_lookup_effect_map"]
    lookup = next(iter(edge["caller_lookup_effect_map"].values()))[0]
    assert lookup["record_variable"] == "Header"
    assert lookup["operation"] == "FINDFIRST"
    assert lookup["runtime_evaluated"] is False



def test_edge_status_counts_distinguish_analyzed_unmatched_and_entrypoint():
    result = analyze_trace_filter_edges(
        [
            {"src": "Codeunit 50020", "dst": "Codeunit 50020.Run"},
            {"src": "Codeunit 50020.Run", "dst": "Codeunit 50020.Missing"},
        ],
        {},
    )
    assert result["edge_count"] == 2
    assert result["analyzed_edge_count"] == 0
    assert result["object_entrypoint_count"] == 1
    assert result["no_matching_direct_call_count"] == 0
    assert result["status_counts"] == {"object_entrypoint": 1, "source_unavailable": 1}
