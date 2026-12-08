# NAV Object Structure Inventory: Report 50248

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50248.txt
- Evidence class: structural_source_evidence
- Object name: Cust. Remain by due date

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 13 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 8 |
| Variable Count | 22 |
| Procedure Count | 0 |
| Dependency Count | 2 |
| Section Count | 4 |

## Properties

- OnPreReport: {'value': 'BEGIN', 'line': 12}
- DataItemTable: {'value': 'Table2000000026', 'line': 149}
- DataItemTableView: {'value': 'SORTING(Number)', 'line': 150}
- WHERE(Dimension Code: {'value': 'FILTER(DEPARTMENT),', 'line': 28}
- Dimension Value Type: {'value': 'FILTER(Standard)) }', 'line': 29}
- SourceExpr: {'value': 'CurrencyTotalBuffer2."Total Amount" }', 'line': 179}
- OnAfterGetRecord: {'value': 'BEGIN', 'line': 157}
- ReqFilterFields: {'value': 'Document Type,Document No.,Customer No.,Posting Date,Due Date,Remaining Amount', 'line': 86}
- DataItemLink: {'value': 'Global Dimension 1 Code=FIELD(Code) }', 'line': 87}
- WHERE(Number: {'value': 'FILTER(1..))', 'line': 151}
- OnPreDataItem: {'value': 'BEGIN', 'line': 152}
- IF Number: {'value': '1 THEN', 'line': 159}
- OnPostDataItem: {'value': 'BEGIN', 'line': 167}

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
- {"line": 52, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 117, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 121, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 131, "name": "OnPostDataItem", "raw": "OnPostDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 152, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 157, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 167, "name": "OnPostDataItem", "raw": "OnPostDataItem=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "Boolean", "line": 209, "name": "IsDetail", "nav_id": 1013, "raw": "IsDetail@1013 : Boolean;"}
- {"data_type": "Decimal", "line": 210, "name": "TotalAll", "nav_id": 1012, "raw": "TotalAll@1012 : Decimal;"}
- {"data_type": "Decimal", "line": 211, "name": "TotalDept", "nav_id": 1011, "raw": "TotalDept@1011 : Decimal;"}
- {"data_type": "Record 18", "line": 212, "name": "recCust", "nav_id": 1010, "raw": "recCust@1010 : Record 18;"}
- {"data_type": "Text[100]", "line": 213, "name": "cust_name", "nav_id": 1009, "raw": "cust_name@1009 : Text[100];"}
- {"data_type": "Text[1024]", "line": 214, "name": "filter_data", "nav_id": 1008, "raw": "filter_data@1008 : Text[1024];"}
- {"data_type": "TEMPORARY Record 332", "line": 215, "name": "CurrencyTotalBuffer", "nav_id": 1007, "raw": "CurrencyTotalBuffer@1007 : TEMPORARY Record 332;"}
- {"data_type": "TEMPORARY Record 332", "line": 216, "name": "CurrencyTotalBuffer2", "nav_id": 1006, "raw": "CurrencyTotalBuffer2@1006 : TEMPORARY Record 332;"}
- {"data_type": "Integer", "line": 217, "name": "Counter1", "nav_id": 1005, "raw": "Counter1@1005 : Integer;"}
- {"data_type": "Boolean", "line": 218, "name": "PrintAmountInLCY", "nav_id": 1004, "raw": "PrintAmountInLCY@1004 : Boolean;"}
- {"data_type": "Decimal", "line": 219, "name": "RemainingAmt", "nav_id": 1003, "raw": "RemainingAmt@1003 : Decimal;"}
- {"data_type": "Code[5]", "line": 220, "name": "CurrencyCode", "nav_id": 1002, "raw": "CurrencyCode@1002 : Code[5];"}
- {"data_type": "Boolean", "line": 221, "name": "Ok", "nav_id": 1001, "raw": "Ok@1001 : Boolean;"}
- {"data_type": "Text[30]", "line": 222, "name": "info_text", "nav_id": 1000, "raw": "info_text@1000 : Text[30];"}
- {"data_type": "Integer", "line": 223, "name": "intIndex", "nav_id": 1016, "raw": "intIndex@1016 : Integer;"}
- {"data_type": "Text[1024]", "line": 224, "name": "TempText", "nav_id": 1015, "raw": "TempText@1015 : Text[1024];"}
- {"data_type": "Integer", "line": 225, "name": "EndFormat", "nav_id": 1014, "raw": "EndFormat@1014 : Integer;"}
- {"data_type": "TextConst 'ENU=Cust. Remain by Due Date'", "line": 226, "name": "ReportLbl", "nav_id": 1019, "raw": "ReportLbl@1019 : TextConst 'ENU=Cust. Remain by Due Date';"}
- {"data_type": "TextConst 'ENU=Page'", "line": 227, "name": "CurrReport_PAGENOCaptionLbl", "nav_id": 1018, "raw": "CurrReport_PAGENOCaptionLbl@1018 : TextConst 'ENU=Page';"}
- {"data_type": "TextConst 'ENU=Filters'", "line": 228, "name": "FilterLbl", "nav_id": 1017, "raw": "FilterLbl@1017 : TextConst 'ENU=Filters';"}
- {"data_type": "TextConst 'ENU=Total Departemen'", "line": 229, "name": "TotalDepartemenLbl", "nav_id": 1020, "raw": "TotalDepartemenLbl@1020 : TextConst 'ENU=Total Departemen';"}
- {"data_type": "TextConst 'ENU=Total Semua Departemen'", "line": 230, "name": "TotalSemuaDepartemenLbl", "nav_id": 1021, "raw": "TotalSemuaDepartemenLbl@1021 : TextConst 'ENU=Total Semua Departemen';"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [212], "evidence_kind": ["variable_declaration"], "object_id": 18, "object_type": "Table"}
- {"confidence": "static", "evidence": [215, 216], "evidence_kind": ["variable_declaration"], "object_id": 332, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.

