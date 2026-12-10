# NAV Object Structure Inventory: Report 50022

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50022.txt
- Evidence class: structural_source_evidence
- Object name: Generate Next NoSeries

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 6 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 2 |
| Variable Count | 15 |
| Procedure Count | 0 |
| Dependency Count | 2 |
| Section Count | 4 |

## Properties

- ProcessingOnly: {'value': 'Yes', 'line': 12}
- OnPostReport: {'value': 'BEGIN', 'line': 13}
- DataItemTable: {'value': 'Table308', 'line': 23}
- DataItemTableView: {'value': 'WHERE(Code=FILTER(<>S-TAXSTD&<>CUSTOMER&<>BANK&<>VENDOR&<>FA*))', 'line': 24}
- OnAfterGetRecord: {'value': 'BEGIN', 'line': 25}
- ReqFilterFields: {'value': 'Code }', 'line': 205}

## Fields

- None extracted

## Keys

- None extracted

## Controls

- None extracted

## Actions

- None extracted

## Trigger declarations

- {"line": 13, "name": "OnPostReport", "raw": "OnPostReport=BEGIN", "section": "PROPERTIES"}
- {"line": 25, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "Integer", "line": 231, "name": "GETDATE", "nav_id": 1000, "raw": "GETDATE@1000 : Integer;"}
- {"data_type": "Record 308", "line": 232, "name": "Noseries", "nav_id": 1001, "raw": "Noseries@1001 : Record 308;"}
- {"data_type": "Record 309", "line": 233, "name": "Noseriesline", "nav_id": 1002, "raw": "Noseriesline@1002 : Record 309;"}
- {"data_type": "Record 309", "line": 234, "name": "Newseriesline", "nav_id": 1003, "raw": "Newseriesline@1003 : Record 309;"}
- {"data_type": "Integer", "line": 235, "name": "lienno", "nav_id": 1004, "raw": "lienno@1004 : Integer;"}
- {"data_type": "Code[20]", "line": 236, "name": "newstartno", "nav_id": 1005, "raw": "newstartno@1005 : Code[20];"}
- {"data_type": "Code[20]", "line": 237, "name": "Prefix", "nav_id": 1006, "raw": "Prefix@1006 : Code[20];"}
- {"data_type": "Code[20]", "line": 238, "name": "Suffix", "nav_id": 1007, "raw": "Suffix@1007 : Code[20];"}
- {"data_type": "Integer", "line": 239, "name": "prefixparam3", "nav_id": 1008, "raw": "prefixparam3@1008 : Integer;"}
- {"data_type": "Code[20]", "line": 240, "name": "FILTERSTARTNO", "nav_id": 1009, "raw": "FILTERSTARTNO@1009 : Code[20];"}
- {"data_type": "Code[20]", "line": 241, "name": "Prefixend", "nav_id": 1011, "raw": "Prefixend@1011 : Code[20];"}
- {"data_type": "Code[20]", "line": 242, "name": "Suffixend", "nav_id": 1010, "raw": "Suffixend@1010 : Code[20];"}
- {"data_type": "Code[20]", "line": 243, "name": "newendno", "nav_id": 1012, "raw": "newendno@1012 : Code[20];"}
- {"data_type": "Text", "line": 244, "name": "noserieslineunused", "nav_id": 1013, "raw": "noserieslineunused@1013 : Text;"}
- {"data_type": "Text", "line": 245, "name": "ConnectionString", "nav_id": 1014, "raw": "ConnectionString@1014 : Text;"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [232], "evidence_kind": ["variable_declaration"], "object_id": 308, "object_type": "Table"}
- {"confidence": "static", "evidence": [233, 234], "evidence_kind": ["variable_declaration"], "object_id": 309, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.

