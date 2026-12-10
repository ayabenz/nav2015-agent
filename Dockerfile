FROM python:3.11-slim
WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
COPY pyproject.toml ./
COPY src/ ./src/
RUN python -m pip install --no-cache-dir -e ".[mcp]" uvicorn
COPY data/ ./data/
COPY reports/ ./reports/
# Build the missing symbol index from the committed Datascrip source archive.
# This does not modify source files, analyzer fingerprints, or candidate inventory.
RUN python -m nav_ai.analysis.search index --company datascrip --incremental data/input/datascrip/datascrip.zip
CMD ["sh", "-c", "exec uvicorn nav_ai.mcp_http:create_http_app --factory --host 0.0.0.0 --port ${PORT:-8000}"]
