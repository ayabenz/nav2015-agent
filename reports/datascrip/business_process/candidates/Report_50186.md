# NAV Object Structure Inventory: Report 50186

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50186.txt
- Evidence class: structural_source_evidence
- Object name: Tanda Terima Gudang (Dev)

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 8 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 3 |
| Variable Count | 12 |
| Procedure Count | 0 |
| Dependency Count | 3 |
| Section Count | 4 |

## Properties

- DataItemTable: {'value': 'Table97', 'line': 186}
- OnAfterGetRecord: {'value': 'BEGIN', 'line': 107}
- ReqFilterFields: {'value': 'No. }', 'line': 50}
- SourceExpr: {'value': '"Comment Line".Comment }', 'line': 204}
- DataItemTableView: {'value': 'SORTING(Table Name,No.,Line No.)', 'line': 187}
- DataItemLink: {'value': 'No.=FIELD(No.) }', 'line': 201}
- WHERE(Table Name: {'value': 'FILTER(Penerimaan Barang))', 'line': 188}
- OnPreDataItem: {'value': 'BEGIN', 'line': 189}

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
- {"line": 107, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 189, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "Text[50]", "line": 222, "name": "AjuMarkingNo", "nav_id": 1007, "raw": "AjuMarkingNo@1007 : Text[50];"}
- {"data_type": "Code[50]", "line": 223, "name": "UserIDText", "nav_id": 1006, "raw": "UserIDText@1006 : Code[50];"}
- {"data_type": "Decimal", "line": 224, "name": "TotalKubikasi", "nav_id": 1005, "raw": "TotalKubikasi@1005 : Decimal;"}
- {"data_type": "Text[30]", "line": 225, "name": "tmpPackageNo", "nav_id": 1004, "raw": "tmpPackageNo@1004 : Text[30];"}
- {"data_type": "Decimal", "line": 226, "name": "TotalBerat", "nav_id": 1003, "raw": "TotalBerat@1003 : Decimal;"}
- {"data_type": "ARRAY [4] OF Decimal", "line": 227, "name": "KolomDec", "nav_id": 1002, "raw": "KolomDec@1002 : ARRAY [4] OF Decimal;"}
- {"data_type": "Text[30]", "line": 228, "name": "TextPackageBoxNo", "nav_id": 1001, "raw": "TextPackageBoxNo@1001 : Text[30];"}
- {"data_type": "Text[100]", "line": 229, "name": "NamaPenerima", "nav_id": 1000, "raw": "NamaPenerima@1000 : Text[100];"}
- {"data_type": "Record 50031", "line": 230, "name": "tPBH", "nav_id": 1008, "raw": "tPBH@1008 : Record 50031;"}
- {"data_type": "Decimal", "line": 231, "name": "TotalKarton", "nav_id": 1009, "raw": "TotalKarton@1009 : Decimal;"}
- {"data_type": "Integer", "line": 232, "name": "JmlLine", "nav_id": 1010, "raw": "JmlLine@1010 : Integer;"}
- {"data_type": "Text[30]", "line": 233, "name": "po_lokal_impor", "nav_id": 1011, "raw": "po_lokal_impor@1011 : Text[30];"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [230], "evidence_kind": ["variable_declaration"], "object_id": 50031, "object_type": "Table"}
- {"confidence": "static", "evidence": [19], "evidence_kind": ["variable_declaration"], "object_id": 50032, "object_type": "Table"}
- {"confidence": "static", "evidence": [18], "evidence_kind": ["variable_declaration"], "object_id": 2000000120, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.

