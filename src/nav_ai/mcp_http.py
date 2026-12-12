"""Authenticated Streamable HTTP adapter for remote MCP deployments."""
from __future__ import annotations

import hmac
import os
from typing import Any, Awaitable, Callable

from mcp.server.transport_security import TransportSecuritySettings

from .mcp_server import create_server


class BearerTokenMiddleware:
    """Fail-closed bearer authentication for the remote MCP endpoint."""

    def __init__(self, app: Any, token_env: str = "NAV_MCP_BEARER_TOKEN") -> None:
        self.app = app
        self.token_env = token_env
        from .knowledge_snapshot import KnowledgeSnapshot
        self.knowledge_snapshot = KnowledgeSnapshot.configured()

    async def __call__(self, scope: dict[str, Any], receive: Callable[..., Awaitable[Any]], send: Callable[..., Awaitable[Any]]) -> None:
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return

        configured = os.environ.get(self.token_env, "")
        headers = {key.lower(): value for key, value in scope.get("headers", [])}
        supplied = headers.get(b"authorization", b"").decode("latin-1")
        expected = f"Bearer {configured}" if configured else ""

        if not configured:
            status = 503
            body = b'{"error":"remote MCP authentication is not configured"}'
            extra_headers = [(b"content-type", b"application/json")]
        elif not hmac.compare_digest(supplied, expected):
            status = 401
            body = b'{"error":"unauthorized"}'
            extra_headers = [
                (b"content-type", b"application/json"),
                (b"www-authenticate", b"Bearer"),
            ]
        else:
            health_check = (
                scope.get("method") == "GET"
                and headers.get(b"x-nav-mcp-health-check") == b"1"
            )
            if health_check:
                import json
                health = {
                    "status": "ok",
                    "commit_sha": os.environ.get("NAV_DEPLOYMENT_COMMIT_SHA") or os.environ.get("RAILWAY_GIT_COMMIT_SHA", ""),
                }
                if headers.get(b"x-nav-mcp-graph-attestation") == b"1":
                    import hashlib
                    from pathlib import Path
                    graph = Path("data/depgraph/datascrip/depgraph.db")
                    source = Path("data/input/datascrip/datascrip.zip")
                    manifest = graph.with_name("depgraph_manifest.json")
                    attestation = {"status": "unbound", "graph_sha256": None,
                                   "source_zip_sha256": None}
                    try:
                        if graph.is_file() and source.is_file() and manifest.is_file():
                            record = json.loads(manifest.read_text(encoding="utf-8"))
                            digest = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
                            attestation["graph_sha256"] = digest(graph)
                            attestation["source_zip_sha256"] = digest(source)
                            if (record.get("schema_version") == 1
                                    and record.get("graph_sha256") == attestation["graph_sha256"]
                                    and record.get("source_zip_sha256") == attestation["source_zip_sha256"]):
                                attestation["status"] = "verified"
                            else:
                                attestation["status"] = "mismatch"
                    except (OSError, ValueError, TypeError):
                        attestation["status"] = "invalid"
                    health["graph_attestation"] = attestation
                if self.knowledge_snapshot:
                    health["knowledge_generation"] = self.knowledge_snapshot.generation
                    health["knowledge_snapshot"] = self.knowledge_snapshot.snapshot
                body = json.dumps(health).encode("utf-8")
                # Attestation is authenticated and opt-in; ordinary health remains stable.
                # The runtime digest validates deployed bytes, not MCP tool consumption.
                await send({
                    "type": "http.response.start",
                    "status": 200,
                    "headers": [
                        (b"content-type", b"application/json"),
                        (b"content-length", str(len(body)).encode("ascii")),
                        (b"cache-control", b"no-store"),
                    ],
                })
                await send({"type": "http.response.body", "body": body})
                return
            if scope.get("method") == "GET":
                # Stateless Streamable HTTP has no server-initiated SSE channel.
                # Return 405 instead of opening an idle stream that can make
                # remote clients time out before sending POST initialize.
                body = b'{"error":"GET is not supported by this stateless MCP endpoint; use POST"}'
                await send({
                    "type": "http.response.start",
                    "status": 405,
                    "headers": [
                        (b"content-type", b"application/json"),
                        (b"allow", b"POST"),
                        (b"content-length", str(len(body)).encode("ascii")),
                        (b"cache-control", b"no-store"),
                    ],
                })
                await send({"type": "http.response.body", "body": body})
                return
            # This ASGI app exposes one MCP route only. A reverse proxy may
            # preserve a public prefix such as /api, so normalize POST requests
            # to the transport root before Starlette route matching.
            if scope.get("method") == "POST":
                scope["path"] = "/"
                scope["raw_path"] = b"/"
                scope["root_path"] = ""
            await self.app(scope, receive, send)
            return

        await send({
            "type": "http.response.start",
            "status": status,
            "headers": extra_headers + [(b"content-length", str(len(body)).encode("ascii"))],
        })
        await send({"type": "http.response.body", "body": body})


def create_http_app() -> Any:
    """Build a stateless, authenticated Streamable HTTP MCP ASGI app.

    The reverse proxy terminates public TLS, so DNS-rebinding checks are
    disabled at the MCP layer. Remote access remains fail-closed behind the
    mandatory bearer token.
    """
    server = create_server()
    transport_security = TransportSecuritySettings(
        enable_dns_rebinding_protection=False,
    )
    app = server.streamable_http_app(
        # The auth middleware normalizes reverse-proxy prefixes to this route.
        streamable_http_path="/",
        stateless_http=True,
        json_response=True,
        max_request_body_size=256 * 1024,
        transport_security=transport_security,
    )
    return BearerTokenMiddleware(app)
