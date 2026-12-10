# NAV Object Structure Inventory: Report 50139

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50139.txt
- Evidence class: structural_source_evidence
- Object name: Tanda Terima Gudang (Dev) STR

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 7 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 2 |
| Variable Count | 9 |
| Procedure Count | 0 |
| Dependency Count | 2 |
| Section Count | 4 |

## Properties

- DataItemTable: {'value': 'Table97', 'line': 179}
- OnAfterGetRecord: {'value': 'BEGIN', 'line': 103}
- ReqFilterFields: {'value': 'No. }', 'line': 49}
- SourceExpr: {'value': '"Comment Line".Comment }', 'line': 185}
- DataItemTableView: {'value': 'SORTING(Table Name,No.,Line No.)', 'line': 180}
- DataItemLink: {'value': 'No.=FIELD(No.) }', 'line': 182}
- WHERE(Table Name: {'value': 'FILTER(Penerimaan Barang))', 'line': 181}

## Fields

- None extracted

## Keys

- None extracted

## Controls

- None extracted

## Actions

- None extracted

## Trigger declarations

- {"line": 17, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=VAR", "section": "PROPERTIES"}
- {"line": 103, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "Text[50]", "line": 203, "name": "AjuMarkingNo", "nav_id": 1007, "raw": "AjuMarkingNo@1007 : Text[50];"}
- {"data_type": "Code[50]", "line": 204, "name": "UserIDText", "nav_id": 1006, "raw": "UserIDText@1006 : Code[50];"}
- {"data_type": "Decimal", "line": 205, "name": "TotalKubikasi", "nav_id": 1005, "raw": "TotalKubikasi@1005 : Decimal;"}
- {"data_type": "Text[30]", "line": 206, "name": "tmpPackageNo", "nav_id": 1004, "raw": "tmpPackageNo@1004 : Text[30];"}
- {"data_type": "Decimal", "line": 207, "name": "TotalBerat", "nav_id": 1003, "raw": "TotalBerat@1003 : Decimal;"}
- {"data_type": "ARRAY [4] OF Decimal", "line": 208, "name": "KolomDec", "nav_id": 1002, "raw": "KolomDec@1002 : ARRAY [4] OF Decimal;"}
- {"data_type": "Text[30]", "line": 209, "name": "TextPackageBoxNo", "nav_id": 1001, "raw": "TextPackageBoxNo@1001 : Text[30];"}
- {"data_type": "Text[100]", "line": 210, "name": "NamaPenerima", "nav_id": 1000, "raw": "NamaPenerima@1000 : Text[100];"}
- {"data_type": "Text[30]", "line": 211, "name": "po_lokal_impor", "nav_id": 1008, "raw": "po_lokal_impor@1008 : Text[30];"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [19], "evidence_kind": ["variable_declaration"], "object_id": 50032, "object_type": "Table"}
- {"confidence": "static", "evidence": [18], "evidence_kind": ["variable_declaration"], "object_id": 2000000120, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.

