"""Vercel ASGI entrypoint for the remote NAV MCP endpoint."""
from __future__ import annotations

import os
import sys
from pathlib import Path

# Keep remote MCP graph tracing within the Vercel function time budget.
# Local STDIO/CLI execution retains the broader defaults in nav_ai.agent.
os.environ.setdefault("NAV_MCP_TRACE_MAX_DEPTH", "2")
os.environ.setdefault("NAV_MCP_TRACE_MAX_NODES", "1000")
os.environ.setdefault("NAV_MCP_TRACE_INTERPROCEDURAL_DEPTH", "1")

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from nav_ai.mcp_http import create_http_app  # noqa: E402

app = create_http_app()
