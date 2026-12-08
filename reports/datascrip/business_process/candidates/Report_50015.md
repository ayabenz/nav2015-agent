# NAV Object Structure Inventory: Report 50015

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50015.txt
- Evidence class: structural_source_evidence
- Object name: Purchase Order Complete

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 12 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 2 |
| Variable Count | 38 |
| Procedure Count | 0 |
| Dependency Count | 4 |
| Section Count | 4 |

## Properties

- ProcessingOnly: {'value': 'No', 'line': 12}
- DataItemTable: {'value': 'Table5110', 'line': 90}
- DataItemTableView: {'value': 'SORTING(Document Type,Document No.,Line No.,Doc. No. Occurrence,Version No.)', 'line': 91}
- OnPreDataItem: {'value': 'BEGIN', 'line': 19}
- ReqFilterFields: {'value': 'User FRONT ID', 'line': 46}
- WHERE(Document Type: {'value': 'CONST(Order))', 'line': 33}
- OnAfterGetRecord: {'value': 'BEGIN', 'line': 34}
- DataItemLink: {'value': 'Document No.=FIELD(No.),', 'line': 93}
- Version No.: {'value': 'FIELD(Version No.) }', 'line': 94}
- SourceExpr: {'value': '"Purchase Line Archive"."Line Discount Amount"* CurrFact }', 'line': 131}
- WHERE(Type: {'value': "FILTER(>' '))", 'line': 92}
- IncludeCaption: {'value': 'Yes', 'line': 109}

## Fields

- None extracted

## Keys

- None extracted

## Controls

- None extracted

## Actions

- None extracted

## Trigger declarations

- {"line": 19, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 34, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "Decimal", "line": 165, "name": "RemainAmount", "nav_id": 1018, "raw": "RemainAmount@1018 : Decimal;"}
- {"data_type": "Record 21", "line": 166, "name": "CustLedgEntry", "nav_id": 1017, "raw": "CustLedgEntry@1017 : Record 21;"}
- {"data_type": "Decimal", "line": 167, "name": "Amount1", "nav_id": 1016, "raw": "Amount1@1016 : Decimal;"}
- {"data_type": "Decimal", "line": 168, "name": "Amount2", "nav_id": 1015, "raw": "Amount2@1015 : Decimal;"}
- {"data_type": "Decimal", "line": 169, "name": "Amount3", "nav_id": 1014, "raw": "Amount3@1014 : Decimal;"}
- {"data_type": "Decimal", "line": 170, "name": "Amount4", "nav_id": 1013, "raw": "Amount4@1013 : Decimal;"}
- {"data_type": "TEMPORARY Record 332", "line": 171, "name": "CurrencyTotalBuffer", "nav_id": 1012, "raw": "CurrencyTotalBuffer@1012 : TEMPORARY Record 332;"}
- {"data_type": "TEMPORARY Record 332", "line": 172, "name": "CurrencyTotalBuffer2", "nav_id": 1011, "raw": "CurrencyTotalBuffer2@1011 : TEMPORARY Record 332;"}
- {"data_type": "TEMPORARY Record 332", "line": 173, "name": "CurrencyTotalBuffer3", "nav_id": 1010, "raw": "CurrencyTotalBuffer3@1010 : TEMPORARY Record 332;"}
- {"data_type": "TEMPORARY Record 332", "line": 174, "name": "CurrencyTotalBuffer4", "nav_id": 1009, "raw": "CurrencyTotalBuffer4@1009 : TEMPORARY Record 332;"}
- {"data_type": "Decimal", "line": 175, "name": "CurrFact", "nav_id": 1008, "raw": "CurrFact@1008 : Decimal;"}
- {"data_type": "Decimal", "line": 176, "name": "VATCurrFact", "nav_id": 1007, "raw": "VATCurrFact@1007 : Decimal;"}
- {"data_type": "Integer", "line": 177, "name": "Counter1", "nav_id": 1006, "raw": "Counter1@1006 : Integer;"}
- {"data_type": "Boolean", "line": 178, "name": "Ok", "nav_id": 1005, "raw": "Ok@1005 : Boolean;"}
- {"data_type": "Integer", "line": 179, "name": "Counter", "nav_id": 1004, "raw": "Counter@1004 : Integer;"}
- {"data_type": "Record 18", "line": 180, "name": "dsCustomer", "nav_id": 1003, "raw": "dsCustomer@1003 : Record 18;"}
- {"data_type": "Text[30]", "line": 181, "name": "Description", "nav_id": 1002, "raw": "Description@1002 : Text[30];"}
- {"data_type": "Record 91", "line": 182, "name": "UserSetup", "nav_id": 1001, "raw": "UserSetup@1001 : Record 91;"}
- {"data_type": "Boolean", "line": 183, "name": "ShowDetail", "nav_id": 1000, "raw": "ShowDetail@1000 : Boolean;"}
- {"data_type": "TextConst 'ENU=Purchase Order Complete'", "line": 184, "name": "JudulRpt", "nav_id": 1019, "raw": "JudulRpt@1019 : TextConst 'ENU=Purchase Order Complete';"}
- {"data_type": "TextConst 'ENU=No.'", "line": 185, "name": "Nocpt", "nav_id": 1020, "raw": "Nocpt@1020 : TextConst 'ENU=No.';"}
- {"data_type": "TextConst 'ENU=Order No.'", "line": 186, "name": "OrderNocpt", "nav_id": 1021, "raw": "OrderNocpt@1021 : TextConst 'ENU=Order No.';"}
- {"data_type": "TextConst 'ENU=Posting Date'", "line": 187, "name": "PostingDatecpt", "nav_id": 1022, "raw": "PostingDatecpt@1022 : TextConst 'ENU=Posting Date';"}
- {"data_type": "TextConst 'ENU=Buy-from Vendor No.'", "line": 188, "name": "BuyfromVendorNocpt", "nav_id": 1023, "raw": "BuyfromVendorNocpt@1023 : TextConst 'ENU=Buy-from Vendor No.';"}
- {"data_type": "TextConst 'ENU=Description'", "line": 189, "name": "Descriptioncpt", "nav_id": 1024, "raw": "Descriptioncpt@1024 : TextConst 'ENU=Description';"}
- {"data_type": "TextConst 'ENU=Currency Code'", "line": 190, "name": "CurrencyCodecpt", "nav_id": 1025, "raw": "CurrencyCodecpt@1025 : TextConst 'ENU=Currency Code';"}
- {"data_type": "TextConst 'ENU=Commercial Rate'", "line": 191, "name": "CommercialRatecpt", "nav_id": 1026, "raw": "CommercialRatecpt@1026 : TextConst 'ENU=Commercial Rate';"}
- {"data_type": "TextConst 'ENU=Amount Including VAT'", "line": 192, "name": "AIVATcpt", "nav_id": 1027, "raw": "AIVATcpt@1027 : TextConst 'ENU=Amount Including VAT';"}
- {"data_type": "TextConst 'ENU=Item No.'", "line": 193, "name": "ItemNocpt", "nav_id": 1028, "raw": "ItemNocpt@1028 : TextConst 'ENU=Item No.';"}
- {"data_type": "TextConst 'ENU=QTY'", "line": 194, "name": "Quantitycpt", "nav_id": 1029, "raw": "Quantitycpt@1029 : TextConst 'ENU=QTY';"}
- {"data_type": "TextConst 'ENU=UOM'", "line": 195, "name": "UOMcpt", "nav_id": 1030, "raw": "UOMcpt@1030 : TextConst 'ENU=UOM';"}
- {"data_type": "TextConst 'ENU=Amount'", "line": 196, "name": "Amountcpt", "nav_id": 1031, "raw": "Amountcpt@1031 : TextConst 'ENU=Amount';"}
- {"data_type": "TextConst 'ENU=Discount Amount'", "line": 197, "name": "DiscountAmountcpt", "nav_id": 1032, "raw": "DiscountAmountcpt@1032 : TextConst 'ENU=Discount Amount';"}
- {"data_type": "TextConst 'ENU=VAT'", "line": 198, "name": "VATcpt", "nav_id": 1033, "raw": "VATcpt@1033 : TextConst 'ENU=VAT';"}
- {"data_type": "TextConst 'ENU=TOTAL'", "line": 199, "name": "TOTALcpt", "nav_id": 1034, "raw": "TOTALcpt@1034 : TextConst 'ENU=TOTAL';"}
- {"data_type": "TextConst 'ENU=TOTAL LCY'", "line": 200, "name": "TOTALLCYcpt", "nav_id": 1035, "raw": "TOTALLCYcpt@1035 : TextConst 'ENU=TOTAL LCY';"}
- {"data_type": "TextConst 'ENU=\"Continued ... \"'", "line": 201, "name": "Continuedcpt", "nav_id": 1036, "raw": "Continuedcpt@1036 : TextConst 'ENU=\"Continued ... \"';"}
- {"data_type": "Integer", "line": 202, "name": "ShowDetail_int", "nav_id": 1037, "raw": "ShowDetail_int@1037 : Integer;"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [180], "evidence_kind": ["variable_declaration"], "object_id": 18, "object_type": "Table"}
- {"confidence": "static", "evidence": [166], "evidence_kind": ["variable_declaration"], "object_id": 21, "object_type": "Table"}
- {"confidence": "static", "evidence": [182], "evidence_kind": ["variable_declaration"], "object_id": 91, "object_type": "Table"}
- {"confidence": "static", "evidence": [171, 172, 173, 174], "evidence_kind": ["variable_declaration"], "object_id": 332, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.

