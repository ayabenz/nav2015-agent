# NAV Object Structure Inventory: Report 50352

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50352.txt
- Evidence class: structural_source_evidence
- Object name: Cash Flow Trend

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 10 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 5 |
| Variable Count | 3 |
| Procedure Count | 0 |
| Dependency Count | 0 |
| Section Count | 4 |

## Properties

- DataItemTable: {'value': 'Table2000000026', 'line': 63}
- DataItemTableView: {'value': 'SORTING(Number)', 'line': 64}
- WHERE(Period Type: {'value': 'CONST(Date))', 'line': 18}
- OnAfterGetRecord: {'value': 'BEGIN', 'line': 55}
- ReqFilterFields: {'value': 'Period Start }', 'line': 23}
- WHERE(No.: {'value': 'FILTER(11111..11121|11151..11155|11159..11164))', 'line': 49}
- OnPreDataItem: {'value': 'BEGIN', 'line': 50}
- CalcFields: {'value': 'Net Change }', 'line': 60}
- WHERE(Number: {'value': 'CONST(1)) }', 'line': 65}
- SourceExpr: {'value': 'Int }', 'line': 74}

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
- {"line": 29, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 34, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 50, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 55, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "Decimal", "line": 92, "name": "GLAccount3Total", "nav_id": 1002, "raw": "GLAccount3Total@1002 : Decimal;"}
- {"data_type": "Decimal", "line": 93, "name": "BankAccount3Total", "nav_id": 1000, "raw": "BankAccount3Total@1000 : Decimal;"}
- {"data_type": "Integer", "line": 94, "name": "Int", "nav_id": 1001, "raw": "Int@1001 : Integer;"}

## Procedures

- None extracted

## Object dependencies

- None extracted

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.

