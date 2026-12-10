# NAV Object Structure Inventory: Report 50283

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50283.txt
- Evidence class: structural_source_evidence
- Object name: Invoice -  DO status w/ amount

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 8 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 1 |
| Variable Count | 6 |
| Procedure Count | 0 |
| Dependency Count | 3 |
| Section Count | 4 |

## Properties

- DataItemTable: {'value': 'Table97', 'line': 93}
- DataItemTableView: {'value': 'SORTING(Table Name,No.,Line No.)', 'line': 94}
- OnAfterGetRecord: {'value': 'BEGIN', 'line': 19}
- IF InvoiceNote: {'value': "'' THEN", 'line': 32}
- ReqFilterFields: {'value': 'Responsibility Center,No. Printed,Delivery Status,Completely Feedback,Shipment Location Code,Shipment No. }', 'line': 45}
- SourceExpr: {'value': '"Comment Line".Comment }', 'line': 100}
- WHERE(Table Name: {'value': 'CONST(110))', 'line': 96}
- DataItemLink: {'value': 'No.=FIELD(Shipment No.) }', 'line': 97}

## Fields

- None extracted

## Keys

- None extracted

## Controls

- None extracted

## Actions

- None extracted

## Trigger declarations

- {"line": 19, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "Text[150]", "line": 118, "name": "InvoiceNote", "nav_id": 1001, "raw": "InvoiceNote@1001 : Text[150];"}
- {"data_type": "Decimal", "line": 119, "name": "Amount", "nav_id": 1000, "raw": "Amount@1000 : Decimal;"}
- {"data_type": "Decimal", "line": 120, "name": "totalAmount", "nav_id": 1005, "raw": "totalAmount@1005 : Decimal;"}
- {"data_type": "Record 112", "line": 121, "name": "SalesInvoiceHeader", "nav_id": 1004, "raw": "SalesInvoiceHeader@1004 : Record 112;"}
- {"data_type": "Record 18", "line": 122, "name": "Customer", "nav_id": 1003, "raw": "Customer@1003 : Record 18;"}
- {"data_type": "Record 379", "line": 123, "name": "DetailedCust.Ledg.Entry", "nav_id": 1002, "raw": "\"DetailedCust.Ledg.Entry\"@1002 : Record 379;"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [122], "evidence_kind": ["variable_declaration"], "object_id": 18, "object_type": "Table"}
- {"confidence": "static", "evidence": [121], "evidence_kind": ["variable_declaration"], "object_id": 112, "object_type": "Table"}
- {"confidence": "static", "evidence": [123], "evidence_kind": ["variable_declaration"], "object_id": 379, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.

