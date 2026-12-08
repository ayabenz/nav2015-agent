# NAV Object Structure Inventory: Report 50030

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50030.txt
- Evidence class: structural_source_evidence
- Object name: Cash Detail Trial Balance

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 18 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 8 |
| Variable Count | 29 |
| Procedure Count | 0 |
| Dependency Count | 4 |
| Section Count | 4 |

## Properties

- OnPreReport: {'value': 'BEGIN', 'line': 12}
- DataItemTable: {'value': 'Table2000000026', 'line': 222}
- DataItemTableView: {'value': 'SORTING(Number)', 'line': 223}
- PrintOnlyIfDetail: {'value': 'Yes', 'line': 23}
- OnPreDataItem: {'value': 'BEGIN', 'line': 116}
- OnAfterGetRecord: {'value': 'BEGIN', 'line': 225}
- ReqFilterFields: {'value': 'Source Type,Journal Batch Name', 'line': 180}
- SourceExpr: {'value': '"G/L Entry".Amount }', 'line': 245}
- WHERE(Number: {'value': 'CONST(1))', 'line': 224}
- UNTIL CustLedgEntry.NEXT: {'value': '0', 'line': 134}
- UNTIL VendLedgEntry.NEXT: {'value': '0', 'line': 144}
- OnPostDataItem: {'value': 'BEGIN', 'line': 169}
- DataItemLinkReference: {'value': 'G/L Account', 'line': 181}
- DataItemLink: {'value': 'G/L Account No.=FIELD(No.),', 'line': 182}
- Posting Date: {'value': 'FIELD(Date Filter),', 'line': 183}
- Global Dimension 1 Code: {'value': 'FIELD(Global Dimension 1 Filter),', 'line': 184}
- Global Dimension 2 Code: {'value': 'FIELD(Global Dimension 2 Filter),', 'line': 185}
- Business Unit Code: {'value': 'FIELD(Business Unit Filter) }', 'line': 186}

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
- {"line": 24, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 28, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 99, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 116, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 121, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 169, "name": "OnPostDataItem", "raw": "OnPostDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 225, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "Text[30]", "line": 286, "name": "GLDateFilter", "nav_id": 1012, "raw": "GLDateFilter@1012 : Text[30];"}
- {"data_type": "Text[250]", "line": 287, "name": "GLFilter", "nav_id": 1011, "raw": "GLFilter@1011 : Text[250];"}
- {"data_type": "Decimal", "line": 288, "name": "GLBalance", "nav_id": 1010, "raw": "GLBalance@1010 : Decimal;"}
- {"data_type": "Decimal", "line": 289, "name": "StartBalance", "nav_id": 1009, "raw": "StartBalance@1009 : Decimal;"}
- {"data_type": "Boolean", "line": 290, "name": "PrintOnlyOnePerPage", "nav_id": 1008, "raw": "PrintOnlyOnePerPage@1008 : Boolean;"}
- {"data_type": "Boolean", "line": 291, "name": "PrintAllHavingBal", "nav_id": 1007, "raw": "PrintAllHavingBal@1007 : Boolean;"}
- {"data_type": "Boolean", "line": 292, "name": "PrintClosingEntries", "nav_id": 1006, "raw": "PrintClosingEntries@1006 : Boolean;"}
- {"data_type": "Record 21", "line": 293, "name": "CustLedgEntry", "nav_id": 1005, "raw": "CustLedgEntry@1005 : Record 21;"}
- {"data_type": "Record 25", "line": 294, "name": "VendLedgEntry", "nav_id": 1004, "raw": "VendLedgEntry@1004 : Record 25;"}
- {"data_type": "Text[50]", "line": 295, "name": "CustVendName", "nav_id": 1003, "raw": "CustVendName@1003 : Text[50];"}
- {"data_type": "Code[20]", "line": 296, "name": "CustVendNo", "nav_id": 1002, "raw": "CustVendNo@1002 : Code[20];"}
- {"data_type": "Record 18", "line": 297, "name": "Customer", "nav_id": 1001, "raw": "Customer@1001 : Record 18;"}
- {"data_type": "Record 23", "line": 298, "name": "Vendor", "nav_id": 1000, "raw": "Vendor@1000 : Record 23;"}
- {"data_type": "TextConst 'ENU=Period: %1'", "line": 299, "name": "Text000", "nav_id": 1013, "raw": "Text000@1013 : TextConst 'ENU=Period: %1';"}
- {"data_type": "TextConst 'ENU=G/L - Cash Detail Trial Balance'", "line": 300, "name": "JudulRpt", "nav_id": 1014, "raw": "JudulRpt@1014 : TextConst 'ENU=G/L - Cash Detail Trial Balance';"}
- {"data_type": "TextConst 'ENU=This also includes G/L accounts that only have a balance.'", "line": 301, "name": "header1", "nav_id": 1015, "raw": "header1@1015 : TextConst 'ENU=This also includes G/L accounts that only have a balance.';"}
- {"data_type": "TextConst 'ENU=This report also includes closing entries within the period.'", "line": 302, "name": "header2", "nav_id": 1016, "raw": "header2@1016 : TextConst 'ENU=This report also includes closing entries within the period.';"}
- {"data_type": "TextConst 'ENU=Posting Date'", "line": 303, "name": "PostingDatecpt", "nav_id": 1017, "raw": "PostingDatecpt@1017 : TextConst 'ENU=Posting Date';"}
- {"data_type": "TextConst 'ENU=Document No.'", "line": 304, "name": "DocumentNocpt", "nav_id": 1018, "raw": "DocumentNocpt@1018 : TextConst 'ENU=Document No.';"}
- {"data_type": "TextConst 'ENU=Cust. / Vendor No'", "line": 305, "name": "CorVNocpt", "nav_id": 1019, "raw": "CorVNocpt@1019 : TextConst 'ENU=Cust. / Vendor No';"}
- {"data_type": "TextConst 'ENU=Cust. / Vendor Name'", "line": 306, "name": "CorVNamecpt", "nav_id": 1020, "raw": "CorVNamecpt@1020 : TextConst 'ENU=Cust. / Vendor Name';"}
- {"data_type": "TextConst 'ENU=Description'", "line": 307, "name": "Descriptioncpt", "nav_id": 1021, "raw": "Descriptioncpt@1021 : TextConst 'ENU=Description';"}
- {"data_type": "TextConst 'ENU=Dept. Code'", "line": 308, "name": "DepartmentCodecpt", "nav_id": 1022, "raw": "DepartmentCodecpt@1022 : TextConst 'ENU=Dept. Code';"}
- {"data_type": "TextConst 'ENU=Area Code'", "line": 309, "name": "AreaCodecpt", "nav_id": 1023, "raw": "AreaCodecpt@1023 : TextConst 'ENU=Area Code';"}
- {"data_type": "TextConst 'ENU=Net Change'", "line": 310, "name": "NetChangecpt", "nav_id": 1024, "raw": "NetChangecpt@1024 : TextConst 'ENU=Net Change';"}
- {"data_type": "TextConst 'ENU=Debit'", "line": 311, "name": "Debitcpt", "nav_id": 1025, "raw": "Debitcpt@1025 : TextConst 'ENU=Debit';"}
- {"data_type": "TextConst 'ENU=Credit'", "line": 312, "name": "Creditcpt", "nav_id": 1026, "raw": "Creditcpt@1026 : TextConst 'ENU=Credit';"}
- {"data_type": "TextConst 'ENU=Balance'", "line": 313, "name": "Balancecpt", "nav_id": 1027, "raw": "Balancecpt@1027 : TextConst 'ENU=Balance';"}
- {"data_type": "TextConst 'ENU=Entry No.'", "line": 314, "name": "EntryNocpt", "nav_id": 1028, "raw": "EntryNocpt@1028 : TextConst 'ENU=Entry No.';"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [297], "evidence_kind": ["variable_declaration"], "object_id": 18, "object_type": "Table"}
- {"confidence": "static", "evidence": [293], "evidence_kind": ["variable_declaration"], "object_id": 21, "object_type": "Table"}
- {"confidence": "static", "evidence": [298], "evidence_kind": ["variable_declaration"], "object_id": 23, "object_type": "Table"}
- {"confidence": "static", "evidence": [294], "evidence_kind": ["variable_declaration"], "object_id": 25, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.

