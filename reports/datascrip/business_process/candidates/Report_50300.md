# NAV Object Structure Inventory: Report 50300

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50300.txt
- Evidence class: structural_source_evidence
- Object name: STBU Report

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 12 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 7 |
| Variable Count | 17 |
| Procedure Count | 0 |
| Dependency Count | 6 |
| Section Count | 4 |

## Properties

- OnPreReport: {'value': 'BEGIN', 'line': 12}
- OnPostReport: {'value': 'BEGIN', 'line': 17}
- DataItemTable: {'value': 'Table2000000026', 'line': 234}
- DataItemTableView: {'value': 'SORTING(Number)', 'line': 235}
- OnPreDataItem: {'value': 'BEGIN', 'line': 86}
- OnAfterGetRecord: {'value': 'BEGIN', 'line': 90}
- IF recKendaraan.Type: {'value': 'recKendaraan.Type::Rekanan THEN', 'line': 72}
- ELSE IF recKendaraan.Type: {'value': 'recKendaraan.Type::"Armada Sendiri" THEN', 'line': 74}
- ReqFilterFields: {'value': 'No.,Tanggal Input,Register,Tanggal Pengiriman,Gudang }', 'line': 81}
- DataItemLink: {'value': 'No.=FIELD(No.) }', 'line': 231}
- WHERE(Number: {'value': 'CONST(1))', 'line': 236}
- OnPostDataItem: {'value': 'BEGIN', 'line': 237}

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
- {"line": 17, "name": "OnPostReport", "raw": "OnPostReport=BEGIN", "section": "PROPERTIES"}
- {"line": 27, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 66, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 86, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 90, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 237, "name": "OnPostDataItem", "raw": "OnPostDataItem=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "TEMPORARY Record 370", "line": 290, "name": "ExcelBuffer", "nav_id": 1000, "raw": "ExcelBuffer@1000 : TEMPORARY Record 370;"}
- {"data_type": "Record 50048", "line": 291, "name": "recKendaraan", "nav_id": 1014, "raw": "recKendaraan@1014 : Record 50048;"}
- {"data_type": "Record 5744", "line": 292, "name": "recTrShipHeader", "nav_id": 1013, "raw": "recTrShipHeader@1013 : Record 5744;"}
- {"data_type": "Record 110", "line": 293, "name": "recSlsShipHeader", "nav_id": 1012, "raw": "recSlsShipHeader@1012 : Record 110;"}
- {"data_type": "Record 6650", "line": 294, "name": "recRetShipHeader", "nav_id": 1011, "raw": "recRetShipHeader@1011 : Record 6650;"}
- {"data_type": "Text[1024]", "line": 295, "name": "STBUFilter", "nav_id": 1010, "raw": "STBUFilter@1010 : Text[1024];"}
- {"data_type": "Text[30]", "line": 296, "name": "NoWHS", "nav_id": 1009, "raw": "NoWHS@1009 : Text[30];"}
- {"data_type": "Text[30]", "line": 297, "name": "NoDO", "nav_id": 1008, "raw": "NoDO@1008 : Text[30];"}
- {"data_type": "Text[30]", "line": 298, "name": "FleetType", "nav_id": 1007, "raw": "FleetType@1007 : Text[30];"}
- {"data_type": "Text[30]", "line": 299, "name": "KirimDari", "nav_id": 1006, "raw": "KirimDari@1006 : Text[30];"}
- {"data_type": "Decimal", "line": 300, "name": "TotalLuasKubikasi", "nav_id": 1005, "raw": "TotalLuasKubikasi@1005 : Decimal;"}
- {"data_type": "Decimal", "line": 301, "name": "TotalBeratKubikasi", "nav_id": 1004, "raw": "TotalBeratKubikasi@1004 : Decimal;"}
- {"data_type": "Decimal", "line": 302, "name": "TotalWHS", "nav_id": 1003, "raw": "TotalWHS@1003 : Decimal;"}
- {"data_type": "Record 6635", "line": 303, "name": "ReturnReason", "nav_id": 1002, "raw": "ReturnReason@1002 : Record 6635;"}
- {"data_type": "Text[50]", "line": 304, "name": "AlasanReject", "nav_id": 1001, "raw": "AlasanReject@1001 : Text[50];"}
- {"data_type": "Integer", "line": 305, "name": "no", "nav_id": 1015, "raw": "no@1015 : Integer;"}
- {"data_type": "Text", "line": 306, "name": "TruckStatus", "nav_id": 1016, "raw": "TruckStatus@1016 : Text;"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [293], "evidence_kind": ["variable_declaration"], "object_id": 110, "object_type": "Table"}
- {"confidence": "static", "evidence": [290], "evidence_kind": ["variable_declaration"], "object_id": 370, "object_type": "Table"}
- {"confidence": "static", "evidence": [292], "evidence_kind": ["variable_declaration"], "object_id": 5744, "object_type": "Table"}
- {"confidence": "static", "evidence": [303], "evidence_kind": ["variable_declaration"], "object_id": 6635, "object_type": "Table"}
- {"confidence": "static", "evidence": [294], "evidence_kind": ["variable_declaration"], "object_id": 6650, "object_type": "Table"}
- {"confidence": "static", "evidence": [291], "evidence_kind": ["variable_declaration"], "object_id": 50048, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.

