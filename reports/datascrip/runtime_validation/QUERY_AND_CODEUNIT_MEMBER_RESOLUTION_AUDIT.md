# Typed Query Members and Codeunit 9180 — Resolution Audit

**Baseline scan:** [run 46531214704](https://github.com/ayabenz/nav2015-agent/actions/runs/46531214704)  
**Artifact:** `15433945405`

## Query variable member references — 23

These are member accesses on typed Query variables. Query objects expose column members rather than user-defined C/AL procedures. The initial Query ELEMENTS parser did not verify their column names, so the current scanner now records unmatched members as `query_member_reference_unverified` rather than misreporting them as missing procedures.

| Query ID | Caller object | Query variable | Member | Caller procedure |
|---:|---|---|---|---|
| 9060 | Table 9053 | CountSalesOrders | Count_Orders | CountOrders@9 |
| 21 | Codeunit 763 | CustLedgEntryRemainAmt | Sum_Remaining_Amt_LCY | CalculateAgedAccReceivable@1 |
| 1311 | Codeunit 1311 | Top10CustomerSales | Sum_Sales_LCY | CalcTop10CustomerSalesYTD@14 |
| 7150 | Codeunit 7150 | ItemAnalysisViewSource | PostingDate | UpdateAnalysisViewEntry@3 |
| 7150 | Codeunit 7150 | ItemAnalysisViewSource | ItemNo | UpdateAnalysisViewEntry@3 |
| 7150 | Codeunit 7150 | ItemAnalysisViewSource | SourceType | UpdateAnalysisViewEntry@3 |
| 7150 | Codeunit 7150 | ItemAnalysisViewSource | SourceNo | UpdateAnalysisViewEntry@3 |
| 7150 | Codeunit 7150 | ItemAnalysisViewSource | EntryType | UpdateAnalysisViewEntry@3 |
| 7150 | Codeunit 7150 | ItemAnalysisViewSource | LocationCode | UpdateAnalysisViewEntry@3 |
| 7150 | Codeunit 7150 | ItemAnalysisViewSource | ILEQuantity | UpdateAnalysisViewEntry@3 |
| 7150 | Codeunit 7150 | ItemAnalysisViewSource | InvoicedQuantity | UpdateAnalysisViewEntry@3 |
| 7150 | Codeunit 7150 | ItemAnalysisViewSource | SalesAmountActual | UpdateAnalysisViewEntry@3 |
| 7150 | Codeunit 7150 | ItemAnalysisViewSource | CostAmountActual | UpdateAnalysisViewEntry@3 |
| 7150 | Codeunit 7150 | ItemAnalysisViewSource | CostAmountNonInvtbl | UpdateAnalysisViewEntry@3 |
| 7150 | Codeunit 7150 | ItemAnalysisViewSource | SalesAmountExpected | UpdateAnalysisViewEntry@3 |
| 7150 | Codeunit 7150 | ItemAnalysisViewSource | CostAmountExpected | UpdateAnalysisViewEntry@3 |
| 7300 | Page 9126 | LotNosByBinCode | Item_No | FillTempTable@5 |
| 7300 | Page 9126 | LotNosByBinCode | Variant_Code | FillTempTable@5 |
| 7300 | Page 9126 | LotNosByBinCode | Zone_Code | FillTempTable@5 |
| 7300 | Page 9126 | LotNosByBinCode | Bin_Code | FillTempTable@5 |
| 7300 | Page 9126 | LotNosByBinCode | Location_Code | FillTempTable@5 |
| 7300 | Page 9126 | LotNosByBinCode | Lot_No | FillTempTable@5 |
| 7300 | Page 9126 | LotNosByBinCode | Sum_Qty_Base | FillTempTable@5 |

**Resolution status:** Query member identity remains unverified against the exported Query metadata. Do not count these as unresolved procedures or as verified columns until metadata evidence is available.

## Codeunit 9180 procedure references — 16

All remaining unresolved procedure references in the baseline typed-call scan target the typed Codeunit variable `GenericChartMgt` (Codeunit 9180). These are not classified as Query members.

| Caller object | Caller procedure | Target variable | Method | Count |
|---|---|---|---|---:|
| Codeunit 1 | CustomizeChart@70 | GenericChartMgt | ChartCustomization | 1 |
| Page 9183 | ValidateDataColumn@13 | GenericChartMgt | CheckSourceTypeID | 1 |
| Page 9183 | ValidateDataColumn@13 | GenericChartMgt | CheckDataTypeAggregationCompliance | 1 |
| Page 9183 | ValidateDimension@14 | GenericChartMgt | CheckSourceTypeID | 1 |
| Page 9183 | FillMatrixWhenOpenPage@1 | GenericChartMgt | RequiredMeasureCode | 1 |
| Page 9183 | ShowChartFiltersPage@11 | GenericChartMgt | CheckSourceTypeID | 1 |
| Page 9183 | ShowChartFiltersPage@11 | GenericChartMgt | BuildFilterText | 1 |
| Page 9183 | ShowChartFiltersPage@11 | GenericChartMgt | FinalizeFilterText | 1 |
| Page 9183 | CheckAggregation@30 | GenericChartMgt | CheckDataTypeAggregationCompliance | 1 |
| Page 9183 | CheckAggregation@30 | GenericChartMgt | GetQueryCountColumnName | 1 |
| Page 9188 | ValidateDataColumn@13 | GenericChartMgt | CheckSourceTypeID | 1 |
| Page 9188 | ValidateDataColumn@13 | GenericChartMgt | CheckDataTypeAggregationCompliance | 1 |
| Page 9188 | ValidateDimension@14 | GenericChartMgt | CheckSourceTypeID | 1 |
| Page 9188 | FillMatrixWhenOpenPage@1 | GenericChartMgt | RequiredMeasureCode | 1 |
| Page 9188 | CheckAggregation@30 | GenericChartMgt | CheckDataTypeAggregationCompliance | 1 |
| Page 9188 | CheckAggregation@30 | GenericChartMgt | GetQueryCountColumnName | 1 |

### Next investigation

1. Confirm that Codeunit 9180 source is present in the Datascrip export and that its procedure declarations are indexed.
2. Compare the exported C/AL procedure names with the dependency graph's `procedures` table for object 9180.
3. If source is missing, record an explicit source-export gap. If source is present, fix the procedure parser or object-name normalization and add a regression test.
4. Use the next balanced-Dynamic-RUN/Query-fallback full scan to refresh line numbers and verify that only these 16 Codeunit 9180 calls remain unresolved.

No runtime invocation is proven by these static call sites.
