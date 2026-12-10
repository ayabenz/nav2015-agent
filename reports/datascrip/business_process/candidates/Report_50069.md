# NAV Object Structure Inventory: Report 50069

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50069.txt
- Evidence class: structural_source_evidence
- Object name: Update MappingKota Kodepos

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
| Section Count | 4 |

## Properties

- ProcessingOnly: {'value': 'Yes', 'line': 12}
- DataItemTable: {'value': 'Table50023', 'line': 17}
- DataItemTableView: {'value': 'SORTING(Table_Type,SeqNo,Text50_1)', 'line': 18}
- OnAfterGetRecord: {'value': 'BEGIN', 'line': 21}

## Fields

- None extracted

## Keys

- None extracted

## Controls

- None extracted

## Actions

- None extracted

## Trigger declarations

- {"line": 21, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "Record 225", "line": 53, "name": "postcode", "nav_id": 1000, "raw": "postcode@1000 : Record 225;"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [53], "evidence_kind": ["variable_declaration"], "object_id": 225, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.

