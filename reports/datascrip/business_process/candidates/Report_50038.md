# NAV Object Structure Inventory: Report 50038

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50038.txt
- Evidence class: structural_source_evidence
- Object name: Report Biaya Import

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 9 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 3 |
| Variable Count | 3 |
| Procedure Count | 0 |
| Dependency Count | 1 |
| Section Count | 4 |

## Properties

- OnPostReport: {'value': 'BEGIN', 'line': 12}
- DataItemTable: {'value': 'Table123', 'line': 64}
- DataItemTableView: {'value': 'SORTING(Document No.,Line No.)', 'line': 65}
- WHERE(Posting Description: {'value': 'FILTER(Invoice P-INV*))', 'line': 23}
- OnPreDataItem: {'value': 'BEGIN', 'line': 24}
- ReqFilterFields: {'value': 'No. }', 'line': 43}
- SourceExpr: {'value': 'ModaValue[5] }', 'line': 131}
- OnAfterGetRecord: {'value': 'VAR', 'line': 67}
- DataItemLink: {'value': 'Document No.=FIELD(No.) }', 'line': 104}

## Fields

- None extracted

## Keys

- None extracted

## Controls

- None extracted

## Actions

- None extracted

## Trigger declarations

- {"line": 12, "name": "OnPostReport", "raw": "OnPostReport=BEGIN", "section": "PROPERTIES"}
- {"line": 24, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 67, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=VAR", "section": "PROPERTIES"}

## Variables

- {"data_type": "TEMPORARY Record 370", "line": 149, "name": "ExcelBuffer", "nav_id": 1002, "raw": "ExcelBuffer@1002 : TEMPORARY Record 370;"}
- {"data_type": "ARRAY [5] OF Decimal", "line": 150, "name": "ModaValue", "nav_id": 1000, "raw": "ModaValue@1000 : ARRAY [5] OF Decimal;"}
- {"data_type": "Text[5]", "line": 151, "name": "TipeModa", "nav_id": 1001, "raw": "TipeModa@1001 : Text[5];"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [149], "evidence_kind": ["variable_declaration"], "object_id": 370, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.

