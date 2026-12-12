from nav_ai.literal_disagreements import literal_disagreements


def observation(text, **changes):
    return dict({'canonical_process': 'sales_order', 'source_path': 'codeunit/Codeunit80.txt',
                 'start': 20, 'end': 20, 'artifact_id': 'sales', 'report_line_start': 10,
                 'observation': text}, **changes)


def test_same_artifact_opposing_boolean_quotes_preserve_provenance():
    rows = [observation('SalesHeader.Invoice := TRUE;'),
            observation('SalesHeader.Invoice := FALSE;', report_line_start=30)]
    result = literal_disagreements(rows)
    assert len(result) == 1
    assert result[0]['same_artifact'] is True
    assert result[0]['confirmed_semantic_contradiction'] is False
    assert {x['report_line_start'] for x in result[0]['observation_provenance']} == {10, 30}


def test_different_fields_lines_paths_and_conditions_do_not_conflict():
    first = observation('SalesHeader.Invoice := TRUE;')
    for second in (
        observation('SalesHeader.Ship := FALSE;'),
        observation('SalesHeader.Invoice := FALSE;', start=21, end=21),
        observation('SalesHeader.Invoice := FALSE;', source_path='codeunit/Codeunit90.txt'),
        observation('IF Receive THEN SalesHeader.Invoice := FALSE;'),
        observation('SalesHeader.Invoice := FALSE;', end=30),
        observation('SalesHeader.Invoice := TRUE;'),
        observation('SalesHeader.Invoice := FALSE; SalesHeader.Ship := TRUE;'),
    ):
        assert literal_disagreements([first, second]) == []


def test_cross_artifact_disagreement_is_also_only_a_review_candidate():
    rows = [observation('SalesHeader."Invoice Flag" := TRUE;'),
            observation('SalesHeader."Invoice Flag" := FALSE;', artifact_id='warehouse')]
    assert literal_disagreements(rows)[0]['same_artifact'] is False
