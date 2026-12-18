# Hardened SQLite integration checkpoint — 2026-12-18

- Branch: datascrip
- Imported guarded SQLite aggregate modules and builder path: 65644c7e2fa9900f25efab0439867b0ffbd3dfa5
- Focused regression trigger: 37f3dc1a448e72fb80e290cf79a0ee80a0572c7e
- Focused CI: https://github.com/ayabenz/nav2015-agent/actions/runs/50271163305 SUCCESS
- Original integration evidence: https://github.com/ayabenz/nav2015-agent/actions/runs/50239460196 (2 candidate exact A/B, not 785)
- Full rebuild Hardened: https://github.com/ayabenz/nav2015-agent/actions/runs/50268998858 FAILED; 32/32 workers SUCCESS; Aggregate failed in revalidate candidate lifecycle plan before ZIP consumption: "Candidate lifecycle plan differs from prepare job outputs".
- Preserve immutable successful worker artifacts and retry Aggregate/recovery only after diagnosing exact mismatched lifecycle fields. Do not retrace.
- SQLite mode NAV_SUMMARY_EXPERIMENTAL_SQLITE_DIR is opt-in; not enabled by default. No verified 785/785 canonical SQLite conversion + aggregate parity; no production release.
- Follow-up gate: prove exact source/analysis/Global fingerprint, original ZIP SHA256, 785 canonical SQLite and 27/17 fields, aggregate equality, peak RSS; run authenticated deployment + rollback acceptance before promotion.
- Keep automatic_production_rebuild=false and production promotion disabled. Do not bypass pinned snapshot or Stage 15 acceptance checks.
