"""P9: provider policy leaves investigation to the AI and encourages explanations."""
from nav_ai.investigation_policy import (
    INVESTIGATION_EXPLANATION_POLICY, explanation_requirements,
)


def test_policy_requires_source_lineage_explanations_without_forced_tool_order():
    text = INVESTIGATION_EXPLANATION_POLICY.casefold()
    for term in ("origin", "callee", "caller", "assignment", "runtime",
                 "unknown", "source", "stopping"):
        assert term in text
    assert "no forced tool minimum" in text
    assert "independently decide" in text
    assert "mandatory orchestration" in text
    assert "minimum five" not in text


def test_explanation_obligations_are_evidence_classes_not_nav_domain_ids():
    assert "upstream_parameters" in explanation_requirements("variable_origin")
    assert "callee_effects" in explanation_requirements("call_explanation")
    assert "runtime_uncertainty" in explanation_requirements("conditional_effect")
    assert explanation_requirements("unknown") == ()
