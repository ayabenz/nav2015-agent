# MCP Knowledge & Staging — private GHCR deployment

## Scope and acceptance

The verified Hardened generation is `50504606182`, the BPR receipt is
`reports/datascrip/business_process/verified_aggregate_bpr/verified-bpr-receipt.json`,
and the reusable MCP-only native catalog is GitHub Actions artifact
`17347015244` from run `50578154541`. The catalog has 785 native
candidate projections, a global SQLite FTS index, and exact SHA-256
source/analysis identity. These are *not* NAV runtime execution proofs.

The workflow `.github/workflows/mcp-knowledge-staging.yml` now uses:

1. Exact BPR/Hardened provenance and fingerprint checks, with guarded
   cross-branch reuse for the known integrated premerge generation.
2. Staging-scoped `RAILWAY_STAGING_TOKEN` preflight; **never** use the
   production `secrets.RAILWAY_TOKEN`.
3. GHCR package visibility verification **before downloading** native
   candidate files.
4. GitHub Actions Docker Buildx, private GHCR push, and output by
   immutable `ghcr.io/ayabenz/nav2015-agent-mcp-private@sha256:...` digest.
5. Only Railway `staging` service source update by digest, followed by
   authenticated remote BPR and native SQLite validation.

The previous `railway up` uploaded 330,531,477 bytes and failed
Cloudflare HTTP 413. It is removed from the deployment path. Production
automatic rebuild and promotion remain disabled.

## Security: private GHCR bootstrap

**The repository itself is public.** A metadata-only bootstrap
`ghcr.io/ayabenz/nav2015-agent-mcp:visibility-probe-50582892673`
created a **public** package; the workflow stopped at visibility check
**before pushing any NAV knowledge**. GitHub does not allow changing
a public container package back to private. Do **not** publish NAV
source/code/evidence to that package.

The replacement is the *new*, distinct
`ghcr.io/ayabenz/nav2015-agent-mcp-private` package. Create/use a
GitHub personal access token (classic) owned by `ayabenz`, with the
minimum GHCR `write:packages` and `read:packages` scopes, and save
it in **GitHub Actions secret `GHCR_PRIVATE_PUSH_TOKEN`** (never commit
or paste the token into logs or chat).

The workflow uses this token to create a harmless unlinked metadata-only
package first if it does not already exist. It checks GitHub's
`/user/packages/container/nav2015-agent-mcp-private` API for exact
`visibility == private` before it is allowed to retrieve or push
the proprietary NAV data. A missing/invalid token, public package,
missing API permissions, or uninspectable visibility fails closed.

Private GHCR packages must also be configured for Railway image pulls:
in the **Railway staging** service Settings → Source → Registry
Credentials, configure a classic GitHub PAT with **`read:packages`**
permission. Railway requires private-registry support (Pro or an
eligible plan). This credential is *not* `RAILWAY_STAGING_TOKEN`.
If Railway requires a service source change to reveal the credential
configuration, make that change only in the staging environment
and keep it staged until credentials are ready.

After both credentials are provisioned, re-run the
`MCP Knowledge & Staging` workflow on `datascrip` using the existing
verified catalog. Its `ghcr-privacy` step must emit
`GHCR_PRIVATE_PACKAGE_PRE_DOWNLOAD_PASS`; publication must produce
`MCP_PRIVATE_GHCR_IMAGE_READY` with an immutable digest. Railway
deployment is accepted only after successful remote authenticated
validation of all 8 BPR artifacts and genuine native samples, and
anonymous HTTP 401. No Hardened rebuild is necessary.

## Verified evidence and unresolved gates

- BPR 8/8 and native candidate 785/785 provenance: verified in
  previous workflow `50578154541` assemble and artifact `17347015244`.
- Railway staging scoped token preflight: verified in workflow
  `50582162547` and subsequent runs.
- Legacy large Railway upload: failed HTTP 413; not an accepted deploy.
- GHCR public package safety gate: workflow `50582892673` failed
  deliberately before proprietary data publication.
- New private GHCR image build, registry access, Railway pull, staging
  source-switch, and authenticated native MCP E2E: **PENDING** until
  `GHCR_PRIVATE_PUSH_TOKEN` and Railway staging GHCR read credentials
  are available and the actual CI results pass.
- Production deployment and OAuth source: unchanged; do not enable
  automatic production rebuild or promote without separate acceptance.
