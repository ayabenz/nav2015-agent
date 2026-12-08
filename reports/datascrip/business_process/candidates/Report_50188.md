# NAV Object Structure Inventory: Report 50188

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50188.txt
- Evidence class: structural_source_evidence
- Object name: Departemen - Sum. Aging Simp.2

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 9 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 4 |
| Variable Count | 15 |
| Procedure Count | 0 |
| Dependency Count | 3 |
| Section Count | 4 |

## Properties

- DataItemTable: {'value': 'Table379', 'line': 87}
- OnPreDataItem: {'value': 'BEGIN', 'line': 89}
- UNTIL DetCustLedgEntry.NEXT: {'value': '0', 'line': 31}
- UNTIL NEXT: {'value': '0', 'line': 32}
- OnAfterGetRecord: {'value': 'BEGIN', 'line': 93}
- ReqFilterFields: {'value': 'Posting Date,Global Dimension 1 Code,Global Dimension 2 Code }', 'line': 63}
- SourceExpr: {'value': 'DetAmountLCY[1] }', 'line': 135}
- DataItemTableView: {'value': 'SORTING(Cust. Ledger Entry No.,Entry Type,Posting Date)', 'line': 88}
- DataItemLink: {'value': 'Cust. Ledger Entry No.=FIELD(Entry No.) }', 'line': 117}

## Fields

- None extracted

## Keys

- None extracted

## Controls

- None extracted

## Actions

- None extracted

## Trigger declarations

- {"line": 17, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 36, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 89, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 93, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "Date", "line": 169, "name": "StartDate", "nav_id": 1005, "raw": "StartDate@1005 : Date;"}
- {"data_type": "Text[250]", "line": 170, "name": "CustFilter", "nav_id": 1004, "raw": "CustFilter@1004 : Text[250];"}
- {"data_type": "ARRAY [6] OF Date", "line": 171, "name": "PeriodStartDate", "nav_id": 1003, "raw": "PeriodStartDate@1003 : ARRAY [6] OF Date;"}
- {"data_type": "Integer", "line": 172, "name": "SelisihTgl", "nav_id": 1002, "raw": "SelisihTgl@1002 : Integer;"}
- {"data_type": "ARRAY [5] OF Decimal", "line": 173, "name": "DetAmountLCY", "nav_id": 1001, "raw": "DetAmountLCY@1001 : ARRAY [5] OF Decimal;"}
- {"data_type": "Date", "line": 174, "name": "MaxDate", "nav_id": 1000, "raw": "MaxDate@1000 : Date;"}
- {"data_type": "Integer", "line": 175, "name": "i", "nav_id": 1006, "raw": "i@1006 : Integer;"}
- {"data_type": "Record 349", "line": 176, "name": "DimValDept", "nav_id": 1007, "raw": "DimValDept@1007 : Record 349;"}
- {"data_type": "Record 349", "line": 177, "name": "DimValArea", "nav_id": 1008, "raw": "DimValArea@1008 : Record 349;"}
- {"data_type": "Code[80]", "line": 178, "name": "DeptName", "nav_id": 1009, "raw": "DeptName@1009 : Code[80];"}
- {"data_type": "Code[50]", "line": 179, "name": "AreaName", "nav_id": 1010, "raw": "AreaName@1010 : Code[50];"}
- {"data_type": "Text[50]", "line": 180, "name": "DeptFilter", "nav_id": 1012, "raw": "DeptFilter@1012 : Text[50];"}
- {"data_type": "Text[50]", "line": 181, "name": "AreaFilter", "nav_id": 1011, "raw": "AreaFilter@1011 : Text[50];"}
- {"data_type": "Record 18", "line": 182, "name": "Customer", "nav_id": 1013, "raw": "Customer@1013 : Record 18;"}
- {"data_type": "Record 379", "line": 183, "name": "DetCustLedgEntry", "nav_id": 1014, "raw": "DetCustLedgEntry@1014 : Record 379;"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [182], "evidence_kind": ["variable_declaration"], "object_id": 18, "object_type": "Table"}
- {"confidence": "static", "evidence": [176, 177], "evidence_kind": ["variable_declaration"], "object_id": 349, "object_type": "Table"}
- {"confidence": "static", "evidence": [183], "evidence_kind": ["variable_declaration"], "object_id": 379, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.

