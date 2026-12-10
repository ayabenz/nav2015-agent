# NAV Object Structure Inventory: Report 50184

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50184.txt
- Evidence class: structural_source_evidence
- Object name: Rekap Pnjualn&Pnrimaan Piutang

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 9 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 4 |
| Variable Count | 13 |
| Procedure Count | 0 |
| Dependency Count | 0 |
| Section Count | 4 |

## Properties

- OnPreReport: {'value': 'BEGIN', 'line': 12}
- DataItemTable: {'value': 'Table2000000026', 'line': 100}
- DataItemTableView: {'value': 'SORTING(Number)', 'line': 101}
- WHERE(No.: {'value': 'FILTER(49999|11311|11510|21560|21610)) }', 'line': 23}
- OnPreDataItem: {'value': 'BEGIN', 'line': 103}
- OnAfterGetRecord: {'value': 'BEGIN', 'line': 65}
- ReqFilterFields: {'value': 'Posting Date }', 'line': 97}
- WHERE(Number: {'value': 'CONST(1))', 'line': 102}
- SourceExpr: {'value': 'totalAllPiutang }', 'line': 234}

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
- {"line": 65, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 103, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "Text[30]", "line": 252, "name": "DateFilter", "nav_id": 1011, "raw": "DateFilter@1011 : Text[30];"}
- {"data_type": "ARRAY [12] OF Decimal", "line": 253, "name": "totalAmtperMonth", "nav_id": 1010, "raw": "totalAmtperMonth@1010 : ARRAY [12] OF Decimal;"}
- {"data_type": "Decimal", "line": 254, "name": "totalAll", "nav_id": 1009, "raw": "totalAll@1009 : Decimal;"}
- {"data_type": "Integer", "line": 255, "name": "month", "nav_id": 1008, "raw": "month@1008 : Integer;"}
- {"data_type": "ARRAY [12] OF Boolean", "line": 256, "name": "showMonth", "nav_id": 1007, "raw": "showMonth@1007 : ARRAY [12] OF Boolean;"}
- {"data_type": "Text[200]", "line": 257, "name": "Filter", "nav_id": 1006, "raw": "Filter@1006 : Text[200];"}
- {"data_type": "ARRAY [12] OF Decimal", "line": 258, "name": "totalAmtperMonthPiutang", "nav_id": 1005, "raw": "totalAmtperMonthPiutang@1005 : ARRAY [12] OF Decimal;"}
- {"data_type": "Decimal", "line": 259, "name": "totalAllPiutang", "nav_id": 1004, "raw": "totalAllPiutang@1004 : Decimal;"}
- {"data_type": "ARRAY [12] OF Decimal", "line": 260, "name": "totalAmtPiutang", "nav_id": 1003, "raw": "totalAmtPiutang@1003 : ARRAY [12] OF Decimal;"}
- {"data_type": "ARRAY [12] OF Decimal", "line": 261, "name": "totalAmtPPH22", "nav_id": 1002, "raw": "totalAmtPPH22@1002 : ARRAY [12] OF Decimal;"}
- {"data_type": "ARRAY [12] OF Decimal", "line": 262, "name": "totalAmtPPNKeluaran", "nav_id": 1001, "raw": "totalAmtPPNKeluaran@1001 : ARRAY [12] OF Decimal;"}
- {"data_type": "ARRAY [12] OF Decimal", "line": 263, "name": "totalAmtUMPenjualan", "nav_id": 1000, "raw": "totalAmtUMPenjualan@1000 : ARRAY [12] OF Decimal;"}
- {"data_type": "Integer", "line": 264, "name": "i", "nav_id": 1012, "raw": "i@1012 : Integer;"}

## Procedures

- None extracted

## Object dependencies

- None extracted

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.

