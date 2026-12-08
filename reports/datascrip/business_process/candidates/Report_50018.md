# NAV Object Structure Inventory: Report 50018

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50018.txt
- Evidence class: structural_source_evidence
- Object name: Salesperson - Sum. Aging Simp.

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 14 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 8 |
| Variable Count | 64 |
| Procedure Count | 0 |
| Dependency Count | 7 |
| Section Count | 4 |

## Properties

- OnPreReport: {'value': 'BEGIN', 'line': 12}
- DataItemTable: {'value': 'Table97', 'line': 603}
- DataItemTableView: {'value': 'SORTING(Table Name,No.,Line No.)', 'line': 604}
- PrintOnlyIfDetail: {'value': 'Yes', 'line': 40}
- OnPreDataItem: {'value': 'BEGIN', 'line': 606}
- OnAfterGetRecord: {'value': 'BEGIN', 'line': 227}
- ReqFilterFields: {'value': 'Global Dimension 1 Code,Global Dimension 2 Code,Customer No.,Due Date', 'line': 199}
- SourceExpr: {'value': 'PrintComment }', 'line': 628}
- UNTIL DetCustLedgEntry.NEXT: {'value': '0', 'line': 125}
- UNTIL NEXT: {'value': '0', 'line': 126}
- CalcFields: {'value': 'Remaining Amt. (LCY),Remaining Amount', 'line': 200}
- DataItemLink: {'value': 'Cust. Ledger Entry No.=FIELD(Entry No.) }', 'line': 363}
- IF(UPPERCASE(USERID): {'value': "'DATASCRIP\\ARI_FERDIAN') THEN BEGIN", 'line': 251}
- WHERE(Table Name: {'value': 'FILTER(TTF))', 'line': 605}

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
- {"line": 41, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 67, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 103, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 129, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 212, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 227, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 606, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "Date", "line": 673, "name": "StartDate", "nav_id": 1052, "raw": "StartDate@1052 : Date;"}
- {"data_type": "Text[250]", "line": 674, "name": "CustFilter", "nav_id": 1051, "raw": "CustFilter@1051 : Text[250];"}
- {"data_type": "ARRAY [6] OF Date", "line": 675, "name": "PeriodStartDate", "nav_id": 1050, "raw": "PeriodStartDate@1050 : ARRAY [6] OF Date;"}
- {"data_type": "Boolean", "line": 676, "name": "PrintCust", "nav_id": 1049, "raw": "PrintCust@1049 : Boolean;"}
- {"data_type": "Integer", "line": 677, "name": "i", "nav_id": 1048, "raw": "i@1048 : Integer;"}
- {"data_type": "ARRAY [5] OF Decimal", "line": 678, "name": "tRemainDueLCY", "nav_id": 1047, "raw": "tRemainDueLCY@1047 : ARRAY [5] OF Decimal;"}
- {"data_type": "Record 21", "line": 679, "name": "CustLedgEntry", "nav_id": 1046, "raw": "CustLedgEntry@1046 : Record 21;"}
- {"data_type": "Integer", "line": 680, "name": "j", "nav_id": 1045, "raw": "j@1045 : Integer;"}
- {"data_type": "Integer", "line": 681, "name": "SelisihTgl", "nav_id": 1044, "raw": "SelisihTgl@1044 : Integer;"}
- {"data_type": "ARRAY [5] OF Decimal", "line": 682, "name": "GRemainDueLCY", "nav_id": 1043, "raw": "GRemainDueLCY@1043 : ARRAY [5] OF Decimal;"}
- {"data_type": "Record 18", "line": 683, "name": "Customer", "nav_id": 1042, "raw": "Customer@1042 : Record 18;"}
- {"data_type": "Boolean", "line": 684, "name": "IsDetail", "nav_id": 1041, "raw": "IsDetail@1041 : Boolean;"}
- {"data_type": "Code[20]", "line": 685, "name": "CustomerNo", "nav_id": 1040, "raw": "CustomerNo@1040 : Code[20];"}
- {"data_type": "Text[50]", "line": 686, "name": "CustomerName", "nav_id": 1039, "raw": "CustomerName@1039 : Text[50];"}
- {"data_type": "Integer", "line": 687, "name": "LoopDetCust", "nav_id": 1038, "raw": "LoopDetCust@1038 : Integer;"}
- {"data_type": "Decimal", "line": 688, "name": "RemainAmt", "nav_id": 1037, "raw": "RemainAmt@1037 : Decimal;"}
- {"data_type": "Integer", "line": 689, "name": "LoopHead", "nav_id": 1036, "raw": "LoopHead@1036 : Integer;"}
- {"data_type": "Record 112", "line": 690, "name": "SalesInvHdr", "nav_id": 1035, "raw": "SalesInvHdr@1035 : Record 112;"}
- {"data_type": "Code[10]", "line": 691, "name": "PaymTerm", "nav_id": 1034, "raw": "PaymTerm@1034 : Code[10];"}
- {"data_type": "Code[20]", "line": 692, "name": "DocNo", "nav_id": 1033, "raw": "DocNo@1033 : Code[20];"}
- {"data_type": "Text[1000]", "line": 693, "name": "CustLedgEntryFilter", "nav_id": 1032, "raw": "CustLedgEntryFilter@1032 : Text[1000];"}
- {"data_type": "Record 379", "line": 694, "name": "DetCustLedgEntry", "nav_id": 1031, "raw": "DetCustLedgEntry@1031 : Record 379;"}
- {"data_type": "Date", "line": 695, "name": "MaxDate", "nav_id": 1030, "raw": "MaxDate@1030 : Date;"}
- {"data_type": "ARRAY [5] OF Decimal", "line": 696, "name": "TotDetAmountLCY", "nav_id": 1029, "raw": "TotDetAmountLCY@1029 : ARRAY [5] OF Decimal;"}
- {"data_type": "Record 97", "line": 697, "name": "CommentLine", "nav_id": 1028, "raw": "CommentLine@1028 : Record 97;"}
- {"data_type": "Text[1000]", "line": 698, "name": "Comment Text", "nav_id": 1027, "raw": "\"Comment Text\"@1027 : Text[1000];"}
- {"data_type": "Text[1000]", "line": 699, "name": "Comment Text2", "nav_id": 1026, "raw": "\"Comment Text2\"@1026 : Text[1000];"}
- {"data_type": "Text[1000]", "line": 700, "name": "Comment Text3", "nav_id": 1025, "raw": "\"Comment Text3\"@1025 : Text[1000];"}
- {"data_type": "Text[1000]", "line": 701, "name": "Comment Text4", "nav_id": 1024, "raw": "\"Comment Text4\"@1024 : Text[1000];"}
- {"data_type": "Date", "line": 702, "name": "Comment Date", "nav_id": 1023, "raw": "\"Comment Date\"@1023 : Date;"}
- {"data_type": "Boolean", "line": 703, "name": "PrintComment", "nav_id": 1022, "raw": "PrintComment@1022 : Boolean;"}
- {"data_type": "Integer", "line": 704, "name": "ExcelRowNo", "nav_id": 1017, "raw": "ExcelRowNo@1017 : Integer;"}
- {"data_type": "Integer", "line": 705, "name": "intIndex", "nav_id": 1016, "raw": "intIndex@1016 : Integer;"}
- {"data_type": "Text[1024]", "line": 706, "name": "TempText", "nav_id": 1015, "raw": "TempText@1015 : Text[1024];"}
- {"data_type": "Integer", "line": 707, "name": "EndFormat", "nav_id": 1014, "raw": "EndFormat@1014 : Integer;"}
- {"data_type": "Boolean", "line": 708, "name": "PrintExcel", "nav_id": 1013, "raw": "PrintExcel@1013 : Boolean;"}
- {"data_type": "Boolean", "line": 709, "name": "HaveDetail", "nav_id": 1012, "raw": "HaveDetail@1012 : Boolean;"}
- {"data_type": "Code[20]", "line": 710, "name": "NoInvTemp", "nav_id": 1011, "raw": "NoInvTemp@1011 : Code[20];"}
- {"data_type": "Integer", "line": 711, "name": "CustLedgerNo", "nav_id": 1010, "raw": "CustLedgerNo@1010 : Integer;"}
- {"data_type": "Boolean", "line": 712, "name": "PrintOriAmount", "nav_id": 1009, "raw": "PrintOriAmount@1009 : Boolean;"}
- {"data_type": "ARRAY [4,5] OF Decimal", "line": 713, "name": "arrRemainDueLCY", "nav_id": 1008, "raw": "arrRemainDueLCY@1008 : ARRAY [4,5] OF Decimal;"}
- {"data_type": "ARRAY [4] OF Code[10]", "line": 714, "name": "arrCurrency", "nav_id": 1007, "raw": "arrCurrency@1007 : ARRAY [4] OF Code[10];"}
- {"data_type": "ARRAY [5] OF Decimal", "line": 715, "name": "RemainDueLCY", "nav_id": 1006, "raw": "RemainDueLCY@1006 : ARRAY [5] OF Decimal;"}
- {"data_type": "ARRAY [5] OF Decimal", "line": 716, "name": "DetAmountLCY", "nav_id": 1005, "raw": "DetAmountLCY@1005 : ARRAY [5] OF Decimal;"}
- {"data_type": "ARRAY [4,5] OF Decimal", "line": 717, "name": "arrDetAmountLCY", "nav_id": 1004, "raw": "arrDetAmountLCY@1004 : ARRAY [4,5] OF Decimal;"}
- {"data_type": "ARRAY [4,5] OF Decimal", "line": 718, "name": "arrTotDetAmountLCY", "nav_id": 1003, "raw": "arrTotDetAmountLCY@1003 : ARRAY [4,5] OF Decimal;"}
- {"data_type": "ARRAY [4,5] OF Decimal", "line": 719, "name": "arrtRemainDueLCY", "nav_id": 1002, "raw": "arrtRemainDueLCY@1002 : ARRAY [4,5] OF Decimal;"}
- {"data_type": "Integer", "line": 720, "name": "intDimCurr", "nav_id": 1001, "raw": "intDimCurr@1001 : Integer;"}
- {"data_type": "Text[30]", "line": 721, "name": "JmlOverdue", "nav_id": 1000, "raw": "JmlOverdue@1000 : Text[30];"}
- {"data_type": "TextConst 'ENU=As of %1'", "line": 722, "name": "Text001", "nav_id": 1053, "raw": "Text001@1053 : TextConst 'ENU=As of %1';"}
- {"data_type": "Boolean", "line": 723, "name": "IDRExists", "nav_id": 1054, "raw": "IDRExists@1054 : Boolean;"}
- {"data_type": "Boolean", "line": 724, "name": "USDExists", "nav_id": 1055, "raw": "USDExists@1055 : Boolean;"}
- {"data_type": "Boolean", "line": 725, "name": "EURExists", "nav_id": 1056, "raw": "EURExists@1056 : Boolean;"}
- {"data_type": "Boolean", "line": 726, "name": "SGDExists", "nav_id": 1057, "raw": "SGDExists@1057 : Boolean;"}
- {"data_type": "Boolean", "line": 727, "name": "IDRExistsH", "nav_id": 1061, "raw": "IDRExistsH@1061 : Boolean;"}
- {"data_type": "Boolean", "line": 728, "name": "USDExistsH", "nav_id": 1060, "raw": "USDExistsH@1060 : Boolean;"}
- {"data_type": "Boolean", "line": 729, "name": "EURExistsH", "nav_id": 1059, "raw": "EURExistsH@1059 : Boolean;"}
- {"data_type": "Boolean", "line": 730, "name": "SGDExistsH", "nav_id": 1058, "raw": "SGDExistsH@1058 : Boolean;"}
- {"data_type": "Text[30]", "line": 731, "name": "CommLineHText", "nav_id": 1062, "raw": "CommLineHText@1062 : Text[30];"}
- {"data_type": "Text[30]", "line": 732, "name": "CommLineHDate", "nav_id": 1064, "raw": "CommLineHDate@1064 : Text[30];"}
- {"data_type": "Integer", "line": 733, "name": "CommLineNoUrut", "nav_id": 1063, "raw": "CommLineNoUrut@1063 : Integer;"}
- {"data_type": "Text", "line": 734, "name": "Datefiltertest", "nav_id": 1065, "raw": "Datefiltertest@1065 : Text;"}
- {"data_type": "Codeunit 1", "line": 735, "name": "app2", "nav_id": 1066, "raw": "app2@1066 : Codeunit 1;"}
- {"data_type": "Record 91", "line": 736, "name": "UserSetup", "nav_id": 1067, "raw": "UserSetup@1067 : Record 91;"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [735], "evidence_kind": ["variable_declaration"], "object_id": 1, "object_type": "Codeunit"}
- {"confidence": "static", "evidence": [683], "evidence_kind": ["variable_declaration"], "object_id": 18, "object_type": "Table"}
- {"confidence": "static", "evidence": [679], "evidence_kind": ["variable_declaration"], "object_id": 21, "object_type": "Table"}
- {"confidence": "static", "evidence": [736], "evidence_kind": ["variable_declaration"], "object_id": 91, "object_type": "Table"}
- {"confidence": "static", "evidence": [697], "evidence_kind": ["variable_declaration"], "object_id": 97, "object_type": "Table"}
- {"confidence": "static", "evidence": [690], "evidence_kind": ["variable_declaration"], "object_id": 112, "object_type": "Table"}
- {"confidence": "static", "evidence": [694], "evidence_kind": ["variable_declaration"], "object_id": 379, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.

