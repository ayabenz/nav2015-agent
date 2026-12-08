# NAV Object Structure Inventory: Report 50051

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50051.txt
- Evidence class: structural_source_evidence
- Object name: Post Dated Checks

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 9 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 3 |
| Variable Count | 11 |
| Procedure Count | 0 |
| Dependency Count | 0 |
| Section Count | 4 |

## Properties

- CaptionML: {'value': '[ENU=Post Dated Checks', 'line': 12}
- ENA: {'value': 'Post Dated Cheques]', 'line': 13}
- OnPreReport: {'value': 'BEGIN', 'line': 14}
- DataItemTable: {'value': 'Table50008', 'line': 22}
- DataItemTableView: {'value': 'SORTING(Check Date)', 'line': 23}
- OnPreDataItem: {'value': 'BEGIN', 'line': 24}
- OnAfterGetRecord: {'value': 'BEGIN', 'line': 28}
- ReqFilterFields: {'value': 'Check Date,Account No. }', 'line': 35}
- SourceExpr: {'value': 'Post_Dated_Check_Line_2__Replacement_Check_CaptionLbl }', 'line': 152}

## Fields

- None extracted

## Keys

- None extracted

## Controls

- None extracted

## Actions

- None extracted

## Trigger declarations

- {"line": 14, "name": "OnPreReport", "raw": "OnPreReport=BEGIN", "section": "PROPERTIES"}
- {"line": 24, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 28, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "Text[250]", "line": 170, "name": "ReportFilter", "nav_id": 1500003, "raw": "ReportFilter@1500003 : Text[250];"}
- {"data_type": "Integer", "line": 171, "name": "LastFieldNo", "nav_id": 1500002, "raw": "LastFieldNo@1500002 : Integer;"}
- {"data_type": "Text[10]", "line": 172, "name": "Marked", "nav_id": 1500000, "raw": "Marked@1500000 : Text[10];"}
- {"data_type": "TextConst 'ENU=\"Total for \";ENA=\"Total for \"'", "line": 173, "name": "TotalFor", "nav_id": 1500005, "raw": "TotalFor@1500005 : TextConst 'ENU=\"Total for \";ENA=\"Total for \"';"}
- {"data_type": "TextConst 'ENU=Report Total;ENA=Report Total'", "line": 174, "name": "ReportTotal", "nav_id": 1500004, "raw": "ReportTotal@1500004 : TextConst 'ENU=Report Total;ENA=Report Total';"}
- {"data_type": "Integer", "line": 175, "name": "flag", "nav_id": 150000, "raw": "flag@150000 : Integer;"}
- {"data_type": "TextConst 'ENU=Post Dated Checks;ENA=Post Dated Cheques'", "line": 176, "name": "Post_Dated_ChecksCaptionLbl", "nav_id": 1507197, "raw": "Post_Dated_ChecksCaptionLbl@1507197 : TextConst 'ENU=Post Dated Checks;ENA=Post Dated Cheques';"}
- {"data_type": "TextConst 'ENU=Page;ENA=Page'", "line": 177, "name": "CurrReport_PAGENOCaptionLbl", "nav_id": 1503005, "raw": "CurrReport_PAGENOCaptionLbl@1503005 : TextConst 'ENU=Page;ENA=Page';"}
- {"data_type": "TextConst 'ENU=Check Date;ENA=Cheque Date'", "line": 178, "name": "Post_Dated_Check_Line_2__Check_Date_CaptionLbl", "nav_id": 1505207, "raw": "Post_Dated_Check_Line_2__Check_Date_CaptionLbl@1505207 : TextConst 'ENU=Check Date;ENA=Cheque Date';"}
- {"data_type": "TextConst 'ENU=Date Received;ENA=Date Received'", "line": 179, "name": "Post_Dated_Check_Line_2__Date_Received_CaptionLbl", "nav_id": 1502541, "raw": "Post_Dated_Check_Line_2__Date_Received_CaptionLbl@1502541 : TextConst 'ENU=Date Received;ENA=Date Received';"}
- {"data_type": "TextConst 'ENU=Replacement Check;ENA=Replacement Cheque'", "line": 180, "name": "Post_Dated_Check_Line_2__Replacement_Check_CaptionLbl", "nav_id": 1508310, "raw": "Post_Dated_Check_Line_2__Replacement_Check_CaptionLbl@1508310 : TextConst 'ENU=Replacement Check;ENA=Replacement Cheque';"}

## Procedures

- None extracted

## Object dependencies

- None extracted

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.

