# NAV Object Structure Inventory: Report 50359

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50359.txt
- Evidence class: structural_source_evidence
- Object name: Fixed Asset

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 10 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 3 |
| Variable Count | 8 |
| Procedure Count | 0 |
| Dependency Count | 2 |
| Section Count | 4 |

## Properties

- OnPostReport: {'value': 'BEGIN', 'line': 12}
- UseRequestPage: {'value': 'Yes', 'line': 16}
- DataItemTable: {'value': 'Table5612', 'line': 69}
- OnPreDataItem: {'value': 'BEGIN', 'line': 22}
- ReqFilterFields: {'value': 'Depreciation Book Code,FA Posting Group', 'line': 125}
- SourceExpr: {'value': 'GETFILTERS }', 'line': 162}
- DataItemTableView: {'value': 'SORTING(FA No.,Depreciation Book Code)', 'line': 70}
- OnAfterGetRecord: {'value': 'BEGIN', 'line': 72}
- UNTIL FALegderEntry.NEXT: {'value': '0', 'line': 95}
- DataItemLink: {'value': 'FA No.=FIELD(No.) }', 'line': 126}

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
- {"line": 22, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 72, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "TEMPORARY Record 370", "line": 180, "name": "ExcelBuffer", "nav_id": 1000, "raw": "ExcelBuffer@1000 : TEMPORARY Record 370;"}
- {"data_type": "Record 5601", "line": 181, "name": "FALegderEntry", "nav_id": 1002, "raw": "FALegderEntry@1002 : Record 5601;"}
- {"data_type": "Decimal", "line": 182, "name": "BookValue", "nav_id": 1001, "raw": "BookValue@1001 : Decimal;"}
- {"data_type": "Text", "line": 183, "name": "Disposed", "nav_id": 1003, "raw": "Disposed@1003 : Text;"}
- {"data_type": "Decimal", "line": 184, "name": "AcquisitionValue", "nav_id": 1004, "raw": "AcquisitionValue@1004 : Decimal;"}
- {"data_type": "Decimal", "line": 185, "name": "AccumulatedDepreciationValue", "nav_id": 1005, "raw": "AccumulatedDepreciationValue@1005 : Decimal;"}
- {"data_type": "Decimal", "line": 186, "name": "AppreciationValue", "nav_id": 1006, "raw": "AppreciationValue@1006 : Decimal;"}
- {"data_type": "Decimal", "line": 187, "name": "WriteDownValue", "nav_id": 1007, "raw": "WriteDownValue@1007 : Decimal;"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [180], "evidence_kind": ["variable_declaration"], "object_id": 370, "object_type": "Table"}
- {"confidence": "static", "evidence": [181], "evidence_kind": ["variable_declaration"], "object_id": 5601, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.

