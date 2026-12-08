# Pipeline Operations and Artifact Lifecycle

This document describes the repository's current GitHub Actions execution model, the source-object cache, candidate-inventory pipeline, artifact lifecycle, recovery rules, and operator procedures. It complements [AUTONOMOUS_EXECUTION.md](./AUTONOMOUS_EXECUTION.md), [CHATGPT_AUTONOMOUS_EXECUTION.md](./CHATGPT_AUTONOMOUS_EXECUTION.md), [INCREMENTAL_ANALYSIS.md](./INCREMENTAL_ANALYSIS.md), [HANDOFF.md](../HANDOFF.md), and [WORKFLOW_FAILURES.md](../WORKFLOW_FAILURES.md).

## 1. Operating principles

- The `datascrip` branch is the active integration branch.
- Static source analysis, dependency relationships, control-flow evidence, data-flow evidence, supplied configuration/snapshots, and actual NAV runtime evidence are separate evidence levels. A static trace never proves that NAV executed a branch or committed a transaction.
- Long-running NAV analysis belongs in GitHub Actions. The autonomous project runner is a manual orchestrator, not a continuously running agent.
- Workflows must pin and verify the exact source revision and analysis fingerprints used to create artifacts.
- Reuse is allowed only after validating artifact provenance, schema/manifest contract, fingerprint, and digest. A filename or successful download alone is not proof of validity.
- Candidate inventory is resumable. Completed candidates for the same analysis fingerprint can be reused; missing, stale, mismatched, or unverifiable results must remain pending.
- Cleanup must not delete source inputs, committed reports/registries, or unrelated artifacts unless the operator explicitly selects repository-wide deletion.

## 2. Workflow map

| Workflow | Purpose | Trigger / role |
|---|---|---|
| `NAV Autonomous Project Runner` | Inspect pipeline state, advance only eligible next stages, and synchronize deterministic execution documentation | Manual dispatch; requires `manual_confirmation=yes` |
| `NAV Agent Tests` (`python-tests.yml`) | Run deterministic Python regression tests and provide the test attestation required by downstream source-cache operations | Push / manual, as defined in workflow |
| `NAV Datascrip Source Object Cache` | Build and publish the verified per-object source snapshot for an exact source archive fingerprint | Source ZIP change or gated manual dispatch |
| `NAV Incremental Source Analysis` | Ingest source changes and rebuild/refresh derived indexes and analysis evidence | Source-cache handoff / configured source changes |
| `Datascrip Global Analysis` | Produce the source-wide analysis package consumed by candidate inventory | Explicit pipeline stage |
| `NAV Datascrip Candidate-Level Business Process Inventory - Hardened` | Plan, trace, resume, aggregate, and persist candidate reports | Manual dispatch with a successful Global Analysis run ID |
| `NAV Extended Entry-point Validation` | Validate extended entry-point extraction against the full source export | Explicit validation stage |
| `NAV Artifact Cleanup` | Retention-based cleanup of eligible old artifacts | Scheduled and manual; dry-run by default |
| `Cleanup Datascrip Global Analysis and Inventory Artifacts` | Selective cleanup of Global Analysis, candidate-inventory, debug, or all repository artifacts | Manual; dry-run by default |

Workflow names and implementation are authoritative in `.github/workflows/`. This table is an operator map, not a promise that every workflow is currently enabled or has a successful run on the current HEAD.

## 3. Autonomous Project Runner

The runner is intentionally manual-only. A dispatch without `manual_confirmation=yes` does not advance the pipeline. Its orchestration job checks current workflow state and dispatches an eligible next stage rather than blindly launching every workflow.

The runner has three responsibilities:

1. **Orchestrate** — inspect the latest source/test/analysis/inventory evidence and choose the next valid stage.
2. **Synchronize project documents** — publish a deterministic execution snapshot to the project documentation files after the orchestration job.
3. **Report failure** — leave a warning and point the operator to the run logs if orchestration or documentation synchronization fails.

The runner's concurrency group is `nav-autonomous-project-runner` with `cancel-in-progress: false`. This prevents a second runner from cancelling an active one; it does not guarantee that a GitHub-hosted runner is immediately available.

### Start the runner

In GitHub, open **Actions → NAV Autonomous Project Runner → Run workflow**. Select the `datascrip` branch and set `manual_confirmation` to `yes` only when intentionally starting the pipeline.

Do not use a push to documentation-only or AI-only files as a substitute for an intentional pipeline dispatch. The workflow is manual-only by design.

## 4. Source-object cache

The reusable source cache is a per-object extraction of the NAV source ZIP, stored under `.cache/nav-source-objects` during a workflow. It is not the same as a workflow artifact and it is not the same as the GitHub Actions dependency cache.

### Cache identity

The composite action `.github/actions/restore-nav-source-object-cache/action.yml` calculates:

- SHA-256 of the exact source ZIP (or validates a supplied SHA-256);
- a builder fingerprint from `scripts/verify_inventory_fingerprint.py --kind source-object`;
- a canonical key with the form `nav-source-objects-v4-<source-sha256>-<builder-fingerprint>`.

The restored cache is verified against the expected source SHA-256 by `scripts/tests/nav_source_object_cache.py verify`. A cache hit is not accepted as ready until verification succeeds.

### Producer and consumer separation

- `NAV Datascrip Source Object Cache` is the dedicated producer. It may build on a cache miss, verify the snapshot, package the enriched source bundle, upload it, and dispatch Incremental Source Analysis.
- Consumer workflows restore and verify the exact cache. They fail closed when the required snapshot is unavailable; they do not independently create competing cache entries.
- The producer requires a successful NAV Agent Tests attestation for manual runs and code-changing pushes. The run ID, workflow path, branch, conclusion, and tested commit SHA are checked before the downstream dispatch.
- Cache save logic in `.github/cache-client/cache.mjs` treats the cache library's best-effort return behavior carefully: it retries transient save failures, checks for an already-existing exact key, and performs an immediate restore plus file-manifest comparison before reporting a verified save.

Changing source content or cache-builder logic changes the canonical key. Do not manually copy an old cache directory into a new key or bypass the verification action.

## 5. Candidate-level business-process inventory

The hardened inventory workflow is a resumable, multi-job pipeline:

1. **Prepare** validates the supplied successful Global Analysis run, discovers the matching analysis fingerprint, downloads and verifies the immutable Global Analysis artifact, checks the extended-validation gate, discovers prior candidate artifacts, validates reusable manifests, and constructs the pending candidate matrix.
2. **Bootstrap** prepares a shared Python environment and makes the verified source-object cache available to workers.
3. **Workers** process candidate shards. The configured maximum is 25 candidates per shard, with up to six shards running in parallel; each worker traces candidates in parallel with a maximum of six local workers. Worker jobs have a six-hour timeout and preserve diagnostics even when tracing fails.
4. **Aggregate** downloads current-run candidate ZIPs with explicit API pagination, retrieves reusable ZIPs from the validated reuse index, verifies and merges candidate results into the durable registry, builds the consolidated inventory summary, and commits generated registry/report updates.
5. **Finalize** publishes authoritative run/job status.
6. **Report failure** records diagnostics when required stages fail.

### Dispatch inputs

- `global_analysis_run_id` is required and must identify a successful Global Analysis run that matches the expected current source and analysis fingerprints.
- `candidate_ids` optionally restricts work to exact candidate object IDs. Empty means automatic pending-candidate selection.
- `skip_completed_candidate` defaults to true and skips results completed for the same fingerprint.
- `max_candidate_per_shard` is limited to 1–25 and defaults to 25.

### Reuse and completion rules

A candidate is reusable only when its manifest and artifact can be validated against the current analysis identity. The pipeline supports a mixture of per-candidate ZIP artifacts and durable-registry-backed candidate results. It validates manifest fields, artifact metadata, and content digests before accepting reuse. Artifact-index API requests and downloads use bounded retry behavior where implemented.

A completed candidate is not necessarily required to have a currently retained ZIP if its durable registry entry and report files satisfy the implemented reuse contract. Conversely, an artifact that exists but fails provenance or digest validation must not be counted as complete.

The aggregate inventory is the consolidated view; worker shard summaries and progress files are intermediate evidence. Do not treat a partial batch report as the complete 785-candidate inventory.

### Candidate outputs

The durable outputs are maintained under `reports/datascrip/business_process/`, including the candidate manifest/progress data, per-candidate reports, cohort/batch summaries, and consolidated inventory summary. The workflow also maintains the machine-readable registry used by the read-only Candidate Result tools. Generated reports are static analysis evidence and retain their bounded-trace limitations.

## 6. Artifact lifecycle and cleanup

There are two cleanup workflows with different scopes.

### Retention-based cleanup

`NAV Artifact Cleanup` uses `retention_days` (default 14) and `dry_run` (default true). It evaluates eligible artifacts and protects configured artifact-name prefixes. Run it in dry-run mode first, inspect the summary, then dispatch again with dry-run disabled if the deletion list is correct.

### Selective Datascrip cleanup

`Cleanup Datascrip Global Analysis and Inventory Artifacts` has these controls:

- `dry_run` — defaults to true;
- `delete_global_analysis` — select Global Analysis artifacts;
- `delete_candidate_inventory` — select candidate inventory and parallel inventory artifacts;
- `delete_debug` — select Debug Single Candidate artifacts;
- `delete_all_artifacts` — explicitly include all repository artifacts and override group selection;
- `confirmation` — type `DELETE` for selected groups, or `DELETE ALL` for repository-wide deletion.

Always preview first. Repository-wide deletion can remove unrelated workflow artifacts and should be exceptional. These workflows delete Actions artifacts; they do not delete the committed files under `reports/`, `data/`, or the Git repository history.

### Clear GitHub Actions cache separately

Actions cache entries are distinct from workflow artifacts. To delete every Actions cache entry for this repository with GitHub CLI:

```powershell
gh auth status
gh cache delete --all --repo ayabenz/nav2015-agent --succeed-on-no-caches
```

Verify the result:

```powershell
gh cache list --repo ayabenz/nav2015-agent --limit 100
```

The cleanup workflows above manage artifacts, not all Actions cache entries. Deleting cache entries does not remove workflow runs or unblock a queued run by itself.

## 7. Queued runs, concurrency, and recovery

A run can remain queued because of runner availability, account/repository concurrency limits, an active run holding a concurrency group, or workflow-level dependency conditions. Cache/artifact cleanup is not a general queue-reset mechanism.

When a run remains queued:

1. Inspect its event, branch, workflow, and queued timestamp.
2. Inspect the repository's active runs and the jobs/concurrency groups that may be holding capacity.
3. Determine whether it is still relevant to the current `datascrip` HEAD. Stale queued Global Analysis runs must not authorize inventory work for a newer source revision.
4. Cancel only runs confirmed obsolete or duplicate; preserve useful logs from failed runs.
5. Re-dispatch through the intended gated entry point after confirming that the exact source SHA, test attestation, and analysis fingerprint are available.

The hardened candidate workflow validates the Global Analysis run against the current expected fingerprint and rejects stale or mismatched provenance. Recovery logic should restart from the earliest missing valid stage, not bypass the NAV Tests or Extended Validation gates.

Do not force-cancel an active run merely because another run is queued. The inventory workflow intentionally uses `cancel-in-progress: false` to protect expensive multi-shard work.

## 8. Operational verification checklist

Before declaring a pipeline cycle complete, verify:

- [ ] The source revision is the intended `datascrip` HEAD.
- [ ] NAV Agent Tests succeeded for the exact commit required by the producer gate.
- [ ] Source archive SHA-256 and source-object cache builder fingerprint match the expected values.
- [ ] Global Analysis succeeded and its artifact provenance matches the current source and analysis fingerprints.
- [ ] Extended Validation is successful for the source/code revision required by the inventory gate.
- [ ] Candidate manifests and ZIPs pass schema, provenance, and digest checks before reuse.
- [ ] Candidate progress has no unexplained pending, failed, or mismatched entries.
- [ ] The aggregate summary and durable registry agree on total, completed, and remaining candidates.
- [ ] The final workflow status is successful; a successful individual worker is not sufficient.
- [ ] The final documentation snapshot records the verified run IDs, commit SHA, test counts, inventory coverage, and any remaining limitations.

## 9. Troubleshooting quick reference

| Symptom | First checks |
|---|---|
| Workflow remains Queued | Runner availability, active concurrency group, stale/duplicate runs, branch and event |
| Source cache miss | Source ZIP SHA-256, builder fingerprint, producer run, exact cache key |
| Source cache verification fails | Manifest, object count, source SHA, builder revision; rebuild only in producer |
| Candidate inventory rejects Global Analysis | Run conclusion, branch, source SHA, analysis fingerprint, Extended Validation attestation |
| Candidate artifact cannot be reused | Manifest schema, candidate identity, fingerprint, artifact ID, ZIP digest, report/registry contract |
| Aggregate has fewer candidates than expected | Worker diagnostics, explicit artifact pagination, reusable artifact index, registry/report validation |
| Cleanup removed expected downloadable files | Check artifact retention/deletion history; committed reports and registry are separate from Actions artifacts |
| Deleting cache did not unblock Queued | Investigate runner and concurrency state; cache deletion does not control scheduling |

## 10. Security and evidence boundaries

- Keep GitHub tokens, MCP bearer tokens, provider API keys, and other credentials out of source files, artifacts, logs, and documentation.
- Workflows should use least-privilege permissions and scoped runtime credentials.
- Candidate tracing and all Agent/MCP query tools are static/read-only. No NAV database write, posting, or runtime execution is implied.
- Keep generated artifacts and logs only as long as operationally useful; preserve the canonical reports/registry and the evidence needed to reproduce or audit a result.
