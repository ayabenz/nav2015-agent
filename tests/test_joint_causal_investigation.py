"""Unseen-domain synthetic tests of general procedural discovery and causality.

No source names, procedure IDs, or literals from the Datascrip regression are
used. These tests exercise the algorithm rather than a known question mapping.
"""
from __future__ import annotations

from zipfile import ZipFile

from nav_ai.joint_procedure_discovery import discover_joint_procedures
from nav_ai.causal_procedure_trace import trace_procedure_witnesses
from nav_ai.causal_answer_assembler import synthesize_causal_source_answer


def _archive(tmp_path):
    root = tmp_path / "input" / "datascrip"
    root.mkdir(parents=True)
    text = """OBJECT Codeunit 73517 Unseen-Document
{
  CODE
  {
    PROCEDURE ProcessReversal@1()
    BEGIN
      IF MustProcess THEN
        VerifyDelivery;
    END;
    LOCAL PROCEDURE VerifyDelivery@2()
    VAR
      ShowError : Boolean;
    BEGIN
      CASE Line."Document Type" OF
        Line."Document Type"::"Reversal":
          IF ((Location."Require Verification") AND
              (Line.Quantity >= 0))
          THEN BEGIN
            IF Location."Directed Handling" THEN
              ShowError := TRUE
            ELSE
              IF ExistingLines THEN
                ShowError := TRUE;
          END;
      END;
      IF ShowError THEN
        ERROR('Validation rejected');
    END;
  }
}
"""
    with ZipFile(root / "datascrip.zip", "w") as z:
        z.writestr("codeunit/Codeunit73517.txt", text)
        z.writestr("codeunit/Codeunit73518.txt", """OBJECT Codeunit 73518 Unrelated
{
 CODE
 {
  PROCEDURE ReversalPrinting@1()
  BEGIN
    MESSAGE('Printing');
  END;
 }
}
""")
    return text


def test_joint_procedure_finds_distributed_business_concepts(tmp_path):
    _archive(tmp_path)
    result = discover_joint_procedures(
        "What makes reversal delivery verification reject?", data_dir=str(tmp_path))
    assert result["status"] == "success"
    names = [(x["path"], x["procedure"]) for x in result["procedures"]]
    assert ("codeunit/Codeunit73517.txt", "VerifyDelivery") in names
    assert result["source_verified"] is False  # index candidate, not yet source proof
    assert len(result["source_archive_sha256"]) == 64


def test_causal_trace_connects_case_condition_assignment_error_and_caller(tmp_path):
    text = _archive(tmp_path)
    line = next(i for i, s in enumerate(text.splitlines(), 1)
                if "PROCEDURE VerifyDelivery" in s)
    out = trace_procedure_witnesses(
        "Why does a reversal delivery get rejected?",
        path="codeunit/Codeunit73517.txt", declaration_line=line,
        data_dir=str(tmp_path))
    assert out["status"] == "success"
    assert out["source_verified"] is True
    assert out["complete_cfg_verified"] is False
    assert out["same_object_callers"][0]["caller_procedure"] == "ProcessReversal"
    assert any(x["guard_variables"] == ["showerror"]
               for x in out["causal_chains"])
    chain = next(x for x in out["causal_chains"]
                 if x["guard_variables"] == ["showerror"])
    assert any(a["target"] == "ShowError" for a in chain["possible_assignments"])
    assert any("Reversal" in b["label"] for b in chain["case_branches"])
    assert any("Require Verification" in g["predicate"]
               for g in chain["possible_branch_guards"])
    assert any("ERROR" in c["effect"]["statement"] for c in out["causal_chains"])
    assert all(c["cfg_path_verified"] is False for c in out["causal_chains"])


def test_answer_assembler_selects_relevant_case_and_cites_actual_caller(tmp_path):
    text = _archive(tmp_path)
    line = next(i for i, s in enumerate(text.splitlines(), 1)
                if "PROCEDURE VerifyDelivery" in s)
    witness = trace_procedure_witnesses(
        "When is reversal delivery rejected during processing?",
        path="codeunit/Codeunit73517.txt", declaration_line=line,
        data_dir=str(tmp_path))
    result = synthesize_causal_source_answer(
        "When is reversal delivery rejected during processing?", [witness])
    assert result["status"] == "conditional_source_explanation"
    assert result["selected_case_branch"]["label"].endswith('::"Reversal"')
    assert "Require Verification" in result["text"]
    assert "ShowError := TRUE" in result["text"]
    assert "Jika tidak (ELSE" in result["business_summary"]
    assert "Jika ShowError terpenuhi" in result["business_summary"]
    assert "ProcessReversal" in result["text"]
    assert "ERROR" in result["text"]
    assert result["complete_answer_ready"] is False
    assert all(ref.startswith("datascrip.zip!/") for ref in result["citations"])


def test_answer_assembler_refuses_unrelated_static_error_observation():
    result = synthesize_causal_source_answer(
        "unseen mutation", [{
            "path": "codeunit/Codeunit73517.txt", "procedure": "NoCausality",
            "causal_chains": [{"effect": {"statement": "ERROR('x')"},
                               "possible_assignments": [],
                               "guard_variables": []}],
        }])
    assert result["status"] == "insufficient_causal_evidence"
    assert not result["complete_answer_ready"]


def test_caller_scope_excludes_preceding_unrelated_sibling(tmp_path):
    _archive(tmp_path)
    text = """OBJECT Codeunit 73519 ShippingValidation
{
 CODE
 {
   PROCEDURE ProcessEvents@1()
   BEGIN
     IF Preliminary THEN BEGIN
       ValidateEvent;
     END;
     IF Reversal THEN BEGIN
       Ledger.SETFILTER("Reversal Count",'<>0');
       ValidateEvent;
     END;
   END;
   LOCAL PROCEDURE ValidateEvent@2()
   VAR
     ShowError : Boolean;
   BEGIN
     CASE Rec."Document Type" OF
       Rec."Document Type"::"Reversal":
         IF Rec.Quantity >= 0 THEN
           ShowError := TRUE;
     END;
     IF ShowError THEN
       ERROR('Rejected');
   END;
 }
}
"""
    archive = tmp_path / "input" / "datascrip" / "datascrip.zip"
    with ZipFile(archive, "a") as z:
        z.writestr("codeunit/Codeunit73519.txt", text)
    line = next(i for i, row in enumerate(text.splitlines(), 1)
                if "PROCEDURE ValidateEvent" in row)
    witness = trace_procedure_witnesses(
        "Why is reversal rejected?",
        path="codeunit/Codeunit73519.txt", declaration_line=line,
        data_dir=str(tmp_path))
    calls = witness["same_object_callers"]
    assert len(calls) == 2
    assert "IF Preliminary" in calls[0]["caller_scope_source"][0]["text"]
    assert "IF Reversal" in calls[1]["caller_scope_source"][0]["text"]
    result = synthesize_causal_source_answer(
        "Why is reversal rejected?", [witness])
    assert result["status"] == "conditional_source_explanation"
    assert "Prasyarat pemanggilan: IF Reversal THEN" not in result["text"] or (
        "Caller context: Ledger.SETFILTER" in result["text"])
    assert "Ledger.SETFILTER" in result["text"]
    assert "IF Preliminary" not in result["text"]


def test_case_option_selection_prefers_exact_requested_option_without_prefix_leak():
    from nav_ai.causal_answer_assembler import _branch_choice
    chain = {"possible_assignments": [
        {"line": 13, "target": "Denied", "value": "TRUE",
         "branch": {"line": 10, "label": 'Entry."Process Type"::Dispatch'}},
        {"line": 23, "target": "Denied", "value": "TRUE",
         "branch": {"line": 20, "label": 'Entry."Process Type"::"Reverse Dispatch"'}},
    ]}
    direct, assignments = _branch_choice("Why can dispatch fail?", chain)
    assert direct["line"] == 10
    assert [a["line"] for a in assignments] == [13]
    reverse, assignments = _branch_choice(
        "Why can reverse dispatch fail?", chain)
    assert reverse["line"] == 20
    assert [a["line"] for a in assignments] == [23]
