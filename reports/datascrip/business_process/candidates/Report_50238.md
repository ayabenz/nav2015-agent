# NAV Object Structure Inventory: Report 50238

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50238.txt
- Evidence class: structural_source_evidence
- Object name: DO Delivery Time

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 10 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 6 |
| Variable Count | 8 |
| Procedure Count | 0 |
| Dependency Count | 0 |
| Section Count | 4 |

## Properties

- OnPreReport: {'value': 'BEGIN', 'line': 12}
- DataItemTable: {'value': 'Table6650', 'line': 130}
- DataItemTableView: {'value': 'SORTING(No.)', 'line': 44}
- WHERE(Number: {'value': 'FILTER(1))', 'line': 24}
- MaxIteration: {'value': '0 }', 'line': 25}
- SourceExpr: {'value': 'DT2TIME("Return Shipment Header"."Truck DateTime") }', 'line': 170}
- WHERE(Shipment No.: {'value': "FILTER(<>''))", 'line': 46}
- OnAfterGetRecord: {'value': 'BEGIN', 'line': 143}
- ReqFilterFields: {'value': 'No.,Posting Date,Truck Status,Shipment No. }', 'line': 54}
- OnPreDataItem: {'value': 'BEGIN', 'line': 131}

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
- {"line": 47, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 85, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 97, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 131, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 143, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "Text[1024]", "line": 188, "name": "AllFilters", "nav_id": 1001, "raw": "AllFilters@1001 : Text[1024];"}
- {"data_type": "Text[30]", "line": 189, "name": "TruckStatus", "nav_id": 1000, "raw": "TruckStatus@1000 : Text[30];"}
- {"data_type": "TextConst 'ENU=DO Delivery Time'", "line": 190, "name": "DODeliveryTimeLbl", "nav_id": 1003, "raw": "DODeliveryTimeLbl@1003 : TextConst 'ENU=DO Delivery Time';"}
- {"data_type": "TextConst 'ENU=Page'", "line": 191, "name": "CurrReport_PAGENOCaptionLbl", "nav_id": 1002, "raw": "CurrReport_PAGENOCaptionLbl@1002 : TextConst 'ENU=Page';"}
- {"data_type": "TextConst 'ENU=Filters'", "line": 192, "name": "FilterLbl", "nav_id": 1004, "raw": "FilterLbl@1004 : TextConst 'ENU=Filters';"}
- {"data_type": "TextConst 'ENU=Source Doc. : Sales Order'", "line": 193, "name": "SourceSalesOrder_Lbl", "nav_id": 1005, "raw": "SourceSalesOrder_Lbl@1005 : TextConst 'ENU=Source Doc. : Sales Order';"}
- {"data_type": "TextConst 'ENU=Source Doc. : Transfer Order'", "line": 194, "name": "SourceTransferOrder_Lbl", "nav_id": 1006, "raw": "SourceTransferOrder_Lbl@1006 : TextConst 'ENU=Source Doc. : Transfer Order';"}
- {"data_type": "TextConst 'ENU=Source Doc. : Purchase Return Order'", "line": 195, "name": "SourcePurchaseReturnOrder_Lbl", "nav_id": 1007, "raw": "SourcePurchaseReturnOrder_Lbl@1007 : TextConst 'ENU=Source Doc. : Purchase Return Order';"}

## Procedures

- None extracted

## Object dependencies

- None extracted

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.

