# NAV Object Structure Inventory: Report 50294

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50294.txt
- Evidence class: structural_source_evidence
- Object name: List PO yg sudah di approve

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 13 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 4 |
| Variable Count | 3 |
| Procedure Count | 0 |
| Dependency Count | 2 |
| Section Count | 4 |

## Properties

- OnPreReport: {'value': 'BEGIN', 'line': 12}
- DataItemTable: {'value': 'Table123', 'line': 124}
- DataItemTableView: {'value': 'SORTING(Document No.,Line No.)', 'line': 125}
- WHERE(Document Type: {'value': 'CONST(Order))', 'line': 22}
- OnPreDataItem: {'value': 'BEGIN', 'line': 86}
- IF (Pilihan: {'value': "1) AND (Kode <> '') THEN", 'line': 24}
- ELSE IF (Pilihan: {'value': "1) AND (Kode = '') THEN", 'line': 26}
- SourceExpr: {'value': '"Purch. Inv. Line"."Direct Unit Cost" }', 'line': 142}
- WHERE(Quantity: {'value': 'FILTER(>0))', 'line': 126}
- DataItemLink: {'value': 'Document No.=FIELD(No.) }', 'line': 127}
- Document No.: {'value': 'FIELD(No.) }', 'line': 66}
- IF Pilihan: {'value': '0 THEN', 'line': 87}
- OnAfterGetRecord: {'value': 'VAR', 'line': 91}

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
- {"line": 23, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 86, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 91, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=VAR", "section": "PROPERTIES"}

## Variables

- {"data_type": "'Completed,Outstanding'", "line": 171, "name": "Pilihan", "nav_id": 1001, "raw": "Pilihan@1001 : 'Completed,Outstanding';"}
- {"data_type": "Code[20]", "line": 172, "name": "Kode", "nav_id": 1000, "raw": "Kode@1000 : Code[20];"}
- {"data_type": "Record 79", "line": 173, "name": "CompInfo", "nav_id": 1002, "raw": "CompInfo@1002 : Record 79;"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [92], "evidence_kind": ["variable_declaration"], "object_id": 38, "object_type": "Table"}
- {"confidence": "static", "evidence": [173], "evidence_kind": ["variable_declaration"], "object_id": 79, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.

