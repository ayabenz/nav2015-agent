"""Vercel ASGI entrypoint for the remote NAV MCP endpoint."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from nav_ai.mcp_http import create_http_app  # noqa: E402

app = create_http_app()
