# NAV Object Structure Inventory: Report 50275

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50275.txt
- Evidence class: structural_source_evidence
- Object name: Report check Blocked COS

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 11 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 2 |
| Variable Count | 19 |
| Procedure Count | 0 |
| Dependency Count | 3 |
| Section Count | 4 |

## Properties

- OnPreReport: {'value': 'BEGIN', 'line': 12}
- DataItemTable: {'value': 'Table36', 'line': 26}
- DataItemTableView: {'value': 'SORTING(Sell-to Customer No.,Last Shipping No.)', 'line': 27}
- ReqFilterFields: {'value': 'Posting Date,Shortcut Dimension 1 Code,Shortcut Dimension 2 Code', 'line': 50}
- WHERE(Document Type: {'value': 'FILTER(Order),', 'line': 29}
- Status: {'value': 'FILTER(Open),', 'line': 30}
- Exc Block Cos: {'value': 'FILTER(No),', 'line': 31}
- Last Shipping No.: {'value': "FILTER(<>''))", 'line': 32}
- OnAfterGetRecord: {'value': 'BEGIN', 'line': 33}
- DataItemLink: {'value': 'Salesperson Code=FIELD(Code) }', 'line': 51}
- SourceExpr: {'value': 'COMPANYNAME }', 'line': 120}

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
- {"line": 33, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "Text[100]", "line": 138, "name": "Vdimval", "nav_id": 1007, "raw": "Vdimval@1007 : Text[100];"}
- {"data_type": "Text[100]", "line": 139, "name": "Vsalhead", "nav_id": 1006, "raw": "Vsalhead@1006 : Text[100];"}
- {"data_type": "Record 110", "line": 140, "name": "Vsalshiph", "nav_id": 1005, "raw": "Vsalshiph@1005 : Record 110;"}
- {"data_type": "Date", "line": 141, "name": "Dopostingdate", "nav_id": 1004, "raw": "Dopostingdate@1004 : Date;"}
- {"data_type": "Text[100]", "line": 142, "name": "salespurcase", "nav_id": 1003, "raw": "salespurcase@1003 : Text[100];"}
- {"data_type": "Record 290", "line": 143, "name": "vatamountline", "nav_id": 1002, "raw": "vatamountline@1002 : Record 290;"}
- {"data_type": "Decimal", "line": 144, "name": "lineamount", "nav_id": 1001, "raw": "lineamount@1001 : Decimal;"}
- {"data_type": "Record 37", "line": 145, "name": "salesline", "nav_id": 1000, "raw": "salesline@1000 : Record 37;"}
- {"data_type": "TextConst 'ENU=Report Check Blocked COS'", "line": 146, "name": "Judulrpt", "nav_id": 1008, "raw": "Judulrpt@1008 : TextConst 'ENU=Report Check Blocked COS';"}
- {"data_type": "TextConst 'ENU=Sales Person Code'", "line": 147, "name": "SalesPersonCodecpt", "nav_id": 1009, "raw": "SalesPersonCodecpt@1009 : TextConst 'ENU=Sales Person Code';"}
- {"data_type": "TextConst 'ENU=Sales Name'", "line": 148, "name": "SalesNamecpt", "nav_id": 1010, "raw": "SalesNamecpt@1010 : TextConst 'ENU=Sales Name';"}
- {"data_type": "TextConst 'ENU=Blocking Status'", "line": 149, "name": "BlockingStatuscpt", "nav_id": 1011, "raw": "BlockingStatuscpt@1011 : TextConst 'ENU=Blocking Status';"}
- {"data_type": "TextConst 'ENU=SO No.'", "line": 150, "name": "SONocpt", "nav_id": 1012, "raw": "SONocpt@1012 : TextConst 'ENU=SO No.';"}
- {"data_type": "TextConst 'ENU=Sell-to Customer No.'", "line": 151, "name": "SelltoCustomerNocpt", "nav_id": 1013, "raw": "SelltoCustomerNocpt@1013 : TextConst 'ENU=Sell-to Customer No.';"}
- {"data_type": "TextConst 'ENU=Sell-to Customer Name'", "line": 152, "name": "SelltoCustomerNamecpt", "nav_id": 1014, "raw": "SelltoCustomerNamecpt@1014 : TextConst 'ENU=Sell-to Customer Name';"}
- {"data_type": "TextConst 'ENU=DO No.'", "line": 153, "name": "DONocpt", "nav_id": 1015, "raw": "DONocpt@1015 : TextConst 'ENU=DO No.';"}
- {"data_type": "TextConst 'ENU=DO Posting Date'", "line": 154, "name": "DOPostingDatecpt", "nav_id": 1016, "raw": "DOPostingDatecpt@1016 : TextConst 'ENU=DO Posting Date';"}
- {"data_type": "TextConst 'ENU=Status'", "line": 155, "name": "Statuscpt", "nav_id": 1017, "raw": "Statuscpt@1017 : TextConst 'ENU=Status';"}
- {"data_type": "TextConst 'ENU=Amount Exl VAT'", "line": 156, "name": "AmountExlVATcpt", "nav_id": 1018, "raw": "AmountExlVATcpt@1018 : TextConst 'ENU=Amount Exl VAT';"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [145], "evidence_kind": ["variable_declaration"], "object_id": 37, "object_type": "Table"}
- {"confidence": "static", "evidence": [140], "evidence_kind": ["variable_declaration"], "object_id": 110, "object_type": "Table"}
- {"confidence": "static", "evidence": [143], "evidence_kind": ["variable_declaration"], "object_id": 290, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.

