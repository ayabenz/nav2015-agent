# NAV Object Structure Inventory: Page 67

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: AllObjects.txt
- Evidence class: structural_source_evidence
- Object name: Sales Comment Sheet

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 10 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 5 |
| Action Count | 0 |
| Trigger Declaration Count | 2 |
| Variable Count | 0 |
| Procedure Count | 0 |
| Dependency Count | 0 |
| Section Count | 4 |

## Properties

- CaptionML: {'value': 'ENU=Comment Sheet', 'line': 12}
- MultipleNewLines: {'value': 'Yes', 'line': 13}
- LinksAllowed: {'value': 'No', 'line': 14}
- SourceTable: {'value': 'Table44', 'line': 15}
- DelayedInsert: {'value': 'Yes', 'line': 16}
- DataCaptionFields: {'value': 'Document Type,No.', 'line': 17}
- PageType: {'value': 'List', 'line': 18}
- AutoSplitKey: {'value': 'Yes', 'line': 19}
- OnNewRecord: {'value': 'BEGIN', 'line': 20}
- OnDeleteRecord: {'value': 'BEGIN', 'line': 24}

## Fields

- None extracted

## Keys

- None extracted

## Controls

- {"control_type": "Container", "id": 1900000001, "indent": 0, "line": 32, "raw": "{ 1900000001;0;Container;"}
- {"control_type": "Group", "id": 1, "indent": 1, "line": 35, "raw": "{ 1   ;1   ;Group     ;"}
- {"control_type": "Field", "id": 2, "indent": 2, "line": 38, "raw": "{ 2   ;2   ;Field     ;"}
- {"control_type": "Field", "id": 4, "indent": 2, "line": 41, "raw": "{ 4   ;2   ;Field     ;"}
- {"control_type": "Field", "id": 6, "indent": 2, "line": 44, "raw": "{ 6   ;2   ;Field     ;"}

## Actions

- None extracted

## Trigger declarations

- {"line": 20, "name": "OnNewRecord", "raw": "OnNewRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 24, "name": "OnDeleteRecord", "raw": "OnDeleteRecord=BEGIN", "section": "PROPERTIES"}

## Variables

- None extracted

## Procedures

- None extracted

## Object dependencies

- None extracted

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.

