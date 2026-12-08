# NAV Object Structure Inventory: Codeunit 103

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Codeunit103.txt
- Evidence class: structural_source_evidence
- Object name: Cust. Entry-Edit

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 4 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 1 |
| Variable Count | 2 |
| Procedure Count | 0 |
| Dependency Count | 3 |
| Section Count | 3 |

## Properties

- TableNo: {'value': '21', 'line': 12}
- Permissions: {'value': 'TableData 21=imd,', 'line': 13}
- TableData 379: {'value': 'm', 'line': 14}
- OnRun: {'value': 'VAR', 'line': 15}

## Fields

- None extracted

## Keys

- None extracted

## Controls

- None extracted

## Actions

- None extracted

## Trigger declarations

- {"line": 15, "name": "OnRun", "raw": "OnRun=VAR", "section": "PROPERTIES"}

## Variables

- {"data_type": "Record 21", "line": 59, "name": "CustLedgEntry", "nav_id": 1000, "raw": "CustLedgEntry@1000 : Record 21;"}
- {"data_type": "Record 379", "line": 60, "name": "DtldCustLedgEntry", "nav_id": 1001, "raw": "DtldCustLedgEntry@1001 : Record 379;"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [12, 59], "evidence_kind": ["object_property", "variable_declaration"], "object_id": 21, "object_type": "Table"}
- {"confidence": "static", "evidence": [16], "evidence_kind": ["variable_declaration"], "object_id": 91, "object_type": "Table"}
- {"confidence": "static", "evidence": [60], "evidence_kind": ["variable_declaration"], "object_id": 379, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.

