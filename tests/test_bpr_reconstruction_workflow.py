import hashlib
import importlib.util
import json
import tempfile
import sys
import unittest
import zipfile
from pathlib import Path

SCRIPT=Path(__file__).resolve().parents[1]/"scripts/workflows/reconstruct_business_process.py"
sys.path.insert(0,str(SCRIPT.parent))
spec=importlib.util.spec_from_file_location("bpr_runner",SCRIPT)
mod=importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

class ReconstructionTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        base=Path(self.tmp.name)
        self.root=base/"reports"
        (self.root/"candidates").mkdir(parents=True)
        self.archive=base/"source.zip"
        with zipfile.ZipFile(self.archive,"w") as z:
            z.writestr("codeunit/Codeunit80.txt","OBJECT Codeunit 80")
            z.writestr("page/Page42.txt","OBJECT Page 42")
        self.report=b"# Codeunit 80\nCALL posting shipment validation\n"
        (self.root/"candidates/Codeunit_80.md").write_bytes(self.report)
        record={"status":"completed","source_sha":"commit","global_analysis_fingerprint":"global","analysis_fingerprint":"analysis","report":"candidates/Codeunit_80.md","report_sha256":hashlib.sha256(self.report).hexdigest()}
        self.manifest={"source_sha":"commit","global_analysis_fingerprint":"global","analysis_fingerprint":"analysis","candidates":{"Codeunit 80":record}}
        (self.root/"candidate_manifest.json").write_text(json.dumps(self.manifest))
    def test_incremental_and_full(self):
        first=mod.reconstruct(self.root,self.archive,"selected","sales_return")
        self.assertTrue(first["sales_return"]["status"].startswith("partial_source_traced"))
        path=self.root/"reconstructed/sales_return.md"
        self.assertIn("Codeunit 80",path.read_text())
        before=path.stat().st_mtime_ns
        mod.reconstruct(self.root,self.archive,"incremental","sales_return")
        self.assertEqual(path.stat().st_mtime_ns,before)
        mod.reconstruct(self.root,self.archive,"full","sales_return")
        self.assertEqual(first["sales_return"]["fingerprint"],json.loads((self.root/"reconstruction_state.json").read_text())["processes"]["sales_return"]["fingerprint"])
    def test_source_parser_procedure_and_typed_dispatch(self):
        from bpr_source_reconstruction import extract
        with zipfile.ZipFile(self.archive,"w") as z:
            z.writestr("codeunit/Codeunit80.txt", """OBJECT Codeunit 80 Sales-Post
  SalesPost@1 : Codeunit 90;
PROCEDURE RunPosting@12();
BEGIN
  SalesPost.RUN(Rec);
  TESTFIELD("Posting Date");
  IF Ready THEN
    COMMIT;
END;
""")
            z.writestr("codeunit/Codeunit90.txt", """OBJECT Codeunit 90 Purch.-Post
PROCEDURE DoPosting@1();
BEGIN
  INSERT(TRUE);
END;
""")
        evidence=extract(self.archive,["Codeunit 80"],max_nodes=100)
        self.assertIn("Codeunit 90",[e["to"] for e in evidence["edges"] if e["resolution"]=="typed_variable"])
        self.assertTrue(any(n["procedure"]=="RunPosting" for n in evidence["nodes"]))
        self.assertEqual(evidence["invalid_evidence_count"],0)
        self.assertGreater(evidence["source_lines_checked"],0)
        from bpr_source_reconstruction import markdown
        report="\n".join(markdown(evidence))
        self.assertIn("Procedure-local source order",report)
        self.assertLess(report.index("TESTFIELD"),report.index("COMMIT"))
        order_edges=[e for e in evidence["edges"] if e["resolution"]=="source_order_only"]
        self.assertTrue(order_edges)
        self.assertTrue(all(e["to"].startswith("Codeunit 80:") or e["to"].startswith("Codeunit 90:") for e in order_edges))
        self.assertIn("not CFG or runtime reachability",report)
        posting=next(n for n in evidence["nodes"] if n["procedure"]=="RunPosting")
        self.assertGreaterEqual(posting["control_flow"]["if_count"],1)
        self.assertEqual(posting["control_flow"]["structure"],"static_ast")
        commits=[s for s in posting["statements"] if "transaction_boundary" in s["semantic"]]
        self.assertTrue(commits)
        self.assertEqual(commits[0]["branch_context"]["branch"],"if_true")
        self.assertIn("Branch-associated source effects",report)

    def test_typed_record_lineage(self):
        from bpr_source_reconstruction import extract, markdown
        with zipfile.ZipFile(self.archive,"w") as z:
            z.writestr("codeunit/Codeunit80.txt", """OBJECT Codeunit 80 Sales-Post
  GLEntry@1 : Record 17;
PROCEDURE Post@1();
BEGIN
  GLEntry.INSERT(TRUE);
  UnknownRec.MODIFY(TRUE);
END;
""")
        evidence=extract(self.archive,["Codeunit 80"])
        operations=[op for node in evidence["nodes"] for stmt in node["statements"] for op in stmt["record_operations"]]
        self.assertTrue(any(op["table"]=="Table 17" and op["resolution"]=="typed_record" for op in operations))
        self.assertTrue(any(op["table"] is None and op["resolution"]=="unresolved_record_receiver" for op in operations))
        self.assertIn("Table 17","\\n".join(markdown(evidence)))

    def test_local_record_shadowing_and_table_rec(self):
        from bpr_source_reconstruction import extract
        with zipfile.ZipFile(self.archive,"w") as z:
            z.writestr("table/Table17.txt", """OBJECT Table 17 G/L Entry
PROCEDURE Post@1();
VAR
  Entry@1 : Record 21;
BEGIN
  Entry.INSERT(TRUE);
  Rec.MODIFY(TRUE);
END;
PROCEDURE Other@2();
BEGIN
  Entry.DELETE(TRUE);
END;
""")
        evidence=extract(self.archive,["Table 17"])
        post=next(n for n in evidence["nodes"] if n["procedure"]=="Post")
        other=next(n for n in evidence["nodes"] if n["procedure"]=="Other")
        post_ops=[o for s in post["statements"] for o in s["record_operations"]]
        other_ops=[o for s in other["statements"] for o in s["record_operations"]]
        self.assertTrue(any(o["table"]=="Table 21" and o["resolution"]=="typed_record" for o in post_ops))
        self.assertTrue(any(o["table"]=="Table 17" and o["resolution"]=="implicit_table_rec" for o in post_ops))
        self.assertTrue(any(o["table"] is None for o in other_ops))

    def test_local_call_effect_provenance_without_duplicate_object_scope(self):
        from bpr_source_reconstruction import extract, markdown
        with zipfile.ZipFile(self.archive,"w") as z:
            z.writestr("codeunit/Codeunit80.txt", """OBJECT Codeunit 80 Sales-Post
  GLEntry@1 : Record 17;
PROCEDURE RunPosting@1();
BEGIN
  PostLedger();
END;
PROCEDURE PostLedger@2();
BEGIN
  GLEntry.INSERT(TRUE);
END;
""")
        evidence=extract(self.archive,["Codeunit 80"])
        calls=[e for e in evidence["edges"] if e["resolution"]=="local" and e["to"]=="Codeunit 80.PostLedger"]
        self.assertTrue(calls)
        self.assertTrue(any(effect["table"]=="Table 17" for e in calls for effect in e["callee_record_effects"]))
        scope=next(n for n in evidence["nodes"] if n["object"]=="Codeunit 80" and n["procedure"] is None)
        self.assertFalse(any("GLEntry.INSERT" in s["text"] for s in scope["statements"]))
        self.assertIn("Local callsite to callee record effects","\\n".join(markdown(evidence)))

    def test_cross_object_dispatch_inventory_not_execution(self):
        from bpr_source_reconstruction import extract, markdown
        with zipfile.ZipFile(self.archive,"w") as z:
            z.writestr("codeunit/Codeunit80.txt", """OBJECT Codeunit 80 Sales-Post
  Posting@1 : Codeunit 90;
PROCEDURE Post@1();
BEGIN
  Posting.RUN(Rec);
END;
""")
            z.writestr("codeunit/Codeunit90.txt", """OBJECT Codeunit 90 Posting
  GLEntry@1 : Record 17;
PROCEDURE InsertLedger@1();
BEGIN
  GLEntry.INSERT(TRUE);
END;
""")
        evidence=extract(self.archive,["Codeunit 80"])
        dispatch=[e for e in evidence["edges"] if e["resolution"]=="typed_variable" and e["to"]=="Codeunit 90"]
        self.assertTrue(dispatch)
        self.assertTrue(any(x["table"]=="Table 17" for e in dispatch for x in e["target_record_effects"]))
        self.assertTrue(all(e["effect_provenance"]=="static_target_object_inventory_only" for e in dispatch))
        self.assertIn("not proven execution","\\n".join(markdown(evidence)))

    def test_branch_contained_callsite_edge(self):
        from bpr_source_reconstruction import extract, markdown
        with zipfile.ZipFile(self.archive,"w") as z:
            z.writestr("codeunit/Codeunit80.txt", """OBJECT Codeunit 80 Sales-Post
PROCEDURE Post@1();
BEGIN
  IF Ready THEN
    PostLedger();
END;
PROCEDURE PostLedger@2();
BEGIN
  COMMIT;
END;
""")
        evidence=extract(self.archive,["Codeunit 80"])
        calls=[e for e in evidence["edges"] if e["resolution"]=="local" and e["to"]=="Codeunit 80.PostLedger"]
        self.assertTrue(calls)
        self.assertEqual(calls[0]["path_context_status"],"static_branch_containment")
        self.assertEqual(calls[0]["branch_context"]["branch"],"if_true")
        self.assertIn("Callsite path conditions","\\n".join(markdown(evidence)))

    def test_nested_callsite_branch_chain(self):
        from bpr_source_reconstruction import extract, markdown
        with zipfile.ZipFile(self.archive,"w") as z:
            z.writestr("codeunit/Codeunit80.txt", """OBJECT Codeunit 80 Sales-Post
PROCEDURE Post@1();
BEGIN
  IF Ready THEN BEGIN
    IF HasStock THEN BEGIN
      PostLedger();
    END;
  END;
END;
PROCEDURE PostLedger@2();
BEGIN
  COMMIT;
END;
""")
        evidence=extract(self.archive,["Codeunit 80"])
        calls=[e for e in evidence["edges"] if e["resolution"]=="local" and e["to"]=="Codeunit 80.PostLedger"]
        self.assertTrue(calls)
        self.assertEqual(calls[0]["path_context_status"],"static_branch_containment")
        self.assertGreaterEqual(len(calls[0]["branch_context_chain"]),2)
        self.assertIn("satisfiability unknown","\\n".join(markdown(evidence)))

    def test_guarded_local_call_record_effect(self):
        from bpr_source_reconstruction import extract, markdown
        with zipfile.ZipFile(self.archive,"w") as z:
            z.writestr("codeunit/Codeunit80.txt", """OBJECT Codeunit 80 Sales-Post
  GLEntry@1 : Record 17;
PROCEDURE Post@1();
BEGIN
  IF Ready THEN
    PostLedger();
END;
PROCEDURE PostLedger@2();
BEGIN
  GLEntry.INSERT(TRUE);
END;
""")
        evidence=extract(self.archive,["Codeunit 80"])
        edges=[e for e in evidence["edges"] if e["resolution"]=="local" and e["to"]=="Codeunit 80.PostLedger"]
        self.assertTrue(edges)
        effects=edges[0]["guarded_record_effects"]
        self.assertTrue(any(x["table"]=="Table 17" and x["guard_chain"] for x in effects))
        self.assertTrue(all(x["provenance"]=="static_callee_source_effect_not_execution" for x in effects))
        self.assertIn("Guarded ledger/record effects","\\n".join(markdown(evidence)))

    def test_guarded_cross_object_dispatch_record_effect(self):
        from bpr_source_reconstruction import extract
        with zipfile.ZipFile(self.archive,"w") as z:
            z.writestr("codeunit/Codeunit80.txt", """OBJECT Codeunit 80 Sales-Post
  Posting@1 : Codeunit 90;
PROCEDURE Post@1();
BEGIN
  IF Ready THEN
    Posting.RUN(Rec);
END;
""")
            z.writestr("codeunit/Codeunit90.txt", """OBJECT Codeunit 90 Purchase-Post
  GLEntry@1 : Record 17;
PROCEDURE InsertLedger@1();
BEGIN
  GLEntry.INSERT(TRUE);
END;
""")
        evidence=extract(self.archive,["Codeunit 80"])
        calls=[e for e in evidence["edges"] if e["resolution"]=="typed_variable" and e["to"]=="Codeunit 90"]
        self.assertTrue(calls)
        effects=calls[0]["guarded_record_effects"]
        self.assertTrue(any(e["table"]=="Table 17" and e["guard_chain"] for e in effects))
        self.assertTrue(all(e["provenance"]=="static_target_object_inventory_not_entrypoint_or_execution" for e in effects))

    def test_case_arm_labels_are_safe_for_static_guard_rendering(self):
        from unittest.mock import patch
        from bpr_source_reconstruction import conditional_structure
        ast={"nodes":[{"type":"case","line_start":3,"expression":"Mode",
                       "arms":[{"labels":["Ship","Invoice"],
                                "body":{"type":"block","line_start":4,"line_end":6}}]}],
             "diagnostics":[]}
        with patch("nav_ai.analysis.control_flow.analyze_control_flow",return_value=ast):
            structure=conditional_structure(["BEGIN","CASE Mode OF","END;","DoPost();","END;"],0,5)
        self.assertEqual(structure["case_count"],1)
        self.assertIn("Ship",structure["branch_spans"][0]["predicate"])
        self.assertIn("Invoice",structure["branch_spans"][0]["predicate"])

    def test_local_codeunit_variable_shadows_global_dispatch(self):
        from bpr_source_reconstruction import extract
        with zipfile.ZipFile(self.archive,"w") as z:
            z.writestr("codeunit/Codeunit80.txt", """OBJECT Codeunit 80 Sales-Post
  Posting@1 : Codeunit 90;
PROCEDURE Post@1();
VAR
  Posting@2 : Codeunit 22;
BEGIN
  Posting.RUN(Rec);
END;
PROCEDURE Other@2();
BEGIN
  Posting.RUN(Rec);
END;
""")
            z.writestr("codeunit/Codeunit22.txt","OBJECT Codeunit 22 Item Jnl.-Post Line")
            z.writestr("codeunit/Codeunit90.txt","OBJECT Codeunit 90 Purch.-Post")
        evidence=extract(self.archive,["Codeunit 80"])
        edges=[e for e in evidence["edges"] if e["resolution"]=="typed_variable" and e["from"]=="Codeunit 80"]
        post=[e for e in edges if e["from_procedure"]=="Post"]
        other=[e for e in edges if e["from_procedure"]=="Other"]
        self.assertEqual([e["to"] for e in post],["Codeunit 22"])
        self.assertEqual([e["to"] for e in other],["Codeunit 90"])

    def test_codeunit_run_onrun_effects_separate_from_object_inventory(self):
        from bpr_source_reconstruction import extract, markdown
        with zipfile.ZipFile(self.archive,"w") as z:
            z.writestr("codeunit/Codeunit80.txt", """OBJECT Codeunit 80 Sales-Post
PROCEDURE Post@1();
BEGIN
  CODEUNIT.RUN(90);
END;
""")
            z.writestr("codeunit/Codeunit90.txt", """OBJECT Codeunit 90 Purch.-Post
  GLEntry@1 : Record 17;
  OtherEntry@2 : Record 21;
PROCEDURE OnRun@1();
BEGIN
  GLEntry.INSERT(TRUE);
END;
PROCEDURE Other@2();
BEGIN
  OtherEntry.INSERT(TRUE);
END;
""")
        evidence=extract(self.archive,["Codeunit 80"])
        edge=next(e for e in evidence["edges"] if e["resolution"]=="numeric" and e["to"]=="Codeunit 90")
        self.assertEqual(edge["target_entrypoint"],"OnRun")
        self.assertEqual([e["table"] for e in edge["entrypoint_record_effects"]],["Table 17"])
        self.assertIn("Table 21",[e["table"] for e in edge["target_record_effects"]])
        self.assertIn("Cross-object OnRun entrypoint source","\\n".join(markdown(evidence)))

    def test_onrun_local_reachability_excludes_unrelated_procedures(self):
        from bpr_source_reconstruction import extract
        with zipfile.ZipFile(self.archive,"w") as z:
            z.writestr("codeunit/Codeunit80.txt", """OBJECT Codeunit 80 Sales-Post
PROCEDURE Post@1();
BEGIN
  CODEUNIT.RUN(90);
END;
""")
            z.writestr("codeunit/Codeunit90.txt", """OBJECT Codeunit 90 Purch.-Post
  GLEntry@1 : Record 17;
  OtherEntry@2 : Record 21;
PROCEDURE OnRun@1();
BEGIN
  PostLedger();
END;
PROCEDURE PostLedger@2();
BEGIN
  GLEntry.INSERT(TRUE);
END;
PROCEDURE Unrelated@3();
BEGIN
  OtherEntry.INSERT(TRUE);
END;
""")
        evidence=extract(self.archive,["Codeunit 80"])
        edge=next(e for e in evidence["edges"] if e["resolution"]=="numeric" and e["to"]=="Codeunit 90")
        self.assertEqual(edge["onrun_local_reachability_status"],"bounded_static_local_graph")
        self.assertEqual([e["table"] for e in edge["onrun_local_reachable_effects"]],["Table 17"])
        self.assertIn("Table 21",[e["table"] for e in edge["target_record_effects"]])

    def test_onrun_local_coverage_reports_missing_source_node(self):
        from bpr_source_reconstruction import extract
        with zipfile.ZipFile(self.archive,"w") as z:
            z.writestr("codeunit/Codeunit80.txt", """OBJECT Codeunit 80 Sales-Post
PROCEDURE Post@1();
BEGIN
  CODEUNIT.RUN(90);
END;
""")
            z.writestr("codeunit/Codeunit90.txt", """OBJECT Codeunit 90 Purch.-Post
PROCEDURE OnRun@1();
BEGIN
  PostLedger();
END;
PROCEDURE PostLedger@2();
BEGIN
  COMMIT;
END;
""")
        evidence=extract(self.archive,["Codeunit 80"],max_nodes=4)
        edge=next(e for e in evidence["edges"] if e["resolution"]=="numeric" and e["to"]=="Codeunit 90")
        self.assertEqual(edge["onrun_local_reachability_status"],"incomplete")
        self.assertTrue(any(g["reason"]=="procedure_source_not_visited"
                            for g in edge["onrun_local_reachability_gaps"]))

    def test_nav_onrun_trigger_syntax_is_recognized(self):
        from bpr_source_reconstruction import extract
        with zipfile.ZipFile(self.archive,"w") as z:
            z.writestr("codeunit/Codeunit80.txt", """OBJECT Codeunit 80 Sales-Post
PROCEDURE Post@1();
BEGIN
  CODEUNIT.RUN(90);
END;
""")
            z.writestr("codeunit/Codeunit90.txt", """OBJECT Codeunit 90 Purch.-Post
  GLEntry@1 : Record 17;
OnRun=BEGIN
  PostLedger();
END;
PROCEDURE PostLedger@1();
BEGIN
  GLEntry.INSERT(TRUE);
END;
""")
        evidence=extract(self.archive,["Codeunit 80"])
        edge=next(e for e in evidence["edges"] if e["resolution"]=="numeric" and e["to"]=="Codeunit 90")
        self.assertEqual(edge["target_entrypoint_status"],"source_procedure_found")
        self.assertEqual([e["table"] for e in edge["onrun_local_reachable_effects"]],["Table 17"])

    def test_onrun_unresolved_record_receiver_is_incomplete_not_ledger_proof(self):
        from bpr_source_reconstruction import extract, markdown
        with zipfile.ZipFile(self.archive,"w") as z:
            z.writestr("codeunit/Codeunit80.txt", """OBJECT Codeunit 80 Sales-Post
PROCEDURE Post@1();
BEGIN
  CODEUNIT.RUN(90);
END;
""")
            z.writestr("codeunit/Codeunit90.txt", """OBJECT Codeunit 90 Purch.-Post
OnRun=BEGIN
  UnknownEntry.INSERT(TRUE);
END;
""")
        evidence=extract(self.archive,["Codeunit 80"])
        edge=next(e for e in evidence["edges"] if e["resolution"]=="numeric" and e["to"]=="Codeunit 90")
        self.assertEqual(edge["onrun_local_reachability_status"],"incomplete")
        self.assertTrue(any(g["reason"]=="unresolved_record_receiver" for g in edge["onrun_local_reachability_gaps"]))
        section="\n".join(markdown(evidence)).split("## OnRun bounded local-call effects")[1].split("## Cross-object dispatch")[0]
        self.assertNotIn("None.INSERT",section)

    def test_candidate_tamper_fails_closed(self):
        (self.root/"candidates/Codeunit_80.md").write_text("tampered")
        with self.assertRaisesRegex(ValueError,"checksum"):
            mod.reconstruct(self.root,self.archive,"selected","sales_return")
    def test_fingerprint_mismatch_fails_closed(self):
        self.manifest["candidates"]["Codeunit 80"]["analysis_fingerprint"]="wrong"
        (self.root/"candidate_manifest.json").write_text(json.dumps(self.manifest))
        with self.assertRaisesRegex(ValueError,"fingerprint"):
            mod.reconstruct(self.root,self.archive,"selected","sales_return")
    def test_unsafe_zip_fails_closed(self):
        with zipfile.ZipFile(self.archive,"w") as z:
            z.writestr("../bad.txt","bad")
            z.writestr("codeunit/Codeunit80.txt","source")
        with self.assertRaisesRegex(ValueError,"Unsafe"):
            mod.reconstruct(self.root,self.archive,"selected","sales_return")

if __name__=="__main__":
    unittest.main()


class RealDatascripStageZeroTests(unittest.TestCase):
    """Source archive and candidate integrity gate; no tracing or report regeneration."""

    def test_archive_candidates_and_source_lines(self):
        root = Path(__file__).resolve().parents[1]
        reports = root / "reports/datascrip/business_process"
        archive = root / "data/input/datascrip/datascrip.zip"
        manifest = json.loads((reports / "candidate_manifest.json").read_text())
        summary = json.loads((reports / "candidate_inventory_summary.json").read_text())
        candidates = manifest["candidates"]
        self.assertEqual(len(candidates), 785)
        for field in ("source_sha", "global_analysis_fingerprint", "analysis_fingerprint"):
            self.assertEqual(manifest[field], summary[field])
        with zipfile.ZipFile(archive) as z:
            bad = z.testzip()
            self.assertIsNone(bad, f"Corrupt ZIP member: {bad}")
            names = [item.filename for item in z.infolist() if not item.is_dir()]
            self.assertEqual(len(names), len(set(names)))
            self.assertTrue(any(name.lower() == "codeunit/codeunit80.txt" for name in names))
            self.assertTrue(any(name.lower() == "page/page42.txt" for name in names))
            for name in names:
                self.assertFalse(name.startswith("/") or ".." in Path(name).parts or "\\\\" in name)
            source = z.read(next(name for name in names if name.lower() == "codeunit/codeunit80.txt"))
            self.assertIn(b"OBJECT Codeunit 80", source)
        for obj, record in candidates.items():
            with self.subTest(object=obj):
                self.assertEqual(record["status"], "completed")
                for field in ("source_sha", "global_analysis_fingerprint", "analysis_fingerprint"):
                    self.assertEqual(record[field], manifest[field])
                path = reports / record["report"]
                self.assertTrue(path.is_file(), str(path))
                self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(),
                                 record["report_sha256"], str(path))

    def test_published_bpr_source_line_validation_receipt(self):
        root = Path(__file__).resolve().parents[1]
        state = json.loads((root / "reports/datascrip/business_process/reconstruction_state.json").read_text())
        self.assertGreaterEqual(len(state["processes"]), 8)
        self.assertTrue(all(value.get("source_lines_verified", 0) > 0
                            for value in state["processes"].values()))


    def test_sales_order_stage1_evidence_anchors_match_source_report(self):
        import re
        root = Path(__file__).resolve().parents[1]
        report = (root / "reports/datascrip/business_process/reconstructed/sales_order.md").read_text()
        evidence = (root / "reports/datascrip/business_process/sales_order_stage1_evidence.md").read_text()
        anchors = [
            "page/Page42.txt:29", "page/Page42.txt:339", "page/Page42.txt:403",
            "page/Page42.txt:2247", "codeunit/Codeunit80.txt:7772",
            "codeunit/Codeunit82.txt:50", "codeunit/Codeunit82.txt:81",
            "codeunit/Codeunit80.txt:88", "codeunit/Codeunit80.txt:2682",
            "codeunit/Codeunit5763.txt:73", "codeunit/Codeunit5763.txt:150",
            "codeunit/Codeunit5763.txt:167", "codeunit/Codeunit5763.txt:180",
            "codeunit/Codeunit5763.txt:1205",
        ]
        for anchor in anchors:
            with self.subTest(anchor=anchor):
                self.assertIn(anchor, report)
                self.assertIn(anchor.split(":")[0], evidence)
        self.assertIn("unverified", evidence.lower())
        self.assertIn("runtime", evidence.lower())


    def test_sales_order_stage1_static_evidence_against_original_zip(self):
        """Verify exact source line text, not merely a citation present in a report."""
        import re
        root = Path(__file__).resolve().parents[1]
        archive = root / "data/input/datascrip/datascrip.zip"
        report = (root / "reports/datascrip/business_process/reconstructed/sales_order.md").read_text()
        evidence = (root / "reports/datascrip/business_process/sales_order_stage1_evidence.md").read_text()
        anchors = {
            "page/Page42.txt": [29, 339, 403, 2124, 2127, 2137, 2247],
            "codeunit/Codeunit80.txt": [101, 109, 132, 151, 195, 215, 2738, 2775, 7772],
            "codeunit/Codeunit82.txt": [50, 68, 75, 78, 81],
            "codeunit/Codeunit5763.txt": [73, 77, 78, 85, 90, 105, 114, 117, 129, 150, 348, 366, 382, 385, 417, 420, 446, 449, 469, 472, 1205],
            "codeunit/Codeunit12.txt": [124, 129, 137, 158, 170],
            "codeunit/Codeunit22.txt": [137, 140, 141, 163, 199],
        }
        with zipfile.ZipFile(archive) as z:
            for path, numbers in anchors.items():
                source = z.read(path).decode("utf-8-sig", errors="replace").splitlines()
                self.assertIn(path, evidence)
                for number in numbers:
                    with self.subTest(source=path, line=number):
                        self.assertLessEqual(number, len(source))
                        pattern = re.compile(
                            r"^- " + re.escape(f"{path}:{number}") +
                            r" \[[^\]]+\] `(.+)`$", re.MULTILINE
                        )
                        matches = pattern.findall(report)
                        self.assertTrue(matches, f"Missing source evidence: {path}:{number}")
                        self.assertEqual(matches[0], source[number - 1].strip()[:400])


    def test_sales_order_all_report_source_statements_against_zip(self):
        """Exhaustively compare all emitted Sales Order report source excerpts to C/AL."""
        import re
        root = Path(__file__).resolve().parents[1]
        report = (root / "reports/datascrip/business_process/reconstructed/sales_order.md").read_text()
        archive = root / "data/input/datascrip/datascrip.zip"
        pattern = re.compile(
            r"^- ((?:page|codeunit|table|report|xmlport)/[A-Za-z]+\d+\.txt):(\d+) "
            r"\[[^\]]+\] `(.*)`$", re.MULTILINE
        )
        citations = pattern.findall(report)
        self.assertGreater(len(citations), 100)
        grouped = {}
        for path, line_no, excerpt in citations:
            grouped.setdefault(path, []).append((int(line_no), excerpt))
        with zipfile.ZipFile(archive) as z:
            for path, entries in grouped.items():
                with self.subTest(path=path):
                    self.assertIn(path, z.namelist())
                    lines = z.read(path).decode("utf-8-sig", errors="replace").splitlines()
                    for number, excerpt in entries:
                        with self.subTest(path=path, line=number):
                            self.assertGreater(number, 0)
                            self.assertLessEqual(number, len(lines))
                            self.assertEqual(excerpt, lines[number - 1].strip()[:400])


    def test_sales_order_stage1_critical_transaction_and_tracking_branches(self):
        """Regression for source-backed decision and transaction sites in original C/AL."""
        root = Path(__file__).resolve().parents[1]
        evidence = (root / "reports/datascrip/business_process/sales_order_stage1_evidence.md").read_text()
        required = {
            "codeunit/Codeunit80.txt": {
                218: "IF Ship THEN BEGIN",
                254: "IF Ship AND NOT (WhseShip OR WhseReceive OR InvtPickPutaway) THEN",
                258: "IF Receive THEN BEGIN",
                440: "COMMIT;",
                459: "COMMIT;",
                464: "ArchiveUnpostedOrder;",
                2854: "CollectTrackingSpecification",
                2864: "TempTrackingSpecification.INSERT",
            },
            "codeunit/Codeunit5763.txt": {
                114: "COMMIT;",
                129: "COMMIT;",
                385: "SalesPost.RUN(SalesHeader)",
            },
        }
        with zipfile.ZipFile(root / "data/input/datascrip/datascrip.zip") as z:
            for path, checks in required.items():
                lines = z.read(path).decode("utf-8-sig", errors="replace").splitlines()
                self.assertIn(path, evidence)
                for number, needle in checks.items():
                    with self.subTest(path=path, line=number):
                        self.assertIn(needle, lines[number - 1])



    def test_sales_order_release_and_warehouse_source_witnesses(self):
        """Focused Stage 1 regression against original Datascrip C/AL, not runtime proof."""
        root = Path(__file__).resolve().parents[1]
        checks = {
            "codeunit/Codeunit414.txt": {
                80: 'TESTFIELD("Sell-to Customer No.")',
                109: 'Rec_DimSetEntry.FINDFIRST',
                120: 'DIM PRODUCTGROUP',
                124: 'DIM SLSPERSON',
                161: 'Status := Status::"Pending Prepayment"',
                162: 'MODIFY(TRUE)',
                174: 'Status := Status::Released',
                184: 'MODIFY(TRUE)',
                212: 'Status := Status::Open',
                221: 'MODIFY(TRUE)',
                245: 'End User Information must be filled',
                255: 'COMMIT;',
                257: 'ERROR(',
                265: 'Release Sales Document',
                283: 'Release Sales Document',
                295: 'Release Sales Document',
            },
            "codeunit/Codeunit22.txt": {
                1934: 'ERROR(',
                1937: 'ERROR(',
                1941: 'ERROR(',
                2550: 'IsFirstValueEntry',
            },
            "codeunit/Codeunit12.txt": {
                796: 'Customer Posting Group',
                824: 'Currency Factor',
                1404: 'G/L Account No.',
            },
            "codeunit/Codeunit5763.txt": {
                85: 'Require Pick',
                88: 'Bin Code',
                91: 'Ownership',
                857: 'Assemble to Order',
                875: 'Serial No.',
                876: 'Lot No.',
            },
        }
        with zipfile.ZipFile(root / "data/input/datascrip/datascrip.zip") as archive:
            for path, anchors in checks.items():
                lines = archive.read(path).decode("utf-8-sig", errors="replace").splitlines()
                for number, expected in anchors.items():
                    with self.subTest(path=path, line=number):
                        self.assertLessEqual(number, len(lines))
                        self.assertIn(expected, lines[number - 1])


    def test_sales_order_ledger_insert_receiver_inventory(self):
        """Inventory typed ledger writes from original ZIP; report candidates, not reachability."""
        import re
        root = Path(__file__).resolve().parents[1]
        targets = {
            "codeunit/Codeunit22.txt": {"32", "5802"},
            "codeunit/Codeunit12.txt": {"17", "21"},
        }
        declaration = re.compile(
            r'^\s*(?:"([^"]+)"|([A-Za-z_][\w]*))@\d+\s*:\s*Record\s+(\d+)\s*;',
            re.IGNORECASE,
        )
        insert = re.compile(
            r'(?:"([^"]+)"|([A-Za-z_][\w]*))\s*\.\s*INSERT\s*(?:\(|;)',
            re.IGNORECASE,
        )
        with zipfile.ZipFile(root / "data/input/datascrip/datascrip.zip") as archive:
            for path, expected_tables in targets.items():
                lines = archive.read(path).decode("utf-8-sig", errors="replace").splitlines()
                declarations = {}
                for line in lines:
                    m = declaration.match(line)
                    if m:
                        declarations.setdefault((m.group(1) or m.group(2)).lower(), set()).add(m.group(3))
                typed_witnesses = {}
                for number, line in enumerate(lines, 1):
                    for match in insert.finditer(line):
                        receiver = (match.group(1) or match.group(2)).lower()
                        for table in declarations.get(receiver, set()):
                            typed_witnesses.setdefault(table, []).append((number, receiver))
                for table in expected_tables:
                    with self.subTest(source=path, table=table):
                        self.assertTrue(
                            typed_witnesses.get(table),
                            f"Missing typed INSERT candidate for Table {table} in {path}",
                        )
                        print(f"STATIC_LEDGER_INSERT {path} Table {table}: {typed_witnesses[table][:6]}")

    def test_sales_order_release_state_machine_original_source(self):
        """Guard against missing release/reopen transitions and custom validation witnesses."""
        root = Path(__file__).resolve().parents[1]
        witnesses = {
            "codeunit/Codeunit414.txt": {
                80: 'TESTFIELD("Sell-to Customer No.");',
                83: 'TESTFIELD("Payment Terms Code");',
                84: 'TESTFIELD("Salesperson Code");',
                85: 'TESTFIELD("Responsibility Center");',
                86: 'TESTFIELD("Location Code");',
                141: 'SalesLine.TESTFIELD("Location Code");',
                161: 'Status := Status::"Pending Prepayment";',
                162: 'MODIFY(TRUE);',
                174: 'Status := Status::Released;',
                184: 'MODIFY(TRUE);',
                210: 'IF Status = Status::Open THEN',
                212: 'Status := Status::Open;',
                221: 'MODIFY(TRUE);',
                236: 'IF "End User Information" =',
                245: 'ERROR',
                249: 'TestSalesPrepayment',
                255: 'COMMIT;',
                260: 'CheckApprSalesDocument',
                265: 'CODEUNIT.RUN(CODEUNIT::"Release Sales Document",SalesHeader);',
                273: 'ApprovalEntry.SETFILTER',
                276: 'ApprovalEntry.Status::Approved',
                283: 'CODEUNIT.RUN(CODEUNIT::"Release Sales Document",SalesHeader)',
                295: 'CODEUNIT.RUN(CODEUNIT::"Release Sales Document",SalesHeader);',
                305: 'CheckApprSalesDocument',
            },
        }
        with zipfile.ZipFile(root / "data/input/datascrip/datascrip.zip") as archive:
            for source, anchors in witnesses.items():
                lines = archive.read(source).decode("utf-8-sig", errors="replace").splitlines()
                for line_no, fragment in anchors.items():
                    with self.subTest(source=source, line=line_no):
                        self.assertIn(fragment, lines[line_no - 1])

    def test_sales_order_ui_release_dispatch_inventory(self):
        """Inventory actual Page 42 release/approval callsites; do not infer routing."""
        import re
        root = Path(__file__).resolve().parents[1]
        with zipfile.ZipFile(root / "data/input/datascrip/datascrip.zip") as archive:
            for source in ("page/Page42.txt", "codeunit/Codeunit414.txt"):
                lines = archive.read(source).decode("utf-8-sig", errors="replace").splitlines()
                matches = [(n, line.strip()) for n, line in enumerate(lines, 1)
                           if any(term in line.lower() for term in ('performmanualrelease', 'performmanualreopen', 'releasesalesdoc', 'release sales document', 'approvalmgt.', 'approvalmanagement.'))]
                self.assertTrue(matches, source)
                print("RELEASE_ROUTING_SOURCE", source, repr(matches[:90]))

    def test_sales_order_page42_release_reopen_typed_call_chain(self):
        """Verify Page42 receiver declaration, callsite, and Codeunit414 targets."""
        root = Path(__file__).resolve().parents[1]
        witnesses = {
            "page/Page42.txt": {
                331: "ReleaseSalesDoc@1003 : Codeunit 414;",
                512: "ReleaseSalesDoc.PerformManualRelease(Rec);",
                523: "ReleaseSalesDoc@1001 : Codeunit 414;",
                525: "ReleaseSalesDoc.PerformManualReopen(Rec);",
                718: "ApprovalMgt.SendSalesApprovalRequest(Rec)",
                727: "ApprovalMgt.CancelSalesApprovalRequest(Rec,TRUE,TRUE)",
            },
            "codeunit/Codeunit414.txt": {
                1: "OBJECT Codeunit 414 Release Sales Document",
                227: "PROCEDURE PerformManualRelease",
                300: "PROCEDURE PerformManualReopen",
                174: "Status := Status::Released;",
                184: "MODIFY(TRUE);",
                212: "Status := Status::Open;",
                221: "MODIFY(TRUE);",
            },
        }
        with zipfile.ZipFile(root / "data/input/datascrip/datascrip.zip") as archive:
            for source, anchors in witnesses.items():
                lines = archive.read(source).decode("utf-8-sig", errors="replace").splitlines()
                for line_no, fragment in anchors.items():
                    with self.subTest(source=source, line=line_no):
                        self.assertIn(fragment, lines[line_no - 1])

    def test_sales_post_document_branch_matrix_source(self):
        """Cross-check branch matrix predicates in original Codeunit80 C/AL."""
        root = Path(__file__).resolve().parents[1]
        anchors = {
            101: 'TESTFIELD("Document Type");',
            109: '"Document Type"::Order',
            110: '"Tipe FP."::Parsial',
            111: 'TESTFIELD("Completely Shipped",TRUE);',
            151: 'IF NOT (Ship OR Invoice OR Receive) THEN',
            195: 'IF Invoice AND (NOT Ship)',
            202: 'IF Invoice AND (NOT Receive)',
            215: 'IF Invoice AND NOT ("Document Type" IN',
            218: 'IF Ship THEN BEGIN',
            225: '"Document Type"::Order',
            226: 'SalesLine.SETFILTER("Qty. to Ship"',
            254: 'WhseShip OR WhseReceive OR InvtPickPutaway',
            258: 'IF Receive THEN BEGIN',
            263: '"Return Qty. to Receive"',
            271: 'WhseReceive OR WhseShip OR InvtPickPutaway',
            279: '"Shipping Advice"::Complete',
            291: 'TESTFIELD("Shipping No. Series");',
            300: 'TESTFIELD("Return Receipt No. Series");',
            310: 'TESTFIELD("Posting No. Series");',
            419: 'Release Purchase Document',
            440: 'COMMIT;',
            459: 'COMMIT;',
            464: 'ArchiveUnpostedOrder;',
        }
        with zipfile.ZipFile(root / "data/input/datascrip/datascrip.zip") as archive:
            lines = archive.read("codeunit/Codeunit80.txt").decode("utf-8-sig", errors="replace").splitlines()
        for line_no, fragment in anchors.items():
            with self.subTest(line=line_no):
                self.assertIn(fragment, lines[line_no - 1])

    def test_sales_post_persistent_document_write_inventory(self):
        """Inspect original Codeunit80 persistent writes and posting wrapper identity."""
        root = Path(__file__).resolve().parents[1]
        with zipfile.ZipFile(root / "data/input/datascrip/datascrip.zip") as archive:
            source = archive.read("codeunit/Codeunit80.txt").decode("utf-8-sig", errors="replace").splitlines()
            targets = ("SalesShptHeader", "SalesShptLine", "SalesInvHeader", "SalesInvLine",
                       "SalesCrMemoHeader", "SalesCrMemoLine", "ReturnRcptHeader", "ReturnRcptLine")
            writes = [(n, line.strip()) for n, line in enumerate(source, 1)
                      if any(target.lower() in line.lower() for target in targets)
                      and any(op in line.upper() for op in (".INSERT", ".MODIFY", ".DELETE"))]
            print("POSTED_DOCUMENT_WRITE_INVENTORY", repr(writes[:130]))
            self.assertTrue(any("ReturnRcptHeader.INSERT" in line for _, line in writes))
            for member in archive.namelist():
                if not member.lower().startswith("codeunit/") or not member.lower().endswith(".txt"):
                    continue
                head = archive.read(member).decode("utf-8-sig", errors="replace").splitlines()
                if head and any(term in head[0].lower() for term in ("sales-post (y/n) invoice", "sales-post (y/n) ship", "sales-post + print invoice", "sales-post (y/n)", "sales-post ")):
                    print("POSTING_WRAPPER_HEADER", member, head[0])

    def test_sales_post_custom_wrapper_callsite_inventory(self):
        """Read full custom wrapper dispatch paths from original C/AL ZIP."""
        root = Path(__file__).resolve().parents[1]
        with zipfile.ZipFile(root / "data/input/datascrip/datascrip.zip") as archive:
            for codeunit in (50081, 50082, 50084, 81, 82):
                source = f"codeunit/Codeunit{codeunit}.txt"
                lines = archive.read(source).decode("utf-8-sig", errors="replace").splitlines()
                witnesses = [(n, line.strip()) for n, line in enumerate(lines, 1)
                             if any(term in line.lower() for term in
                                    ("sales-post", "ship :=", "invoice :=", "receive :=",
                                     "codeunit.run", "salespost.run", "post.run",
                                     "commit;", "procedure onrun", "trigger onrun"))]
                print("WRAPPER_CALLSITE", source, repr(witnesses[:110]))
                self.assertTrue(witnesses, source)

    def test_sales_order_warehouse_pick_source_inventory(self):
        """Identify actual NAV Warehouse Pick/registration object names and callsites."""
        root = Path(__file__).resolve().parents[1]
        with zipfile.ZipFile(root / "data/input/datascrip/datascrip.zip") as archive:
            candidates = []
            for member in archive.namelist():
                if not member.lower().startswith(("codeunit/", "page/")) or not member.lower().endswith(".txt"):
                    continue
                lines = archive.read(member).decode("utf-8-sig", errors="replace").splitlines()
                if lines and any(term in lines[0].lower() for term in
                                 ("whse.-activity-register", "whse.-activity-post", "whse.-shipment release",
                                  "whse.-post shipment", "warehouse pick", "warehouse shipment")):
                    candidates.append((member, lines[0]))
                    if member.lower().startswith("codeunit/"):
                        edges = [(n, line.strip()) for n, line in enumerate(lines, 1)
                                 if any(term in line.lower() for term in
                                        ("codeunit.run", "register", "whse.-post", "whse.-activity", "warehouse activity", "postshipment"))]
                        print("WAREHOUSE_PICK_EDGES", member, repr(edges[:65]))
            print("WAREHOUSE_PICK_OBJECTS", repr(candidates[:80]))
            self.assertTrue(candidates)

    def test_sales_order_registered_pick_shipment_link_inventory(self):
        """Capture registered pick and shipment line quantity/key predicates."""
        root = Path(__file__).resolve().parents[1]
        with zipfile.ZipFile(root / "data/input/datascrip/datascrip.zip") as archive:
            for codeunit, terms in (
                (7307, ('whseactivline.', 'registeredwhseactivline.', 'whseshptline.', 'qty. to handle', 'qty. handled')),
                (5763, ('whseactivline.', 'registeredwhseactivline.', 'whseshptline.', 'qty. picked', 'qty. to ship', 'qty. registered')),
            ):
                source = f"codeunit/Codeunit{codeunit}.txt"
                lines = archive.read(source).decode("utf-8-sig", errors="replace").splitlines()
                witnesses = [(n, line.strip()) for n, line in enumerate(lines, 1)
                             if any(term in line.lower() for term in terms)]
                print("PICK_SHIPMENT_LINK", source, repr(witnesses[:145]))
                self.assertTrue(witnesses, source)

    def test_sales_order_posting_ledger_dispatch_inventory(self):
        """Locate exact Codeunit80 posting-to-ledger dispatch sites and reservation mutations."""
        root = Path(__file__).resolve().parents[1]
        with zipfile.ZipFile(root / "data/input/datascrip/datascrip.zip") as archive:
            for codeunit, terms in (
                (80, ('itemjnlpostline.', 'genjnlpostline.', 'codeunit 22', 'codeunit 12', 'reservationentry.', 'itemjnlpostline.run', 'genjnlpostline.run')),
                (22, ('itemledgentry.insert', 'valueentry.insert', 'reservationentry.', 'insertitemledgentry', 'insertvalueentry')),
                (12, ('custledgentry.insert', 'globalglentry.insert', 'insertglentry', 'postcust')),
            ):
                source = f"codeunit/Codeunit{codeunit}.txt"
                lines = archive.read(source).decode("utf-8-sig", errors="replace").splitlines()
                witnesses = [(n, line.strip()) for n, line in enumerate(lines, 1)
                             if any(term in line.lower() for term in terms)]
                print("LEDGER_DISPATCH", source, repr(witnesses[:100]))
                self.assertTrue(witnesses, source)

    def test_sales_order_reservation_tracking_write_inventory(self):
        """Inspect reservation lifecycle and item tracking writes in posting engine."""
        root = Path(__file__).resolve().parents[1]
        with zipfile.ZipFile(root / "data/input/datascrip/datascrip.zip") as archive:
            for codeunit in (80, 22, 5763):
                source = f"codeunit/Codeunit{codeunit}.txt"
                lines = archive.read(source).decode("utf-8-sig", errors="replace").splitlines()
                witnesses = [(n, line.strip()) for n, line in enumerate(lines, 1)
                             if any(term in line.lower() for term in
                                    ('reservationentry.insert', 'reservationentry.modify',
                                     'reservationentry.delete', 'reservationentry.', 'tracking specification',
                                     'trackingSpecification'.lower(), 'itemtrackingmgt.', 'itemtrackingcodeunit.'))]
                print("RESERVATION_TRACKING", source, repr(witnesses[:105]))
                self.assertTrue(witnesses, source)

    def test_sales_order_reservation_management_and_transaction_inventory(self):
        """Inventory reservation management write paths and posting transaction guards."""
        root = Path(__file__).resolve().parents[1]
        with zipfile.ZipFile(root / "data/input/datascrip/datascrip.zip") as archive:
            for member in archive.namelist():
                if not member.lower().startswith("codeunit/") or not member.lower().endswith(".txt"):
                    continue
                lines = archive.read(member).decode("utf-8-sig", errors="replace").splitlines()
                if not lines:
                    continue
                header = lines[0].lower()
                if any(k in header for k in ("reservation", "item tracking", "sales-post")):
                    witnesses = [(n, line.strip()) for n, line in enumerate(lines, 1)
                                 if any(k in line.lower() for k in
                                        ("reservationentry.insert", "reservationentry.modify",
                                         "reservationentry.delete", "reservationentry2.insert",
                                         "reservationentry2.modify", "reservationentry2.delete",
                                         "commit;", "error(", "codeunit.run"))]
                    if witnesses:
                        print("RESERVATION_MGT_WRITES", member, lines[0], repr(witnesses[:70]))
            for codeunit in (80, 5763, 414):
                source = f"codeunit/Codeunit{codeunit}.txt"
                lines = archive.read(source).decode("utf-8-sig", errors="replace").splitlines()
                witnesses = [(n, line.strip()) for n, line in enumerate(lines, 1)
                             if any(k in line.lower() for k in
                                    ("commit;", "error(", "if salespost.run", "if not", "rollback",
                                     "archiveunpostedorder", "salespost.run"))]
                print("TRANSACTION_BOUNDARIES", source, repr(witnesses[:90]))

    def test_sales_order_persistent_reservation_writer_ownership(self):
        """Find non-temporary Table337 writer ownership across all source codeunits."""
        root = Path(__file__).resolve().parents[1]
        with zipfile.ZipFile(root / "data/input/datascrip/datascrip.zip") as archive:
            matches = []
            for member in archive.namelist():
                if not member.lower().startswith("codeunit/") or not member.lower().endswith(".txt"):
                    continue
                lines = archive.read(member).decode("utf-8-sig", errors="replace").splitlines()
                decl = [(n, line.strip()) for n, line in enumerate(lines, 1)
                        if "Record 337" in line]
                if not decl:
                    continue
                writers = [(n, line.strip()) for n, line in enumerate(lines, 1)
                           if any(k in line.upper() for k in (".INSERT", ".MODIFY", ".DELETE", ".DELETEALL"))
                           and any(k in line.lower() for k in ("reserv", "entry"))]
                if writers:
                    matches.append((member, decl[:12], writers[:32]))
            print("RESERVATION_TABLE337_WRITERS", repr(matches[:85]))
            self.assertTrue(matches, "No Table337 writer candidates found")

    def test_sales_order_posting_transaction_boundary_regression(self):
        """Guard custom release COMMIT-before-ERROR and posting route boundaries."""
        root = Path(__file__).resolve().parents[1]
        with zipfile.ZipFile(root / "data/input/datascrip/datascrip.zip") as archive:
            expected = {
                414: {255: "COMMIT;", 257: "ERROR("},
                80: {440: "COMMIT;", 459: "COMMIT;", 464: "ArchiveUnpostedOrder;",
                     2292: "COMMIT;", 2443: "COMMIT;"},
                5763: {114: "COMMIT;", 129: "COMMIT;", 385: "IF SalesPost.RUN(SalesHeader) THEN"},
            }
            for codeunit, anchors in expected.items():
                lines = archive.read(f"codeunit/Codeunit{codeunit}.txt").decode("utf-8-sig", errors="replace").splitlines()
                for line_no, fragment in anchors.items():
                    with self.subTest(codeunit=codeunit, line=line_no):
                        self.assertIn(fragment, lines[line_no - 1])

    def test_sales_order_integrated_narrative_and_source_anchors(self):
        """Validate human-readable reconstruction and its cited source locations."""
        root = Path(__file__).resolve().parents[1]
        narrative_path = root / "reports/datascrip/business_process/reconstructed/sales_order_process_narrative.md"
        canonical_path = root / "reports/datascrip/business_process/reconstructed/sales_order.md"
        narrative = narrative_path.read_text(encoding="utf-8")
        canonical = canonical_path.read_text(encoding="utf-8")
        self.assertIn("# Sales Order", canonical)
        evidence = (root / "reports/datascrip/business_process/sales_order_stage1_evidence.md").read_text(encoding="utf-8")
        self.assertIn("reconstructed/sales_order_process_narrative.md", evidence)
        self.assertIn("source-static", narrative.lower())
        for section in ("## End-to-end flow and branch choices", "## Failure/rollback and conditional persistence",
                        "Reservation ownership", "Partial posting", "Proof boundary"):
            with self.subTest(section=section):
                self.assertIn(section, narrative)
        expected = {
            "page/Page42.txt": {512: "PerformManualRelease(Rec)", 2034: "Sales-Post (Y/N) Invoice",
                               2137: "Sales-Post (Y/N) Ship"},
            "codeunit/Codeunit50081.txt": {100: "SalesPost.RUN(SalesHeader)"},
            "codeunit/Codeunit50082.txt": {58: "SalesPost.RUN(SalesHeader)"},
            "codeunit/Codeunit50084.txt": {84: "SalesPost.RUN(SalesHeader)"},
            "codeunit/Codeunit7307.txt": {549: "WhseShptLine.GET", 568: "WhseShptLine.MODIFY"},
            "codeunit/Codeunit5763.txt": {385: "SalesPost.RUN(SalesHeader)"},
            "codeunit/Codeunit80.txt": {656: "SalesShptHeader.INSERT", 832: "SalesInvHeader.INSERT",
                                        871: "SalesCrMemoHeader.INSERT", 5153: "TrackingSpecification.INSERT"},
            "codeunit/Codeunit22.txt": {1982: "ItemLedgEntry.INSERT", 2608: "ValueEntry.INSERT"},
            "codeunit/Codeunit12.txt": {845: "CustLedgEntry.INSERT", 1248: "GlobalGLEntry.INSERT"},
            "codeunit/Codeunit6502.txt": {334: "ReservEntry.DELETE", 341: "ReservEntry.MODIFY",
                                          356: "ReservEntry.INSERT"},
        }
        with zipfile.ZipFile(root / "data/input/datascrip/datascrip.zip") as archive:
            for path, anchors in expected.items():
                lines = archive.read(path).decode("utf-8-sig", errors="replace").splitlines()
                for line_no, fragment in anchors.items():
                    with self.subTest(path=path, line=line_no):
                        self.assertIn(fragment, lines[line_no - 1])

    def test_purchase_order_entry_release_source_inventory(self):
        """Identify actual Purchase Order entry/release objects and custom validation."""
        root = Path(__file__).resolve().parents[1]
        with zipfile.ZipFile(root / "data/input/datascrip/datascrip.zip") as archive:
            for member in ("page/Page50.txt", "codeunit/Codeunit415.txt", "codeunit/Codeunit90.txt"):
                if member not in archive.namelist():
                    continue
                lines = archive.read(member).decode("utf-8-sig", errors="replace").splitlines()
                witnesses = [(n, line.strip()) for n, line in enumerate(lines, 1)
                             if any(k in line.lower() for k in
                                    ("releasepurch", "performmanualrelease", "performmanualreopen",
                                     "vendor", "dimension", "responsibility center", "approval",
                                     "checkdept", "purchpost.run", "posting date", "commit;"))]
                print("PURCHASE_ORDER_ENTRY_RELEASE", member, lines[0], repr(witnesses[:110]))
                self.assertTrue(lines, member)

    def test_purchase_release_vendor_dimension_source_inventory(self):
        """Inspect purchase release, vendor and dimension validation source gates."""
        root = Path(__file__).resolve().parents[1]
        with zipfile.ZipFile(root / "data/input/datascrip/datascrip.zip") as archive:
            for member, terms in (
                ("codeunit/Codeunit415.txt", ("performmanualrelease", "performmanualreopen", "testfield", "status :=", "status::", "checkdim", "error(", "commit;")),
                ("table/Table38.txt", ("buy-from vendor no.", "pay-to vendor no.", "shortcut dimension", "responsibility center", "posting date", "status", "testfield")),
                ("table/Table39.txt", ("shortcut dimension", "dimension set id", "quantity", "direct unit cost", "buy-from vendor no.", "testfield")),
                ("page/Page50.txt", ("reqapproval.sendapprove", "updatepurchcommreqapprv", "approval now", "not include approval po", "approval po")),
            ):
                lines = archive.read(member).decode("utf-8-sig", errors="replace").splitlines()
                witnesses = [(n, line.strip()) for n, line in enumerate(lines, 1)
                             if any(term in line.lower() for term in terms)]
                print("PURCHASE_RELEASE_GATES", member, repr(witnesses[:95]))
                self.assertTrue(witnesses, member)

    def test_purchase_custom_approval_state_write_inventory(self):
        """Locate custom purchase approval state persistence and historical department guards."""
        root = Path(__file__).resolve().parents[1]
        with zipfile.ZipFile(root / "data/input/datascrip/datascrip.zip") as archive:
            for member in ("page/Page50.txt", "codeunit/Codeunit415.txt", "table/Table38.txt"):
                lines = archive.read(member).decode("utf-8-sig", errors="replace").splitlines()
                witnesses = [(n, line.strip()) for n, line in enumerate(lines, 1)
                             if any(k in line.lower() for k in
                                    ('approval now', 'sendapprove', 'updatepurchcommreqapprv',
                                     'status :=', 'purchheader.modify', 'rec.modify',
                                     'recpurchaseheader.modify', '2019', 'checkdept'))]
                print("PURCHASE_APPROVAL_PERSISTENCE", member, repr(witnesses[:100]))
            for member in archive.namelist():
                if not member.lower().startswith("codeunit/") or not member.lower().endswith(".txt"):
                    continue
                lines = archive.read(member).decode("utf-8-sig", errors="replace").splitlines()
                if not lines or not any(k in lines[0].lower() for k in ("approval", "purchase", "purch.")):
                    continue
                matches = [(n, line.strip()) for n, line in enumerate(lines, 1)
                           if "approval now" in line.lower() or "sendapprove" in line.lower()
                           or "updatepurchcommreqapprv" in line.lower()]
                if matches:
                    print("PURCHASE_APPROVAL_OWNER", member, lines[0], repr(matches[:35]))

    def test_purchase_approval_persisted_writes_and_warehouse_receipt_inventory(self):
        """Verify custom approval write sites and discover inbound warehouse posting entrypoints."""
        root = Path(__file__).resolve().parents[1]
        with zipfile.ZipFile(root / "data/input/datascrip/datascrip.zip") as archive:
            for member in ("codeunit/Codeunit50104.txt", "codeunit/Codeunit415.txt",
                           "codeunit/Codeunit90.txt", "codeunit/Codeunit5760.txt",
                           "codeunit/Codeunit5761.txt", "codeunit/Codeunit5762.txt"):
                if member not in archive.namelist():
                    continue
                lines = archive.read(member).decode("utf-8-sig", errors="replace").splitlines()
                hits = [(n, line.strip()) for n, line in enumerate(lines, 1)
                        if any(t in line.lower() for t in
                               ("purchhdr.modify", "purchheader.modify", "rec.modify",
                                "purchhdr.insert", "purchheader.insert", "approval now",
                                "checkdept(", "whsepostreceipt", "purchpost.run",
                                "postsource", "put-away", "qty. to receive", "commit;"))]
                print("PURCHASE_APPROVAL_WMS_WRITES", member, lines[0], repr(hits[:105]))
                self.assertTrue(lines)

    def test_purchase_warehouse_receipt_putaway_persistence_inventory(self):
        """Trace warehouse receipt posted document writes, source keys and put-away creation."""
        root = Path(__file__).resolve().parents[1]
        with zipfile.ZipFile(root / "data/input/datascrip/datascrip.zip") as archive:
            for member in ("codeunit/Codeunit5760.txt", "codeunit/Codeunit90.txt",
                           "codeunit/Codeunit7312.txt", "codeunit/Codeunit7307.txt"):
                if member not in archive.namelist():
                    continue
                lines = archive.read(member).decode("utf-8-sig", errors="replace").splitlines()
                hits = [(n, line.strip()) for n, line in enumerate(lines, 1)
                        if any(t in line.lower() for t in
                               ("postedwhsercpt", "postedwhsereceipt", "whsercptheader.insert",
                                "whsercptline.insert", "whseactivheader.insert",
                                "whseactivline.insert", "posted whse. receipt",
                                "putaway", "put-away", "createputaway", "source document",
                                "source no.", "source line no.", "purchpost.run",
                                "qty. received", "qty. outstanding"))]
                print("PURCHASE_WHSE_RECEIPT_PUTAWAY", member, lines[0], repr(hits[:135]))
                self.assertTrue(lines, member)

    def test_purchase_whse_receipt_persisted_line_and_putaway_register_anchors(self):
        """Regress source-static posted receipt, put-away creation and registration linkage."""
        root = Path(__file__).resolve().parents[1]
        anchors = {
            "codeunit/Codeunit5760.txt": {
                45: "Codeunit 7313", 96: "COMMIT;", 108: "COMMIT;",
                111: "PostSourceDocument", 358: "PurchPost.RUN(PurchHeader)",
                440: '"Qty. Received"', 441: '"Qty. Outstanding"',
                473: "WhsePutawayRequest.INSERT",
                477: "CreatePostedRcptHeader", 493: '"Whse. Receipt No."',
                500: "PostedWhseRcptHeader.INSERT",
                515: "CreatePostedRcptLine",
                765: "CreatePutAway.RUN",
            },
            "codeunit/Codeunit7307.txt": {
                345: "RegisteredWhseActivHeader.INSERT",
                383: "RegisteredWhseActivLine.INSERT",
                429: "UpdatePostedWhseRcptLine",
                576: "PostedWhseRcptLine.GET(WhseDocNo,WhseDocLineNo)",
            },
        }
        with zipfile.ZipFile(root / "data/input/datascrip/datascrip.zip") as archive:
            for member, expected in anchors.items():
                lines = archive.read(member).decode("utf-8-sig", errors="replace").splitlines()
                for line_no, needle in expected.items():
                    with self.subTest(member=member, line=line_no):
                        self.assertIn(needle, lines[line_no - 1])
            for member in ("codeunit/Codeunit5760.txt", "codeunit/Codeunit7307.txt"):
                lines = archive.read(member).decode("utf-8-sig", errors="replace").splitlines()
                for n, line in enumerate(lines, 1):
                    if "PostedWhseRcptLine.INSERT" in line or '"Qty. Put Away (Base)"' in line or "PostedWhseRcptLine.MODIFY" in line:
                        print("PURCHASE_WHSE_PERSISTENCE", member, n, line.strip())

    def test_purchase_posted_receipt_line_insert_and_invoice_dispatch_inventory(self):
        """Find posted warehouse receipt line INSERT owner and purchase invoice ledger callsites."""
        root = Path(__file__).resolve().parents[1]
        with zipfile.ZipFile(root / "data/input/datascrip/datascrip.zip") as archive:
            for member in ("codeunit/Codeunit90.txt", "codeunit/Codeunit5760.txt"):
                lines = archive.read(member).decode("utf-8-sig", errors="replace").splitlines()
                hits = [(n, line.strip()) for n, line in enumerate(lines, 1)
                        if any(t in line.lower() for t in
                               ("postedwhsercptline.insert", "postedwhsercptline.modify",
                                "purchrcptheader.insert", "purchrcptline.insert",
                                "purchinvheader.insert", "purchinvline.insert",
                                "vendledgentry.insert", "itemjnlpostline.runwithcheck",
                                "genjnlpostline.runwithcheck", "genjnlpostline.",
                                "itemjnlpostline.", "invoice := ", "receive := "))]
                print("PURCHASE_RECEIPT_INVOICE_DISPATCH", member, repr(hits[:125]))
                self.assertTrue(hits)

    def test_purchase_posted_warehouse_receipt_line_writer_and_branch_context(self):
        """Find Table7319 actual writer across all C/AL and inspect WMS PO branch guards."""
        root = Path(__file__).resolve().parents[1]
        with zipfile.ZipFile(root / "data/input/datascrip/datascrip.zip") as archive:
            for member in archive.namelist():
                if not member.lower().endswith(".txt") or not member.lower().startswith(("codeunit/", "table/")):
                    continue
                lines = archive.read(member).decode("utf-8-sig", errors="replace").splitlines()
                if not lines:
                    continue
                hits = [(n, line.strip()) for n, line in enumerate(lines, 1)
                        if ("postedwhsercptline.insert" in line.lower()
                            or "postedwhsercptline.insert(" in line.lower()
                            or ("record 7319" in line.lower() and member.lower().startswith("codeunit/"))
                            or "postedwhsercptline := " in line.lower())]
                if hits:
                    print("PURCHASE_POSTED_WHSE_LINE_WRITERS", member, repr(hits[:50]))
            for member, start, stop in (("codeunit/Codeunit5760.txt", 320, 373),
                                         ("codeunit/Codeunit90.txt", 550, 685),
                                         ("codeunit/Codeunit5760.txt", 515, 566)):
                lines = archive.read(member).decode("utf-8-sig", errors="replace").splitlines()
                print("PURCHASE_POSTED_WHSE_BRANCH", member, start, repr([(n, lines[n-1].strip()) for n in range(start, min(stop,len(lines))+1)]))

    def test_purchase_invoice_ledger_dispatch_and_posted_documents(self):
        """Inspect purchase receipt/invoice ledger and vendor entry receiver callsites."""
        root = Path(__file__).resolve().parents[1]
        with zipfile.ZipFile(root / "data/input/datascrip/datascrip.zip") as archive:
            for member in ("codeunit/Codeunit90.txt", "codeunit/Codeunit12.txt",
                           "codeunit/Codeunit22.txt", "table/Table25.txt",
                           "table/Table17.txt", "table/Table5802.txt"):
                lines = archive.read(member).decode("utf-8-sig", errors="replace").splitlines()
                hits = [(n, line.strip()) for n, line in enumerate(lines, 1)
                        if any(t in line.lower() for t in
                               ("vendledgentry.insert", "globalglentry.insert",
                                "valueentry.insert", "itemledgentry.insert",
                                "purchinvline.insert", "purchinvheader.insert",
                                "purchrcptline.insert", "purchrcptheader.insert",
                                "postvend", "genjnlpostline.runwithcheck",
                                "itemjnlpostline.runwithcheck", "insertvendledg",
                                "insertgle", "insertvalueentry",
                                "qty. rcd. not invoiced", "qty. to invoice",
                                "receipt no.", "invoice := "))]
                print("PURCHASE_INVOICE_LEDGER", member, repr(hits[:100]))
                self.assertTrue(lines)

    def test_purchase_invoice_source_static_branch_contract(self):
        """Assert source evidence for guarded invoice creation, receipt matching, and ledgers."""
        root = Path(__file__).resolve().parents[1]
        anchors = {
            "codeunit/Codeunit90.txt": {
                326: '"Qty. to Invoice"', 327: '"Qty. to Invoice (Base)"',
                565: "PurchRcptHeader.INSERT", 623: "Insert invoice",
                624: "IF Invoice THEN", 625: '"Document Type"::Order',
                659: "PurchInvHeader.INSERT", 1007: '"Qty. Rcd. Not Invoiced"',
                1232: "PurchRcptLine.INSERT", 1583: "GenJnlPostLine.RunWithCheck",
                1639: "GenJnlPostLine.RunWithCheck", 1697: '"Quantity Invoiced"',
                1759: "PurchRcptLine.GET", 2399: "ItemJnlPostLine.RunWithCheck",
                6261: "PurchInvLine.INSERT",
            },
            "codeunit/Codeunit12.txt": {
                189: "PostVend", 925: "VendLedgEntry.INSERT",
                1248: "GlobalGLEntry.INSERT",
            },
            "codeunit/Codeunit22.txt": {
                1982: "ItemLedgEntry.INSERT", 2608: "ValueEntry.INSERT",
            },
            "codeunit/Codeunit5760.txt": {
                340: '"Purchase Order"', 341: "PurchHeader.Receive := TRUE",
                346: "PurchHeader.Invoice := TRUE",
                355: '"Receipt Posting Policy"',
                358: "IF PurchPost.RUN(PurchHeader) THEN",
                363: "PurchPost.RUN(PurchHeader)",
            },
        }
        with zipfile.ZipFile(root / "data/input/datascrip/datascrip.zip") as archive:
            for member, lines_expected in anchors.items():
                lines = archive.read(member).decode("utf-8-sig", errors="replace").splitlines()
                for line_no, expected in lines_expected.items():
                    with self.subTest(member=member, line=line_no):
                        self.assertIn(expected.lower(), lines[line_no - 1].lower())

    def test_purchase_invoice_commit_error_and_direct_posting_inventory(self):
        """Locate purchase posting transaction boundaries and direct posting wrappers."""
        root = Path(__file__).resolve().parents[1]
        with zipfile.ZipFile(root / "data/input/datascrip/datascrip.zip") as archive:
            for member in ("codeunit/Codeunit90.txt", "codeunit/Codeunit91.txt",
                           "codeunit/Codeunit92.txt", "codeunit/Codeunit93.txt",
                           "codeunit/Codeunit5760.txt"):
                if member not in archive.namelist():
                    continue
                lines = archive.read(member).decode("utf-8-sig", errors="replace").splitlines()
                hits = [(n, line.strip()) for n, line in enumerate(lines, 1)
                        if any(term in line.lower() for term in
                               ("commit;", "purchpost.run", "codeunit.run(codeunit::\"purch.-post\"",
                                "receive := ", "invoice := ", "ship := ", "testfield(\"vendor invoice no.\"",
                                "testfield(\"posting date\"", "posting errors are not processed",
                                "stop and show the first posting error", "error("))]
                print("PURCHASE_POSTING_BOUNDARIES", member, lines[0], repr(hits[:105]))
                self.assertTrue(lines)

    def test_vendor_payment_application_reversal_source_inventory(self):
        """Inventory vendor journal payment, detailed ledger application and reversal."""
        root = Path(__file__).resolve().parents[1]
        with zipfile.ZipFile(root / "data/input/datascrip/datascrip.zip") as archive:
            for member in ("codeunit/Codeunit12.txt", "codeunit/Codeunit227.txt",
                           "codeunit/Codeunit225.txt", "codeunit/Codeunit367.txt",
                           "codeunit/Codeunit226.txt", "codeunit/Codeunit13.txt",
                           "codeunit/Codeunit17.txt", "table/Table25.txt",
                           "table/Table380.txt", "page/Page256.txt"):
                if member not in archive.namelist():
                    continue
                lines = archive.read(member).decode("utf-8-sig", errors="replace").splitlines()
                hits = [(n, line.strip()) for n, line in enumerate(lines, 1)
                        if any(t in line.lower() for t in
                               ("applyvend", "apply vend", "vendentry-apply", "vend. entry-apply",
                                "vendledgentry.insert", "dtldvendledgentry.insert",
                                "detailedvendledgentry.insert", "applies-to id",
                                "applies-to doc.", "unapply", "reverse", "payment tolerance",
                                "remaining amount", "closed by entry no.", "postvend",
                                "genjnlpostline.run", "payment journal", "applyentries"))]
                print("VENDOR_SETTLEMENT_SOURCE", member, lines[0], repr(hits[:95]))
                self.assertTrue(lines)

    def test_vendor_settlement_persistent_writer_and_bank_ledger_inventory(self):
        """Inspect original C/AL writes and journal application/void source gates."""
        root = Path(__file__).resolve().parents[1]
        with zipfile.ZipFile(root / "data/input/datascrip/datascrip.zip") as archive:
            for member in ("codeunit/Codeunit12.txt", "codeunit/Codeunit17.txt",
                           "codeunit/Codeunit227.txt", "codeunit/Codeunit367.txt",
                           "codeunit/Codeunit13.txt", "page/Page256.txt"):
                lines = archive.read(member).decode("utf-8-sig", errors="replace").splitlines()
                hits = [(n, line.strip()) for n, line in enumerate(lines, 1)
                        if any(t in line.lower() for t in
                               ("dtldvendledgentry.insert", "dtldvendledgentry.modify",
                                "detailedvendledgentry.insert", "detailedvendledgentry.modify",
                                "dtldcvledgentry.insert", "bankaccledgentry.insert",
                                "bankaccledgentry.modify", "insertdtldvend",
                                "insertdtldcv", "postvend", "applyvendledgentry",
                                "unapplyvendledgentry", "reversevendledgentry",
                                "genjnlpostline.run", "codeunit.run", "appliestoid",
                                "applyentries", "postbatch", "postjournal"))]
                print("VENDOR_PERSISTENCE", member, repr(hits[:130]))
                self.assertTrue(lines)

    def test_vendor_detailed_entry_writer_source_context(self):
        """Inspect persistent vendor detailed ledger insert, bank and partial settlement context."""
        root = Path(__file__).resolve().parents[1]
        with zipfile.ZipFile(root / "data/input/datascrip/datascrip.zip") as archive:
            for member, windows in {
                "codeunit/Codeunit12.txt": [(900, 934), (960, 975), (2308, 2355),
                    (2835, 2905), (3080, 3140), (3768, 3860), (4092, 4135)],
                "codeunit/Codeunit17.txt": [(285, 355), (489, 515)],
                "page/Page256.txt": [(235, 270), (300, 345)],
            }.items():
                lines = archive.read(member).decode("utf-8-sig", errors="replace").splitlines()
                for start, end in windows:
                    snippet = " | ".join(f"{n}:{lines[n-1].strip()}" for n in range(start, end+1)
                                       if lines[n-1].strip())
                    print("VENDOR_WRITER_CONTEXT", member, f"{start}-{end}", snippet[:10500])
                self.assertTrue(lines)

    def test_vendor_payment_persistence_application_and_reversal_contract(self):
        """Assert persistent writes and source-guarded settlement against original ZIP."""
        root = Path(__file__).resolve().parents[1]
        anchors = {
            "page/Page256.txt": {
                253: "RunObject=Codeunit 225", 315: 'CODEUNIT.RUN(CODEUNIT::"Gen. Jnl.-Post"',
                311: "Department Code 434, harus isi Area Code.",
            },
            "codeunit/Codeunit12.txt": {
                918: "ApplyVendLedgEntry(", 925: "VendLedgEntry.INSERT",
                971: "BankAccLedgEntry.INSERT",
                2310: "InsertDtldVendLedgEntry", 2321: "INSERT(TRUE)",
                2857: '"Amount to Apply" = 0',
                2861: '"Applies-to Doc. No."',
                2863: '"Apply to Oldest"',
                2878: "Payment", 2886: "PostApply(",
                2896: "OldVendLedgEntry.MODIFY",
                3099: "PostDtldVendLedgEntries",
                3108: '"Account Type"::Vendor',
                3123: "InsertDtldVendLedgEntry(",
                3806: '"Entry Type"::Application',
                3847: "InsertDtldVendLedgEntryUnapply(",
                4106: "Unapplied := TRUE", 4111: "INSERT",
            },
            "codeunit/Codeunit17.txt": {
                328: "INSERT", 349: "NewDtldVendLedgEntry.INSERT(TRUE)",
                500: "Open := FALSE", 511: "NewDtldVendLedgEntry.INSERT(TRUE)",
            },
            "codeunit/Codeunit227.txt": {
                112: "GenJnlPostLine.VendPostApplyVendLedgEntry",
                289: "GenJnlPostLine.UnapplyVendLedgEntry",
                327: "CannotUnapplyInReversalErr",
            },
        }
        with zipfile.ZipFile(root / "data/input/datascrip/datascrip.zip") as archive:
            for member, expected_lines in anchors.items():
                lines = archive.read(member).decode("utf-8-sig", errors="replace").splitlines()
                for line_no, expected in expected_lines.items():
                    with self.subTest(member=member, line=line_no):
                        self.assertIn(expected.lower(), lines[line_no-1].lower())

    def test_purchase_to_pay_stage2_regression_evidence_consistency(self):
        """Guard all four accepted purchase-to-pay subtasks against missing source evidence."""
        root = Path(__file__).resolve().parents[1]
        plan = (root / "completed/business-process-reconstruction/EXECUTION_PLAN.md").read_text(encoding="utf-8")
        evidence = (root / "reports/datascrip/business_process/purchase_order_stage2_evidence.md").read_text(encoding="utf-8")
        for number in ("2.1", "2.2", "2.3", "2.4"):
            with self.subTest(subtask=number):
                self.assertIn("- [x] ~~" + number + " ", plan)
                self.assertIn("Stage " + number, evidence)
        for witness in (
            "Codeunit415", "Codeunit90", "Codeunit5760",
            "Codeunit12", "Codeunit17", "Codeunit227",
            "Page256", "Table380", "48560224242",
            "source-static", "COMMIT", "INSERT",
        ):
            with self.subTest(witness=witness):
                self.assertIn(witness.lower(), evidence.lower())
        with zipfile.ZipFile(root / "data/input/datascrip/datascrip.zip") as archive:
            for member in ("page/Page50.txt", "page/Page256.txt",
                           "codeunit/Codeunit90.txt", "codeunit/Codeunit415.txt",
                           "codeunit/Codeunit5760.txt", "codeunit/Codeunit12.txt",
                           "codeunit/Codeunit17.txt", "codeunit/Codeunit227.txt",
                           "table/Table380.txt"):
                with self.subTest(source=member):
                    self.assertIn(member, archive.namelist())

    def test_warehouse_stage3_setup_bin_and_activity_source_inventory(self):
        """Locate location/bin setup and WMS receipt, shipment and pick handoffs."""
        root = Path(__file__).resolve().parents[1]
        with zipfile.ZipFile(root / "data/input/datascrip/datascrip.zip") as archive:
            for member in ("table/Table14.txt", "table/Table27.txt",
                           "table/Table7354.txt", "table/Table7355.txt",
                           "table/Table5766.txt", "table/Table5767.txt",
                           "table/Table7321.txt", "codeunit/Codeunit5760.txt",
                           "codeunit/Codeunit5763.txt", "codeunit/Codeunit7307.txt",
                           "codeunit/Codeunit7313.txt", "codeunit/Codeunit50051.txt"):
                if member not in archive.namelist():
                    print("WAREHOUSE_STAGE3_MISSING", member)
                    continue
                lines = archive.read(member).decode("utf-8-sig", errors="replace").splitlines()
                hits = [(n, line.strip()) for n, line in enumerate(lines, 1)
                        if any(t in line.lower() for t in
                               ("bin mandatory", "directed put-away", "require pick",
                                "require put-away", "require receive", "require shipment",
                                "bin code", "zone code", "qty. to handle",
                                "qty. picked", "qty. put away", "register",
                                "whsepost", "whse.-post", "whseactiv", "whse.jnl",
                                "location code", "location.get", "postedwhse",
                                "put-away", "pick", "commit;"))]
                print("WAREHOUSE_STAGE3", member, lines[0], repr(hits[:55]))
                self.assertTrue(lines)

    def test_stage3_warehouse_branch_context_inventory(self):
        """Collect exact branch and transaction boundaries from original Datascrip ZIP."""
        root = Path(__file__).resolve().parents[1]
        windows = {
            "table/Table14.txt": [(78, 96), (96, 150), (156, 174)],
            "table/Table7354.txt": [(10, 34), (72, 86), (130, 145)],
            "table/Table5766.txt": [(45, 72), (170, 205)],
            "codeunit/Codeunit5760.txt": [(70, 145), (330, 372), (490, 555), (735, 780)],
            "codeunit/Codeunit5763.txt": [(70, 135), (340, 400), (530, 548), (670, 705)],
            "codeunit/Codeunit7307.txt": [(270, 320), (365, 390), (540, 573), (578, 600)],
            "codeunit/Codeunit7313.txt": [(40, 120), (200, 270)],
        }
        with zipfile.ZipFile(root / "data/input/datascrip/datascrip.zip") as archive:
            for member, ranges in windows.items():
                lines = archive.read(member).decode("utf-8-sig", errors="replace").splitlines()
                for start, end in ranges:
                    fragments = [f"{i}:{lines[i-1].strip()}" for i in range(start, min(end, len(lines))+1)
                                 if lines[i-1].strip()]
                    print("STAGE3_BRANCH_CONTEXT", member, f"{start}-{end}", " | ".join(fragments)[:10000])
                self.assertTrue(lines)

    def test_stage3_warehouse_setup_receipt_pick_putaway_source_contract(self):
        """Assert original source location/bin gates and receipt-to-activity persistence."""
        root = Path(__file__).resolve().parents[1]
        anchors = {
            "table/Table14.txt": {103:"ERROR(", 110:"ERROR(", 125:"ERROR(",
                132:"ERROR(", 146:'TESTFIELD("Require Receive")',
                147:'TESTFIELD("Require Shipment")',
                148:'TESTFIELD("Require Put-away")',
                149:'TESTFIELD("Require Pick")',
                165:"ERROR(", 173:"ERROR("},
            "table/Table7354.txt": {15:'Directed Put-away and Pick',
                16:'TESTFIELD("Zone Code")', 17:'TESTFIELD("Bin Type Code")',
                19:'TESTFIELD("Zone Code",', 20:'TESTFIELD("Bin Type Code",',
                82:'BinContent.MODIFYALL("Zone Code"',
                142:'WhseActivLine.MODIFYALL("Bin Ranking"'},
            "table/Table5766.txt": {56:"LocationIsAllowed",
                63:'TESTFIELD("Require Receive",FALSE)',
                66:'TESTFIELD("Require Shipment",FALSE)',
                68:'TESTFIELD("Directed Put-away and Pick",FALSE)',
                193:"CreateInvtPick.SetWhseRequest",
                194:"CreateInvtPick.RUN"},
            "codeunit/Codeunit5760.txt": {341:"PurchHeader.Receive := TRUE",
                346:"PurchHeader.Invoice := TRUE",
                358:"IF PurchPost.RUN(PurchHeader)",
                363:"PurchPost.RUN(PurchHeader)",
                500:"PostedWhseRcptHeader.INSERT",
                547:"INSERT", 765:"CreatePutAway.RUN"},
            "codeunit/Codeunit5763.txt": {367:"SalesHeader.Ship := TRUE",
                370:"SalesHeader.Invoice := Invoice",
                385:"IF SalesPost.RUN(SalesHeader)",
                390:"SalesPost.RUN(SalesHeader)",
                540:'"Qty. Shipped" :=',
                545:"WhseShptLine2.MODIFY", 703:"INSERT"},
            "codeunit/Codeunit7307.txt": {281:"WhseJnlRegisterLine.RUN",
                549:"WhseShptLine.GET", 565:'VALIDATE("Qty. to Ship"',
                568:"WhseShptLine.MODIFY", 588:"PostedWhseRcptLine.MODIFY"},
            "codeunit/Codeunit7313.txt": {81:'IF NOT Location."Bin Mandatory"',
                87:'IF Location."Directed Put-away and Pick"',
                91:"PutAwayTemplHeader.Code",
                98:"PutAwayTemplLine.FIND", 200:'"Always Create Put-away Line"',
                256:"WhseActivLine.INSERT"},
        }
        with zipfile.ZipFile(root / "data/input/datascrip/datascrip.zip") as archive:
            for member, checks in anchors.items():
                lines = archive.read(member).decode("utf-8-sig", errors="replace").splitlines()
                for line_no, fragment in checks.items():
                    with self.subTest(source=member, line=line_no):
                        self.assertIn(fragment.lower(), lines[line_no-1].lower())

    def test_stage3_transfer_order_source_inventory(self):
        """Inventory direct and WMS transfer shipment, receipt and in-transit branches."""
        root = Path(__file__).resolve().parents[1]
        with zipfile.ZipFile(root / "data/input/datascrip/datascrip.zip") as archive:
            for member in ("page/Page5740.txt", "table/Table5740.txt",
                           "table/Table5741.txt", "codeunit/Codeunit5704.txt",
                           "codeunit/Codeunit5705.txt", "codeunit/Codeunit5760.txt",
                           "codeunit/Codeunit5763.txt", "codeunit/Codeunit22.txt"):
                if member not in archive.namelist():
                    print("STAGE3_TRANSFER_MISSING", member)
                    continue
                lines = archive.read(member).decode("utf-8-sig", errors="replace").splitlines()
                hits = [(n, line.strip()) for n, line in enumerate(lines, 1)
                        if any(t in line.lower() for t in
                               ("transferorder", "transfer-order", "transferpost",
                                "transfer-post", "in-transit", "in transit",
                                "transfer-from", "transfer-to", "qty. to ship",
                                "qty. to receive", "transfer shipment", "transfer receipt",
                                "transshpt", "transrcpt", "whse", "commit;"))]
                print("STAGE3_TRANSFER", member, lines[0], repr(hits[:85]))
                self.assertTrue(lines)

    def test_stage3_transfer_posting_persistence_context(self):
        """Inspect posted transfer, in-transit and WMS source dispatch contexts."""
        root = Path(__file__).resolve().parents[1]
        members = ("page/Page5740.txt", "table/Table5740.txt",
                   "codeunit/Codeunit5704.txt", "codeunit/Codeunit5705.txt",
                   "codeunit/Codeunit5760.txt", "codeunit/Codeunit5763.txt")
        tokens = ("transshptheader.insert", "transshptline.insert",
                  "transrcptheader.insert", "transrcptline.insert",
                  "in-transit", "itemjnlpostline.run", "itemjnlpostline.runwithcheck",
                  "itemjnlline", "transferpostshipment.run", "transferpostreceipt.run",
                  "transferpostshipment", "transferpostreceipt", "transline.modify",
                  "qty. shipped", "qty. received", "commit;", "codeunit.run")
        with zipfile.ZipFile(root / "data/input/datascrip/datascrip.zip") as archive:
            for member in members:
                lines = archive.read(member).decode("utf-8-sig", errors="replace").splitlines()
                hits = [(i, line.strip()) for i, line in enumerate(lines, 1)
                        if any(t in line.lower() for t in tokens)]
                print("TRANSFER_PERSISTENCE", member, repr(hits[:130]))
                self.assertTrue(lines)

    def test_stage3_transfer_shipment_receipt_intransit_source_contract(self):
        """Assert posted transfer writes, item journal movement and WMS dispatch."""
        root = Path(__file__).resolve().parents[1]
        anchors = {
            "table/Table14.txt": {83:'Use As In-Transit', 85:'TESTFIELD("Require Put-away",FALSE)', 90:'TESTFIELD("Bin Mandatory",FALSE)'},
            "page/Page5740.txt": {165:"CreateFromOutbndTransferOrder",176:"CreateFromInbndTransferOrder"},
            "codeunit/Codeunit5704.txt": {35:"COMMIT",49:'TESTFIELD("In-Transit Code")',
                74:'"Qty. to Ship"',200:"TransShptHeader.INSERT",
                268:"PostItemJnlLine(",285:"TransShptLine.INSERT",
                333:"TransLine.MODIFY",358:"COMMIT",
                441:'"Entry Type"::Transfer',450:'"Location Code" :=',
                451:'"New Location Code" :=',492:"ItemJnlPostLine.RunWithCheck"},
            "codeunit/Codeunit5705.txt": {40:"COMMIT",54:'TESTFIELD("In-Transit Code")',
                67:'"Qty. to Receive"',210:"TransRcptHeader.INSERT",
                276:"TransRcptLine.INSERT",288:"PostItemJnlLine(",
                342:"TransLine.MODIFY",365:"COMMIT",
                485:'"Entry Type"::Transfer',494:'"Location Code" :=',
                495:'"New Location Code" :=',534:"ItemJnlPostLine.RunWithCheck"},
            "codeunit/Codeunit5760.txt": {395:"TransferPostReceipt.SetHideValidationDialog",
                396:"TransferPostReceipt.SetWhseRcptHeader",
                400:"IF TransferPostReceipt.RUN(TransHeader)",
                405:"TransferPostReceipt.RUN(TransHeader)"},
            "codeunit/Codeunit5763.txt": {445:"TransferPostShipment.SetWhseShptHeader",
                449:"IF TransferPostShipment.RUN(TransHeader)",
                454:"TransferPostShipment.RUN(TransHeader)"},
        }
        with zipfile.ZipFile(root / "data/input/datascrip/datascrip.zip") as archive:
            for member, checks in anchors.items():
                lines = archive.read(member).decode("utf-8-sig", errors="replace").splitlines()
                for line_no, fragment in checks.items():
                    with self.subTest(source=member, line=line_no):
                        self.assertIn(fragment.lower(), lines[line_no-1].lower())

    def test_stage3_item_journal_adjustment_physical_source_inventory(self):
        """Inventory item journal posting and physical inventory source gates."""
        root = Path(__file__).resolve().parents[1]
        tokens = ("positive adjmt.", "negative adjmt.", "phys. inventory",
                  "entry type", "itemjnlpostline", "item ledger entry",
                  "value entry", "itemledgentry.insert", "valueentry.insert",
                  "runwithcheck", "codeunit 22", "codeunit 23",
                  "owner", "quantity (base)", "commit;")
        with zipfile.ZipFile(root / "data/input/datascrip/datascrip.zip") as archive:
            for member in ("page/Page40.txt", "table/Table83.txt",
                           "codeunit/Codeunit22.txt", "codeunit/Codeunit23.txt",
                           "codeunit/Codeunit21.txt", "codeunit/Codeunit241.txt",
                           "report/Report790.txt"):
                if member not in archive.namelist():
                    print("STAGE3_ITEM_MISSING", member)
                    continue
                lines = archive.read(member).decode("utf-8-sig", errors="replace").splitlines()
                hits = [(i, line.strip()) for i, line in enumerate(lines, 1)
                        if any(t in line.lower() for t in tokens)]
                print("STAGE3_ITEM", member, lines[0], repr(hits[:95]))
                self.assertTrue(lines)

    def test_stage3_item_ledger_writer_context(self):
        """Inspect Item Ledger Entry persistence and physical inventory posting branches."""
        root = Path(__file__).resolve().parents[1]
        with zipfile.ZipFile(root / "data/input/datascrip/datascrip.zip") as archive:
            for member, terms in {
                "codeunit/Codeunit22.txt": ("itemledgentry.insert", "globalitemledgentry.insert", "insertitemledgentry", "insertitemledgentry(", "itemledgentry.modify", "valueentry.insert", "insertownership", "phys. inventory", "itemledgentry", "ownership.insert"),
                "codeunit/Codeunit21.txt": ("owner", "phys. inventory", "entry type", "qty. (phys. inventory)"),
                "codeunit/Codeunit23.txt": ("itemjnlpostline.runwithcheck", "phys. inventory", "commit;"),
                "report/Report790.txt": ('"phys. inventory" := true', '"qty. (phys. inventory)"', 'validate("entry type"'),
                "page/Page40.txt": ("codeunit.run", "itemjnlpost", "post", "reservation"),
            }.items():
                lines=archive.read(member).decode("utf-8-sig",errors="replace").splitlines()
                hits=[(n,line.strip()) for n,line in enumerate(lines,1) if any(t in line.lower() for t in terms)]
                print("STAGE3_ITEM_WRITER",member,repr(hits[:110]))
                self.assertTrue(lines)

    def test_stage3_item_ledger_insert_procedure_inventory(self):
        """Inspect the actual InsertItemLedgEntry body, not only its callsite."""
        root=Path(__file__).resolve().parents[1]
        with zipfile.ZipFile(root / "data/input/datascrip/datascrip.zip") as archive:
            lines=archive.read("codeunit/Codeunit22.txt").decode("utf-8-sig",errors="replace").splitlines()
            hits=[i for i,line in enumerate(lines,1) if "PROCEDURE InsertItemLedgEntry@" in line or "PROCEDURE InsertOwnership@" in line or "PROCEDURE InsertValueEntry@" in line]
            for n in hits:
                print("STAGE3_INSERT_PROC",n,repr([(i,lines[i-1].strip()) for i in range(n,min(n+75,len(lines)+1))]))
            self.assertGreaterEqual(len(hits),2)

    def test_stage3_item_journal_posting_ledger_ownership_source_contract(self):
        """Verify Item Journal UI, physical count, posting and real ledger writes."""
        root=Path(__file__).resolve().parents[1]
        anchors={
            "page/Page40.txt":{44:'"Entry Type" >',275:'CODEUNIT.RUN(CODEUNIT::"Item Jnl.-Post",Rec)',288:'CODEUNIT.RUN(CODEUNIT::"Item Jnl.-Post+Print",Rec)'},
            "table/Table83.txt":{217:'"Positive Adjmt.","Entry Type"::"Negative Adjmt."',218:'TESTFIELD("Phys. Inventory",FALSE)'},
            "codeunit/Codeunit21.txt":{92:'Rec_Location.Ownership',93:'Location %1 harus isi Owner.',420:'"Positive Adjmt."',428:'"Negative Adjmt."'},
            "codeunit/Codeunit23.txt":{268:'ItemJnlPostLine.RunWithCheck',544:'ItemJnlPostLine.RunWithCheck',100:'COMMIT;',189:'COMMIT;'},
            "codeunit/Codeunit22.txt":{967:'InsertItemLedgEntry(',996:'InsertValueEntry(',1917:'PROCEDURE InsertItemLedgEntry@',1982:'ItemLedgEntry.INSERT;',2515:'PROCEDURE InsertValueEntry@',906:'ValueEntry.INSERT;',4846:'PROCEDURE InsertOwnership@',4852:'IF NOT Location.Ownership THEN EXIT',4856:'INVTADJMT',4891:'"Transfer Shipment"',4906:'"Transfer Receipt"',4911:'Ownership.INSERT;'},
            "report/Report790.txt":{342:'"Positive Adjmt."',344:'"Negative Adjmt."',354:'"Qty. (Phys. Inventory)" := PhysInvQuantity',355:'"Phys. Inventory" := TRUE'},
        }
        with zipfile.ZipFile(root/"data/input/datascrip/datascrip.zip") as archive:
            for member,checks in anchors.items():
                lines=archive.read(member).decode("utf-8-sig",errors="replace").splitlines()
                for n,fragment in checks.items():
                    with self.subTest(member=member,line=n):
                        self.assertIn(fragment.lower(),lines[n-1].lower())


















    def test_stage9_source_identity_and_freshness(self):
        root=Path(__file__).resolve().parents[1]
        reports=root/"reports/datascrip/business_process"
        archive=(root/"data/input/datascrip/datascrip.zip").read_bytes()
        blob=hashlib.sha1(("blob %d"%len(archive)).encode()+b"\x00"+archive).hexdigest()
        self.assertEqual(blob,"7264aa4b9c93a48d8a076349be4081e6f3ba4a60")
        manifest=json.loads((reports/"candidate_manifest.json").read_text())
        # Stage 9 reconstruction and the later Hardened candidate catalog
        # are different immutable analyzer generations. Verify both exact
        # identities independently; never relabel the newer reports as old.
        state=json.loads((reports/"reconstruction_state.json").read_text())
        self.assertEqual(state["source_sha"],"5845d2897ba41e8cda5c230eb9d2ee1014e4aa0d")
        self.assertEqual(state["global_analysis_fingerprint"],"9fe850b617324e1c45a9a997f1acaff553c0acfee077e0494468344452582607")
        self.assertEqual(state["analysis_fingerprint"],"dac7f527305ac3b9542ccd71e3508a8c250af5bce15000c19d147b87d6fb697f")
        self.assertRegex(manifest["source_sha"], r"^[0-9a-f]{40}$")
        self.assertEqual(manifest["total_candidate_count"], 785)
        # Hardened manifests are regenerated at an immutable tested revision;
        # Stage 9 historical state above remains pinned independently.
        # Hardened generations may advance independently from Stage 9.
        # Require a complete internally identical generation rather than a stale literal.
        for key in ("global_analysis_fingerprint", "analysis_fingerprint"):
            self.assertRegex(manifest[key], r"^[0-9a-f]{64}$")
            self.assertTrue(all(entry[key] == manifest[key] for entry in manifest["candidates"].values()), key)
        self.assertTrue(all(entry["source_sha"] == manifest["source_sha"] for entry in manifest["candidates"].values()))
        print("STAGE9_SOURCE",blob,hashlib.sha256(archive).hexdigest())

    def test_stage9_canonical_catalog(self):
        root=Path(__file__).resolve().parents[1]/"reports/datascrip/business_process"
        import re
        registry=(root/"PROCESS_REGISTRY.md").read_text()
        self.assertNotIn("Not reconstructed",registry)
        self.assertIn("PROCESS_REGISTRY.md",(root/"INDEX.md").read_text())
        links=re.findall(r"\[Stage evidence\]\(([^)]+)\)",registry)
        self.assertEqual(len(set(links)),8)
        for link in links:
            self.assertTrue((root/link).is_file(),link)
        for alias,key in (("Sales Post","sales_order"),("Gen. Journal Line","general_journal"),("P2B","p2b"),("inventory period closing","cross_cutting"),("purchase return","purchase_return")):
            self.assertTrue(any(alias.lower() in line.lower() and line.startswith("| "+key+" |") for line in registry.splitlines()),alias)

    def test_stage8_inventory_close_and_custom_inventory(self):
        root=Path(__file__).resolve().parents[1]
        import re
        from collections import Counter
        with zipfile.ZipFile(root/"data/input/datascrip/datascrip.zip") as archive:
            objects={}
            for member in archive.namelist():
                if not member.endswith(".txt"): continue
                lines=archive.read(member).decode("utf-8-sig",errors="replace").splitlines()
                if not lines: continue
                m=re.match(r"OBJECT\s+(\w+)\s+(\d+)\s+(.+)",lines[0])
                if m: objects[(m[1].lower(),int(m[2]))]=(member,m[3],lines)
            refs=Counter()
            for key,(member,name,lines) in objects.items():
                for line in lines:
                    for m in re.finditer(r"\b(Codeunit|Page|Report|Table|Record|XMLport)\s+(\d+)\b",line,re.I):
                        target=(("table" if m[1].lower()=="record" else m[1].lower()),int(m[2]))
                        if target!=key and target in objects: refs[target]+=1
            for key,(member,name,lines) in sorted(objects.items()):
                if 50000<=key[1]<100000:
                    writes=sum(bool(re.search(r"\.(INSERT|MODIFY|DELETE|RUNWITHCHECK)\b",line,re.I)) for line in lines)
                    print("CUSTOM_TRIAGE",key[0],key[1],name,"refs",refs[key],"write_signals",writes)
                if "inventory period" in name.lower() or "close inventory" in name.lower() or "close year" in name.lower():
                    print("CLOSE_OBJECT",member,name)
                    for n,line in enumerate(lines,1):
                        if re.search(r"close|cost|posting date|error|commit|procedure|modify|insert|testfield",line,re.I):
                            print("CLOSE_SOURCE",member,n,line.strip())
            self.assertTrue(any("inventory period" in v[1].lower() for v in objects.values()))

    def test_stage8_cross_cutting_anchors(self):
        root=Path(__file__).resolve().parents[1]
        anchors={"codeunit/Codeunit439.txt":{79:"SendSalesApprovalRequest",197:"SendPurchaseApprovalRequest",938:"ApproveApprovalRequest",992:"RejectApprovalRequest",1089:"PrePostApprovalCheck",1114:"MoveApprvalEntryToPosted"},"codeunit/Codeunit414.txt":{111:"DIM DEPARTMENT",116:"DIM AREA",120:"DIM PRODUCTGROUP",124:"DIM SLSPERSON",245:"End User Information"},"codeunit/Codeunit7010.txt":{561:"GetPurchLinePrice",607:"GetPurchLineLineDisc"},"report/Report94.txt":{457:"ValidateEndDate",494:"HandleGenJnlLine",589:"IsInvtPeriodClosed"},"codeunit/Codeunit17.txt":{34:"Reverse",210:"ReverseCustLedgEntry",285:"ReverseVendLedgEntry",399:"ReverseVAT",514:"CheckDimComb"}}
        with zipfile.ZipFile(root/"data/input/datascrip/datascrip.zip") as archive:
            for member,checks in anchors.items():
                lines=archive.read(member).decode("utf-8-sig",errors="replace").splitlines()
                for n,fragment in checks.items():
                    self.assertIn(fragment.lower(),lines[n-1].lower(),(member,n))
            ids=(50000,50002,50085,50104,50105,50106,50107)
            for member in archive.namelist():
                if not member.endswith(".txt"): continue
                lines=archive.read(member).decode("utf-8-sig",errors="replace").splitlines()
                if not lines: continue
                for n,line in enumerate(lines,1):
                    if member in ["codeunit/Codeunit%d.txt"%x for x in ids] and any(k in line.lower() for k in ("procedure ",".insert",".modify","error(","commit;","runwithcheck")):
                        print("CUSTOM_BODY",member,n,line.strip())
                    elif any(("Codeunit %d;"%x) in line or ("Codeunit %d "%x) in line for x in ids):
                        print("CUSTOM_REF",member,n,line.strip())

    def test_stage8_cross_cutting_source(self):
        root=Path(__file__).resolve().parents[1]
        with zipfile.ZipFile(root/"data/input/datascrip/datascrip.zip") as archive:
            for member in ("codeunit/Codeunit439.txt","codeunit/Codeunit414.txt","codeunit/Codeunit415.txt","codeunit/Codeunit7000.txt","codeunit/Codeunit7010.txt","table/Table36.txt","table/Table37.txt","table/Table38.txt","table/Table39.txt","table/Table98.txt","table/Table50.txt","report/Report94.txt","codeunit/Codeunit17.txt"):
                self.assertIn(member,archive.namelist())
                lines=archive.read(member).decode("utf-8-sig",errors="replace").splitlines()
                print("CROSS_OBJECT",member,lines[0])
                for n,line in enumerate(lines,1):
                    if any(x in line.lower() for x in ("procedure ","commit;","error(","approval","vat amount","line discount","invoice discount","allow posting","closed","reversal","release","responsibility center")):
                        print("CROSS_SOURCE",member,n,line.strip())
            for member in archive.namelist():
                if member.startswith(("codeunit/","page/","report/","table/")) and member.endswith(".txt"):
                    lines=archive.read(member).decode("utf-8-sig",errors="replace").splitlines()
                    if lines and len(lines[0].split())>3 and lines[0].split()[2].isdigit() and 50000<=int(lines[0].split()[2])<100000:
                        print("CUSTOM_OBJECT",member,lines[0])

    def test_stage7_finance_costing_anchors(self):
        root=Path(__file__).resolve().parents[1]
        anchors={"codeunit/Codeunit11.txt":{49:"RunCheck",351:"CheckDimIDComb",367:"CheckDimValuePosting",424:"SalesDocAlreadyExistsErr",434:"PurchDocAlreadyExistsErr"},"codeunit/Codeunit13.txt":{381:"RunWithCheck",472:"CheckBalance",517:"CheckAddExchRateBalance",464:"COMMIT;"},"codeunit/Codeunit12.txt":{845:"CustLedgEntry.INSERT",925:"VendLedgEntry.INSERT",1248:"INSERT",2452:"CustPostApplyCustLedgEntry",2963:"VendPostApplyVendLedgEntry",3621:"UnapplyCustLedgEntry",3768:"UnapplyVendLedgEntry"},"codeunit/Codeunit226.txt":{34:"Apply",118:"COMMIT;",259:"UnapplyAllPostedAfterThisEntryErr",337:"CannotApplyClosedEntriesErr"},"codeunit/Codeunit227.txt":{34:"Apply",118:"COMMIT;",184:"UnapplyPostedAfterThisEntryErr"},"codeunit/Codeunit5895.txt":{83:"MakeMultiLevelAdjmt",203:"AdjustItemAppliedCost",929:"AdjustItemAvgCost",1720:"RunWithCheck"},"codeunit/Codeunit5802.txt":{122:"Expected Cost Posted to G/L",125:"Cost Posted to G/L",885:"RunWithCheck",1010:"Expected Cost Posted to G/L"},"codeunit/Codeunit22.txt":{1982:"ItemLedgEntry.INSERT",2608:"INSERT",4911:"Ownership.INSERT"},"codeunit/Codeunit99000830.txt":{124:"ReservEntry.INSERT",159:"Serial No."},"codeunit/Codeunit99000845.txt":{1971:"DELETE;"}}
        with zipfile.ZipFile(root/"data/input/datascrip/datascrip.zip") as archive:
            for member,checks in anchors.items():
                lines=archive.read(member).decode("utf-8-sig",errors="replace").splitlines()
                for n,fragment in checks.items():
                    self.assertIn(fragment.lower(),lines[n-1].lower(),(member,n))
            for member,ranges in {"codeunit/Codeunit5802.txt":[(1000,1030)],"codeunit/Codeunit13.txt":[(472,525)],"codeunit/Codeunit12.txt":[(800,850),(880,930)],"report/Report795.txt":[(1,120)]}.items():
                lines=archive.read(member).decode("utf-8-sig",errors="replace").splitlines()
                for start,end in ranges:
                    for n in range(start,min(end,len(lines))+1):
                        print("FIN_EXACT",member,n,lines[n-1].strip())

    def test_stage7_finance_costing_source(self):
        root=Path(__file__).resolve().parents[1]
        with zipfile.ZipFile(root/"data/input/datascrip/datascrip.zip") as archive:
            for member in ("table/Table81.txt","codeunit/Codeunit11.txt","codeunit/Codeunit12.txt","codeunit/Codeunit13.txt","codeunit/Codeunit226.txt","codeunit/Codeunit227.txt","codeunit/Codeunit22.txt","codeunit/Codeunit5895.txt","codeunit/Codeunit5802.txt","report/Report795.txt","codeunit/Codeunit6500.txt","codeunit/Codeunit99000830.txt","codeunit/Codeunit99000845.txt"):
                self.assertIn(member,archive.namelist())
                lines=archive.read(member).decode("utf-8-sig",errors="replace").splitlines()
                print("FIN_OBJECT",member,lines[0])
                for n,line in enumerate(lines,1):
                    if any(x in line.lower() for x in ("procedure ","commit;","error(",".insert;","runwithcheck","dimension set id","checkdim","balance","unapply","applycust","applyvend","adjustcost","postcost","cost amount","remaining amount","ownership")):
                        print("FIN_SOURCE",member,n,line.strip())

    def test_stage6_purchase_return_anchors(self):
        root=Path(__file__).resolve().parents[1]
        anchors={"page/Page6640.txt":{260:"PrePostApprovalCheck",277:"SendPurchaseApprovalRequest",286:"CancelPurchaseApprovalRequest",451:"CreateFromPurchaseReturnOrder"},"codeunit/Codeunit5752.txt":{116:"CreateFromPurchaseReturnOrder"},"codeunit/Codeunit5763.txt":{420:"PurchPost.RUN",425:"PurchPost.RUN",114:"COMMIT;"},"codeunit/Codeunit90.txt":{257:"Return Qty. Shipped",603:"ReturnShptHeader.INSERT",605:"MoveApprvalEntryToPosted",709:"PurchCrMemoHeader.INSERT",1293:"ReturnShptLine.INSERT",1289:"InsertReturnEntryRelation",1583:"GenJnlPostLine.RunWithCheck",2207:"Applies-to Entry",2339:"Exact Cost Reversing Mandatory",2381:"Appl.-to Item Entry",2399:"ItemJnlPostLine.RunWithCheck",6270:"PurchCrMemoLine.INSERT",6271:"CollectValueEntryRelation",411:"COMMIT;",1913:"COMMIT;",1673:"Return Qty. Shipped"}}
        with zipfile.ZipFile(root/"data/input/datascrip/datascrip.zip") as archive:
            for member,checks in anchors.items():
                lines=archive.read(member).decode("utf-8-sig",errors="replace").splitlines()
                for n,fragment in checks.items():
                    self.assertIn(fragment.lower(),lines[n-1].lower(),(member,n))
            for member in archive.namelist():
                if member.startswith("codeunit/") and member.endswith(".txt"):
                    lines=archive.read(member).decode("utf-8-sig",errors="replace").splitlines()
                    if lines and "undo return shipment" in lines[0].lower():
                        for n,line in enumerate(lines,1):
                            if any(x in line.lower() for x in ("procedure ","error(",".insert","runwithcheck","commit;","correction","quantity","invoice")):
                                print("PURCH_UNDO",member,n,line.strip())
            for member,ranges in {"codeunit/Codeunit91.txt":[(1,100)],"codeunit/Codeunit90.txt":[(110,145),(1490,1510),(1550,1585),(1810,1825),(6215,6235)],"page/Page6640.txt":[(250,265)]}.items():
                lines=archive.read(member).decode("utf-8-sig",errors="replace").splitlines()
                for start,end in ranges:
                    for n in range(start,min(end,len(lines))+1):
                        print("PURCH_EXACT",member,n,lines[n-1].strip())

    def test_stage6_purchase_return_source(self):
        root=Path(__file__).resolve().parents[1]
        with zipfile.ZipFile(root/"data/input/datascrip/datascrip.zip") as archive:
            for member in ("page/Page6640.txt","page/Page6641.txt","page/Page52.txt","codeunit/Codeunit90.txt","codeunit/Codeunit91.txt","codeunit/Codeunit5763.txt","codeunit/Codeunit5752.txt","table/Table39.txt","table/Table6650.txt","table/Table6651.txt","table/Table124.txt","table/Table125.txt"):
                self.assertIn(member,archive.namelist())
                lines=archive.read(member).decode("utf-8-sig",errors="replace").splitlines()
                print("PURCH_RETURN_OBJECT",member,lines[0])
                for n,line in enumerate(lines,1):
                    if any(x in line.lower() for x in ("return order","return shipment","returnshpt","purchcrmemo","purch. cr. memo","approval","exact cost reversing","appl.-to item entry","itemjnlpostline","genjnlpostline","commit;","purchpost.run","createfrompurch","undo return","return qty.","ownership")):
                        print("PURCH_RETURN",member,n,line.strip())

    def test_stage5_branch_contracts(self):
        root=Path(__file__).resolve().parents[1]
        anchors={
            "table/Table50013.txt":{121:"Item Journal,Transfer Order,Loan",333:"Open,Release,Cancel,Approve,Close",599:"Status::Open"},
            "table/Table50056.txt":{38:"Requester,Owner,Confirmation"},
            "page/Page50062.txt":{98:"P2BManagement.Approved",121:"P2BManagement.Canceled",166:"P2BManagement.Posted",490:"IsSkipApproveLevel"},
            "codeunit/Codeunit50100.txt":{1044:"Status::Approve",1345:"MODIFYALL(Status",3300:"Status::Release",3312:"IsSkipApproveLevel",3356:"Status::Release",3389:"Status::Cancel",3697:"ERROR",3716:"PostingTransferOrderWMS",3719:"PostingItemJournal",3726:"PostingOwnerTransfer",3728:"PostingTransferOrder",3733:"PostingLoan",3745:"Status::Close",3749:"COMMIT;",3811:"P2B Document No.",3853:"COMMIT;",3933:"DELETEALL",3934:"COMMIT;",3991:"INSERT",4009:"COMMIT;",4113:"DELETEALL",4114:"COMMIT;",4218:"COMMIT;",4223:"//cWMS_Mgt.PostingOwnershipTransfer",4264:"INSERT",4301:"COMMIT;",4392:"INSERT",4441:"COMMIT;",4597:"Comment Line"},
            "codeunit/Codeunit50051.txt":{69:"CekPostOwnTransfer"},
            "codeunit/Codeunit22.txt":{4911:"Ownership.INSERT"},
        }
        with zipfile.ZipFile(root/"data/input/datascrip/datascrip.zip") as archive:
            for member,checks in anchors.items():
                lines=archive.read(member).decode("utf-8-sig",errors="replace").splitlines()
                for n,fragment in checks.items():
                    self.assertIn(fragment.lower(),lines[n-1].lower(),(member,n))
            for member,ranges in {
                "codeunit/Codeunit50100.txt":[(1030,1075),(3707,3736),(4010,4035),(4140,4225)],
                "codeunit/Codeunit50051.txt":[(1,110),(155,220)],
                "page/Page50062.txt":[(70,185),(469,493)],
                "table/Table50013.txt":[(70,125)],
                "table/Table50014.txt":[(1,100)],
            }.items():
                lines=archive.read(member).decode("utf-8-sig",errors="replace").splitlines()
                for start,end in ranges:
                    for n in range(start,min(end,len(lines))+1):
                        print("P2B_EXACT",member,n,lines[n-1].strip())

    def test_stage5_p2b_ownership_source_reconstruction(self):
        root = Path(__file__).resolve().parents[1]
        with zipfile.ZipFile(root / "data/input/datascrip/datascrip.zip") as archive:
            required = ("page/Page50062.txt","codeunit/Codeunit50100.txt","codeunit/Codeunit50051.txt","table/Table50014.txt","table/Table50035.txt","table/Table50037.txt","table/Table50055.txt","table/Table50056.txt")
            for member in required:
                self.assertIn(member,archive.namelist())
            for member in archive.namelist():
                if not member.endswith(".txt"):
                    continue
                lines=archive.read(member).decode("utf-8-sig",errors="replace").splitlines()
                if not lines:
                    continue
                if member not in required and not any(t in lines[0].lower() for t in ("p2b","ownership transfer","loan")):
                    continue
                print("P2B_OBJECT",member,lines[0])
                for n,line in enumerate(lines,1):
                    if any(t in line.lower() for t in ("procedure ","optionstring","captionml","status","approve","reject","skip","cancel","release","comment","requester","permission","userid","user id","posting","post","commit;","error(",".insert"," .modify",".delete","loan","transfer","p2b")):
                        print("P2B_SOURCE",member,n,line.strip())

    def test_stage4_return_posting_contract_and_context(self):
        root = Path(__file__).resolve().parents[1]
        anchors = {
            "page/Page6630.txt": {378:"CreateFromSalesReturnOrder",411:"Sales-Post (Y/N) Ship",424:"Sales-Post (Y/N) Invoice",780:'Responsibility Center'},
            "codeunit/Codeunit50081.txt": {56:"Receive := TRUE",57:"Invoice := FALSE",100:"SalesPost.RUN"},
            "codeunit/Codeunit50082.txt": {48:"Receive := FALSE",49:"Invoice := TRUE",58:"SalesPost.RUN"},
            "codeunit/Codeunit80.txt": {206:"Return Qty. Received",871:"SalesCrMemoHeader.INSERT",1588:"SalesCrMemoLine.INSERT",1647:"CollectValueEntryRelation"},
        }
        with zipfile.ZipFile(root / "data/input/datascrip/datascrip.zip") as archive:
            for member, checks in anchors.items():
                lines = archive.read(member).decode("utf-8-sig", errors="replace").splitlines()
                for n, fragment in checks.items():
                    self.assertIn(fragment.lower(),lines[n-1].lower())
            for member in ("codeunit/Codeunit80.txt","codeunit/Codeunit5751.txt","codeunit/Codeunit5760.txt","codeunit/Codeunit439.txt","codeunit/Codeunit50081.txt","codeunit/Codeunit50082.txt","codeunit/Codeunit12.txt","codeunit/Codeunit22.txt","table/Table37.txt","table/Table6661.txt"):
                lines = archive.read(member).decode("utf-8-sig", errors="replace").splitlines()
                proc = ""
                for n,line in enumerate(lines,1):
                    if "PROCEDURE " in line:
                        proc=line.strip().split("@")[0]
                    if any(t in line.lower() for t in ("returnrcptheader.insert","returnrcptline.insert","returnreceiptheader.insert","returnreceiptline.insert","salescrmemoheader.insert","salescrmemoline.insert","genjnlpostline.run","itemjnlpostline.run","custledgerentry.insert","gle ntry.insert".replace(" ",""),"gledgentry.insert","valueentry.insert","itemledgentry.insert","exact cost reversing","appl.-from item entry","createfromsalesreturnorder","prepostapprovalchecksales","salespost.run","commit;","undo return receipt","return qty. to receive","return qty. received","salespost.setwhse","salespost.run","codeunit::\"sales-post\"")):
                        print("RETURN_POST_CONTEXT",member,n,proc,repr(lines[max(0,n-3):n+2]))

    def test_stage4_return_entry_contract(self):
        root = Path(__file__).resolve().parents[1]
        anchors = {
            "page/Page6630.txt": {14:"Document Type=FILTER(Return Order)",22:"UserMgt.GetSalesFilter",34:"UserMgt.GetSalesFilter",355:"SendSalesApprovalRequest",364:"CancelSalesApprovalRequest",411:"Sales-Post (Y/N) Ship",424:"Sales-Post (Y/N) Invoice",487:"Batch Post Sales Return Orders",781:"Responsibility Center must filled"},
            "page/Page6631.txt": {17:"Document Type=FILTER(Return Order)"},
            "page/Page9304.txt": {17:"CardPageID=Sales Return Order",233:"Sales-Post (Yes/No)"},
            "page/Page44.txt": {233:"SendSalesApprovalRequest",261:"Sales-Post (Yes/No)"},
        }
        with zipfile.ZipFile(root / "data/input/datascrip/datascrip.zip") as archive:
            for member, checks in anchors.items():
                lines = archive.read(member).decode("utf-8-sig", errors="replace").splitlines()
                for n, fragment in checks.items():
                    self.assertIn(fragment.lower(),lines[n-1].lower())
                if member.endswith("Page6630.txt"):
                    for start,end in ((18,65),(370,470),(765,805)):
                        print("RETURN_ENTRY_CONTEXT",member,start,repr(lines[start-1:end]))
            for member in archive.namelist():
                if not member.startswith("codeunit/") or not member.endswith(".txt"):
                    continue
                lines = archive.read(member).decode("utf-8-sig", errors="replace").splitlines()
                if not lines:
                    continue
                if member in ("codeunit/Codeunit439.txt","codeunit/Codeunit80.txt","codeunit/Codeunit81.txt") or "sales-post (y/n)" in lines[0].lower():
                    for n,line in enumerate(lines,1):
                        if any(t in line.lower() for t in ("prepostapprovalcheck","checksalesapproval","checksales","checkdept","responsibility center","salespost.run","sales-post","return order","receive :=","invoice :=")):
                            print("RETURN_AUTH_CONTEXT",member,n,line.strip())

    def test_stage4_sales_return_source_inventory(self):
        root = Path(__file__).resolve().parents[1]
        with zipfile.ZipFile(root / "data/input/datascrip/datascrip.zip") as archive:
            targets = {"table/Table36.txt","table/Table37.txt","codeunit/Codeunit80.txt","codeunit/Codeunit81.txt","codeunit/Codeunit82.txt","codeunit/Codeunit5760.txt","codeunit/Codeunit5763.txt","codeunit/Codeunit22.txt","codeunit/Codeunit12.txt","table/Table6660.txt","table/Table6661.txt","table/Table114.txt","table/Table115.txt"}
            for member in archive.namelist():
                if not member.lower().endswith(".txt"):
                    continue
                lines = archive.read(member).decode("utf-8-sig", errors="replace").splitlines()
                if not lines:
                    continue
                if member not in targets and not (member.startswith("page/") and any(t in lines[0].lower() for t in ("sales return","sales credit memo","return receipt"))):
                    continue
                hits = [(n,line.strip()) for n,line in enumerate(lines,1)
                        if any(t in line.lower() for t in ("return order","return receipt","return qty","credit memo","checkdept","responsibility center","approval","authorize","commit;","sales-post","returnreceipt","salescrmemo","appl.-from item entry","exact cost reversing"))]
                print("STAGE4_OBJECT",member,lines[0],len(hits))
                for n,line in hits[:160]:
                    print("STAGE4_ANCHOR",member,n,line)
            for member in targets:
                self.assertIn(member,archive.namelist())

    def test_stage3_custom_wms_callers_and_transaction_context(self):
        root = Path(__file__).resolve().parents[1]
        anchors = {
            "table/Table37.txt": {655:".CekQuantity(1"},
            "table/Table39.txt": {593:".CekQuantity(2"},
            "table/Table50014.txt": {222:".CekQuantity(",238:".CekQuantity(",339:".CekQuantity(",433:".CekQuantity("},
            "table/Table50037.txt": {94:".CekQuantity("},
            "table/Table5741.txt": {142:".CekQuantity(3",712:".ValidateOwnerTransferField("},
            "table/Table5745.txt": {113:".ValidateOwnerTransferField("},
            "table/Table83.txt": {383:".NewCekQuantity(4"},
            "table/Table7321.txt": {340:".ValidateOwnerField("},
        }
        with zipfile.ZipFile(root / "data/input/datascrip/datascrip.zip") as archive:
            for member, checks in anchors.items():
                lines = archive.read(member).decode("utf-8-sig", errors="replace").splitlines()
                for n, fragment in checks.items():
                    self.assertIn(fragment.lower(), lines[n-1].lower())
                    print("WMS_GUARD_CONTEXT", member, n, repr(lines[max(0,n-4):n+10]))
            for member in archive.namelist():
                if not member.lower().endswith(".txt"):
                    continue
                lines = archive.read(member).decode("utf-8-sig", errors="replace").splitlines()
                hits = [(n,line.strip()) for n,line in enumerate(lines,1)
                        if any(t in line.lower() for t in ("cekpostowntransfer","postowntransfer"))]
                if hits or member in ("codeunit/Codeunit50051.txt","codeunit/Codeunit23.txt","codeunit/Codeunit5704.txt","codeunit/Codeunit5705.txt"):
                    commits = [(n,line.strip()) for n,line in enumerate(lines,1) if "commit;" in line.lower()]
                    print("WMS_TRANSACTION",member,repr(hits),repr(commits))

    def test_stage3_reservation_and_custom_wms_source_contract(self):
        """Verify observed reservation persistence, application and WMS guards."""
        root = Path(__file__).resolve().parents[1]
        anchors = {
            "codeunit/Codeunit99000830.txt": {124:"ReservEntry.INSERT",128:"ReservEntry2.INSERT",156:"sign * Quantity",157:"sign * QuantityBase",159:"ForSerialNo",160:"ForLotNo",787:'InsertReservEntry."Item Ledger Entry No." := EntryNo',792:'InsertReservEntry."Appl.-to Item Entry" := EntryNo',797:'InsertReservEntry."Appl.-from Item Entry" := EntryNo',829:"ReservEntry.MODIFY",877:"ReservEntry.MODIFY",878:"DELETE",898:"ReservEntry.INSERT",901:"ReservEntryTo.INSERT"},
            "codeunit/Codeunit99000845.txt": {1970:"QtyToRelease",1971:"ReservEntry.DELETE"},
            "codeunit/Codeunit22.txt": {956:"ApplyItemLedgEntry",1483:"NOT PostponeReservationHandling",1493:"Reservation Status",1497:"ReservEntry.FINDFIRST",1510:"UseReservationApplication",1571:"ReservationPreventsApplication",1980:"ItemLedgEntry.UpdateItemTracking",2203:"ItemApplnEntry.INSERT",4911:"Ownership.INSERT"},
            "codeunit/Codeunit50051.txt": {176:"ERROR(",184:"sudah pernah diposting",216:"Quantity must be Balance",231:"Location Code cannot be blank",379:"Owner cannot be blank",491:"Unit of Measure Code invalid",613:"ERROR(",1284:"Owner cannot be blank",1372:"Unit of Measure Code invalid"},
        }
        with zipfile.ZipFile(root / "data/input/datascrip/datascrip.zip") as archive:
            for member, checks in anchors.items():
                lines = archive.read(member).decode("utf-8-sig", errors="replace").splitlines()
                for n, fragment in checks.items():
                    with self.subTest(member=member, line=n):
                        self.assertIn(fragment.lower(), lines[n-1].lower())
            for member in archive.namelist():
                if not member.lower().endswith(".txt"):
                    continue
                lines = archive.read(member).decode("utf-8-sig", errors="replace").splitlines()
                hits = [(n, line.strip()) for n, line in enumerate(lines, 1)
                        if "codeunit 50051" in line.lower() or any(t in line.lower() for t in (".cekpostowntransfer", ".cekquantity", ".newcekquantity", ".validateownerfield", ".validateownertransferfield"))]
                if hits:
                    print("WMS_CALLER", member, repr(hits))

    def test_stage3_reservation_persistence_and_wms_context(self):
        """Extract mutation and posting contexts from original source."""
        root = Path(__file__).resolve().parents[1]
        with zipfile.ZipFile(root / "data/input/datascrip/datascrip.zip") as archive:
            targets = {
                "codeunit/Codeunit99000830.txt": ("insert", "delete", "modify", "record 337"),
                "codeunit/Codeunit99000845.txt": ("insert", "delete", "modify", "record 337"),
                "codeunit/Codeunit22.txt": ("applyitemledgentry", "itemapplnentry.insert", "reservation", "updateitemtracking", "ownership.insert"),
                "codeunit/Codeunit50051.txt": ("procedure ", "commit;", "error(", ".run", "ownership", "p2b"),
            }
            for member, terms in targets.items():
                lines = archive.read(member).decode("utf-8-sig", errors="replace").splitlines()
                proc = "object scope"
                hits = []
                for n, line in enumerate(lines, 1):
                    if "PROCEDURE " in line:
                        proc = line.strip()
                    if any(t in line.lower() for t in terms):
                        hits.append((n, proc, line.strip()))
                self.assertTrue(hits, member)
                for hit in hits:
                    print("STAGE3_MUTATION_CONTEXT", member, repr(hit))

    def test_stage3_reservation_tracking_ownership_source_inventory(self):
        """Inventory reservation, tracking, application and ownership reconciliation."""
        root=Path(__file__).resolve().parents[1]
        targets={
            "table/Table337.txt":("reservation status","quantity (base)","source type","binding","item tracking","owner"),
            "table/Table336.txt":("serial no.","lot no.","quantity (base)","tracking"),
            "table/Table6507.txt":("serial no.","lot no.","item no.","quantity"),
            "codeunit/Codeunit99000845.txt":("reservation","tracking","transfer","quantity"),
            "codeunit/Codeunit6500.txt":("tracking","serial","lot","reservation"),
            "codeunit/Codeunit22.txt":("applyitemledgentry","insertownership","checkremainingqty","itemledgentry.insert","item application entry","reservation"),
            "table/Table50035.txt":("owner","quantity","location code","item ledger entry"),
        }
        with zipfile.ZipFile(root/"data/input/datascrip/datascrip.zip") as archive:
            for member,terms in targets.items():
                if member not in archive.namelist():
                    print("STAGE3_RESERVATION_MISSING",member)
                    continue
                lines=archive.read(member).decode("utf-8-sig",errors="replace").splitlines()
                hits=[(n,line.strip()) for n,line in enumerate(lines,1) if any(t in line.lower() for t in terms)]
                print("STAGE3_RESERVATION",member,lines[0],repr(hits[:90]))
                self.assertTrue(lines)

    def test_sales_order_invoice_custom_rules_and_dimension_guard(self):
        """Assert source predicates for custom invoice controls and department mismatch."""
        root = Path(__file__).resolve().parents[1]
        rules = {
            "page/Page42.txt": {
                1951: "VAT Bus. Posting Group",
                1965: "10000000",
                1967: "Code Transaction",
                1972: "Code Transaction",
                2008: "Qty. to Invoice",
                2020: "Quantity Shipped",
                2027: "PrePostApprovalCheck",
                2034: "Sales-Post (Y/N) Invoice",
            },
            "codeunit/Codeunit80.txt": {
                4318: "Shortcut Dimension 1 Code",
                4319: "ERROR(",
                4815: "Directed Put-away and Pick",
                4849: "Adjustment Bin Code",
            },
        }
        with zipfile.ZipFile(root / "data/input/datascrip/datascrip.zip") as z:
            for path, checks in rules.items():
                source = z.read(path).decode("utf-8-sig", errors="replace").splitlines()
                for number, fragment in checks.items():
                    with self.subTest(path=path, line=number):
                        self.assertIn(fragment, source[number - 1])
