# NAV Object Structure Inventory: XMLport 50010

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: XMLPort50010.txt
- Evidence class: structural_source_evidence
- Object name: Import Tax Invoice No

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 4 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 1 |
| Variable Count | 1 |
| Procedure Count | 0 |
| Dependency Count | 1 |
| Section Count | 5 |

## Properties

- Direction: {'value': 'Import', 'line': 12}
- PreserveWhiteSpace: {'value': 'Yes', 'line': 13}
- OnPostXMLport: {'value': 'BEGIN', 'line': 14}
- Format: {'value': 'Variable Text', 'line': 18}

## Fields

- None extracted

## Keys

- None extracted

## Controls

- None extracted

## Actions

- None extracted

## Trigger declarations

- {"line": 14, "name": "OnPostXMLport", "raw": "OnPostXMLport=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "Record 112", "line": 60, "name": "SIH", "nav_id": 1000, "raw": "SIH@1000 : Record 112;"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [60], "evidence_kind": ["variable_declaration"], "object_id": 112, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.

