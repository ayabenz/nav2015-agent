# NAV Object Structure Inventory: Report 50340

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50340.txt
- Evidence class: structural_source_evidence
- Object name: Invoice w/ DO status List

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 8 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 2 |
| Variable Count | 6 |
| Procedure Count | 0 |
| Dependency Count | 2 |
| Section Count | 4 |

## Properties

- OnPreReport: {'value': 'BEGIN', 'line': 12}
- DataItemTable: {'value': 'Table44', 'line': 86}
- DataItemTableView: {'value': 'SORTING(Document Type,No.,Document Line No.,Line No.)', 'line': 87}
- OnAfterGetRecord: {'value': 'BEGIN', 'line': 23}
- IF InvoiceNote: {'value': "'' THEN", 'line': 36}
- ReqFilterFields: {'value': 'Responsibility Center,No. Printed,Delivery Status,Completely Feedback,Shipment Location Code,Shipment No.,Salesperson Code }', 'line': 41}
- SourceExpr: {'value': '"Sales Comment Line".Comment }', 'line': 91}
- DataItemLink: {'value': 'No.=FIELD(Shipment No.) }', 'line': 88}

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
- {"line": 23, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "Integer", "line": 109, "name": "LastFieldNo", "nav_id": 1005, "raw": "LastFieldNo@1005 : Integer;"}
- {"data_type": "Boolean", "line": 110, "name": "FooterPrinted", "nav_id": 1004, "raw": "FooterPrinted@1004 : Boolean;"}
- {"data_type": "Text[1024]", "line": 111, "name": "Filter", "nav_id": 1003, "raw": "Filter@1003 : Text[1024];"}
- {"data_type": "Record 112", "line": 112, "name": "SalesInvoiceHeader", "nav_id": 1002, "raw": "SalesInvoiceHeader@1002 : Record 112;"}
- {"data_type": "Text[150]", "line": 113, "name": "InvoiceNote", "nav_id": 1001, "raw": "InvoiceNote@1001 : Text[150];"}
- {"data_type": "Record 18", "line": 114, "name": "Customer", "nav_id": 1000, "raw": "Customer@1000 : Record 18;"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [114], "evidence_kind": ["variable_declaration"], "object_id": 18, "object_type": "Table"}
- {"confidence": "static", "evidence": [112], "evidence_kind": ["variable_declaration"], "object_id": 112, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.

