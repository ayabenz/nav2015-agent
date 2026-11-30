# Datascrip Custom Process Trace Cohorts

This directory contains 24 bounded static process traces across five cohorts. See the [785-candidate discovery catalog](../discovery/candidate_catalog.md) and the [initial three-process inventory](../process_inventory.md) for the broader discovery baseline. The cohorts expand coverage across purchasing, P2B, warehouse operations, inventory ownership, sales reporting, finance, loan handling, and DMS integration.

All traces use the Datascrip source export and dependency graph. They are static evidence, not proof of runtime invocation or execution. Each object report includes process summary, source-level branch effects, condition-to-data lineage where supported, Table metadata resolution, and evidence limitations. Full JSON trace payloads are retained inside each ZIP archive to keep individual Markdown files navigable.

## Cohort index

| Cohort | Investigation focus | Objects | Archive |
|---|---|---:|---|
| Wave 001 | P2B Transaction, Warehouse Put-away Handheld, PO Approval, PO Substitute Approval | 4 | [custom_wave_001.zip](custom_wave_001.zip) |
| Wave 002 | Return Loan, Item Availability by Owner, P2B Approval, Proforma Invoice, Warehouse Pick Handheld | 5 | [custom_wave_002.zip](custom_wave_002.zip) |
| Wave 003 | Inventory Ownership, Sales Reports, DMS XMLport | 5 | [custom_wave_003.zip](custom_wave_003.zip) |
| Wave 004 | Warehouse Put-away, Goods Receipt, Packing List, Handheld Receipt, Item Availability by Owner | 5 | [custom_wave_004.zip](custom_wave_004.zip) |
| Wave 005 | Sales Reporting, Credit Memo, VAT-specific Sales, Customer/Item Sales | 5 | [custom_wave_005.zip](custom_wave_005.zip) |

## Object reports

### Wave 001

- [Page 50054 — P2B Transaction](custom_wave_001/Page_50054.md)
- [Page 50162 — Whse. Put-away Sub - Handheld](custom_wave_001/Page_50162.md)
- [Page 50201 — PO Approval](custom_wave_001/Page_50201.md)
- [Page 50202 — PO Substitute Approval](custom_wave_001/Page_50202.md)

### Wave 002

- [Page 50004 — Return Loan](custom_wave_002/Page_50004.md)
- [Page 50063 — P2B Approval subform](custom_wave_002/Page_50063.md)
- [Page 50155 — Item Avail. by Loc Owner Lines](custom_wave_002/Page_50155.md)
- [Page 50165 — Warehouse Pick - Handheld](custom_wave_002/Page_50165.md)
- [Page 50288 — Proforma Sales Invoice](custom_wave_002/Page_50288.md)

### Wave 003

- [Page 50099 — Items by Owner](custom_wave_003/Page_50099.md)
- [Page 50298 — Inventory by Lines subform](custom_wave_003/Page_50298.md)
- [Report 50066 — Hasil Penjualan Salesman test](custom_wave_003/Report_50066.md)
- [Report 50320 — Hasil Penjualan Sales AFR](custom_wave_003/Report_50320.md)
- [XMLport 50098 — DMS Universal XMLport](custom_wave_003/XMLport_50098.md)

### Wave 004

- [Page 50081 — Warehouse Put-away Handheld](custom_wave_004/Page_50081.md)
- [Page 50087 — Penerimaan Barang](custom_wave_004/Page_50087.md)
- [Page 50091 — Packing List](custom_wave_004/Page_50091.md)
- [Page 50117 — Penerimaan Barang Handheld](custom_wave_004/Page_50117.md)
- [Page 50154 — Item Avail. by Loc Owner](custom_wave_004/Page_50154.md)

### Wave 005

- [Page 50111 — Bayangan VAT Specific Subform](custom_wave_005/Page_50111.md)
- [Report 50010 — Customer/Item Sales tes](custom_wave_005/Report_50010.md)
- [Report 50230 — Sales - Credit Memo test](custom_wave_005/Report_50230.md)
- [Report 50345 — Hasil Penjualan gue](custom_wave_005/Report_50345.md)
- [Report 50386 — Hasil Penjualan Salesman AFR](custom_wave_005/Report_50386.md)

## Interpretation

- Dependency graph CALL edges indicate static references, not actual runtime calls.
- Branch effects are syntactic statements under possible source branches.
- Table/field/Option resolution is metadata evidence.
- Assignment provenance is symbolic and path-aware but does not execute C/AL.
- Snapshot-selected THEN/ELSE requires an explicit caller-supplied JSON snapshot.
- Missing snapshot values or unsupported expressions remain UNKNOWN, never FALSE.
- A source-level database write is not proof of a committed transaction.

See [Condition-to-Data Lineage](../../../../docs/CONDITION_TO_DATA_LINEAGE.md) and [Record Snapshot Contract](../../../../docs/RECORD_SNAPSHOT_CONTRACT.md) for details.
