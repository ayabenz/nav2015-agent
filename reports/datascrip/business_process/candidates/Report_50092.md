# NAV Object Structure Inventory: Report 50092

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50092.txt
- Evidence class: structural_source_evidence
- Object name: Cust - Summary Aging Simp. bak

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 12 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 5 |
| Variable Count | 25 |
| Procedure Count | 0 |
| Dependency Count | 3 |
| Section Count | 4 |

## Properties

- OnPreReport: {'value': 'BEGIN', 'line': 12}
- DataItemTable: {'value': 'Table379', 'line': 86}
- DataItemTableView: {'value': 'SORTING(Cust. Ledger Entry No.,Entry Type,Posting Date)', 'line': 87}
- WHERE(Document Type: {'value': 'FILTER(Invoice|Credit Memo))', 'line': 22}
- OnPreDataItem: {'value': 'BEGIN', 'line': 88}
- UNTIL DetCustLedgEntry.NEXT: {'value': '0', 'line': 37}
- UNTIL NEXT: {'value': '0', 'line': 38}
- OnAfterGetRecord: {'value': 'BEGIN', 'line': 92}
- ReqFilterFields: {'value': 'Luar Kota,Dalam Kota', 'line': 82}
- SourceExpr: {'value': 'IsOpen_91 }', 'line': 231}
- DataItemLink: {'value': 'Cust. Ledger Entry No.=FIELD(Entry No.) }', 'line': 171}
- DataItemLinkReference: {'value': 'Cust. Ledger Entry', 'line': 170}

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
- {"line": 42, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 88, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 92, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "Date", "line": 268, "name": "StartDate", "nav_id": 1005, "raw": "StartDate@1005 : Date;"}
- {"data_type": "Text[250]", "line": 269, "name": "CustFilter", "nav_id": 1004, "raw": "CustFilter@1004 : Text[250];"}
- {"data_type": "ARRAY [6] OF Date", "line": 270, "name": "PeriodStartDate", "nav_id": 1003, "raw": "PeriodStartDate@1003 : ARRAY [6] OF Date;"}
- {"data_type": "Integer", "line": 271, "name": "SelisihTgl", "nav_id": 1002, "raw": "SelisihTgl@1002 : Integer;"}
- {"data_type": "ARRAY [5] OF Decimal", "line": 272, "name": "DetAmountLCY", "nav_id": 1001, "raw": "DetAmountLCY@1001 : ARRAY [5] OF Decimal;"}
- {"data_type": "Date", "line": 273, "name": "MaxDate", "nav_id": 1000, "raw": "MaxDate@1000 : Date;"}
- {"data_type": "Integer", "line": 274, "name": "i", "nav_id": 1006, "raw": "i@1006 : Integer;"}
- {"data_type": "Record 349", "line": 275, "name": "DimValDept", "nav_id": 1007, "raw": "DimValDept@1007 : Record 349;"}
- {"data_type": "Record 349", "line": 276, "name": "DimValArea", "nav_id": 1008, "raw": "DimValArea@1008 : Record 349;"}
- {"data_type": "Code[80]", "line": 277, "name": "DeptName", "nav_id": 1009, "raw": "DeptName@1009 : Code[80];"}
- {"data_type": "Code[50]", "line": 278, "name": "AreaName", "nav_id": 1010, "raw": "AreaName@1010 : Code[50];"}
- {"data_type": "Text[50]", "line": 279, "name": "DeptFilter", "nav_id": 1012, "raw": "DeptFilter@1012 : Text[50];"}
- {"data_type": "Text[50]", "line": 280, "name": "AreaFilter", "nav_id": 1011, "raw": "AreaFilter@1011 : Text[50];"}
- {"data_type": "Record 18", "line": 281, "name": "Customer", "nav_id": 1013, "raw": "Customer@1013 : Record 18;"}
- {"data_type": "Record 379", "line": 282, "name": "DetCustLedgEntry", "nav_id": 1014, "raw": "DetCustLedgEntry@1014 : Record 379;"}
- {"data_type": "Text[50]", "line": 283, "name": "CustName", "nav_id": 1015, "raw": "CustName@1015 : Text[50];"}
- {"data_type": "Integer", "line": 284, "name": "TotalInv", "nav_id": 1016, "raw": "TotalInv@1016 : Integer;"}
- {"data_type": "ARRAY [5] OF Integer", "line": 285, "name": "OutstandingInv", "nav_id": 1017, "raw": "OutstandingInv@1017 : ARRAY [5] OF Integer;"}
- {"data_type": "Text[2]", "line": 286, "name": "IsOpen", "nav_id": 1018, "raw": "IsOpen@1018 : Text[2];"}
- {"data_type": "Text[2]", "line": 287, "name": "IsOpen_notdue", "nav_id": 1019, "raw": "IsOpen_notdue@1019 : Text[2];"}
- {"data_type": "Text[2]", "line": 288, "name": "IsOpen_130", "nav_id": 1020, "raw": "IsOpen_130@1020 : Text[2];"}
- {"data_type": "Text[2]", "line": 289, "name": "IsOpen_3160", "nav_id": 1021, "raw": "IsOpen_3160@1021 : Text[2];"}
- {"data_type": "Text[2]", "line": 290, "name": "IsOpen_6190", "nav_id": 1022, "raw": "IsOpen_6190@1022 : Text[2];"}
- {"data_type": "Text[2]", "line": 291, "name": "IsOpen_91", "nav_id": 1023, "raw": "IsOpen_91@1023 : Text[2];"}
- {"data_type": "Date", "line": 292, "name": "MinDate", "nav_id": 1024, "raw": "MinDate@1024 : Date;"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [281], "evidence_kind": ["variable_declaration"], "object_id": 18, "object_type": "Table"}
- {"confidence": "static", "evidence": [275, 276], "evidence_kind": ["variable_declaration"], "object_id": 349, "object_type": "Table"}
- {"confidence": "static", "evidence": [282], "evidence_kind": ["variable_declaration"], "object_id": 379, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.

