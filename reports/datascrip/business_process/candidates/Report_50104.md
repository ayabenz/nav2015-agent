# NAV Object Structure Inventory: Report 50104

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50104.txt
- Evidence class: structural_source_evidence
- Object name: Report KPI Koor. Collector tes

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 9 |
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

- DataItemTable: {'value': 'Table21', 'line': 40}
- DataItemTableView: {'value': 'SORTING(Document No.)', 'line': 41}
- OnPreDataItem: {'value': 'BEGIN', 'line': 18}
- OnAfterGetRecord: {'value': 'BEGIN', 'line': 43}
- ReqFilterFields: {'value': 'Coordinator Code,Sales Admin Date }', 'line': 27}
- PrintOnlyIfDetail: {'value': 'Yes', 'line': 32}
- DataItemLink: {'value': 'Document No.=FIELD(No.) }', 'line': 97}
- WHERE(Document Type: {'value': 'FILTER(Invoice))', 'line': 42}
- SourceExpr: {'value': 'exc_ecom_hyper }', 'line': 151}

## Fields

- None extracted

## Keys

- None extracted

## Controls

- None extracted

## Actions

- None extracted

## Trigger declarations

- {"line": 18, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 23, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 33, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 43, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "Query 50029", "line": 177, "name": "qry_lunas_scm_rpt_kpi_collect", "nav_id": 1000, "raw": "qry_lunas_scm_rpt_kpi_collect@1000 : Query 50029;"}
- {"data_type": "Integer", "line": 178, "name": "hitung_invoice", "nav_id": 1001, "raw": "hitung_invoice@1001 : Integer;"}
- {"data_type": "Integer", "line": 179, "name": "hitung_invoice_lunas", "nav_id": 1002, "raw": "hitung_invoice_lunas@1002 : Integer;"}
- {"data_type": "Integer", "line": 180, "name": "hitung_invoice_belum_lunas", "nav_id": 1003, "raw": "hitung_invoice_belum_lunas@1003 : Integer;"}
- {"data_type": "Decimal", "line": 181, "name": "sum_amount_cn", "nav_id": 1004, "raw": "sum_amount_cn@1004 : Decimal;"}
- {"data_type": "Text", "line": 182, "name": "coor_name", "nav_id": 1005, "raw": "coor_name@1005 : Text;"}
- {"data_type": "Decimal", "line": 183, "name": "amt", "nav_id": 1006, "raw": "amt@1006 : Decimal;"}
- {"data_type": "Decimal", "line": 184, "name": "amt_lunas", "nav_id": 1007, "raw": "amt_lunas@1007 : Decimal;"}
- {"data_type": "Decimal", "line": 185, "name": "amt_blm_lunas", "nav_id": 1008, "raw": "amt_blm_lunas@1008 : Decimal;"}
- {"data_type": "Decimal", "line": 186, "name": "amt_duedate", "nav_id": 1009, "raw": "amt_duedate@1009 : Decimal;"}
- {"data_type": "Boolean", "line": 187, "name": "exc_ecom_hyper", "nav_id": 1010, "raw": "exc_ecom_hyper@1010 : Boolean;"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [177], "evidence_kind": ["variable_declaration"], "object_id": 50029, "object_type": "Query"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.

