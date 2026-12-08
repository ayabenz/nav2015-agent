# NAV Object Structure Inventory: Report 50270

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50270.txt
- Evidence class: structural_source_evidence
- Object name: Slsperson - Sum. Aging Simp 2

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 13 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 13 |
| Variable Count | 41 |
| Procedure Count | 0 |
| Dependency Count | 6 |
| Section Count | 4 |

## Properties

- OnPreReport: {'value': 'BEGIN', 'line': 12}
- DataItemTable: {'value': 'Table2000000026', 'line': 496}
- DataItemTableView: {'value': 'SORTING(Number)', 'line': 497}
- OnPreDataItem: {'value': 'BEGIN', 'line': 499}
- OnAfterGetRecord: {'value': 'BEGIN', 'line': 505}
- ReqFilterFields: {'value': 'Global Dimension 1 Code,Global Dimension 2 Code,Customer No.', 'line': 156}
- SourceExpr: {'value': 'tAbfTotal."Column 5 Amt."+tAbfTotal."Column 4 Amt."+tAbfTotal."Column 3 Amt."+tAbfTotal."Column 2 Amt."+tAbfTotal."Column 1 Amt." }', 'line': 542}
- UNTIL DetCustLedgEntry.NEXT: {'value': '0', 'line': 88}
- UNTIL NEXT: {'value': '0', 'line': 89}
- CalcFields: {'value': 'Remaining Amt. (LCY),Remaining Amount', 'line': 157}
- DataItemLink: {'value': 'Cust. Ledger Entry No.=FIELD(Entry No.) }', 'line': 300}
- IF LoopDetCust: {'value': '1 THEN', 'line': 375}
- IF (Number: {'value': '1) THEN', 'line': 507}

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
- {"line": 28, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 34, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 75, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 92, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 181, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 212, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 372, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 381, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 421, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 427, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 499, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 505, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "Date", "line": 584, "name": "StartDate", "nav_id": 1043, "raw": "StartDate@1043 : Date;"}
- {"data_type": "Text[250]", "line": 585, "name": "CustFilter", "nav_id": 1042, "raw": "CustFilter@1042 : Text[250];"}
- {"data_type": "ARRAY [6] OF Date", "line": 586, "name": "PeriodStartDate", "nav_id": 1041, "raw": "PeriodStartDate@1041 : ARRAY [6] OF Date;"}
- {"data_type": "Boolean", "line": 587, "name": "PrintCust", "nav_id": 1040, "raw": "PrintCust@1040 : Boolean;"}
- {"data_type": "Integer", "line": 588, "name": "i", "nav_id": 1039, "raw": "i@1039 : Integer;"}
- {"data_type": "ARRAY [5] OF Decimal", "line": 589, "name": "RemainDueLCY", "nav_id": 1038, "raw": "RemainDueLCY@1038 : ARRAY [5] OF Decimal;"}
- {"data_type": "ARRAY [5] OF Decimal", "line": 590, "name": "tRemainDueLCY", "nav_id": 1037, "raw": "tRemainDueLCY@1037 : ARRAY [5] OF Decimal;"}
- {"data_type": "Record 21", "line": 591, "name": "CustLedgEntry", "nav_id": 1036, "raw": "CustLedgEntry@1036 : Record 21;"}
- {"data_type": "Integer", "line": 592, "name": "j", "nav_id": 1035, "raw": "j@1035 : Integer;"}
- {"data_type": "Integer", "line": 593, "name": "SelisihTgl", "nav_id": 1034, "raw": "SelisihTgl@1034 : Integer;"}
- {"data_type": "ARRAY [5] OF Decimal", "line": 594, "name": "GRemainDueLCY", "nav_id": 1033, "raw": "GRemainDueLCY@1033 : ARRAY [5] OF Decimal;"}
- {"data_type": "ARRAY [5] OF Decimal", "line": 595, "name": "DetAmountLCY", "nav_id": 1032, "raw": "DetAmountLCY@1032 : ARRAY [5] OF Decimal;"}
- {"data_type": "Record 18", "line": 596, "name": "Customer", "nav_id": 1031, "raw": "Customer@1031 : Record 18;"}
- {"data_type": "Boolean", "line": 597, "name": "IsDetail", "nav_id": 1030, "raw": "IsDetail@1030 : Boolean;"}
- {"data_type": "Code[20]", "line": 598, "name": "CustomerNo", "nav_id": 1029, "raw": "CustomerNo@1029 : Code[20];"}
- {"data_type": "Text[50]", "line": 599, "name": "CustomerName", "nav_id": 1028, "raw": "CustomerName@1028 : Text[50];"}
- {"data_type": "Integer", "line": 600, "name": "LoopDetCust", "nav_id": 1027, "raw": "LoopDetCust@1027 : Integer;"}
- {"data_type": "Decimal", "line": 601, "name": "RemainAmt", "nav_id": 1026, "raw": "RemainAmt@1026 : Decimal;"}
- {"data_type": "Integer", "line": 602, "name": "LoopHead", "nav_id": 1025, "raw": "LoopHead@1025 : Integer;"}
- {"data_type": "Record 112", "line": 603, "name": "SalesInvHdr", "nav_id": 1024, "raw": "SalesInvHdr@1024 : Record 112;"}
- {"data_type": "Code[10]", "line": 604, "name": "PaymTerm", "nav_id": 1023, "raw": "PaymTerm@1023 : Code[10];"}
- {"data_type": "Code[20]", "line": 605, "name": "DocNo", "nav_id": 1022, "raw": "DocNo@1022 : Code[20];"}
- {"data_type": "Text[150]", "line": 606, "name": "CustLedgEntryFilter", "nav_id": 1021, "raw": "CustLedgEntryFilter@1021 : Text[150];"}
- {"data_type": "Record 379", "line": 607, "name": "DetCustLedgEntry", "nav_id": 1020, "raw": "DetCustLedgEntry@1020 : Record 379;"}
- {"data_type": "Date", "line": 608, "name": "MaxDate", "nav_id": 1019, "raw": "MaxDate@1019 : Date;"}
- {"data_type": "ARRAY [5] OF Decimal", "line": 609, "name": "TotDetAmountLCY", "nav_id": 1018, "raw": "TotDetAmountLCY@1018 : ARRAY [5] OF Decimal;"}
- {"data_type": "Record 97", "line": 610, "name": "CommentLine", "nav_id": 1017, "raw": "CommentLine@1017 : Record 97;"}
- {"data_type": "Text[250]", "line": 611, "name": "Comment Text", "nav_id": 1016, "raw": "\"Comment Text\"@1016 : Text[250];"}
- {"data_type": "Date", "line": 612, "name": "Comment Date", "nav_id": 1015, "raw": "\"Comment Date\"@1015 : Date;"}
- {"data_type": "Boolean", "line": 613, "name": "PrintComment", "nav_id": 1014, "raw": "PrintComment@1014 : Boolean;"}
- {"data_type": "Integer", "line": 614, "name": "intIndex", "nav_id": 1008, "raw": "intIndex@1008 : Integer;"}
- {"data_type": "Text[1024]", "line": 615, "name": "TempText", "nav_id": 1007, "raw": "TempText@1007 : Text[1024];"}
- {"data_type": "Integer", "line": 616, "name": "EndFormat", "nav_id": 1006, "raw": "EndFormat@1006 : Integer;"}
- {"data_type": "Boolean", "line": 617, "name": "PrintExcel", "nav_id": 1005, "raw": "PrintExcel@1005 : Boolean;"}
- {"data_type": "Boolean", "line": 618, "name": "HaveDetail", "nav_id": 1004, "raw": "HaveDetail@1004 : Boolean;"}
- {"data_type": "TEMPORARY Record 47", "line": 619, "name": "tABF", "nav_id": 1003, "raw": "tABF@1003 : TEMPORARY Record 47;"}
- {"data_type": "TEMPORARY Record 47", "line": 620, "name": "tAbfTotal", "nav_id": 1002, "raw": "tAbfTotal@1002 : TEMPORARY Record 47;"}
- {"data_type": "TEMPORARY Record 47", "line": 621, "name": "tAbfGroup", "nav_id": 1001, "raw": "tAbfGroup@1001 : TEMPORARY Record 47;"}
- {"data_type": "Text[100]", "line": 622, "name": "CaptionField", "nav_id": 1000, "raw": "CaptionField@1000 : Text[100];"}
- {"data_type": "TextConst 'ENU=As of %1'", "line": 623, "name": "Text001", "nav_id": 1009, "raw": "Text001@1009 : TextConst 'ENU=As of %1';"}
- {"data_type": "TextConst 'ENU=Salesperson - Sum. Aging Simp.(ms.139-100510-CR)'", "line": 624, "name": "Judul_Report", "nav_id": 1010, "raw": "Judul_Report@1010 : TextConst 'ENU=Salesperson - Sum. Aging Simp.(ms.139-100510-CR)';"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [596], "evidence_kind": ["variable_declaration"], "object_id": 18, "object_type": "Table"}
- {"confidence": "static", "evidence": [591], "evidence_kind": ["variable_declaration"], "object_id": 21, "object_type": "Table"}
- {"confidence": "static", "evidence": [619, 620, 621], "evidence_kind": ["variable_declaration"], "object_id": 47, "object_type": "Table"}
- {"confidence": "static", "evidence": [610], "evidence_kind": ["variable_declaration"], "object_id": 97, "object_type": "Table"}
- {"confidence": "static", "evidence": [603], "evidence_kind": ["variable_declaration"], "object_id": 112, "object_type": "Table"}
- {"confidence": "static", "evidence": [607], "evidence_kind": ["variable_declaration"], "object_id": 379, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.

