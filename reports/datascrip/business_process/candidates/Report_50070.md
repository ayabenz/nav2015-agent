# NAV Object Structure Inventory: Report 50070

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50070.txt
- Evidence class: structural_source_evidence
- Object name: Report Item Jurnal-2

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 12 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 2 |
| Variable Count | 22 |
| Procedure Count | 0 |
| Dependency Count | 1 |
| Section Count | 4 |

## Properties

- OnPreReport: {'value': 'BEGIN', 'line': 12}
- DataItemTable: {'value': 'Table5802', 'line': 26}
- ReqFilterFields: {'value': 'Posting Date,Global Dimension 1 Code,Gen. Bus. Posting Group,Location Code', 'line': 48}
- DataItemTableView: {'value': 'SORTING(Item No.,Posting Date,Item Ledger Entry Type,Entry Type,Variance Type,Item Charge No.,Location Code,Variant Code)', 'line': 27}
- OnPreDataItem: {'value': 'BEGIN', 'line': 28}
- UNTIL CommentLine.NEXT: {'value': '0', 'line': 45}
- DataItemLink: {'value': 'Item No.=FIELD(No.),', 'line': 49}
- Variant Code: {'value': 'FIELD(Variant Filter),', 'line': 50}
- Location Code: {'value': 'FIELD(Location Filter),', 'line': 51}
- Global Dimension 1 Code: {'value': 'FIELD(Global Dimension 1 Filter),', 'line': 52}
- Global Dimension 2 Code: {'value': 'FIELD(Global Dimension 2 Filter) }', 'line': 53}
- SourceExpr: {'value': 'CommentDescription }', 'line': 116}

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

## Variables

- {"data_type": "Record 97", "line": 134, "name": "CommentLine", "nav_id": 1011, "raw": "CommentLine@1011 : Record 97;"}
- {"data_type": "Text[200]", "line": 135, "name": "RangeFilter", "nav_id": 1010, "raw": "RangeFilter@1010 : Text[200];"}
- {"data_type": "Text[200]", "line": 136, "name": "ItemFilter", "nav_id": 1009, "raw": "ItemFilter@1009 : Text[200];"}
- {"data_type": "Text[200]", "line": 137, "name": "ValueEntryFilter", "nav_id": 1008, "raw": "ValueEntryFilter@1008 : Text[200];"}
- {"data_type": "Text[30]", "line": 138, "name": "RangePostingDate", "nav_id": 1007, "raw": "RangePostingDate@1007 : Text[30];"}
- {"data_type": "Text[30]", "line": 139, "name": "RangeDepartementCode", "nav_id": 1006, "raw": "RangeDepartementCode@1006 : Text[30];"}
- {"data_type": "Text[50]", "line": 140, "name": "RangeGenBusPostingGroup", "nav_id": 1005, "raw": "RangeGenBusPostingGroup@1005 : Text[50];"}
- {"data_type": "Text[50]", "line": 141, "name": "StockDescription", "nav_id": 1004, "raw": "StockDescription@1004 : Text[50];"}
- {"data_type": "Text[1024]", "line": 142, "name": "CommentDescription", "nav_id": 1003, "raw": "CommentDescription@1003 : Text[1024];"}
- {"data_type": "Decimal", "line": 143, "name": "TotalAmount", "nav_id": 1002, "raw": "TotalAmount@1002 : Decimal;"}
- {"data_type": "Decimal", "line": 144, "name": "Amount", "nav_id": 1001, "raw": "Amount@1001 : Decimal;"}
- {"data_type": "Integer", "line": 145, "name": "TotalQty", "nav_id": 1000, "raw": "TotalQty@1000 : Integer;"}
- {"data_type": "TextConst 'ENU=Report Item Jurnal'", "line": 146, "name": "JudulRPT", "nav_id": 1012, "raw": "JudulRPT@1012 : TextConst 'ENU=Report Item Jurnal';"}
- {"data_type": "TextConst 'ENU=Posting Date'", "line": 147, "name": "PostingDatecpt", "nav_id": 1013, "raw": "PostingDatecpt@1013 : TextConst 'ENU=Posting Date';"}
- {"data_type": "TextConst 'ENU=Document No.'", "line": 148, "name": "DocumentNocpt", "nav_id": 1014, "raw": "DocumentNocpt@1014 : TextConst 'ENU=Document No.';"}
- {"data_type": "TextConst 'ENU=Stock Code'", "line": 149, "name": "StockCodecpt", "nav_id": 1015, "raw": "StockCodecpt@1015 : TextConst 'ENU=Stock Code';"}
- {"data_type": "TextConst 'ENU=Stock Description'", "line": 150, "name": "StockDescriptioncpt", "nav_id": 1016, "raw": "StockDescriptioncpt@1016 : TextConst 'ENU=Stock Description';"}
- {"data_type": "TextConst 'ENU=Departement'", "line": 151, "name": "Departementcpt", "nav_id": 1017, "raw": "Departementcpt@1017 : TextConst 'ENU=Departement';"}
- {"data_type": "TextConst 'ENU=Quantity'", "line": 152, "name": "Quantitycpt", "nav_id": 1018, "raw": "Quantitycpt@1018 : TextConst 'ENU=Quantity';"}
- {"data_type": "TextConst 'ENU=Amount'", "line": 153, "name": "Amountcpt", "nav_id": 1019, "raw": "Amountcpt@1019 : TextConst 'ENU=Amount';"}
- {"data_type": "TextConst 'ENU=Description'", "line": 154, "name": "Descriptioncpt", "nav_id": 1020, "raw": "Descriptioncpt@1020 : TextConst 'ENU=Description';"}
- {"data_type": "TextConst 'ENU=Total'", "line": 155, "name": "Totalcpt", "nav_id": 1021, "raw": "Totalcpt@1021 : TextConst 'ENU=Total';"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [134], "evidence_kind": ["variable_declaration"], "object_id": 97, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.

