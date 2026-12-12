"""Narrow contradiction candidates; never a general semantic verifier."""
from __future__ import annotations
import re

_ASSIGNMENT = re.compile(r'(?i)([A-Za-z_]\w*(?:\."[^"\n]+"|\.[A-Za-z_]\w*)+)\s*:=\s*(TRUE|FALSE)\b')
_BRANCH = re.compile(r'(?i)\b(?:IF|ELSE|CASE|WHEN|THEN)\b')


def literal_disagreements(items: list[dict]) -> list[dict]:
    """Flag opposing boolean quotes at one source line, including one artifact.

    Multiple-line spans, branch prose and multiple assignments are deliberately
    excluded: opposite values across paths are not contradictions. Line identity
    is only a correlation key; review against actual source is still required.
    """
    groups = {}
    for item in items:
        if item.get('start') != item.get('end') or not isinstance(item.get('start'), int):
            continue
        observation = item.get('observation', '')
        if _BRANCH.search(observation):
            continue
        assignments = list(_ASSIGNMENT.finditer(observation))
        if len(assignments) != 1:
            continue
        match = assignments[0]
        key = (item.get('canonical_process'), str(item.get('source_path', '')).casefold(),
               item['start'], match[1].casefold())
        if not key[0] or not key[1]:
            continue
        groups.setdefault(key, {}).setdefault(match[2].upper(), []).append(item)
    results = []
    for key, values in sorted(groups.items()):
        if set(values) != {'TRUE', 'FALSE'}:
            continue
        witnesses = [values[value][0] for value in ('TRUE', 'FALSE')]
        results.append({
            'canonical_process': key[0], 'source_path': witnesses[0]['source_path'],
            'start': key[2], 'end': key[2], 'subject': key[3],
            'classification': 'opposing_boolean_quotes_same_source_line',
            'observations': [w['observation'] for w in witnesses],
            'observation_provenance': [dict(w) for w in witnesses],
            'same_artifact': len({w['artifact_id'] for w in witnesses}) == 1,
            'confirmed_semantic_contradiction': False,
            'requires_semantic_review': True, 'runtime_verified': False,
        })
    return results
