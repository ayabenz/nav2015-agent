# NAV Object Structure Inventory: Report 50323

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50323.txt
- Evidence class: structural_source_evidence
- Object name: Report Kubikasi

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 13 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 26 |
| Variable Count | 11 |
| Procedure Count | 0 |
| Dependency Count | 2 |
| Section Count | 4 |

## Properties

- OnPreReport: {'value': 'BEGIN', 'line': 12}
- IF LocationCode: {'value': "'' THEN", 'line': 30}
- OnPostReport: {'value': 'BEGIN', 'line': 39}
- DataItemTable: {'value': 'Table32', 'line': 407}
- DataItemTableView: {'value': 'SORTING(Entry No.)', 'line': 408}
- OnPreDataItem: {'value': 'BEGIN', 'line': 412}
- IF Tipe: {'value': 'Tipe::"Barang Keluar" THEN', 'line': 413}
- IF USERID: {'value': "'DATASCRIP\\BENNY_AZIZ' THEN", 'line': 436}
- OnAfterGetRecord: {'value': 'BEGIN', 'line': 420}
- DataItemLink: {'value': 'Document No.=FIELD(No.) }', 'line': 404}
- WHERE(Document No.: {'value': 'FILTER(PRMS*),', 'line': 410}
- Quantity: {'value': 'FILTER(>0))', 'line': 411}
- OnPostDataItem: {'value': 'BEGIN', 'line': 443}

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
- {"line": 39, "name": "OnPostReport", "raw": "OnPostReport=BEGIN", "section": "PROPERTIES"}
- {"line": 52, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 81, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 85, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 114, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 126, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 130, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 159, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 171, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 175, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 206, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 214, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 237, "name": "OnPostDataItem", "raw": "OnPostDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 258, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 287, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 291, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 320, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 332, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 336, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 365, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 377, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 381, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 412, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 420, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 443, "name": "OnPostDataItem", "raw": "OnPostDataItem=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "Date", "line": 500, "name": "StartDate", "nav_id": 1003, "raw": "StartDate@1003 : Date;"}
- {"data_type": "Date", "line": 501, "name": "EndDate", "nav_id": 1002, "raw": "EndDate@1002 : Date;"}
- {"data_type": "Code[10]", "line": 502, "name": "LocationCode", "nav_id": 1001, "raw": "LocationCode@1001 : Code[10];"}
- {"data_type": "'Semua,Barang Masuk,Barang Keluar'", "line": 503, "name": "Tipe", "nav_id": 1000, "raw": "Tipe@1000 : 'Semua,Barang Masuk,Barang Keluar';"}
- {"data_type": "TEMPORARY Record 370", "line": 504, "name": "ExcelBuffer", "nav_id": 1004, "raw": "ExcelBuffer@1004 : TEMPORARY Record 370;"}
- {"data_type": "Decimal", "line": 505, "name": "TotalKubikasiOut", "nav_id": 1005, "raw": "TotalKubikasiOut@1005 : Decimal;"}
- {"data_type": "Decimal", "line": 506, "name": "TotalQuantityOut", "nav_id": 1006, "raw": "TotalQuantityOut@1006 : Decimal;"}
- {"data_type": "Decimal", "line": 507, "name": "TotalKubikasiIn", "nav_id": 1008, "raw": "TotalKubikasiIn@1008 : Decimal;"}
- {"data_type": "Decimal", "line": 508, "name": "TotalQuantityIn", "nav_id": 1007, "raw": "TotalQuantityIn@1007 : Decimal;"}
- {"data_type": "Decimal", "line": 509, "name": "Kubikasi", "nav_id": 1010, "raw": "Kubikasi@1010 : Decimal;"}
- {"data_type": "Record 5404", "line": 510, "name": "ItemUOM", "nav_id": 1009, "raw": "ItemUOM@1009 : Record 5404;"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [504], "evidence_kind": ["variable_declaration"], "object_id": 370, "object_type": "Table"}
- {"confidence": "static", "evidence": [510], "evidence_kind": ["variable_declaration"], "object_id": 5404, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.

