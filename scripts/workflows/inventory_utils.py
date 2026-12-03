#!/usr/bin/env python3
import hashlib
import json
import os
import re
import urllib.error
import urllib.request


def slug(value: str) -> str:
    return re.sub(r"[^A-Za-z0-9._-]+", "_", value).strip("._-") or "nav_process"


def compute_analysis_fingerprint(global_fingerprint: str) -> str:
    config = {
        "global_fingerprint": global_fingerprint,
        "max_depth": 2,
        "max_nodes": 150,
        "max_interprocedural_depth": 2,
        "analyze_conditions": True,
        "include_standard": False,
    }
    return hashlib.sha256(
        json.dumps(config, sort_keys=True, separators=(",", ":")).encode()
    ).hexdigest()


def download_artifact(
    artifact_id: int,
    *,
    api_timeout: int = 60,
    redirect_timeout: int = 90,
) -> bytes:
    url = (
        f"https://api.github.com/repos/{os.environ['GH_REPOSITORY']}"
        f"/actions/artifacts/{artifact_id}/zip"
    )
    request = urllib.request.Request(
        url,
        headers={
            "Authorization": f"Bearer {os.environ['GH_TOKEN']}",
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "nav2015-candidate-inventory",
        },
    )

    class NoRedirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, req, fp, code, msg, headers, newurl):
            return None

    opener = urllib.request.build_opener(NoRedirect)
    try:
        with opener.open(request, timeout=api_timeout) as response:
            return response.read()
    except urllib.error.HTTPError as redirect:
        if redirect.code not in (301, 302, 303, 307, 308):
            raise
        location = redirect.headers.get("Location")
        if not location:
            raise RuntimeError("artifact API redirect missing Location")
        with urllib.request.urlopen(location, timeout=redirect_timeout) as response:
            return response.read()
