FROM python:3.11-slim
WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
COPY pyproject.toml ./
COPY src/ ./src/
RUN python -m pip install --no-cache-dir -e ".[mcp]" uvicorn
COPY data/ ./data/
COPY reports/ ./reports/
# A committed graph is not automatically source-bound. Validate an existing
# manifest, and explicitly retain legacy graphs as unbound evidence.
RUN python -c "import hashlib,json,pathlib; g=pathlib.Path('data/depgraph/datascrip/depgraph.db'); s=pathlib.Path('data/input/datascrip/datascrip.zip'); m=g.with_name('depgraph_manifest.json'); d=lambda p: hashlib.sha256(p.read_bytes()).hexdigest(); v=json.loads(m.read_text()) if m.is_file() else None; assert v is None or (v.get('schema_version')==1 and v.get('graph_sha256')==d(g) and v.get('source_zip_sha256')==d(s)), 'stale graph provenance in Docker build'; print('Docker graph provenance: verified' if v else 'Docker graph provenance: legacy unbound')"
# Build the missing symbol index from the committed Datascrip source archive.
# This does not modify source files, analyzer fingerprints, or candidate inventory.
RUN python -m nav_ai.analysis.search index --company datascrip --incremental data/input/datascrip/datascrip.zip
CMD ["sh", "-c", "exec uvicorn nav_ai.mcp_http:create_http_app --factory --host 0.0.0.0 --port ${PORT:-8000}"]
