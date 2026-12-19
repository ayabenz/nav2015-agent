# Native Candidate SQLite + Global Candidate Catalog

## Purpose

Provide MCP with the **full original candidate analysis**, without copying every
procedure, condition and cached analysis object into a monolithic 14.28 GB
Knowledge SQLite. The monolithic build remains available as historical/fallback
evidence and is not modified by this implementation.

## Immutable evidence flow

1. Hardened or Hardened Testing produces immutable per-candidate ZIPs.
2. `build_candidate_catalog.py` validates the successful producer run,
   consolidated manifest, per-artifact GitHub digest, and nested candidate ZIP SHA.
3. Each candidate's native `objects/<slug>.sqlite` is copied unchanged. For
   structural objects with legacy JSON, the builder converts the JSON into the
   same per-candidate SQLite field/member schema. The extra structural JSON
   sidecar, where present alongside SQLite, is preserved.
4. `catalog.sqlite` contains candidate ID, provenance, file SHA-256, size,
   every native top-level field with member count, plus bounded FTS5 search
   rows for procedure identifiers and cross-object references.
5. MCP opens the relevant candidate SQLite **read-only** after verifying
   its full file SHA-256; it can browse every field and every member, including
   checkpoint and non-search-indexed payloads, without a truncated result.
6. Retrieval returns `evidence_sha256` of the exact JSON member value,
   `candidate_zip_sha256`, source and analysis fingerprint and supports
   deterministic `offset` pagination.

## Runtime configuration

```text
NAV_CANDIDATE_CATALOG_DIR=/knowledge/native-candidates
```

The directory must contain `catalog.sqlite`, `receipt.json`,
`candidates/*.sqlite`, and `structural/*.json` if needed. Do not set
`NAV_CANDIDATE_CATALOG_DIR` until all native files and the catalog pass
integrity and generation checks. Never combine candidates from two source
or analysis generations. Publish a new directory atomically; retain the
previous directory for rollback.

New MCP tools:
- `search_native_candidate_catalog`
- `list_native_candidate_sections`
- `list_native_candidate_records`
- `get_native_candidate_evidence`

Existing `search_candidate_knowledge` prefers the catalog when
`NAV_CANDIDATE_CATALOG_DIR` is configured; if it is absent it uses the
existing monolithic knowledge database.

## Reproduce from existing producer

Run in a GitHub Actions runner with `GH_TOKEN` and `GH_REPOSITORY`:

```sh
python scripts/workflows/build_candidate_catalog.py \
  --run-id 50352287034 --candidate 'Codeunit 80' \
  --output-dir knowledge/native-candidates
```

Omit `--candidate` to rebuild the whole catalog from **existing** 785
immutable candidate artifacts. Neither command runs new tracing. The
output directory must not exist (immutable generation staging).

Use workflow `NAV Native Candidate Catalog (Testing)` and its separate
`.github/nav-native-catalog-request.json` trigger. The full 785 run,
runtime storage, authenticated remote MCP, generation deployment and rollback
are independent acceptance gates. The testing workflow does not automatically
deploy or enable production rebuild.

## Boundaries

- The small catalog is a **discovery index**, not a replacement for the
  native candidate detail; an unindexed member remains available by
  section/ordinal.
- FTS5 indexes bounded identifying strings, not arbitrary nested payloads.
  For high-precision condition questions, browse related procedures and
  their nested `condition_analysis` structures in the original native SQLite.
- Traversal checkpoints are operational and need not be searched by FTS5,
  but are preserved in native candidate evidence when present.
- GitHub Actions artifacts are retention-limited. Permanent hosting and
  authenticated remote retrieval require explicit staging promotion and
  checksum-verified durable storage.
