# NAV Object Structure Inventory: Report 50353

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50353.txt
- Evidence class: structural_source_evidence
- Object name: Sales Charge Matrix

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 11 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 10 |
| Variable Count | 8 |
| Procedure Count | 0 |
| Dependency Count | 2 |
| Section Count | 4 |

## Properties

- OnPreReport: {'value': 'BEGIN', 'line': 12}
- DataItemTable: {'value': 'Table2000000026', 'line': 124}
- OnPreDataItem: {'value': 'BEGIN', 'line': 125}
- ReqFilterFields: {'value': 'Item Category Code,Product Group Code', 'line': 120}
- DataItemTableView: {'value': 'SORTING(Document No.,Line No.)', 'line': 99}
- OnAfterGetRecord: {'value': 'BEGIN', 'line': 129}
- PrintOnlyIfDetail: {'value': 'Yes', 'line': 88}
- DataItemLink: {'value': 'Document No.=FIELD(No.) }', 'line': 121}
- WHERE(Sales Charge Invcd. Line Amt.: {'value': 'FILTER(<>0))', 'line': 101}
- IF Integer.Number: {'value': '1 THEN BEGIN', 'line': 130}
- SourceExpr: {'value': 'SalesInvoiceLine."Location Code" }', 'line': 156}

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
- {"line": 32, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 39, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 51, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 64, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=VAR", "section": "PROPERTIES"}
- {"line": 89, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 102, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=VAR", "section": "PROPERTIES"}
- {"line": 125, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 129, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "Date", "line": 196, "name": "StartDate", "nav_id": 1001, "raw": "StartDate@1001 : Date;"}
- {"data_type": "Date", "line": 197, "name": "EndDate", "nav_id": 1002, "raw": "EndDate@1002 : Date;"}
- {"data_type": "Integer", "line": 198, "name": "Year", "nav_id": 1003, "raw": "Year@1003 : Integer;"}
- {"data_type": "Code[10]", "line": 199, "name": "Product", "nav_id": 1004, "raw": "Product@1004 : Code[10];"}
- {"data_type": "Boolean", "line": 200, "name": "ShowDetail", "nav_id": 1005, "raw": "ShowDetail@1005 : Boolean;"}
- {"data_type": "Code[10]", "line": 201, "name": "Division", "nav_id": 1006, "raw": "Division@1006 : Code[10];"}
- {"data_type": "TEMPORARY Record 113", "line": 202, "name": "SalesInvoiceLine", "nav_id": 1000, "raw": "SalesInvoiceLine@1000 : TEMPORARY Record 113;"}
- {"data_type": "Integer", "line": 203, "name": "Int", "nav_id": 1007, "raw": "Int@1007 : Integer;"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [202], "evidence_kind": ["variable_declaration"], "object_id": 113, "object_type": "Table"}
- {"confidence": "static", "evidence": [65, 103], "evidence_kind": ["variable_declaration"], "object_id": 480, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.

