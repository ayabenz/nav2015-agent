# NAV Object Structure Inventory: Report 320

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: AllObjects.txt
- Evidence class: structural_source_evidence
- Object name: Vendor Item Catalog

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 12 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 3 |
| Variable Count | 14 |
| Procedure Count | 0 |
| Dependency Count | 3 |
| Section Count | 4 |

## Properties

- CaptionML: {'value': 'ENU=Vendor Item Catalog', 'line': 12}
- OnPreReport: {'value': 'BEGIN', 'line': 13}
- DataItemTable: {'value': 'Table7012', 'line': 74}
- DataItemTableView: {'value': 'SORTING(Vendor No.)', 'line': 75}
- PrintOnlyIfDetail: {'value': 'Yes', 'line': 23}
- OnAfterGetRecord: {'value': 'BEGIN', 'line': 76}
- ReqFilterFields: {'value': 'No. }', 'line': 31}
- SourceExpr: {'value': 'ItemVend."Vendor Item No." }', 'line': 112}
- IncludeCaption: {'value': 'No', 'line': 111}
- DataItemLink: {'value': 'Vendor No.=FIELD(No.) }', 'line': 84}
- AutoFormatType: {'value': '2', 'line': 100}
- AutoFormatExpr: {'value': '"Currency Code" }', 'line': 101}

## Fields

- None extracted

## Keys

- None extracted

## Controls

- None extracted

## Actions

- None extracted

## Trigger declarations

- {"line": 13, "name": "OnPreReport", "raw": "OnPreReport=BEGIN", "section": "PROPERTIES"}
- {"line": 24, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 76, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "TextConst 'ENU=Prices Include VAT'", "line": 130, "name": "Text000", "nav_id": 1000, "raw": "Text000@1000 : TextConst 'ENU=Prices Include VAT';"}
- {"data_type": "TextConst 'ENU=Prices Exclude VAT'", "line": 131, "name": "Text001", "nav_id": 1001, "raw": "Text001@1001 : TextConst 'ENU=Prices Exclude VAT';"}
- {"data_type": "Record 27", "line": 132, "name": "Item", "nav_id": 1002, "raw": "Item@1002 : Record 27;"}
- {"data_type": "Text", "line": 133, "name": "VendFilter", "nav_id": 1003, "raw": "VendFilter@1003 : Text;"}
- {"data_type": "Text[30]", "line": 134, "name": "PricesInclVATText", "nav_id": 1004, "raw": "PricesInclVATText@1004 : Text[30];"}
- {"data_type": "Record 99", "line": 135, "name": "ItemVend", "nav_id": 1005, "raw": "ItemVend@1005 : Record 99;"}
- {"data_type": "TextConst 'ENU=Vendor Item Catalog'", "line": 136, "name": "VendorItemCatalogCaptionLbl", "nav_id": 4390, "raw": "VendorItemCatalogCaptionLbl@4390 : TextConst 'ENU=Vendor Item Catalog';"}
- {"data_type": "TextConst 'ENU=Page'", "line": 137, "name": "CurrReportPageNoCaptionLbl", "nav_id": 2595, "raw": "CurrReportPageNoCaptionLbl@2595 : TextConst 'ENU=Page';"}
- {"data_type": "TextConst 'ENU=Description'", "line": 138, "name": "ItemDescriptionCaptionLbl", "nav_id": 5694, "raw": "ItemDescriptionCaptionLbl@5694 : TextConst 'ENU=Description';"}
- {"data_type": "TextConst 'ENU=Starting Date'", "line": 139, "name": "PurchPriceStartDateCaptionLbl", "nav_id": 6377, "raw": "PurchPriceStartDateCaptionLbl@6377 : TextConst 'ENU=Starting Date';"}
- {"data_type": "TextConst 'ENU=Lead Time Calculation'", "line": 140, "name": "ItemVendLeadTimeCalcCaptnLbl", "nav_id": 9617, "raw": "ItemVendLeadTimeCalcCaptnLbl@9617 : TextConst 'ENU=Lead Time Calculation';"}
- {"data_type": "TextConst 'ENU=Vendor Item No.'", "line": 141, "name": "ItemVendorItemNoCaptionLbl", "nav_id": 8647, "raw": "ItemVendorItemNoCaptionLbl@8647 : TextConst 'ENU=Vendor Item No.';"}
- {"data_type": "Record 17", "line": 142, "name": "GLEntries", "nav_id": 1006, "raw": "GLEntries@1006 : Record 17;"}
- {"data_type": "Record 17", "line": 143, "name": "GLEntries2", "nav_id": 1007, "raw": "GLEntries2@1007 : Record 17;"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [142, 143], "evidence_kind": ["variable_declaration"], "object_id": 17, "object_type": "Table"}
- {"confidence": "static", "evidence": [132], "evidence_kind": ["variable_declaration"], "object_id": 27, "object_type": "Table"}
- {"confidence": "static", "evidence": [135], "evidence_kind": ["variable_declaration"], "object_id": 99, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.

