# NAV Object Structure Inventory: Report 50123

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50123.txt
- Evidence class: structural_source_evidence
- Object name: Stock Avail. Bin Content Detai

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 10 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 2 |
| Variable Count | 15 |
| Procedure Count | 0 |
| Dependency Count | 5 |
| Section Count | 4 |

## Properties

- DataItemTable: {'value': 'Table7312', 'line': 74}
- DataItemTableView: {'value': 'SORTING(Item No.,Location Code,Variant Code,Bin Type Code,Unit of Measure Code,Lot No.,Serial No.,Dedicated)', 'line': 75}
- OnAfterGetRecord: {'value': 'BEGIN', 'line': 77}
- ReqFilterFields: {'value': 'Location Code,Item No.,Bin Code,Zone Code }', 'line': 29}
- SourceExpr: {'value': '"Warehouse Entry".Quantity }', 'line': 158}
- WHERE(Quantity: {'value': 'FILTER(>0))', 'line': 76}
- DataItemLink: {'value': 'Location Code=FIELD(Location Code),', 'line': 128}
- Bin Code: {'value': 'FIELD(Bin Code),', 'line': 129}
- Item No.: {'value': 'FIELD(Item No.),', 'line': 130}
- Variant Code: {'value': 'FIELD(Variant Code) }', 'line': 131}

## Fields

- None extracted

## Keys

- None extracted

## Controls

- None extracted

## Actions

- None extracted

## Trigger declarations

- {"line": 18, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 77, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "Decimal", "line": 176, "name": "qty_out", "nav_id": 1000, "raw": "qty_out@1000 : Decimal;"}
- {"data_type": "Decimal", "line": 177, "name": "qty_pick", "nav_id": 1001, "raw": "qty_pick@1001 : Decimal;"}
- {"data_type": "Record 7312", "line": 178, "name": "recWE", "nav_id": 1002, "raw": "recWE@1002 : Record 7312;"}
- {"data_type": "Record 5767", "line": 179, "name": "recWAL", "nav_id": 1003, "raw": "recWAL@1003 : Record 5767;"}
- {"data_type": "Query 50015", "line": 180, "name": "WarehouseEntryOut", "nav_id": 1004, "raw": "WarehouseEntryOut@1004 : Query 50015;"}
- {"data_type": "Query 50016", "line": 181, "name": "WHSPick", "nav_id": 1005, "raw": "WHSPick@1005 : Query 50016;"}
- {"data_type": "Record 27", "line": 182, "name": "recItem", "nav_id": 1006, "raw": "recItem@1006 : Record 27;"}
- {"data_type": "Text[100]", "line": 183, "name": "item_desc", "nav_id": 1007, "raw": "item_desc@1007 : Text[100];"}
- {"data_type": "TextConst 'ENU=Stock Avail. Bin Content Detail'", "line": 184, "name": "Judul_rpt", "nav_id": 1008, "raw": "Judul_rpt@1008 : TextConst 'ENU=Stock Avail. Bin Content Detail';"}
- {"data_type": "Code[20]", "line": 185, "name": "item_cat", "nav_id": 1009, "raw": "item_cat@1009 : Code[20];"}
- {"data_type": "Code[20]", "line": 186, "name": "prod_group", "nav_id": 1010, "raw": "prod_group@1010 : Code[20];"}
- {"data_type": "Code[100]", "line": 187, "name": "item_qty_out", "nav_id": 1011, "raw": "item_qty_out@1011 : Code[100];"}
- {"data_type": "Code[100]", "line": 188, "name": "item_qty_out_first", "nav_id": 1012, "raw": "item_qty_out_first@1012 : Code[100];"}
- {"data_type": "Code[100]", "line": 189, "name": "item_qty_pick", "nav_id": 1014, "raw": "item_qty_pick@1014 : Code[100];"}
- {"data_type": "Code[100]", "line": 190, "name": "item_qty_pick_first", "nav_id": 1013, "raw": "item_qty_pick_first@1013 : Code[100];"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [180], "evidence_kind": ["variable_declaration"], "object_id": 50015, "object_type": "Query"}
- {"confidence": "static", "evidence": [181], "evidence_kind": ["variable_declaration"], "object_id": 50016, "object_type": "Query"}
- {"confidence": "static", "evidence": [182], "evidence_kind": ["variable_declaration"], "object_id": 27, "object_type": "Table"}
- {"confidence": "static", "evidence": [179], "evidence_kind": ["variable_declaration"], "object_id": 5767, "object_type": "Table"}
- {"confidence": "static", "evidence": [178], "evidence_kind": ["variable_declaration"], "object_id": 7312, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.

