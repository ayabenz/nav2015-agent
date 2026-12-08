# NAV Object Structure Inventory: Report 50218

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50218.txt
- Evidence class: structural_source_evidence
- Object name: Total Volume Incoming

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 12 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 4 |
| Variable Count | 11 |
| Procedure Count | 0 |
| Dependency Count | 1 |
| Section Count | 4 |

## Properties

- OnPreReport: {'value': 'BEGIN', 'line': 12}
- DataItemTable: {'value': 'Table2000000026', 'line': 70}
- DataItemTableView: {'value': 'SORTING(Number)', 'line': 71}
- WHERE(Doc. Status: {'value': 'FILTER(Registered))', 'line': 26}
- ReqFilterFields: {'value': 'Item Category Code', 'line': 66}
- WHERE(Item No.: {'value': "FILTER(<>''))", 'line': 33}
- OnAfterGetRecord: {'value': 'BEGIN', 'line': 83}
- DataItemLink: {'value': 'No.=FIELD(No.) }', 'line': 67}
- MaxIteration: {'value': '0', 'line': 73}
- OnPreDataItem: {'value': 'BEGIN', 'line': 74}
- IF Number: {'value': '1 THEN', 'line': 85}
- SourceExpr: {'value': '\'Total PB : \'+FORMAT("Penerimaan Barang Header".COUNT ) + \' Records\' }', 'line': 135}

## Fields

- None extracted

## Keys

- None extracted

## Controls

- None extracted

## Actions

- None extracted

## Trigger declarations

- {"line": 12, "name": "OnPreReport", "raw": "OnPreReport=BEGIN", "section": "PROPERTIES"}
- {"line": 34, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 74, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 83, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "ARRAY [2] OF Text[500]", "line": 153, "name": "TableFilter", "nav_id": 1000, "raw": "TableFilter@1000 : ARRAY [2] OF Text[500];"}
- {"data_type": "ARRAY [2] OF Decimal", "line": 154, "name": "GrandTotal", "nav_id": 1004, "raw": "GrandTotal@1004 : ARRAY [2] OF Decimal;"}
- {"data_type": "TEMPORARY Record 50023", "line": 155, "name": "tmpAPT", "nav_id": 1003, "raw": "tmpAPT@1003 : TEMPORARY Record 50023;"}
- {"data_type": "Text[250]", "line": 156, "name": "tmpKartonNo", "nav_id": 1002, "raw": "tmpKartonNo@1002 : Text[250];"}
- {"data_type": "Integer", "line": 157, "name": "TotalPB", "nav_id": 1001, "raw": "TotalPB@1001 : Integer;"}
- {"data_type": "TextConst 'ENU=Total Volume Incoming'", "line": 158, "name": "TotalVolumeIncomingLbl", "nav_id": 1006, "raw": "TotalVolumeIncomingLbl@1006 : TextConst 'ENU=Total Volume Incoming';"}
- {"data_type": "TextConst 'ENU=Page'", "line": 159, "name": "CurrReport_PAGENOCaptionLbl", "nav_id": 1005, "raw": "CurrReport_PAGENOCaptionLbl@1005 : TextConst 'ENU=Page';"}
- {"data_type": "TextConst 'ENU=Filters..'", "line": 160, "name": "FilterLbl", "nav_id": 1007, "raw": "FilterLbl@1007 : TextConst 'ENU=Filters..';"}
- {"data_type": "TextConst 'ENU=\"(Pnr. Brg. Header ) \"'", "line": 161, "name": "PnrBrgHeaderLbl", "nav_id": 1008, "raw": "PnrBrgHeaderLbl@1008 : TextConst 'ENU=\"(Pnr. Brg. Header ) \"';"}
- {"data_type": "TextConst 'ENU=(Pnr. Brg. Line )'", "line": 162, "name": "PnrBrgLineLbl", "nav_id": 1009, "raw": "PnrBrgLineLbl@1009 : TextConst 'ENU=(Pnr. Brg. Line )';"}
- {"data_type": "TextConst 'ENU=\"Total : \"'", "line": 163, "name": "TotalLbl", "nav_id": 1010, "raw": "TotalLbl@1010 : TextConst 'ENU=\"Total : \"';"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [155], "evidence_kind": ["variable_declaration"], "object_id": 50023, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.

