# NAV Object Structure Inventory: Report 50226

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50226.txt
- Evidence class: metadata_only
- Object name: Report PO (Gudang)

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 9 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 0 |
| Variable Count | 2 |
| Procedure Count | 0 |
| Dependency Count | 0 |
| Section Count | 4 |

## Properties

- DataItemTable: {'value': 'Table39', 'line': 39}
- DataItemTableView: {'value': 'SORTING(Document Type,Document No.,Line No.)', 'line': 40}
- WHERE(Document Type: {'value': 'CONST(Order))', 'line': 19}
- PrintOnlyIfDetail: {'value': 'Yes', 'line': 20}
- ReqFilterFields: {'value': 'No.,Location Code,Responsibility Center', 'line': 43}
- SourceExpr: {'value': '"Outstanding Quantity" }', 'line': 69}
- WHERE(Type: {'value': 'CONST(Item))', 'line': 42}
- DataItemLink: {'value': 'Document Type=FIELD(Document Type),', 'line': 44}
- Document No.: {'value': 'FIELD(No.) }', 'line': 45}

## Fields

- None extracted

## Keys

- None extracted

## Controls

- None extracted

## Actions

- None extracted

## Trigger declarations

- None extracted

## Variables

- {"data_type": "TextConst 'ENU=Report PO (Gudang)'", "line": 87, "name": "ReportPO_GudangLbl", "nav_id": 1001, "raw": "ReportPO_GudangLbl@1001 : TextConst 'ENU=Report PO (Gudang)';"}
- {"data_type": "TextConst 'ENU=Page'", "line": 88, "name": "CurrReport_PAGENOCaptionLbl", "nav_id": 1000, "raw": "CurrReport_PAGENOCaptionLbl@1000 : TextConst 'ENU=Page';"}

## Procedures

- None extracted

## Object dependencies

- None extracted

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.

