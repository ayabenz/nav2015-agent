# Datascrip Typed Object-Variable Call — Unresolved Audit

**Source validation:** [GitHub Actions run 46528341108](https://github.com/ayabenz/nav2015-agent/actions/runs/46528341108)  
**Validated commit:** `d7bb2168411ab2e8f91d4c0b107206c329db722f`  
**Artifact:** `15430049064`

## Summary

The full source scan found 11,022 typed object-variable member calls:
- 9,564 resolve to indexed procedures.
- 1,419 are classified as built-in/platform methods.
- 39 remain unresolved as custom procedures.

All 11,022 target objects exist in the dependency graph. The 39 unresolved members are therefore member/procedure-resolution gaps, not missing target objects.

## 23 Query-object members

These 23 unresolved Query members are likely Query column reads rather than C/AL procedures. Query variables expose result columns as members after a successful `READ`; the current scanner classifies unknown members conservatively as unresolved procedure calls.

| Query object | Caller | Member names | Count |
|---|---|---|---:|
| Query 9060 | Table 9053 — CountOrders | `Count_Orders` | 1 |
| Query 21 | Codeunit 763 — CalculateAgedAccReceivable | `Sum_Remaining_Amt_LCY` | 1 |
| Query 1311 | Codeunit 1311 — CalcTop10CustomerSalesYTD | `Sum_Sales_LCY` | 1 |
| Query 7150 | Codeunit 7150 — UpdateAnalysisViewEntry | `PostingDate`, `ItemNo`, `SourceType`, `SourceNo`, `EntryType`, `LocationCode`, `ILEQuantity`, `InvoicedQuantity`, `SalesAmountActual`, `CostAmountActual`, `CostAmountNonInvtbl`, `SalesAmountExpected`, `CostAmountExpected` | 13 |
| Query 7300 | Page 9126 — FillTempTable | `Item_No`, `Variant_Code`, `Zone_Code`, `Bin_Code`, `Location_Code`, `Lot_No`, `Sum_Qty_Base` | 7 |
| **Total** | | | **23** |

**Next static improvement:** parse each Query object's `ELEMENTS` metadata and classify a member as `query_column_reference` only when its name matches an actual column in the target Query. Keep non-matching members unresolved.

## 16 Codeunit 9180 members

The remaining unresolved procedure-like members all target Codeunit 9180:

| Method | Occurrences |
|---|---:|
| `CheckSourceTypeID` | 5 |
| `CheckDataTypeAggregationCompliance` | 4 |
| `RequiredMeasureCode` | 2 |
| `GetQueryCountColumnName` | 2 |
| `ChartCustomization` | 1 |
| `BuildFilterText` | 1 |
| `FinalizeFilterText` | 1 |
| **Total** | **16** |

Callers are Codeunit 1 and Pages 9183/9188. The object itself is indexed, but these method names did not resolve to procedure nodes in the graph. Before changing resolution logic, compare the exact Codeunit 9180 source declarations with the `procedures` table and determine whether these are omitted procedure declarations, special platform methods, or source-index gaps.

## Evidence boundary

Do not relabel these 39 entries as successful procedure calls. Query column candidates must be verified against Query ELEMENTS metadata. Codeunit 9180 members must be verified against source and graph procedure declarations. None of these static references proves that the member was invoked at runtime.
undefined

**Follow-up note:** The 23 Query members listed above were provisional candidates. The scanner now parses Query `ELEMENTS` metadata and resolves only exact column-name matches; unmatched Query members remain unresolved. A fresh full-source artifact is pending.


## Follow-up classification correction

Full-source run 46531214704 (artifact 15433945405) reported 39 unresolved members. Review showed 23 of these are Query-variable member accesses, not C/AL procedure calls. The scanner now records unmatched Query members as query_member_reference_unverified, preserving the uncertainty without misreporting them as missing procedures. The remaining 16 are Codeunit 9180 procedure references and still require source/procedure-index investigation. A new full-source scan after commit acbc2735 is pending.
