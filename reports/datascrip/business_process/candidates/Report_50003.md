# NAV Object Structure Inventory: Report 50003

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50003.txt
- Evidence class: structural_source_evidence
- Object name: Statement of Account

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 22 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 8 |
| Variable Count | 45 |
| Procedure Count | 0 |
| Dependency Count | 3 |
| Section Count | 4 |

## Properties

- OnInitReport: {'value': 'BEGIN', 'line': 12}
- IF USERID: {'value': "'DATASCRIP\\BENNY_AZIZ' THEN", 'line': 14}
- OnPreReport: {'value': 'BEGIN', 'line': 18}
- DataItemTable: {'value': 'Table2000000026', 'line': 444}
- DataItemTableView: {'value': 'SORTING(Number)', 'line': 445}
- OnAfterGetRecord: {'value': 'BEGIN', 'line': 328}
- IF StartBalanceFCY: {'value': '0 THEN BEGIN', 'line': 63}
- IF ToDateFilter: {'value': '0D THEN ToDateFilter:= TODAY', 'line': 71}
- ReqFilterFields: {'value': 'No.,Search Name,Customer Posting Group,Date Filter }', 'line': 83}
- SourceExpr: {'value': 'DCLE_Show }', 'line': 435}
- WHERE(Document Type: {'value': 'FILTER(Invoice|Credit Memo))', 'line': 118}
- OnPreDataItem: {'value': 'BEGIN', 'line': 322}
- UNTIL DtldCustLedgEntry.NEXT: {'value': '0', 'line': 134}
- UNTIL NEXT: {'value': '0', 'line': 143}
- IF CustCurrencyCode: {'value': "'' THEN", 'line': 344}
- OnPostDataItem: {'value': 'BEGIN', 'line': 222}
- DataItemLink: {'value': 'Cust. Ledger Entry No.=FIELD(Entry No.),', 'line': 404}
- WHERE(Entry Type: {'value': 'FILTER(<>Initial Entry))', 'line': 321}
- IF (USERID: {'value': '\'DATASCRIP\\BENNY_AZIZ\') AND ("Detailed Cust. Ledg. Entry"."Entry No." = 2109650) THEN', 'line': 329}
- Posting Date: {'value': 'FIELD(Date Filter) }', 'line': 405}
- WHERE(Number: {'value': 'FILTER(1..))', 'line': 446}
- MaxIteration: {'value': '1 }', 'line': 447}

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
- {"line": 18, "name": "OnPreReport", "raw": "OnPreReport=BEGIN", "section": "PROPERTIES"}
- {"line": 30, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 119, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 164, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 222, "name": "OnPostDataItem", "raw": "OnPostDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 322, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 328, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "Boolean", "line": 493, "name": "PrintAmountsInLCY", "nav_id": 1000, "raw": "PrintAmountsInLCY@1000 : Boolean;"}
- {"data_type": "Boolean", "line": 494, "name": "SupressZero", "nav_id": 1001, "raw": "SupressZero@1001 : Boolean;"}
- {"data_type": "Boolean", "line": 495, "name": "PrintAllHavingBal", "nav_id": 1002, "raw": "PrintAllHavingBal@1002 : Boolean;"}
- {"data_type": "Boolean", "line": 496, "name": "ShowHeaderEmail", "nav_id": 1003, "raw": "ShowHeaderEmail@1003 : Boolean;"}
- {"data_type": "Boolean", "line": 497, "name": "ShowHeader", "nav_id": 1017, "raw": "ShowHeader@1017 : Boolean;"}
- {"data_type": "Boolean", "line": 498, "name": "Ok", "nav_id": 1043, "raw": "Ok@1043 : Boolean;"}
- {"data_type": "Date", "line": 499, "name": "ToDateFilter", "nav_id": 1004, "raw": "ToDateFilter@1004 : Date;"}
- {"data_type": "Text[250]", "line": 500, "name": "CustFilter", "nav_id": 1006, "raw": "CustFilter@1006 : Text[250];"}
- {"data_type": "Text[30]", "line": 501, "name": "CustDateFilter", "nav_id": 1005, "raw": "CustDateFilter@1005 : Text[30];"}
- {"data_type": "Integer", "line": 502, "name": "i", "nav_id": 1011, "raw": "i@1011 : Integer;"}
- {"data_type": "Decimal", "line": 503, "name": "StartBalanceLCY", "nav_id": 1012, "raw": "StartBalanceLCY@1012 : Decimal;"}
- {"data_type": "Decimal", "line": 504, "name": "StartBalanceFCY", "nav_id": 1016, "raw": "StartBalanceFCY@1016 : Decimal;"}
- {"data_type": "Date", "line": 505, "name": "MaxDate", "nav_id": 1014, "raw": "MaxDate@1014 : Date;"}
- {"data_type": "Date", "line": 506, "name": "MinDate", "nav_id": 1015, "raw": "MinDate@1015 : Date;"}
- {"data_type": "Decimal", "line": 507, "name": "OriginalAmt", "nav_id": 1019, "raw": "OriginalAmt@1019 : Decimal;"}
- {"data_type": "Decimal", "line": 508, "name": "RemainingAmt", "nav_id": 1020, "raw": "RemainingAmt@1020 : Decimal;"}
- {"data_type": "Code[10]", "line": 509, "name": "CustCurrencyCode", "nav_id": 1021, "raw": "CustCurrencyCode@1021 : Code[10];"}
- {"data_type": "Integer", "line": 510, "name": "Aging", "nav_id": 1024, "raw": "Aging@1024 : Integer;"}
- {"data_type": "Decimal", "line": 511, "name": "CustAmount", "nav_id": 1042, "raw": "CustAmount@1042 : Decimal;"}
- {"data_type": "Decimal", "line": 512, "name": "CLEBalanceValue1", "nav_id": 1048, "raw": "CLEBalanceValue1@1048 : Decimal;"}
- {"data_type": "Decimal", "line": 513, "name": "CLEBalanceValue2", "nav_id": 1049, "raw": "CLEBalanceValue2@1049 : Decimal;"}
- {"data_type": "Decimal", "line": 514, "name": "DCLEBalanceValue1", "nav_id": 1031, "raw": "DCLEBalanceValue1@1031 : Decimal;"}
- {"data_type": "Decimal", "line": 515, "name": "DCLEBalanceValue2", "nav_id": 1030, "raw": "DCLEBalanceValue2@1030 : Decimal;"}
- {"data_type": "ARRAY [6] OF Decimal", "line": 516, "name": "TotalAmount", "nav_id": 1050, "raw": "TotalAmount@1050 : ARRAY [6] OF Decimal;"}
- {"data_type": "ARRAY [6] OF Decimal", "line": 517, "name": "TotalAmountLCY", "nav_id": 1051, "raw": "TotalAmountLCY@1051 : ARRAY [6] OF Decimal;"}
- {"data_type": "ARRAY [7] OF TEMPORARY Record 332", "line": 518, "name": "CurrencyTotalBuffer", "nav_id": 1008, "raw": "CurrencyTotalBuffer@1008 : ARRAY [7] OF TEMPORARY Record 332;"}
- {"data_type": "TEMPORARY Record 332", "line": 519, "name": "CurrencyTotalBuffer1", "nav_id": 1022, "raw": "CurrencyTotalBuffer1@1022 : TEMPORARY Record 332;"}
- {"data_type": "TEMPORARY Record 332", "line": 520, "name": "CurrencyTotalBuffer2", "nav_id": 1023, "raw": "CurrencyTotalBuffer2@1023 : TEMPORARY Record 332;"}
- {"data_type": "TEMPORARY Record 332", "line": 521, "name": "CurrencyTotalBuffer3", "nav_id": 1028, "raw": "CurrencyTotalBuffer3@1028 : TEMPORARY Record 332;"}
- {"data_type": "TEMPORARY Record 332", "line": 522, "name": "CurrencyTotalBuffer4", "nav_id": 1035, "raw": "CurrencyTotalBuffer4@1035 : TEMPORARY Record 332;"}
- {"data_type": "TEMPORARY Record 332", "line": 523, "name": "CurrencyTotalBuffer5", "nav_id": 1034, "raw": "CurrencyTotalBuffer5@1034 : TEMPORARY Record 332;"}
- {"data_type": "TEMPORARY Record 332", "line": 524, "name": "CurrencyTotalBuffer6", "nav_id": 1033, "raw": "CurrencyTotalBuffer6@1033 : TEMPORARY Record 332;"}
- {"data_type": "TEMPORARY Record 332", "line": 525, "name": "CurrencyTotalBuffer7", "nav_id": 1036, "raw": "CurrencyTotalBuffer7@1036 : TEMPORARY Record 332;"}
- {"data_type": "Integer", "line": 526, "name": "Counter", "nav_id": 1009, "raw": "Counter@1009 : Integer;"}
- {"data_type": "Record 21", "line": 527, "name": "CustLedgEntry", "nav_id": 1010, "raw": "CustLedgEntry@1010 : Record 21;"}
- {"data_type": "Record 379", "line": 528, "name": "DCLE", "nav_id": 1013, "raw": "DCLE@1013 : Record 379;"}
- {"data_type": "Record 379", "line": 529, "name": "DtldCustLedgEntry", "nav_id": 1007, "raw": "DtldCustLedgEntry@1007 : Record 379;"}
- {"data_type": "Decimal", "line": 530, "name": "BalanceFCY", "nav_id": 1018, "raw": "BalanceFCY@1018 : Decimal;"}
- {"data_type": "Decimal", "line": 531, "name": "BalanceLCY", "nav_id": 1025, "raw": "BalanceLCY@1025 : Decimal;"}
- {"data_type": "Integer", "line": 532, "name": "iCLE", "nav_id": 1026, "raw": "iCLE@1026 : Integer;"}
- {"data_type": "Integer", "line": 533, "name": "iDCLE", "nav_id": 1027, "raw": "iDCLE@1027 : Integer;"}
- {"data_type": "Decimal", "line": 534, "name": "DCLETotalBalance1", "nav_id": 1029, "raw": "DCLETotalBalance1@1029 : Decimal;"}
- {"data_type": "Decimal", "line": 535, "name": "DCLETotalBalance2", "nav_id": 1032, "raw": "DCLETotalBalance2@1032 : Decimal;"}
- {"data_type": "Boolean", "line": 536, "name": "CLE_Show", "nav_id": 1037, "raw": "CLE_Show@1037 : Boolean;"}
- {"data_type": "Boolean", "line": 537, "name": "DCLE_Show", "nav_id": 1038, "raw": "DCLE_Show@1038 : Boolean;"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [527], "evidence_kind": ["variable_declaration"], "object_id": 21, "object_type": "Table"}
- {"confidence": "static", "evidence": [518, 519, 520, 521, 522, 523, 524, 525], "evidence_kind": ["variable_declaration"], "object_id": 332, "object_type": "Table"}
- {"confidence": "static", "evidence": [528, 529], "evidence_kind": ["variable_declaration"], "object_id": 379, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.

