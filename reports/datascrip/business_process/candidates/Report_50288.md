# NAV Object Structure Inventory: Report 50288

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50288.txt
- Evidence class: structural_source_evidence
- Object name: Update DimSalesHeader

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 4 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 3 |
| Variable Count | 0 |
| Procedure Count | 0 |
| Dependency Count | 1 |
| Section Count | 4 |

## Properties

- OnInitReport: {'value': 'BEGIN', 'line': 12}
- OnPostReport: {'value': 'BEGIN', 'line': 16}
- DataItemTable: {'value': 'Table50059', 'line': 24}
- OnAfterGetRecord: {'value': 'VAR', 'line': 25}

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
- {"line": 25, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=VAR", "section": "PROPERTIES"}

## Variables

- None extracted

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [26], "evidence_kind": ["variable_declaration"], "object_id": 36, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.

