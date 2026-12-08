# NAV Object Structure Inventory: Report 50319

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50319.txt
- Evidence class: structural_source_evidence
- Object name: Purchasing/Warehouse - Excel

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 12 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 4 |
| Variable Count | 6 |
| Procedure Count | 0 |
| Dependency Count | 2 |
| Section Count | 4 |

## Properties

- OnPreReport: {'value': 'BEGIN', 'line': 12}
- OnPostReport: {'value': 'BEGIN', 'line': 17}
- DataItemTable: {'value': 'Table39', 'line': 54}
- DataItemTableView: {'value': 'SORTING(Document Type,Document No.,Line No.)', 'line': 55}
- WHERE(Document Type: {'value': 'FILTER(Order))', 'line': 29}
- OnPreDataItem: {'value': 'BEGIN', 'line': 30}
- ReqFilterFields: {'value': 'No.,Buy-from Vendor No.,Order Date,Released Date,Shortcut Dimension 1 Code,Responsibility Center }', 'line': 51}
- WHERE(Type: {'value': 'FILTER(Item),', 'line': 57}
- Document Type: {'value': 'FILTER(Order))', 'line': 58}
- OnAfterGetRecord: {'value': 'BEGIN', 'line': 59}
- DataItemLink: {'value': 'Document No.=FIELD(No.) }', 'line': 91}
- SourceExpr: {'value': 'ReleasedDate }', 'line': 127}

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
- {"line": 17, "name": "OnPostReport", "raw": "OnPostReport=BEGIN", "section": "PROPERTIES"}
- {"line": 30, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 59, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "Boolean", "line": 157, "name": "PrintExcel", "nav_id": 1004, "raw": "PrintExcel@1004 : Boolean;"}
- {"data_type": "Date", "line": 158, "name": "ReleasedDate", "nav_id": 1003, "raw": "ReleasedDate@1003 : Date;"}
- {"data_type": "Record 38", "line": 159, "name": "PurchaseHeader", "nav_id": 1001, "raw": "PurchaseHeader@1001 : Record 38;"}
- {"data_type": "TEMPORARY Record 370", "line": 160, "name": "ExcelBuffer", "nav_id": 1005, "raw": "ExcelBuffer@1005 : TEMPORARY Record 370;"}
- {"data_type": "Text[250]", "line": 161, "name": "Supplier", "nav_id": 1002, "raw": "Supplier@1002 : Text[250];"}
- {"data_type": "Text[100]", "line": 162, "name": "PurchaseHeaderFilter", "nav_id": 1000, "raw": "PurchaseHeaderFilter@1000 : Text[100];"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [159], "evidence_kind": ["variable_declaration"], "object_id": 38, "object_type": "Table"}
- {"confidence": "static", "evidence": [160], "evidence_kind": ["variable_declaration"], "object_id": 370, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.

