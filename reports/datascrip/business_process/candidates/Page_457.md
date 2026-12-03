# NAV Object Structure Inventory: Page 457

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: AllObjects.txt
- Evidence class: structural_source_evidence
- Object name: No. Series Lines

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 9 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 14 |
| Action Count | 0 |
| Trigger Declaration Count | 2 |
| Variable Count | 2 |
| Procedure Count | 0 |
| Dependency Count | 2 |
| Section Count | 4 |

## Properties

- CaptionML: {'value': 'ENU=No. Series Lines', 'line': 12}
- SourceTable: {'value': 'Table309', 'line': 13}
- DelayedInsert: {'value': 'Yes', 'line': 14}
- SourceTableView: {'value': 'SORTING(Series Code,Starting Date,Starting No.)', 'line': 15}
- DataCaptionFields: {'value': 'Series Code', 'line': 16}
- PageType: {'value': 'List', 'line': 17}
- AutoSplitKey: {'value': 'Yes', 'line': 18}
- OnOpenPage: {'value': 'BEGIN', 'line': 19}
- OnInsertRecord: {'value': 'BEGIN', 'line': 26}

## Fields

- None extracted

## Keys

- None extracted

## Controls

- {"control_type": "Container", "id": 1900000001, "indent": 0, "line": 38, "raw": "{ 1900000001;0;Container;"}
- {"control_type": "Group", "id": 1, "indent": 1, "line": 41, "raw": "{ 1   ;1   ;Group     ;"}
- {"control_type": "Field", "id": 17, "indent": 2, "line": 44, "raw": "{ 17  ;2   ;Field     ;"}
- {"control_type": "Field", "id": 2, "indent": 2, "line": 48, "raw": "{ 2   ;2   ;Field     ;"}
- {"control_type": "Field", "id": 4, "indent": 2, "line": 51, "raw": "{ 4   ;2   ;Field     ;"}
- {"control_type": "Field", "id": 15, "indent": 2, "line": 54, "raw": "{ 15  ;2   ;Field     ;"}
- {"control_type": "Field", "id": 21, "indent": 2, "line": 57, "raw": "{ 21  ;2   ;Field     ;"}
- {"control_type": "Field", "id": 6, "indent": 2, "line": 60, "raw": "{ 6   ;2   ;Field     ;"}
- {"control_type": "Field", "id": 19, "indent": 2, "line": 63, "raw": "{ 19  ;2   ;Field     ;"}
- {"control_type": "Field", "id": 11, "indent": 2, "line": 66, "raw": "{ 11  ;2   ;Field     ;"}
- {"control_type": "Field", "id": 13, "indent": 2, "line": 69, "raw": "{ 13  ;2   ;Field     ;"}
- {"control_type": "Container", "id": 1900000007, "indent": 0, "line": 72, "raw": "{ 1900000007;0;Container;"}
- {"control_type": "Part", "id": 1900383207, "indent": 1, "line": 75, "raw": "{ 1900383207;1;Part   ;"}
- {"control_type": "Part", "id": 1905767507, "indent": 1, "line": 80, "raw": "{ 1905767507;1;Part   ;"}

## Actions

- None extracted

## Trigger declarations

- {"line": 19, "name": "OnOpenPage", "raw": "OnOpenPage=BEGIN", "section": "PROPERTIES"}
- {"line": 26, "name": "OnInsertRecord", "raw": "OnInsertRecord=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "Record 309", "line": 89, "name": "NoSeriesLine", "nav_id": 1000, "raw": "NoSeriesLine@1000 : Record 309;"}
- {"data_type": "Record 91", "line": 90, "name": "UserSetup", "nav_id": 1001, "raw": "UserSetup@1001 : Record 91;"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [90], "evidence_kind": ["variable_declaration"], "object_id": 91, "object_type": "Table"}
- {"confidence": "static", "evidence": [89], "evidence_kind": ["variable_declaration"], "object_id": 309, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.

