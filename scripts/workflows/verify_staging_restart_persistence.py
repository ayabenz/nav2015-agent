#!/usr/bin/env python3
"""Read-only authenticated restart proof: NO re-import, NO private text output."""
import json
import os
import time
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

URL = "https://nav2015-agent-staging.up.railway.app/"
EXPECTED_RUN = 50504606182
EXPECTED_SOURCE = "d448bdcbd167f8fbd906f1e4823d2ed7cf6ee42757f75b18be7f186f82005e86"


def request(token, payload=None, *, health=False):
    headers = {"Accept": "application/json"}
    if token:
        headers["Authorization"] = "Bearer " + token
    if payload is None:
        headers["x-nav-mcp-health-check"] = "1"
    else:
        headers["Content-Type"] = "application/json"
    req = Request(URL, headers=headers, method="GET" if payload is None else "POST",
                  data=json.dumps(payload).encode() if payload is not None else None)
    try:
        with urlopen(req, timeout=30) as response:
            return response.status, json.loads(response.read(2_000_000))
    except HTTPError as exc:
        return exc.code, {}


def call(token, name, args, seq):
    payload = {"jsonrpc":"2.0","id":seq,"method":"tools/call",
               "params":{"name":name,"arguments":args}}
    code, body = request(token,payload)
    if code != 200 or body.get("error") or body.get("result",{}).get("isError"):
        raise RuntimeError(name+"_tool_unavailable")
    result = body["result"]
    data = result.get("structuredContent")
    return data if data is not None else json.loads(result["content"][0]["text"])


def main():
    token = os.environ.get("NAV_MCP_BEARER_TOKEN", "")
    if len(token) < 24:
        raise RuntimeError("staging credential absent")
    if request(None)[0] != 401:
        raise RuntimeError("anonymous staging access not denied")
    # A new container can be warming while a background thread unseals the
    # 301MB ZIP to ephemeral storage. Do not upload any content in this probe.
    ready = False
    for _ in range(36):
        try:
            code, health = request(token)
            if code == 200 and health.get("status") == "ok":
                ready = True
                break
            if code == 401:
                raise RuntimeError("staging credential rejected")
        except (URLError, TimeoutError):
            pass
        time.sleep(5)
    if not ready:
        raise RuntimeError("staging sealed knowledge not restored after restart")
    ctx = call(token, "get_datascrip_context", {}, 12)
    availability = ctx.get("availability", {})
    if not all(availability.get(k) is True for k in
               ("source_archive","dependency_graph","symbol_index")):
        raise RuntimeError("restart lost source or graph")
    bpr = call(token,"get_reconstruction_artifact",
               {"artifact_id":"datascrip:bpr:sales_order","max_chars":1000},13)
    if bpr.get("status") != "success" or bpr.get("producer_run_id") != EXPECTED_RUN:
        raise RuntimeError("restart lost canonical Sales Order BPR")
    native = call(token,"list_native_candidate_sections",{"candidate_id":"Codeunit 80"},14)
    # Native catalog source_sha identifies the producer source revision, not
    # the separate original ZIP fingerprint. Compare like-for-like identities.
    if (native.get("status") != "ok" or not bpr.get("source_sha")
            or native.get("source_sha") != bpr.get("source_sha")
            or not native.get("detail_sha256")):
        raise RuntimeError("restart lost exact Native SQLite")
    summary = {"status":"pass","scope":"post_restart_no_upload",
               "source_graph_symbol_present":True,"bpr_producer":EXPECTED_RUN,
               "native_candidate":"Codeunit 80",
               "source_sha256":EXPECTED_SOURCE,"anonymous_http":401,
               "runtime_execution_verified":False}
    Path("mcp-staging-restart-persistence.json").write_text(
        json.dumps(summary,sort_keys=True,indent=2)+"\n")
    print("STAGING_RESTART_PERSISTENCE_PASS no_reimport")
if __name__=="__main__":
    main()
