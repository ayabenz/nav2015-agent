FROM python:3.11-slim
# Some lifecycle provenance helpers invoke git during image construction.
# Install the executable; repository-independent fingerprints still use
# NAV_FINGERPRINT_BUILD_TREE=1 because .git is not shipped in the image.
RUN apt-get update && apt-get install -y --no-install-recommends git ca-certificates && rm -rf /var/lib/apt/lists/*
WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
COPY pyproject.toml ./
COPY src/ ./src/
RUN python -m pip install --no-cache-dir -e ".[mcp]" uvicorn httpx
COPY data/ ./data/
# Build an immutable per-company full procedure/trigger body FTS index from
# original NAV archives. No query/object/business mapping and no Hardened rebuild.
RUN python -c "from pathlib import Path; from nav_ai.source_body_index import build_source_body_index; root=Path('data/input'); archives=[p for p in sorted(root.glob('*/*.zip')) if p.stem==p.parent.name]; assert archives, 'original NAV source archives required'; [print(build_source_body_index(p,Path('data/search')/p.parent.name/'source_body.db')) for p in archives]"
COPY reports/ ./reports/
# A committed graph is not automatically source-bound. Validate an existing
# manifest, and explicitly retain legacy graphs as unbound evidence.
RUN python -c "import hashlib,json,pathlib; g=pathlib.Path('data/depgraph/datascrip/depgraph.db'); s=pathlib.Path('data/input/datascrip/datascrip.zip'); m=g.with_name('depgraph_manifest.json'); d=lambda p: hashlib.sha256(p.read_bytes()).hexdigest(); v=json.loads(m.read_text()) if m.is_file() else None; assert v is None or (v.get('schema_version')==1 and v.get('graph_sha256')==d(g) and v.get('source_zip_sha256')==d(s)), 'stale graph provenance in Docker build'; print('Docker graph provenance: verified' if v else 'Docker graph provenance: legacy unbound')"
# Bake a verified generation into the image. Failure keeps the prior deployment live.
COPY scripts/ ./scripts/
COPY .github/workflows/ ./.github/workflows/
RUN NAV_FINGERPRINT_BUILD_TREE=1 python scripts/workflows/build_knowledge_generation.py --store /app/knowledge --receipt /app/generation-receipt.json
ENV NAV_KB_GENERATION_RECEIPT=/app/generation-receipt.json
CMD ["sh", "-c", "exec uvicorn nav_ai.mcp_http:create_http_app --factory --host 0.0.0.0 --port ${PORT:-8000}"]
