# NAV Object Structure Inventory: Codeunit 50200

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Codeunit50200.txt
- Evidence class: structural_source_evidence
- Object name: Update Owner Whse. Entry

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 2 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 1 |
| Variable Count | 12 |
| Procedure Count | 0 |
| Dependency Count | 11 |
| Section Count | 3 |

## Properties

- OnRun: {'value': 'BEGIN', 'line': 12}
- UNTIL WhseEntry.NEXT: {'value': '0', 'line': 161}

## Fields

- None extracted

## Keys

- None extracted

## Controls

- None extracted

## Actions

- None extracted

## Trigger declarations

- {"line": 12, "name": "OnRun", "raw": "OnRun=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "Record 7312", "line": 173, "name": "WhseEntry", "nav_id": 1004, "raw": "WhseEntry@1004 : Record 7312;"}
- {"data_type": "Record 7321", "line": 174, "name": "WhseShptLine", "nav_id": 1000, "raw": "WhseShptLine@1000 : Record 7321;"}
- {"data_type": "Record 7323", "line": 175, "name": "PostedWhseShptLine", "nav_id": 1001, "raw": "PostedWhseShptLine@1001 : Record 7323;"}
- {"data_type": "Record 111", "line": 176, "name": "SalesShptLine", "nav_id": 1002, "raw": "SalesShptLine@1002 : Record 111;"}
- {"data_type": "Record 5773", "line": 177, "name": "RegWhseActivity", "nav_id": 1003, "raw": "RegWhseActivity@1003 : Record 5773;"}
- {"data_type": "Record 121", "line": 178, "name": "PurchRcptLine", "nav_id": 1005, "raw": "PurchRcptLine@1005 : Record 121;"}
- {"data_type": "Record 7319", "line": 179, "name": "PostedWhseRcptLine", "nav_id": 1006, "raw": "PostedWhseRcptLine@1006 : Record 7319;"}
- {"data_type": "Record 6661", "line": 180, "name": "ReturnRcptLine", "nav_id": 1007, "raw": "ReturnRcptLine@1007 : Record 6661;"}
- {"data_type": "Record 5747", "line": 181, "name": "TrnfRcptLine", "nav_id": 1008, "raw": "TrnfRcptLine@1008 : Record 5747;"}
- {"data_type": "Record 5745", "line": 182, "name": "TrnfShptLine", "nav_id": 1009, "raw": "TrnfShptLine@1009 : Record 5745;"}
- {"data_type": "Boolean", "line": 183, "name": "RunScript", "nav_id": 1010, "raw": "RunScript@1010 : Boolean;"}
- {"data_type": "Record 37", "line": 184, "name": "SalesLine", "nav_id": 1011, "raw": "SalesLine@1011 : Record 37;"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [184], "evidence_kind": ["variable_declaration"], "object_id": 37, "object_type": "Table"}
- {"confidence": "static", "evidence": [176], "evidence_kind": ["variable_declaration"], "object_id": 111, "object_type": "Table"}
- {"confidence": "static", "evidence": [178], "evidence_kind": ["variable_declaration"], "object_id": 121, "object_type": "Table"}
- {"confidence": "static", "evidence": [182], "evidence_kind": ["variable_declaration"], "object_id": 5745, "object_type": "Table"}
- {"confidence": "static", "evidence": [181], "evidence_kind": ["variable_declaration"], "object_id": 5747, "object_type": "Table"}
- {"confidence": "static", "evidence": [177], "evidence_kind": ["variable_declaration"], "object_id": 5773, "object_type": "Table"}
- {"confidence": "static", "evidence": [180], "evidence_kind": ["variable_declaration"], "object_id": 6661, "object_type": "Table"}
- {"confidence": "static", "evidence": [173], "evidence_kind": ["variable_declaration"], "object_id": 7312, "object_type": "Table"}
- {"confidence": "static", "evidence": [179], "evidence_kind": ["variable_declaration"], "object_id": 7319, "object_type": "Table"}
- {"confidence": "static", "evidence": [174], "evidence_kind": ["variable_declaration"], "object_id": 7321, "object_type": "Table"}
- {"confidence": "static", "evidence": [175], "evidence_kind": ["variable_declaration"], "object_id": 7323, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.

