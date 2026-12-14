FROM python:3.11-slim
WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
COPY pyproject.toml ./
COPY src/ ./src/
RUN python -m pip install --no-cache-dir -e ".[mcp]" uvicorn httpx
COPY data/ ./data/
COPY reports/ ./reports/
# A committed graph is not automatically source-bound. Validate an existing
# manifest, and explicitly retain legacy graphs as unbound evidence.
RUN python -c "import hashlib,json,pathlib; g=pathlib.Path('data/depgraph/datascrip/depgraph.db'); s=pathlib.Path('data/input/datascrip/datascrip.zip'); m=g.with_name('depgraph_manifest.json'); d=lambda p: hashlib.sha256(p.read_bytes()).hexdigest(); v=json.loads(m.read_text()) if m.is_file() else None; assert v is None or (v.get('schema_version')==1 and v.get('graph_sha256')==d(g) and v.get('source_zip_sha256')==d(s)), 'stale graph provenance in Docker build'; print('Docker graph provenance: verified' if v else 'Docker graph provenance: legacy unbound')"
# Bake a verified generation into the image. Failure keeps the prior deployment live.
COPY scripts/ ./scripts/
COPY .github/workflows/ ./.github/workflows/
COPY .github/actions/ ./.github/actions/
ARG RAILWAY_GIT_COMMIT_SHA
# Never stage an immutable generation without an explicit source identity.
# Railway build ARG propagation must be proven separately before promotion.
RUN case "${RAILWAY_GIT_COMMIT_SHA}" in ''|*[!0-9a-f]*) echo 'ERROR: valid RAILWAY_GIT_COMMIT_SHA build arg required' >&2; exit 1;; esac \
    && test "${#RAILWAY_GIT_COMMIT_SHA}" -eq 40
ENV NAV_SOURCE_COMMIT_SHA=${RAILWAY_GIT_COMMIT_SHA}
# The fingerprint implementation requires git blob objects; construct an ephemeral
# tree from the exact bytes copied into this image (not a source-commit claim).
RUN apt-get update && apt-get install -y --no-install-recommends git && rm -rf /var/lib/apt/lists/* \
    && git init -q && git config user.name "Stage15 Docker Snapshot" \
    && git config user.email "stage15-snapshot@localhost" \
    && git add -f pyproject.toml src data reports scripts .github/workflows .github/actions \
    && git commit -qm "Docker image input snapshot"
RUN python scripts/workflows/build_knowledge_generation.py --reconcile --store /app/knowledge --receipt /app/generation-receipt.json
ENV NAV_KB_GENERATION_RECEIPT=/app/generation-receipt.json
CMD ["sh", "-c", "exec uvicorn nav_ai.mcp_http:create_http_app --factory --host 0.0.0.0 --port ${PORT:-8000}"]
