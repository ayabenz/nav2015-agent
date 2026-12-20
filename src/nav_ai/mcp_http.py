"""Authenticated Streamable HTTP adapter for remote MCP deployments."""
from __future__ import annotations

import hmac
import os
import json
from functools import lru_cache
from urllib.parse import urlsplit

import anyio
import jwt
from typing import Any, Awaitable, Callable

from mcp.server.transport_security import TransportSecuritySettings

from .mcp_server import create_server


@lru_cache(maxsize=4)
def jwks_client(issuer: str) -> jwt.PyJWKClient:
    return jwt.PyJWKClient(issuer + ".well-known/jwks.json", timeout=5)


async def oauth_valid(supplied: str, issuer: str, audience: str) -> bool:
    if not supplied.startswith("Bearer ") or not issuer or not audience:
        return False
    if urlsplit(issuer).scheme != "https" or not issuer.endswith("/"):
        return False
    token = supplied[7:]
    if len(token) > 16384:
        return False
    def verify() -> bool:
        try:
            key = jwks_client(issuer).get_signing_key_from_jwt(token)
            claims = jwt.decode(token, key.key, algorithms=["RS256"], issuer=issuer,
                                audience=audience, options={"require": ["exp", "iss", "aud", "sub"]})
            allowed = set(os.environ.get("NAV_MCP_OAUTH_ALLOWED_SUBJECTS", "").split())
            client = os.environ.get("NAV_MCP_OAUTH_CLIENT_ID", "")
            return bool(allowed and client and claims["sub"] in allowed
                        and claims.get("azp") == client
                        and "nav:read" in claims.get("scope", "").split())
        except (jwt.PyJWTError, OSError, ValueError, TypeError, AttributeError):
            return False
    return await anyio.to_thread.run_sync(verify)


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

        issuer = os.environ.get("NAV_MCP_OAUTH_ISSUER", "")
        audience = os.environ.get("NAV_MCP_OAUTH_AUDIENCE", "")
        resource = os.environ.get("NAV_MCP_OAUTH_RESOURCE", "")
        oauth_enabled = bool(issuer and audience and resource)
        if oauth_enabled and scope.get("method") == "GET" and scope.get("path") == "/.well-known/oauth-protected-resource":
            body = json.dumps({"resource": resource, "authorization_servers": [issuer],
                               "scopes_supported": ["nav:read"], "bearer_methods_supported": ["header"]}).encode()
            await send({"type": "http.response.start", "status": 200,
                        "headers": [(b"content-type", b"application/json")]})
            await send({"type": "http.response.body", "body": body})
            return
        static_valid = bool(configured and hmac.compare_digest(supplied.encode('latin-1'), expected.encode('utf-8')))
        authorized = static_valid or (oauth_enabled and await oauth_valid(supplied, issuer, audience))
        if scope.get("path", "").startswith("/_nav/staging/"):
            # Never route staging import through MCP/OAuth or production.
            enabled = os.environ.get("NAV_MCP_STAGING_IMPORT") == "1"
            if not enabled or not static_valid:
                status = 404 if not enabled else 401
                body = b'{"error":"unavailable"}'
                await send({"type":"http.response.start","status":status,
                            "headers":[(b"content-type",b"application/json"),
                                       (b"content-length",str(len(body)).encode())]})
                await send({"type":"http.response.body","body":body})
                return
            from .staging_import import handle as handle_staging_import
            await handle_staging_import(scope, receive, send)
            return
        if not configured and not oauth_enabled:
            status = 503
            body = b'{"error":"remote MCP authentication is not configured"}'
            extra_headers = [(b"content-type", b"application/json")]
        elif not authorized:
            status = 401
            body = b'{"error":"unauthorized"}'
            extra_headers = [
                (b"content-type", b"application/json"),
                (b"www-authenticate", (f'Bearer resource_metadata="{resource.rstrip("/")}/.well-known/oauth-protected-resource", scope="nav:read"' if oauth_enabled else "Bearer").encode("ascii")),
            ]
        else:
            if os.environ.get("NAV_MCP_STAGING_IMPORT") == "1":
                from .staging_import import current_ready
                if not current_ready():
                    body = b'{"status":"warming","reason":"verified_native_knowledge_not_active"}'
                    await send({"type":"http.response.start","status":503,
                                "headers":[(b"content-type",b"application/json"),
                                           (b"content-length",str(len(body)).encode())]})
                    await send({"type":"http.response.body","body":body})
                    return
            health_check = (
                scope.get("method") == "GET"
                and headers.get(b"x-nav-mcp-health-check") == b"1"
            )
            if health_check:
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
