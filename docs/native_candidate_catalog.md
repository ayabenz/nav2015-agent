## Strict internal vs MCP split (2026-12-19)

The two consumers have different immutable data contracts:

| Consumer | Storage | Included | Excluded |
| --- | --- | --- | --- |
| Internal worker lifecycle | Original SHA-verified nested ZIP in GitHub artifact, referenced by `internal/artifact-references.json` | Full native v1 candidate detail, `traversal_checkpoint`, `local_analysis_cache` and `condition_cache` nested in checkpoint, progress and debugging inputs | Nothing from the original analysis |
| MCP read-only retrieval | Compressed native v2 SQLite in `candidates/<slug>.sqlite` plus `catalog.sqlite` | All original sections except operational-only `traversal_checkpoint`; complete procedures, conditions, interprocedural analysis, call graph and dependencies | `traversal_checkpoint` (includes internal resume state and caches) |

The original internal candidate ZIP **is not copied** into the MCP deployment
artifact. The compact MCP SQLite projection is generated from that ZIP with
byte-for-byte parity checks on every included member. Original immutable ZIP
provenance is captured in the catalog, receipt and internal artifact reference.

CI publishes two distinct artifacts, `nav-mcp-candidate-evidence-<run>`
and `nav-internal-candidate-references-<run>`. The latter holds provenance
pointers, **not** the large original checkpoint; the actual checkpoint remains
in the verified, retention-limited worker ZIP. In production, internal
artifact references and ZIP storage require a separate persistent retention
policy; only the MCP artifact should be mounted into the remote service.

The exclusion list is explicit and shared by all candidate projections.
A new internal-only field must be added deliberately, with parity and MCP
visibility tests, before promotion. The full 785-candidate rebuild must
validate that every knowledge-relevant field remains visible to the MCP
and that no internal-only field leaked.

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
- `read_native_candidate_evidence_by_ordinal`

Existing `search_indexed_candidate_evidence` prefers the catalog when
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
