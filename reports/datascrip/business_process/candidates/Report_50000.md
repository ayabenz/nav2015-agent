# NAV Object Structure Inventory: Report 50000

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50000.txt
- Evidence class: structural_source_evidence
- Object name: Statement of Account Original

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 21 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 6 |
| Variable Count | 30 |
| Procedure Count | 0 |
| Dependency Count | 3 |
| Section Count | 4 |

## Properties

- OnInitReport: {'value': 'BEGIN', 'line': 12}
- OnPreReport: {'value': 'BEGIN', 'line': 16}
- DataItemTable: {'value': 'Table2000000026', 'line': 317}
- DataItemTableView: {'value': 'SORTING(Number)', 'line': 318}
- OnAfterGetRecord: {'value': 'BEGIN', 'line': 241}
- REPEAT UNTIL CustLedgEntry.NEXT: {'value': '0', 'line': 53}
- REPEAT UNTIL DtldCustLedgEntry.NEXT: {'value': '0', 'line': 55}
- IF StartBalanceFCY: {'value': '0 THEN BEGIN', 'line': 72}
- IF ToDateFilter: {'value': '0D THEN ToDateFilter:= TODAY', 'line': 80}
- ReqFilterFields: {'value': 'No.,Search Name,Customer Posting Group,Date Filter }', 'line': 92}
- WHERE(Document Type: {'value': 'FILTER(Invoice|Credit Memo))', 'line': 97}
- OnPreDataItem: {'value': 'BEGIN', 'line': 98}
- UNTIL DtldCustLedgEntry.NEXT: {'value': '0', 'line': 114}
- UNTIL NEXT: {'value': '0', 'line': 123}
- IF CustCurrencyCode: {'value': "'' THEN", 'line': 253}
- DataItemLink: {'value': 'Cust. Ledger Entry No.=FIELD(Entry No.),', 'line': 286}
- SourceExpr: {'value': 'CustAmount }', 'line': 308}
- WHERE(Entry Type: {'value': 'FILTER(<>Initial Entry))', 'line': 240}
- Posting Date: {'value': 'FIELD(Date Filter) }', 'line': 287}
- WHERE(Number: {'value': 'FILTER(1..))', 'line': 319}
- MaxIteration: {'value': '1 }', 'line': 320}

## Fields

- None extracted

## Keys

- None extracted

## Controls

- None extracted

## Actions

- None extracted

## Trigger declarations

- {"line": 12, "name": "OnInitReport", "raw": "OnInitReport=BEGIN", "section": "PROPERTIES"}
- {"line": 16, "name": "OnPreReport", "raw": "OnPreReport=BEGIN", "section": "PROPERTIES"}
- {"line": 28, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 98, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 132, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 241, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "Boolean", "line": 366, "name": "PrintAmountsInLCY", "nav_id": 1000, "raw": "PrintAmountsInLCY@1000 : Boolean;"}
- {"data_type": "Boolean", "line": 367, "name": "SupressZero", "nav_id": 1001, "raw": "SupressZero@1001 : Boolean;"}
- {"data_type": "Boolean", "line": 368, "name": "PrintAllHavingBal", "nav_id": 1002, "raw": "PrintAllHavingBal@1002 : Boolean;"}
- {"data_type": "Boolean", "line": 369, "name": "ShowHeaderEmail", "nav_id": 1003, "raw": "ShowHeaderEmail@1003 : Boolean;"}
- {"data_type": "Boolean", "line": 370, "name": "ShowHeader", "nav_id": 1017, "raw": "ShowHeader@1017 : Boolean;"}
- {"data_type": "Boolean", "line": 371, "name": "Ok", "nav_id": 1043, "raw": "Ok@1043 : Boolean;"}
- {"data_type": "Date", "line": 372, "name": "ToDateFilter", "nav_id": 1004, "raw": "ToDateFilter@1004 : Date;"}
- {"data_type": "Text[250]", "line": 373, "name": "CustFilter", "nav_id": 1006, "raw": "CustFilter@1006 : Text[250];"}
- {"data_type": "Text[30]", "line": 374, "name": "CustDateFilter", "nav_id": 1005, "raw": "CustDateFilter@1005 : Text[30];"}
- {"data_type": "Integer", "line": 375, "name": "i", "nav_id": 1011, "raw": "i@1011 : Integer;"}
- {"data_type": "Decimal", "line": 376, "name": "StartBalanceLCY", "nav_id": 1012, "raw": "StartBalanceLCY@1012 : Decimal;"}
- {"data_type": "Decimal", "line": 377, "name": "StartBalanceFCY", "nav_id": 1016, "raw": "StartBalanceFCY@1016 : Decimal;"}
- {"data_type": "Date", "line": 378, "name": "MaxDate", "nav_id": 1014, "raw": "MaxDate@1014 : Date;"}
- {"data_type": "Date", "line": 379, "name": "MinDate", "nav_id": 1015, "raw": "MinDate@1015 : Date;"}
- {"data_type": "Decimal", "line": 380, "name": "OriginalAmt", "nav_id": 1019, "raw": "OriginalAmt@1019 : Decimal;"}
- {"data_type": "Decimal", "line": 381, "name": "RemainingAmt", "nav_id": 1020, "raw": "RemainingAmt@1020 : Decimal;"}
- {"data_type": "Code[10]", "line": 382, "name": "CustCurrencyCode", "nav_id": 1021, "raw": "CustCurrencyCode@1021 : Code[10];"}
- {"data_type": "Decimal", "line": 383, "name": "Balance1", "nav_id": 1022, "raw": "Balance1@1022 : Decimal;"}
- {"data_type": "Decimal", "line": 384, "name": "Balance2", "nav_id": 1023, "raw": "Balance2@1023 : Decimal;"}
- {"data_type": "Integer", "line": 385, "name": "Aging", "nav_id": 1024, "raw": "Aging@1024 : Integer;"}
- {"data_type": "Decimal", "line": 386, "name": "CustAmount", "nav_id": 1042, "raw": "CustAmount@1042 : Decimal;"}
- {"data_type": "Decimal", "line": 387, "name": "BalanceValue1", "nav_id": 1048, "raw": "BalanceValue1@1048 : Decimal;"}
- {"data_type": "Decimal", "line": 388, "name": "BalanceValue2", "nav_id": 1049, "raw": "BalanceValue2@1049 : Decimal;"}
- {"data_type": "ARRAY [6] OF Decimal", "line": 389, "name": "TotalAmount", "nav_id": 1050, "raw": "TotalAmount@1050 : ARRAY [6] OF Decimal;"}
- {"data_type": "ARRAY [6] OF Decimal", "line": 390, "name": "TotalAmountLCY", "nav_id": 1051, "raw": "TotalAmountLCY@1051 : ARRAY [6] OF Decimal;"}
- {"data_type": "ARRAY [6] OF Record 332", "line": 391, "name": "CurrencyTotalBuffer", "nav_id": 1008, "raw": "CurrencyTotalBuffer@1008 : ARRAY [6] OF Record 332;"}
- {"data_type": "Integer", "line": 392, "name": "Counter", "nav_id": 1009, "raw": "Counter@1009 : Integer;"}
- {"data_type": "Record 21", "line": 393, "name": "CustLedgEntry", "nav_id": 1010, "raw": "CustLedgEntry@1010 : Record 21;"}
- {"data_type": "Record 379", "line": 394, "name": "DCLE", "nav_id": 1013, "raw": "DCLE@1013 : Record 379;"}
- {"data_type": "Record 379", "line": 395, "name": "DtldCustLedgEntry", "nav_id": 1007, "raw": "DtldCustLedgEntry@1007 : Record 379;"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [393], "evidence_kind": ["variable_declaration"], "object_id": 21, "object_type": "Table"}
- {"confidence": "static", "evidence": [391], "evidence_kind": ["variable_declaration"], "object_id": 332, "object_type": "Table"}
- {"confidence": "static", "evidence": [394, 395], "evidence_kind": ["variable_declaration"], "object_id": 379, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.

