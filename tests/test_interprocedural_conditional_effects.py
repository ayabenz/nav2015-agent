from nav_ai.analysis.interprocedural import build_caller_var_effect_map


def _binding(actual, path):
    return {
        "call_sites": [{
            "line": 42,
            "arguments": [{
                "parameter": "DoUpdate",
                "formal_type": "Boolean",
                "argument": actual,
                "type_match": "compatible_literal",
            }],
            "var_parameter_effects": [{
                "parameter": "Header",
                "caller_argument": "SalesHeader",
                "mutations": [{
                    "target": "Header.Status",
                    "expression": "Header.Status::Released",
                    "line": 18,
                    "source_file": "callee.txt",
                    "path": path,
                }],
            }],
        }]
    }


def test_conditional_var_mutation_propagates_when_callsite_selects_path():
    binding = _binding(
        "FALSE",
        [{"if": "DoUpdate", "outcome": False}],
    )
    effects = build_caller_var_effect_map(binding)
    assert len(effects[42]) == 1
    assert effects[42][0]["target"] == "SalesHeader.Status"
    assert effects[42][0]["path_specialization"] == "call_site_boolean_arguments"
    assert effects[42][0]["runtime_evaluated"] is False


def test_conditional_var_mutation_discards_incompatible_path():
    binding = _binding(
        "FALSE",
        [{"if": "DoUpdate", "outcome": True}],
    )
    assert build_caller_var_effect_map(binding) == {}


def test_conditional_var_mutation_is_not_propagated_when_predicate_unknown():
    binding = _binding(
        "FALSE",
        [{"if": "SomeOtherCondition", "outcome": True}],
    )
    assert build_caller_var_effect_map(binding) == {}


def test_mixed_resolved_and_unknown_path_is_not_claimed_definite():
    binding = _binding(
        "FALSE",
        [
            {"if": "DoUpdate", "outcome": False},
            {"if": "DatabaseFlag", "outcome": True},
        ],
    )
    assert build_caller_var_effect_map(binding) == {}


def test_unconditional_var_mutation_still_propagates():
    binding = _binding("FALSE", [])
    effects = build_caller_var_effect_map(binding)
    assert len(effects[42]) == 1
    assert effects[42][0]["path_specialization"] == "unconditional"


def test_conflicting_static_var_assignments_do_not_become_definite_caller_value():
    binding = _binding("TRUE", [])
    binding["call_sites"][0]["var_parameter_effects"][0]["mutations"] = [
        {"target": "Header.Status", "expression": "Status::Open",
         "line": 10, "source_file": "callee.txt", "path": []},
        {"target": "Header.Status", "expression": "Status::Released",
         "line": 13, "source_file": "callee.txt", "path": []},
    ]
    assert build_caller_var_effect_map(binding) == {}


def test_duplicate_agreeing_var_mutations_do_not_create_duplicate_definite_effects():
    binding = _binding("TRUE", [])
    original = binding["call_sites"][0]["var_parameter_effects"][0]["mutations"][0]
    binding["call_sites"][0]["var_parameter_effects"][0]["mutations"].append(dict(original))
    effects = build_caller_var_effect_map(binding)
    assert len(effects[42]) == 1
    assert effects[42][0]["target"] == "SalesHeader.Status"


def test_mismatched_record_type_and_non_var_formal_refuse_effect_propagation():
    binding = _binding("TRUE", [])
    site = binding["call_sites"][0]
    site["arguments"].append({
        "parameter": "Header", "argument": "SalesHeader",
        "formal_type": "Record 36", "by_reference": True,
        "type_match": False})
    assert build_caller_var_effect_map(binding) == {}
    site["arguments"][-1]["type_match"] = True
    assert build_caller_var_effect_map(binding)[42]
    site["arguments"][-1]["by_reference"] = False
    assert build_caller_var_effect_map(binding) == {}


def test_invalid_argument_arity_must_not_propagate_record_effects():
    binding = _binding("TRUE", [])
    binding["call_sites"][0]["argument_count_valid"] = False
    assert build_caller_var_effect_map(binding) == {}


def test_possible_conditional_overwrite_blocks_unconditional_var_propagation():
    binding = _binding("TRUE", [])
    binding["call_sites"][0]["var_parameter_effects"][0]["mutations"] = [
        {"target": "Header.Status", "expression": "Status::Open",
         "line": 10, "source_file": "callee.txt", "path": []},
        {"target": "Header.Status", "expression": "Status::Released",
         "line": 13, "source_file": "callee.txt",
         "path": [{"if": "UnknownPredicate", "outcome": True}]},
    ]
    assert build_caller_var_effect_map(binding) == {}


def test_impossible_conditional_overwrite_does_not_block_known_literal_path():
    binding = _binding("FALSE", [])
    binding["call_sites"][0]["var_parameter_effects"][0]["mutations"] = [
        {"target": "Header.Status", "expression": "Status::Open",
         "line": 10, "source_file": "callee.txt", "path": []},
        {"target": "Header.Status", "expression": "Status::Released",
         "line": 13, "source_file": "callee.txt",
         "path": [{"if": "DoUpdate", "outcome": True}]},
    ]
    mapped = build_caller_var_effect_map(binding)
    assert len(mapped[42]) == 1
    assert mapped[42][0]["expression"] == "Status::Open"


def test_boolean_var_literal_is_not_a_writable_alias():
    binding = _binding("TRUE", [])
    site = binding["call_sites"][0]
    site["var_parameter_effects"][0]["parameter"] = "UpdateFlag"
    site["var_parameter_effects"][0]["caller_argument"] = "FALSE"
    site["var_parameter_effects"][0]["mutations"] = [
        {"target": "UpdateFlag", "expression": "TRUE", "path": []}
    ]
    assert build_caller_var_effect_map(binding) == {}
