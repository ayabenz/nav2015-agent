# NAV Object Structure Inventory: Report 50171

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50171.txt
- Evidence class: structural_source_evidence
- Object name: Report DO Luar Kota(asuransi)

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 9 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 7 |
| Variable Count | 28 |
| Procedure Count | 0 |
| Dependency Count | 3 |
| Section Count | 4 |

## Properties

- OnPostReport: {'value': 'BEGIN', 'line': 12}
- DataItemTable: {'value': 'Table2000000026', 'line': 90}
- DataItemTableView: {'value': 'SORTING(Number)', 'line': 91}
- OnPreDataItem: {'value': 'BEGIN', 'line': 55}
- OnAfterGetRecord: {'value': 'BEGIN', 'line': 59}
- ReqFilterFields: {'value': 'Transfer Order No.,Shipment Date }', 'line': 50}
- DataItemLink: {'value': 'Document No.=FIELD(No.) }', 'line': 69}
- WHERE(Number: {'value': 'CONST(1))', 'line': 92}
- OnPostDataItem: {'value': 'BEGIN', 'line': 93}

## Fields

- None extracted

## Keys

- None extracted

## Controls

- None extracted

## Actions

- None extracted

## Trigger declarations

- {"line": 12, "name": "OnPostReport", "raw": "OnPostReport=BEGIN", "section": "PROPERTIES"}
- {"line": 22, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 38, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 55, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 59, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 75, "name": "OnPostDataItem", "raw": "OnPostDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 93, "name": "OnPostDataItem", "raw": "OnPostDataItem=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "',Januari,Februari,Maret,April,Mei,Juni,Juli,Agustus,September,Oktober,Novembar,Desember'", "line": 130, "name": "ListMonth", "nav_id": 1033, "raw": "ListMonth@1033 : ',Januari,Februari,Maret,April,Mei,Juni,Juli,Agustus,September,Oktober,Novembar,Desember';"}
- {"data_type": "Integer", "line": 131, "name": "Year", "nav_id": 1032, "raw": "Year@1032 : Integer;"}
- {"data_type": "Codeunit 5804", "line": 132, "name": "ItemCostMgt", "nav_id": 1031, "raw": "ItemCostMgt@1031 : Codeunit 5804;"}
- {"data_type": "Decimal", "line": 133, "name": "AverageCostLCY", "nav_id": 1030, "raw": "AverageCostLCY@1030 : Decimal;"}
- {"data_type": "Record 27", "line": 134, "name": "ItemRec", "nav_id": 1029, "raw": "ItemRec@1029 : Record 27;"}
- {"data_type": "Decimal", "line": 135, "name": "AverageCostACY", "nav_id": 1028, "raw": "AverageCostACY@1028 : Decimal;"}
- {"data_type": "Decimal", "line": 136, "name": "Amount", "nav_id": 1019, "raw": "Amount@1019 : Decimal;"}
- {"data_type": "Decimal", "line": 137, "name": "SubTotal", "nav_id": 1018, "raw": "SubTotal@1018 : Decimal;"}
- {"data_type": "Decimal", "line": 138, "name": "GrandTotal", "nav_id": 1017, "raw": "GrandTotal@1017 : Decimal;"}
- {"data_type": "Code[20]", "line": 139, "name": "DONo", "nav_id": 1016, "raw": "DONo@1016 : Code[20];"}
- {"data_type": "Date", "line": 140, "name": "TglKirim", "nav_id": 1015, "raw": "TglKirim@1015 : Date;"}
- {"data_type": "Text[100]", "line": 141, "name": "CustName", "nav_id": 1014, "raw": "CustName@1014 : Text[100];"}
- {"data_type": "Text[100]", "line": 142, "name": "CustAddress", "nav_id": 1013, "raw": "CustAddress@1013 : Text[100];"}
- {"data_type": "Decimal", "line": 143, "name": "AmountTW", "nav_id": 1012, "raw": "AmountTW@1012 : Decimal;"}
- {"data_type": "Decimal", "line": 144, "name": "SubTotalTW", "nav_id": 1011, "raw": "SubTotalTW@1011 : Decimal;"}
- {"data_type": "Decimal", "line": 145, "name": "GrandTotalTW", "nav_id": 1010, "raw": "GrandTotalTW@1010 : Decimal;"}
- {"data_type": "Code[20]", "line": 146, "name": "DONoTW", "nav_id": 1009, "raw": "DONoTW@1009 : Code[20];"}
- {"data_type": "Date", "line": 147, "name": "TglKirimTW", "nav_id": 1008, "raw": "TglKirimTW@1008 : Date;"}
- {"data_type": "Text[200]", "line": 148, "name": "CustNameTW", "nav_id": 1007, "raw": "CustNameTW@1007 : Text[200];"}
- {"data_type": "Text[200]", "line": 149, "name": "CustAddressTW", "nav_id": 1006, "raw": "CustAddressTW@1006 : Text[200];"}
- {"data_type": "Decimal", "line": 150, "name": "MarkUp", "nav_id": 1005, "raw": "MarkUp@1005 : Decimal;"}
- {"data_type": "Decimal", "line": 151, "name": "MarkUpValue", "nav_id": 1004, "raw": "MarkUpValue@1004 : Decimal;"}
- {"data_type": "Decimal", "line": 152, "name": "MarkUpTotal", "nav_id": 1003, "raw": "MarkUpTotal@1003 : Decimal;"}
- {"data_type": "Decimal", "line": 153, "name": "MarkUpPlusAmount", "nav_id": 1002, "raw": "MarkUpPlusAmount@1002 : Decimal;"}
- {"data_type": "Text[200]", "line": 154, "name": "CustAddressTW2", "nav_id": 1001, "raw": "CustAddressTW2@1001 : Text[200];"}
- {"data_type": "Text[200]", "line": 155, "name": "CustAddressTW3", "nav_id": 1000, "raw": "CustAddressTW3@1000 : Text[200];"}
- {"data_type": "TEMPORARY Record 370", "line": 156, "name": "ExcelBuffer", "nav_id": 1020, "raw": "ExcelBuffer@1020 : TEMPORARY Record 370;"}
- {"data_type": "Code[30]", "line": 157, "name": "TransNo", "nav_id": 1021, "raw": "TransNo@1021 : Code[30];"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [132], "evidence_kind": ["variable_declaration"], "object_id": 5804, "object_type": "Codeunit"}
- {"confidence": "static", "evidence": [134], "evidence_kind": ["variable_declaration"], "object_id": 27, "object_type": "Table"}
- {"confidence": "static", "evidence": [156], "evidence_kind": ["variable_declaration"], "object_id": 370, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.

