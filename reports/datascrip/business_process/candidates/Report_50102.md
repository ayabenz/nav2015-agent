# NAV Object Structure Inventory: Report 50102

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50102.txt
- Evidence class: structural_source_evidence
- Object name: TTF 2

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 10 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 6 |
| Variable Count | 7 |
| Procedure Count | 0 |
| Dependency Count | 0 |
| Section Count | 4 |

## Properties

- OnPreReport: {'value': 'BEGIN', 'line': 12}
- DataItemTable: {'value': 'Table332', 'line': 184}
- DataItemTableView: {'value': 'SORTING(Currency Code)', 'line': 185}
- OnPreDataItem: {'value': 'BEGIN', 'line': 27}
- OnAfterGetRecord: {'value': 'BEGIN', 'line': 75}
- OnPostDataItem: {'value': 'BEGIN', 'line': 109}
- ReqFilterFields: {'value': 'Rencana Tagih Date,Collector }', 'line': 55}
- SourceExpr: {'value': '"Total Amount" }', 'line': 198}
- IncludeCaption: {'value': 'Yes', 'line': 197}
- DataItemLink: {'value': 'No.=FIELD(Document No.) }', 'line': 126}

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
- {"line": 27, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 43, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 49, "name": "OnPostDataItem", "raw": "OnPostDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 75, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 109, "name": "OnPostDataItem", "raw": "OnPostDataItem=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "Integer", "line": 237, "name": "Nomor Urut", "nav_id": 1000, "raw": "\"Nomor Urut\"@1000 : Integer;"}
- {"data_type": "Boolean", "line": 238, "name": "Print Total", "nav_id": 1001, "raw": "\"Print Total\"@1001 : Boolean;"}
- {"data_type": "Date", "line": 239, "name": "Tanggal Tagih Filter", "nav_id": 1003, "raw": "\"Tanggal Tagih Filter\"@1003 : Date;"}
- {"data_type": "Text[30]", "line": 240, "name": "Tanggal Tagih Filter Text", "nav_id": 1002, "raw": "\"Tanggal Tagih Filter Text\"@1002 : Text[30];"}
- {"data_type": "Text[30]", "line": 241, "name": "Collector Filter", "nav_id": 1004, "raw": "\"Collector Filter\"@1004 : Text[30];"}
- {"data_type": "Code[100]", "line": 242, "name": "Old Collector", "nav_id": 1005, "raw": "\"Old Collector\"@1005 : Code[100];"}
- {"data_type": "Code[20]", "line": 243, "name": "Old Customer", "nav_id": 1006, "raw": "\"Old Customer\"@1006 : Code[20];"}

## Procedures

- None extracted

## Object dependencies

- None extracted

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.

