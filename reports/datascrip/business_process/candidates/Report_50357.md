# NAV Object Structure Inventory: Report 50357

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50357.txt
- Evidence class: structural_source_evidence
- Object name: Proforma Invoice Belum Lunas

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 8 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 1 |
| Variable Count | 4 |
| Procedure Count | 0 |
| Dependency Count | 0 |
| Section Count | 4 |

## Properties

- DataItemTable: {'value': 'Table44', 'line': 70}
- OnPreDataItem: {'value': 'BEGIN', 'line': 17}
- ReqFilterFields: {'value': 'No.,Search Name,Blocked }', 'line': 21}
- SourceExpr: {'value': '"Sales Comment Line".Comment }', 'line': 83}
- DataItemTableView: {'value': 'SORTING(Document Type,No.,Line No.)', 'line': 71}
- WHERE(Flag Pembayaran: {'value': 'CONST(No))', 'line': 51}
- DataItemLink: {'value': 'No.=FIELD(No.) }', 'line': 74}
- WHERE(Document Type: {'value': 'CONST(Proforma Sales Invoice))', 'line': 73}

## Fields

- None extracted

## Keys

- None extracted

## Controls

- None extracted

## Actions

- None extracted

## Trigger declarations

- {"line": 17, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "Date", "line": 122, "name": "EndingDate", "nav_id": 1000, "raw": "EndingDate@1000 : Date;"}
- {"data_type": "Boolean", "line": 123, "name": "ShowAmountLCY", "nav_id": 1001, "raw": "ShowAmountLCY@1001 : Boolean;"}
- {"data_type": "Boolean", "line": 124, "name": "NewPagePerCustomer", "nav_id": 1002, "raw": "NewPagePerCustomer@1002 : Boolean;"}
- {"data_type": "Text[200]", "line": 125, "name": "CustomerFilter", "nav_id": 1003, "raw": "CustomerFilter@1003 : Text[200];"}

## Procedures

- None extracted

## Object dependencies

- None extracted

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.

