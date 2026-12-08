# NAV Object Structure Inventory: Report 50199

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50199.txt
- Evidence class: structural_source_evidence
- Object name: Report Koordinator Kolektor

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 8 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 4 |
| Variable Count | 16 |
| Procedure Count | 0 |
| Dependency Count | 2 |
| Section Count | 4 |

## Properties

- OnInitReport: {'value': 'BEGIN', 'line': 12}
- OnPostReport: {'value': 'BEGIN', 'line': 16}
- DataItemTable: {'value': 'Table112', 'line': 24}
- DataItemTableView: {'value': 'SORTING(Coordinator Code,Sales Admin Date)', 'line': 25}
- OnPreDataItem: {'value': 'BEGIN', 'line': 26}
- OnAfterGetRecord: {'value': 'BEGIN', 'line': 44}
- ReqFilterFields: {'value': 'Sales Admin Date,Coordinator Code }', 'line': 74}
- SourceExpr: {'value': '"Sales Invoice Header"."Giro/Cash Date" }', 'line': 116}

## Fields

- None extracted

## Keys

- None extracted

## Controls

- None extracted

## Actions

- None extracted

## Trigger declarations

- {"line": 12, "name": "OnInitReport", "raw": "OnInitReport=BEGIN", "section": "PROPERTIES"}
- {"line": 16, "name": "OnPostReport", "raw": "OnPostReport=BEGIN", "section": "PROPERTIES"}
- {"line": 26, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 44, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "Text[30]", "line": 135, "name": "Collector Filter", "nav_id": 1018, "raw": "\"Collector Filter\"@1018 : Text[30];"}
- {"data_type": "Date", "line": 136, "name": "Tanggal Tagih Filter", "nav_id": 1017, "raw": "\"Tanggal Tagih Filter\"@1017 : Date;"}
- {"data_type": "Code[10]", "line": 137, "name": "Old Customer", "nav_id": 1016, "raw": "\"Old Customer\"@1016 : Code[10];"}
- {"data_type": "Integer", "line": 138, "name": "Nomor Urut", "nav_id": 1015, "raw": "\"Nomor Urut\"@1015 : Integer;"}
- {"data_type": "Text[30]", "line": 139, "name": "Tanggal Tagih Filter Text", "nav_id": 1014, "raw": "\"Tanggal Tagih Filter Text\"@1014 : Text[30];"}
- {"data_type": "Text[30]", "line": 140, "name": "Old Collector", "nav_id": 1013, "raw": "\"Old Collector\"@1013 : Text[30];"}
- {"data_type": "Boolean", "line": 141, "name": "Print Total", "nav_id": 1012, "raw": "\"Print Total\"@1012 : Boolean;"}
- {"data_type": "Integer", "line": 142, "name": "NoPage", "nav_id": 1011, "raw": "NoPage@1011 : Integer;"}
- {"data_type": "Integer", "line": 143, "name": "ExcelRowNo", "nav_id": 1006, "raw": "ExcelRowNo@1006 : Integer;"}
- {"data_type": "Integer", "line": 144, "name": "intIndex", "nav_id": 1005, "raw": "intIndex@1005 : Integer;"}
- {"data_type": "Text[100]", "line": 145, "name": "TempText", "nav_id": 1004, "raw": "TempText@1004 : Text[100];"}
- {"data_type": "Integer", "line": 146, "name": "EndFormat", "nav_id": 1003, "raw": "EndFormat@1003 : Integer;"}
- {"data_type": "Date", "line": 147, "name": "TransferDate", "nav_id": 1002, "raw": "TransferDate@1002 : Date;"}
- {"data_type": "Record 21", "line": 148, "name": "recCustLedger", "nav_id": 1001, "raw": "recCustLedger@1001 : Record 21;"}
- {"data_type": "Record 21", "line": 149, "name": "recCustLedger2", "nav_id": 1000, "raw": "recCustLedger2@1000 : Record 21;"}
- {"data_type": "TEMPORARY Record 370", "line": 150, "name": "ExcelBuffer", "nav_id": 1019, "raw": "ExcelBuffer@1019 : TEMPORARY Record 370;"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [148, 149], "evidence_kind": ["variable_declaration"], "object_id": 21, "object_type": "Table"}
- {"confidence": "static", "evidence": [150], "evidence_kind": ["variable_declaration"], "object_id": 370, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.

