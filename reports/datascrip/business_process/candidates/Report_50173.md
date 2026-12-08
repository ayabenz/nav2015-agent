# NAV Object Structure Inventory: Report 50173

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50173.txt
- Evidence class: structural_source_evidence
- Object name: Average Days TOP Customer

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 15 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 6 |
| Variable Count | 11 |
| Procedure Count | 0 |
| Dependency Count | 1 |
| Section Count | 4 |

## Properties

- OnPreReport: {'value': 'BEGIN', 'line': 12}
- PreviewMode: {'value': 'PrintLayout', 'line': 17}
- DataItemTable: {'value': 'Table379', 'line': 109}
- DataItemTableView: {'value': 'SORTING(Cust. Ledger Entry No.,Posting Date)', 'line': 110}
- OnPreDataItem: {'value': 'BEGIN', 'line': 57}
- ReqFilterFields: {'value': 'Global Dimension 1 Code,Global Dimension 2 Code,Posting Date,Salesperson Code', 'line': 78}
- SourceExpr: {'value': 'Selisih2 }', 'line': 178}
- WHERE(Document Type: {'value': 'FILTER(Invoice),', 'line': 55}
- Open: {'value': 'FILTER(No))', 'line': 56}
- OnAfterGetRecord: {'value': 'BEGIN', 'line': 112}
- OnPostDataItem: {'value': 'BEGIN', 'line': 72}
- IF QtyInv: {'value': '0 THEN', 'line': 73}
- DataItemLink: {'value': 'Cust. Ledger Entry No.=FIELD(Entry No.),', 'line': 150}
- WHERE(Entry Type: {'value': 'FILTER(<>Initial Entry))', 'line': 111}
- Posting Date: {'value': 'FIELD(Date Filter) }', 'line': 151}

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
- {"line": 25, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 57, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 65, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 72, "name": "OnPostDataItem", "raw": "OnPostDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 112, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "Boolean", "line": 196, "name": "PrintHeader", "nav_id": 1000, "raw": "PrintHeader@1000 : Boolean;"}
- {"data_type": "Integer", "line": 197, "name": "QtyInv", "nav_id": 1001, "raw": "QtyInv@1001 : Integer;"}
- {"data_type": "Integer", "line": 198, "name": "TotalTOP", "nav_id": 1002, "raw": "TotalTOP@1002 : Integer;"}
- {"data_type": "Integer", "line": 199, "name": "PrevSelish2", "nav_id": 1003, "raw": "PrevSelish2@1003 : Integer;"}
- {"data_type": "Integer", "line": 200, "name": "Selisih", "nav_id": 1007, "raw": "Selisih@1007 : Integer;"}
- {"data_type": "Integer", "line": 201, "name": "Selisih2", "nav_id": 1006, "raw": "Selisih2@1006 : Integer;"}
- {"data_type": "Record 21", "line": 202, "name": "CustLedgerEntry", "nav_id": 1004, "raw": "CustLedgerEntry@1004 : Record 21;"}
- {"data_type": "Text[30]", "line": 203, "name": "KU Date Text", "nav_id": 1005, "raw": "\"KU Date Text\"@1005 : Text[30];"}
- {"data_type": "Text[100]", "line": 204, "name": "cust_filter", "nav_id": 1008, "raw": "cust_filter@1008 : Text[100];"}
- {"data_type": "Text[350]", "line": 205, "name": "cust_LE_filter", "nav_id": 1009, "raw": "cust_LE_filter@1009 : Text[350];"}
- {"data_type": "Decimal", "line": 206, "name": "RataRata", "nav_id": 1010, "raw": "RataRata@1010 : Decimal;"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [202], "evidence_kind": ["variable_declaration"], "object_id": 21, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.

