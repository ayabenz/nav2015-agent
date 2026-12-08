# NAV Object Structure Inventory: Report 50143

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50143.txt
- Evidence class: structural_source_evidence
- Object name: Return Sales List2

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 12 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 5 |
| Variable Count | 4 |
| Procedure Count | 0 |
| Dependency Count | 3 |
| Section Count | 4 |

## Properties

- OnPreReport: {'value': 'BEGIN', 'line': 12}
- DataItemTable: {'value': 'Table2000000026', 'line': 108}
- DataItemTableView: {'value': 'SORTING(Number)', 'line': 109}
- OnPreDataItem: {'value': 'BEGIN', 'line': 111}
- OnAfterGetRecord: {'value': 'VAR', 'line': 120}
- ReqFilterFields: {'value': 'Type,No.,Item Category Code,Product Group Code', 'line': 86}
- SourceExpr: {'value': '"Sales Comment Line".Comment }', 'line': 141}
- WHERE(Description: {'value': "FILTER(<>''),", 'line': 84}
- Type: {'value': "FILTER(Item|Resource|' '))", 'line': 85}
- DataItemLink: {'value': 'Document No.=FIELD(No.) }', 'line': 87}
- WHERE(Number: {'value': 'FILTER(1..))', 'line': 110}
- IF Number: {'value': '1 THEN "Comment Text" := \'Comment : \'', 'line': 131}

## Fields

- None extracted

## Keys

- None extracted

## Controls

- None extracted

## Actions

- None extracted

## Trigger declarations

- {"line": 12, "name": "OnPreReport", "raw": "OnPreReport=BEGIN", "section": "PROPERTIES"}
- {"line": 25, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 36, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=VAR", "section": "PROPERTIES"}
- {"line": 111, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 120, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=VAR", "section": "PROPERTIES"}

## Variables

- {"data_type": "Record 91", "line": 159, "name": "UserSetup", "nav_id": 1003, "raw": "UserSetup@1003 : Record 91;"}
- {"data_type": "Record 44", "line": 160, "name": "Sales Comment Line", "nav_id": 1001, "raw": "\"Sales Comment Line\"@1001 : Record 44;"}
- {"data_type": "Text[100]", "line": 161, "name": "Comment Text", "nav_id": 1002, "raw": "\"Comment Text\"@1002 : Text[100];"}
- {"data_type": "Integer", "line": 162, "name": "NomorUrut", "nav_id": 1000, "raw": "NomorUrut@1000 : Integer;"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [160], "evidence_kind": ["variable_declaration"], "object_id": 44, "object_type": "Table"}
- {"confidence": "static", "evidence": [159], "evidence_kind": ["variable_declaration"], "object_id": 91, "object_type": "Table"}
- {"confidence": "static", "evidence": [37], "evidence_kind": ["variable_declaration"], "object_id": 115, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.

