# Datascrip — Consolidated Candidate Inventory

> Static source/dependency analysis. This report consolidates candidate traces; it does not confirm runtime execution or end-to-end business-process boundaries.

## Coverage

- Global Analysis fingerprint: 9fe850b617324e1c45a9a997f1acaff553c0acfee077e0494468344452582607
- Candidates: 785
- Completed: 785
- Remaining: 0
- Trace statuses: generated=785

## Candidate distribution

| Dimension | Count |
|---|---:|
| Object type: Codeunit | 98 |
| Object type: Page | 368 |
| Object type: Report | 296 |
| Object type: XMLport | 23 |
| Company origin: CUSTOM | 421 |
| Company origin: MODIFIED_STANDARD | 364 |
| Domain hint: ambiguous | 64 |
| Domain hint: finance | 74 |
| Domain hint: integration | 26 |
| Domain hint: inventory | 19 |
| Domain hint: item_master | 98 |
| Domain hint: job_project | 5 |
| Domain hint: ownership | 9 |
| Domain hint: production | 1 |
| Domain hint: purchase | 64 |
| Domain hint: sales | 205 |
| Domain hint: service | 5 |
| Domain hint: transfer | 23 |
| Domain hint: unclassified | 96 |
| Domain hint: warehouse | 96 |
| Role hint: data_exchange_candidate | 33 |
| Role hint: data_maintenance_candidate | 115 |
| Role hint: posting_or_transaction_candidate | 121 |
| Role hint: read_or_inquiry_candidate | 393 |
| Role hint: setup_or_configuration_candidate | 15 |
| Role hint: undetermined | 108 |
| Analysis kind: call_graph | 579 |
| Analysis kind: object_structure | 174 |
| Analysis kind: source_entrypoint_evidence | 7 |
| Analysis kind: ui_navigation | 25 |
| Evidence class: metadata_only | 43 |
| Evidence class: source_dependency_evidence | 579 |
| Evidence class: source_entrypoint_evidence | 7 |
| Evidence class: structural_source_evidence | 131 |
| Evidence class: ui_navigation_source_evidence | 25 |

## Trace coverage quality

| Measure | Count |
|---|---:|
| Zero indexed procedures | 332 |
| Zero reachable procedures | 206 |
| Zero procedures in candidate trace | 206 |
| Truncated candidate traversals | 0 |
| Unresolved CALL targets across candidates | 0 |

A generated structural inventory is not equivalent to a procedure trace. Check the analysis kind and evidence class before treating an object as executable business logic.

## Conditional logic evidence coverage

| Measure | Count |
|---|---:|
| Candidate traces with CALL-graph analysis | 579 |
| Procedures in those traces | 23444 |
| Procedures with condition analysis | 23441 |
| IF nodes | 61093 |
| CASE nodes | 3412 |
| Resolved Table-field references | 26600 |
| Unresolved Table-field references | 1587 |
| Resolved option members | 4299 |
| Unverified option members | 706 |
| Allowed option values extracted | 24596 |

### Most referenced condition fields

| Table | Table name | Field | References |
|---|---|---|---:|
| 337 | Reservation Entry | Source Type | 716 |
| 14 | Location | Directed Put-away and Pick | 494 |
| 337 | Reservation Entry | Quantity (Base) | 457 |
| 337 | Reservation Entry | Reservation Status | 419 |
| 27 | Item | Order Tracking Policy | 415 |
| 337 | Reservation Entry | Source Subtype | 395 |
| 337 | Reservation Entry | Positive | 334 |
| 27 | Item | No. | 308 |
| 36 | Sales Header | Document Type | 261 |
| 14 | Location | Bin Mandatory | 250 |
| 27 | Item | Item Tracking Code | 245 |
| 336 | Tracking Specification | Source Type | 238 |
| 337 | Reservation Entry | Serial No. | 220 |
| 337 | Reservation Entry | Lot No. | 195 |
| 322 | Tax Detail | Maximum Amount/Qty. | 194 |
| 337 | Reservation Entry | Entry No. | 189 |
| 37 | Sales Line | Document Type | 186 |
| 337 | Reservation Entry | Binding | 173 |
| unresolved | unknown | RUNMODAL | 169 |
| 38 | Purchase Header | Prices Including VAT | 161 |

### Branch effect categories

| Effect | Count |
|---|---:|
| commit | 449 |
| confirmation | 29 |
| error | 3785 |
| exit | 20917 |
| message | 475 |
| object_run | 704 |
| record_calculation | 1512 |
| record_filter | 31617 |
| record_lookup | 8310 |
| record_validation | 6205 |
| record_write | 8897 |

Condition expressions and field references are static source evidence. The analyzer does not choose IF/ELSE or CASE outcomes; actual field values remain unknown without a matching runtime snapshot.

## Heuristic cluster sensitivity

| Jaccard threshold | Pairwise links | Clusters (2+ members) | Candidates in clusters | Largest component |
|---:|---:|---:|---:|---:|
| 0.25 | 7382 | 7 | 722 | 707 |
| 0.35 | 2751 | 42 | 668 | 491 |
| 0.40 | 2347 | 60 | 653 | 329 |
| 0.50 | 1577 | 87 | 596 | 127 |
| 0.60 | 880 | 126 | 475 | 45 |
| 0.70 | 612 | 126 | 399 | 19 |
| 0.80 | 414 | 126 | 350 | 10 |
| 0.90 | 339 | 115 | 305 | 10 |

At the configured threshold of 0.50, the largest connected component contains 127 candidates. This is a transitive similarity component, not a single business process.

### Most common Tables inside the largest component

| Table | Name | Candidate count |
|---|---|---:|
| Table 27 | Item | 84 |
| Table 91 | User Setup | 60 |
| Table 5802 | Value Entry | 43 |
| Table 349 | Dimension Value | 40 |
| Table 79 | Company Information | 34 |
| Table 32 | Item Ledger Entry | 34 |
| Table 156 | Resource | 25 |
| Table 5722 | Item Category | 24 |
| Table 5723 | Product Group | 24 |
| Table 112 | Sales Invoice Header | 22 |
| Table 18 | Customer | 19 |
| Table 21 | Cust. Ledger Entry | 18 |
| Table 14 | Location | 15 |
| Table 114 | Sales Cr.Memo Header | 14 |
| Table 36 | Sales Header | 14 |

## Highest-ranked candidates

| Candidate | Origin | Score | Domain hint | Role hint | Reachable procedures | Tables | Trace | Report |
|---|---|---:|---|---|---:|---:|---|---|
| Page 46 — Sales Order Subform | MODIFIED_STANDARD | 110 | sales | posting_or_transaction_candidate | 93 | 24 | generated | [open](candidates/Page_46.md) |
| Page 47 — Sales Invoice Subform | MODIFIED_STANDARD | 110 | sales | posting_or_transaction_candidate | 74 | 17 | generated | [open](candidates/Page_47.md) |
| Page 50000 — Loan | CUSTOM | 110 | transfer | posting_or_transaction_candidate | 23 | 10 | generated | [open](candidates/Page_50000.md) |
| Page 50054 — P2B Transaction | CUSTOM | 110 | inventory | posting_or_transaction_candidate | 29 | 14 | generated | [open](candidates/Page_50054.md) |
| Page 50162 — Whse. Put-away Sub - Handheld | CUSTOM | 110 | warehouse | read_or_inquiry_candidate | 33 | 15 | generated | [open](candidates/Page_50162.md) |
| Page 50201 — PO Approval | CUSTOM | 110 | purchase | data_exchange_candidate | 78 | 36 | generated | [open](candidates/Page_50201.md) |
| Page 50202 — PO Subtitute Approval | CUSTOM | 110 | purchase | data_exchange_candidate | 79 | 36 | generated | [open](candidates/Page_50202.md) |
| Page 54 — Purchase Order Subform | MODIFIED_STANDARD | 110 | item_master | posting_or_transaction_candidate | 77 | 20 | generated | [open](candidates/Page_54.md) |
| Page 55 — Purch. Invoice Subform | MODIFIED_STANDARD | 110 | item_master | posting_or_transaction_candidate | 72 | 17 | generated | [open](candidates/Page_55.md) |
| Page 5769 — Whse. Receipt Subform | MODIFIED_STANDARD | 110 | warehouse | posting_or_transaction_candidate | 34 | 15 | generated | [open](candidates/Page_5769.md) |
| Page 5771 — Whse. Put-away Subform | MODIFIED_STANDARD | 110 | warehouse | read_or_inquiry_candidate | 35 | 16 | generated | [open](candidates/Page_5771.md) |
| Page 5780 — Whse. Pick Subform | MODIFIED_STANDARD | 110 | warehouse | read_or_inquiry_candidate | 36 | 16 | generated | [open](candidates/Page_5780.md) |
| Page 6631 — Sales Return Order Subform | MODIFIED_STANDARD | 110 | sales | posting_or_transaction_candidate | 70 | 18 | generated | [open](candidates/Page_6631.md) |
| Page 6641 — Purchase Return Order Subform | MODIFIED_STANDARD | 110 | item_master | posting_or_transaction_candidate | 59 | 18 | generated | [open](candidates/Page_6641.md) |
| Page 7336 — Whse. Shipment Subform | MODIFIED_STANDARD | 110 | warehouse | posting_or_transaction_candidate | 23 | 12 | generated | [open](candidates/Page_7336.md) |
| Page 96 — Sales Cr. Memo Subform | MODIFIED_STANDARD | 110 | sales | posting_or_transaction_candidate | 65 | 16 | generated | [open](candidates/Page_96.md) |
| Page 98 — Purch. Cr. Memo Subform | MODIFIED_STANDARD | 110 | item_master | posting_or_transaction_candidate | 59 | 16 | generated | [open](candidates/Page_98.md) |
| Page 50004 — Return Loan | CUSTOM | 108 | transfer | posting_or_transaction_candidate | 21 | 7 | generated | [open](candidates/Page_50004.md) |
| Page 7316 — Warehouse Movement Subform | MODIFIED_STANDARD | 108 | warehouse | read_or_inquiry_candidate | 17 | 3 | generated | [open](candidates/Page_7316.md) |
| Page 50155 — Item Avail. by Loc Owner Lines | CUSTOM | 107 | item_master | read_or_inquiry_candidate | 33 | 5 | generated | [open](candidates/Page_50155.md) |
| Page 50063 — P2B Approval subform | CUSTOM | 106 | item_master | read_or_inquiry_candidate | 16 | 15 | generated | [open](candidates/Page_50063.md) |
| Page 50288 — Proforma Sls Invoice | CUSTOM | 106 | sales | read_or_inquiry_candidate | 12 | 10 | generated | [open](candidates/Page_50288.md) |
| Page 5666 — FA Depreciation Books Subform | MODIFIED_STANDARD | 106 | finance | read_or_inquiry_candidate | 9 | 4 | generated | [open](candidates/Page_5666.md) |
| Page 50298 — Inventory by Lines subform | CUSTOM | 105 | item_master | read_or_inquiry_candidate | 19 | 5 | generated | [open](candidates/Page_50298.md) |
| Page 50165 — Warehouse Pick - Handheld | CUSTOM | 104 | warehouse | posting_or_transaction_candidate | 7 | 2 | generated | [open](candidates/Page_50165.md) |
| Report 50066 — Hasil Penjualan Salesman test | CUSTOM | 104 | item_master | read_or_inquiry_candidate | 11 | 17 | generated | [open](candidates/Report_50066.md) |
| Report 50320 — Hasil Penjualan Sales AFR | CUSTOM | 104 | item_master | read_or_inquiry_candidate | 11 | 17 | generated | [open](candidates/Report_50320.md) |
| Report 50386 — Hasil Penjualan Salesman AFR | CUSTOM | 104 | item_master | read_or_inquiry_candidate | 11 | 17 | generated | [open](candidates/Report_50386.md) |
| Page 50099 — Items by Owner | CUSTOM | 103 | ownership | read_or_inquiry_candidate | 13 | 6 | generated | [open](candidates/Page_50099.md) |
| Page 9087 — Sales Line FactBox | MODIFIED_STANDARD | 103 | sales | read_or_inquiry_candidate | 48 | 6 | generated | [open](candidates/Page_9087.md) |
| Report 50230 — Sales - Credit Memo test | CUSTOM | 103 | sales | posting_or_transaction_candidate | 19 | 29 | generated | [open](candidates/Report_50230.md) |
| Report 50345 — Hasil Penjualan gue | CUSTOM | 103 | item_master | read_or_inquiry_candidate | 10 | 17 | generated | [open](candidates/Report_50345.md) |
| Report 50346 — Hasil Penjualan Backup | CUSTOM | 103 | item_master | read_or_inquiry_candidate | 10 | 17 | generated | [open](candidates/Report_50346.md) |
| Page 50111 — Bayangan VAT Specific Subform | CUSTOM | 102 | finance | posting_or_transaction_candidate | 14 | 5 | generated | [open](candidates/Page_50111.md) |
| Report 50010 — Customer/Item Sales tes | CUSTOM | 102 | sales | read_or_inquiry_candidate | 9 | 14 | generated | [open](candidates/Report_50010.md) |
| Page 50091 — Packing List | CUSTOM | 101 | unclassified | data_maintenance_candidate | 7 | 2 | generated | [open](candidates/Page_50091.md) |
| Page 50101 — STBU | CUSTOM | 101 | sales | posting_or_transaction_candidate | 5 | 7 | generated | [open](candidates/Page_50101.md) |
| Page 50115 — Loan List | CUSTOM | 101 | transfer | posting_or_transaction_candidate | 15 | 8 | generated | [open](candidates/Page_50115.md) |
| Page 50293 — Items Avail. inc ownership | CUSTOM | 101 | ownership | read_or_inquiry_candidate | 8 | 5 | generated | [open](candidates/Page_50293.md) |
| Page 5703 — Location Card | MODIFIED_STANDARD | 101 | ownership | read_or_inquiry_candidate | 6 | 4 | generated | [open](candidates/Page_5703.md) |
| Report 50036 — Landed Cost (Detail) | CUSTOM | 101 | item_master | read_or_inquiry_candidate | 6 | 11 | generated | [open](candidates/Report_50036.md) |
| Report 50039 — SGMP AGC | CUSTOM | 101 | item_master | read_or_inquiry_candidate | 8 | 9 | generated | [open](candidates/Report_50039.md) |
| Report 50120 — Customer/Item Sales backup | CUSTOM | 101 | sales | read_or_inquiry_candidate | 8 | 14 | generated | [open](candidates/Report_50120.md) |
| Report 50121 — Customer/Item Sales test2 | CUSTOM | 101 | sales | read_or_inquiry_candidate | 8 | 12 | generated | [open](candidates/Report_50121.md) |
| Report 50122 — Customer/Item Sales test | CUSTOM | 101 | sales | read_or_inquiry_candidate | 8 | 14 | generated | [open](candidates/Report_50122.md) |
| Report 50344 — Customer/Item Sales_ | CUSTOM | 101 | sales | read_or_inquiry_candidate | 8 | 14 | generated | [open](candidates/Report_50344.md) |
| Page 50081 — Warehouse Put-away - Handheld | CUSTOM | 100 | warehouse | read_or_inquiry_candidate | 6 | 1 | generated | [open](candidates/Page_50081.md) |
| Page 50116 — Return Loan List | CUSTOM | 100 | transfer | posting_or_transaction_candidate | 14 | 7 | generated | [open](candidates/Page_50116.md) |
| Page 50120 — Admin WMS Role Center | CUSTOM | 100 | unclassified | undetermined | 0 | 0 | generated | [open](candidates/Page_50120.md) |
| Page 50289 — Proforma Sls Invoice Subform | CUSTOM | 100 | finance | posting_or_transaction_candidate | 13 | 8 | generated | [open](candidates/Page_50289.md) |

## Interpretation limits

- Candidate scores, domain hints and role hints prioritize investigation; they are not confirmed business classifications.
- Shared Table usage and connected components do not prove that candidates belong to one end-to-end workflow.
- Static CALL edges do not prove runtime invocation; dynamic RUN, UI actions, event dispatch, Job Queue execution and field-trigger firing need separate evidence.
- Zero-procedure candidates may still have structural, UI-navigation, trigger or other entry-point evidence; inspect their analysis kind and evidence class.
- Runtime field values and IF/ELSE/CASE outcomes remain unknown without a matching runtime snapshot.

## Candidate-level index

All candidate rows, evidence classifications, trace status and report paths are available in the companion candidate_inventory_summary.json.
