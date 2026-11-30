# Datascrip Table Field Trigger Extraction Audit

**Validation run:** [46528341108](https://github.com/ayabenz/nav2015-agent/actions/runs/46528341108)  
**Validated commit:** `d7bb2168411ab2e8f91d4c0b107206c329db722f`  
**Artifact ID:** `15430049064`

## Corrected extraction totals

| Measure | Count |
|---|---:|
| All Table field triggers | 4,157 |
| OnValidate | 3,609 |
| OnLookup | 548 |
| Branch/control-flow call mappings | 2,353 |
| CUSTOM Table field triggers | 280 |
| CUSTOM OnValidate | 238 |
| CUSTOM OnLookup | 42 |
| CUSTOM triggers with branch-call mappings | 157 |
| CUSTOM Tables containing triggers | 24 |
| Extracted trigger bodies containing only `VAR` | 0 |

The previous scan found 1,512 triggers and was incomplete. It treated indented `BEGIN` lines as section headers, so later field declarations could be skipped. It also stopped at `VAR` when a trigger declared local variables before its executable body. A previous artifact audit found 361 bodies containing only `VAR`, including 26 CUSTOM triggers.

The corrected parser:
1. Recognizes NAV export section headers at the exact two-space indentation.
2. Continues through local `VAR` declarations to the executable `BEGIN/CASE` block.
3. Tracks nested `BEGIN/CASE ... END` structure.
4. Keeps each field's OnValidate/OnLookup body and source line span separate.

## CUSTOM Table coverage

| Table | OnValidate | OnLookup | Branch mappings |
|---|---:|---:|---:|
| 50001 | 2 | 0 | 2 |
| 50003 | 28 | 4 | 12 |
| 50004 | 14 | 2 | 10 |
| 50005 | 1 | 0 | 1 |
| 50008 | 10 | 3 | 11 |
| 50009 | 0 | 1 | 0 |
| 50010 | 2 | 0 | 2 |
| 50013 | 16 | 2 | 15 |
| 50014 | 6 | 3 | 9 |
| 50022 | 2 | 0 | 0 |
| 50025 | 7 | 2 | 9 |
| 50026 | 16 | 2 | 10 |
| 50031 | 11 | 2 | 11 |
| 50032 | 20 | 0 | 11 |
| 50037 | 10 | 4 | 10 |
| 50043 | 20 | 4 | 5 |
| 50044 | 6 | 2 | 3 |
| 50045 | 7 | 0 | 5 |
| 50046 | 8 | 3 | 0 |
| 50050 | 7 | 2 | 9 |
| 50059 | 1 | 0 | 0 |
| 50060 | 28 | 4 | 12 |
| 50061 | 14 | 2 | 10 |
| 50064 | 2 | 0 | 0 |
| **Total** | **238** | **42** | **157** |

### High-volume examples

- **Table 50003**: 32 triggers, 12 branch-call mappings; includes Sell-to Customer No., No., Bill-to Customer No., and other document-header fields.
- **Table 50060**: 32 triggers, 12 mappings; similar document-header validation surface.
- **Table 50043**: 24 triggers, 5 mappings; includes bill-to and ship-to field validation.
- **Table 50032**: 20 triggers, 11 mappings; includes Weight, Item No., Description, and Quantity.
- **Table 50013**: 18 triggers, 15 mappings; includes No., Document Type, Requester, and From Location.

## How to use the artifact

The full `extended_entrypoints.json` contains, for each trigger:
- Table ID/name and field ID/name.
- Trigger kind (OnValidate or OnLookup).
- Source archive path and line start/end.
- Extracted trigger body.
- Field metadata and the Table field catalog.
- Static control-flow nodes and branch effects.
- Branch-specific call mappings and condition field references.

Artifact ZIP: [Download from GitHub Actions run 46528341108](https://github.com/ayabenz/nav2015-agent/actions/runs/46528341108).

## Evidence boundary

These are complete static source declarations and static control-flow/call mappings from the exported object source. They do not prove that a trigger fires in NAV, which caller path invokes it, what database values are present, or whether a transaction commits. Individual runtime verification still requires the matching non-production NAV 2015 environment.
