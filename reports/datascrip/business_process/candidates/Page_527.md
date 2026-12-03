# NAV Object Structure Inventory: Page 527

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: AllObjects.txt
- Evidence class: structural_source_evidence
- Object name: Posted Sales Credit Memo Lines

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 10 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 26 |
| Action Count | 5 |
| Trigger Declaration Count | 3 |
| Variable Count | 1 |
| Procedure Count | 0 |
| Dependency Count | 1 |
| Section Count | 4 |

## Properties

- Editable: {'value': 'No', 'line': 12}
- CaptionML: {'value': 'ENU=Item &Tracking Lines', 'line': 43}
- SourceTable: {'value': 'Table115', 'line': 14}
- PageType: {'value': 'List', 'line': 15}
- ActionList: {'value': 'ACTIONS', 'line': 16}
- ActionContainerType: {'value': 'RelatedInformation }', 'line': 19}
- Image: {'value': 'ItemTrackingLines', 'line': 44}
- ShortCutKey: {'value': 'Shift+Ctrl+I', 'line': 42}
- OnAction: {'value': 'BEGIN', 'line': 45}
- AccessByPermission: {'value': 'TableData 348=R', 'line': 33}

## Fields

- None extracted

## Keys

- None extracted

## Controls

- {"control_type": "Container", "id": 1900000001, "indent": 0, "line": 53, "raw": "{ 1900000001;0;Container;"}
- {"control_type": "Group", "id": 1, "indent": 1, "line": 56, "raw": "{ 1   ;1   ;Group     ;"}
- {"control_type": "Field", "id": 2, "indent": 2, "line": 59, "raw": "{ 2   ;2   ;Field     ;"}
- {"control_type": "Field", "id": 4, "indent": 2, "line": 62, "raw": "{ 4   ;2   ;Field     ;"}
- {"control_type": "Field", "id": 6, "indent": 2, "line": 65, "raw": "{ 6   ;2   ;Field     ;"}
- {"control_type": "Field", "id": 8, "indent": 2, "line": 68, "raw": "{ 8   ;2   ;Field     ;"}
- {"control_type": "Field", "id": 10, "indent": 2, "line": 72, "raw": "{ 10  ;2   ;Field     ;"}
- {"control_type": "Field", "id": 12, "indent": 2, "line": 76, "raw": "{ 12  ;2   ;Field     ;"}
- {"control_type": "Field", "id": 14, "indent": 2, "line": 79, "raw": "{ 14  ;2   ;Field     ;"}
- {"control_type": "Field", "id": 16, "indent": 2, "line": 83, "raw": "{ 16  ;2   ;Field     ;"}
- {"control_type": "Field", "id": 22, "indent": 2, "line": 87, "raw": "{ 22  ;2   ;Field     ;"}
- {"control_type": "Field", "id": 24, "indent": 2, "line": 90, "raw": "{ 24  ;2   ;Field     ;"}
- {"control_type": "Field", "id": 26, "indent": 2, "line": 93, "raw": "{ 26  ;2   ;Field     ;"}
- {"control_type": "Field", "id": 28, "indent": 2, "line": 97, "raw": "{ 28  ;2   ;Field     ;"}
- {"control_type": "Field", "id": 30, "indent": 2, "line": 100, "raw": "{ 30  ;2   ;Field     ;"}
- {"control_type": "Field", "id": 32, "indent": 2, "line": 104, "raw": "{ 32  ;2   ;Field     ;"}
- {"control_type": "Field", "id": 34, "indent": 2, "line": 107, "raw": "{ 34  ;2   ;Field     ;"}
- {"control_type": "Field", "id": 36, "indent": 2, "line": 111, "raw": "{ 36  ;2   ;Field     ;"}
- {"control_type": "Field", "id": 38, "indent": 2, "line": 114, "raw": "{ 38  ;2   ;Field     ;"}
- {"control_type": "Field", "id": 40, "indent": 2, "line": 118, "raw": "{ 40  ;2   ;Field     ;"}
- {"control_type": "Field", "id": 42, "indent": 2, "line": 122, "raw": "{ 42  ;2   ;Field     ;"}
- {"control_type": "Field", "id": 48, "indent": 2, "line": 126, "raw": "{ 48  ;2   ;Field     ;"}
- {"control_type": "Field", "id": 50, "indent": 2, "line": 130, "raw": "{ 50  ;2   ;Field     ;"}
- {"control_type": "Container", "id": 1900000007, "indent": 0, "line": 134, "raw": "{ 1900000007;0;Container;"}
- {"control_type": "Part", "id": 1900383207, "indent": 1, "line": 137, "raw": "{ 1900383207;1;Part   ;"}
- {"control_type": "Part", "id": 1905767507, "indent": 1, "line": 142, "raw": "{ 1905767507;1;Part   ;"}

## Actions

- {"control_type": "ActionContainer", "id": 1900000003, "indent": 0, "line": 18, "raw": "{ 1900000003;0 ;ActionContainer;"}
- {"control_type": "ActionGroup", "id": 59, "indent": 1, "line": 20, "raw": "{ 59      ;1   ;ActionGroup;"}
- {"control_type": "Action", "id": 60, "indent": 2, "line": 23, "raw": "{ 60      ;2   ;Action    ;"}
- {"control_type": "Action", "id": 61, "indent": 2, "line": 32, "raw": "{ 61      ;2   ;Action    ;"}
- {"control_type": "Action", "id": 6500, "indent": 2, "line": 41, "raw": "{ 6500    ;2   ;Action    ;"}

## Trigger declarations

- {"line": 27, "name": "OnAction", "raw": "OnAction=BEGIN", "section": "PROPERTIES"}
- {"line": 37, "name": "OnAction", "raw": "OnAction=BEGIN", "section": "PROPERTIES"}
- {"line": 45, "name": "OnAction", "raw": "OnAction=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "Record 114", "line": 151, "name": "SalesCrMemoHeader", "nav_id": 1000, "raw": "SalesCrMemoHeader@1000 : Record 114;"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [151], "evidence_kind": ["variable_declaration"], "object_id": 114, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.

