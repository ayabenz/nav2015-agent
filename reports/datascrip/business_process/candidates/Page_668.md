# NAV Object Structure Inventory: Page 668

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: AllObjects.txt
- Evidence class: structural_source_evidence
- Object name: Approval Templates

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 10 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 13 |
| Action Count | 2 |
| Trigger Declaration Count | 1 |
| Variable Count | 2 |
| Procedure Count | 0 |
| Dependency Count | 2 |
| Section Count | 4 |

## Properties

- CaptionML: {'value': 'ENU=&Additional Appr.', 'line': 21}
- SourceTable: {'value': 'Table464', 'line': 13}
- PageType: {'value': 'List', 'line': 14}
- ActionList: {'value': 'ACTIONS', 'line': 15}
- ActionContainerType: {'value': 'ActionItems }', 'line': 18}
- Name: {'value': 'AdditionalAppr', 'line': 20}
- Promoted: {'value': 'Yes', 'line': 22}
- Image: {'value': 'Approval', 'line': 23}
- PromotedCategory: {'value': 'Process', 'line': 24}
- OnAction: {'value': 'BEGIN', 'line': 25}

## Fields

- None extracted

## Keys

- None extracted

## Controls

- {"control_type": "Container", "id": 1900000001, "indent": 0, "line": 39, "raw": "{ 1900000001;0;Container;"}
- {"control_type": "Group", "id": 1, "indent": 1, "line": 42, "raw": "{ 1   ;1   ;Group     ;"}
- {"control_type": "Field", "id": 3, "indent": 2, "line": 45, "raw": "{ 3   ;2   ;Field     ;"}
- {"control_type": "Field", "id": 2, "indent": 2, "line": 48, "raw": "{ 2   ;2   ;Field     ;"}
- {"control_type": "Field", "id": 4, "indent": 2, "line": 51, "raw": "{ 4   ;2   ;Field     ;"}
- {"control_type": "Field", "id": 6, "indent": 2, "line": 54, "raw": "{ 6   ;2   ;Field     ;"}
- {"control_type": "Field", "id": 8, "indent": 2, "line": 57, "raw": "{ 8   ;2   ;Field     ;"}
- {"control_type": "Field", "id": 10, "indent": 2, "line": 60, "raw": "{ 10  ;2   ;Field     ;"}
- {"control_type": "Field", "id": 12, "indent": 2, "line": 63, "raw": "{ 12  ;2   ;Field     ;"}
- {"control_type": "Field", "id": 14, "indent": 2, "line": 66, "raw": "{ 14  ;2   ;Field     ;"}
- {"control_type": "Container", "id": 1900000007, "indent": 0, "line": 69, "raw": "{ 1900000007;0;Container;"}
- {"control_type": "Part", "id": 1900383207, "indent": 1, "line": 72, "raw": "{ 1900383207;1;Part   ;"}
- {"control_type": "Part", "id": 1905767507, "indent": 1, "line": 77, "raw": "{ 1905767507;1;Part   ;"}

## Actions

- {"control_type": "ActionContainer", "id": 1900000004, "indent": 0, "line": 17, "raw": "{ 1900000004;0 ;ActionContainer;"}
- {"control_type": "Action", "id": 21, "indent": 1, "line": 19, "raw": "{ 21      ;1   ;Action    ;"}

## Trigger declarations

- {"line": 25, "name": "OnAction", "raw": "OnAction=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "Record 465", "line": 86, "name": "AddApprovers", "nav_id": 1001, "raw": "AddApprovers@1001 : Record 465;"}
- {"data_type": "Page 667", "line": 87, "name": "AddApproverForm", "nav_id": 1002, "raw": "AddApproverForm@1002 : Page 667;"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [87], "evidence_kind": ["variable_declaration"], "object_id": 667, "object_type": "Page"}
- {"confidence": "static", "evidence": [86], "evidence_kind": ["variable_declaration"], "object_id": 465, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.

