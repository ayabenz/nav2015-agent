# NAV Object Structure Inventory: Report 50073

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50073.txt
- Evidence class: structural_source_evidence
- Object name: SGM Project to Excel

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 16 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 6 |
| Variable Count | 22 |
| Procedure Count | 0 |
| Dependency Count | 5 |
| Section Count | 4 |

## Properties

- OnPreReport: {'value': 'BEGIN', 'line': 12}
- UNTIL SIH.NEXT: {'value': '0', 'line': 45}
- OnPostReport: {'value': 'BEGIN', 'line': 57}
- DataItemTable: {'value': 'Table113', 'line': 224}
- DataItemTableView: {'value': 'SORTING(Order No.)', 'line': 68}
- WHERE(EU 3-Party Trade: {'value': 'FILTER(Yes))', 'line': 70}
- OnPreDataItem: {'value': 'BEGIN', 'line': 71}
- OnAfterGetRecord: {'value': 'BEGIN', 'line': 225}
- IF showdetail: {'value': 'TRUE THEN', 'line': 227}
- IF SIL.Type: {'value': 'SIL.Type::Resource THEN BEGIN', 'line': 189}
- UNTIL SIL.NEXT: {'value': '0;      //', 'line': 193}
- END ELSE  // if prevvalue: {'value': "'' or orderno still same", 'line': 147}
- OnPostDataItem: {'value': 'BEGIN', 'line': 201}
- ReqFilterFields: {'value': 'Posting Date,No.,Order No. }', 'line': 215}
- SourceExpr: {'value': '"Sales Invoice Line".Quantity }', 'line': 297}
- DataItemLink: {'value': 'Document No.=FIELD(No.) }', 'line': 264}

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
- {"line": 57, "name": "OnPostReport", "raw": "OnPostReport=BEGIN", "section": "PROPERTIES"}
- {"line": 71, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 79, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 201, "name": "OnPostDataItem", "raw": "OnPostDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 225, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "Record 203", "line": 323, "name": "RLE", "nav_id": 1000, "raw": "RLE@1000 : Record 203;"}
- {"data_type": "Record 5802", "line": 324, "name": "VE", "nav_id": 1001, "raw": "VE@1001 : Record 5802;"}
- {"data_type": "Decimal", "line": 325, "name": "TotalModal", "nav_id": 1002, "raw": "TotalModal@1002 : Decimal;"}
- {"data_type": "Record 113", "line": 326, "name": "SIL", "nav_id": 1003, "raw": "SIL@1003 : Record 113;"}
- {"data_type": "Decimal", "line": 327, "name": "TotalCost", "nav_id": 1004, "raw": "TotalCost@1004 : Decimal;"}
- {"data_type": "Decimal", "line": 328, "name": "TotalSales", "nav_id": 1005, "raw": "TotalSales@1005 : Decimal;"}
- {"data_type": "Text", "line": 329, "name": "SIHFilter", "nav_id": 1006, "raw": "SIHFilter@1006 : Text;"}
- {"data_type": "Text", "line": 330, "name": "SILFilter", "nav_id": 1007, "raw": "SILFilter@1007 : Text;"}
- {"data_type": "Boolean", "line": 331, "name": "showdetail", "nav_id": 1008, "raw": "showdetail@1008 : Boolean;"}
- {"data_type": "TEMPORARY Record 370", "line": 332, "name": "ExcelBuffer", "nav_id": 1009, "raw": "ExcelBuffer@1009 : TEMPORARY Record 370;"}
- {"data_type": "Record 112", "line": 333, "name": "SIH", "nav_id": 1010, "raw": "SIH@1010 : Record 112;"}
- {"data_type": "Integer", "line": 334, "name": "counter", "nav_id": 1012, "raw": "counter@1012 : Integer;"}
- {"data_type": "Text", "line": 335, "name": "prevValue", "nav_id": 1013, "raw": "prevValue@1013 : Text;"}
- {"data_type": "Decimal", "line": 336, "name": "TotalCostbyCOS", "nav_id": 1011, "raw": "TotalCostbyCOS@1011 : Decimal;"}
- {"data_type": "Decimal", "line": 337, "name": "TotalSalesbyCOS", "nav_id": 1014, "raw": "TotalSalesbyCOS@1014 : Decimal;"}
- {"data_type": "Decimal", "line": 338, "name": "GrandtotalCost", "nav_id": 1015, "raw": "GrandtotalCost@1015 : Decimal;"}
- {"data_type": "Decimal", "line": 339, "name": "GrandTotalSales", "nav_id": 1016, "raw": "GrandTotalSales@1016 : Decimal;"}
- {"data_type": "Text", "line": 340, "name": "ProjectNamebyCOS", "nav_id": 1017, "raw": "ProjectNamebyCOS@1017 : Text;"}
- {"data_type": "Text", "line": 341, "name": "type", "nav_id": 1018, "raw": "type@1018 : Text;"}
- {"data_type": "Text", "line": 342, "name": "no", "nav_id": 1019, "raw": "no@1019 : Text;"}
- {"data_type": "Text", "line": 343, "name": "Desc", "nav_id": 1020, "raw": "Desc@1020 : Text;"}
- {"data_type": "Record 112", "line": 344, "name": "xRecSIH", "nav_id": 1021, "raw": "xRecSIH@1021 : Record 112;"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [333, 344], "evidence_kind": ["variable_declaration"], "object_id": 112, "object_type": "Table"}
- {"confidence": "static", "evidence": [326], "evidence_kind": ["variable_declaration"], "object_id": 113, "object_type": "Table"}
- {"confidence": "static", "evidence": [323], "evidence_kind": ["variable_declaration"], "object_id": 203, "object_type": "Table"}
- {"confidence": "static", "evidence": [332], "evidence_kind": ["variable_declaration"], "object_id": 370, "object_type": "Table"}
- {"confidence": "static", "evidence": [324], "evidence_kind": ["variable_declaration"], "object_id": 5802, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.

