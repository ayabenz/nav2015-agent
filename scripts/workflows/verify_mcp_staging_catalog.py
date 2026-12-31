#!/usr/bin/env python3
"""Fail-closed verification of the MCP-only 785-candidate bundle and staging endpoint.

Never reads or deploys original internal worker references. Every file is bound
to the exact Hardened producer and verified BPR generation.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sqlite3
import time
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

PROCESSES = (
    "sales_order", "purchase_order", "warehouse", "sales_return",
    "p2b", "purchase_return", "general_journal", "cross_cutting",
)
SAMPLES = ("Codeunit 80", "Codeunit 90", "Page 668")


def digest(path: Path) -> str:
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def verify(root: Path, expected_run: int, *, mcp_only: bool = False) -> dict:
    root = root.resolve()
    receipt = json.loads((root / "receipt.json").read_text())
    bpr = json.loads(Path(
        "reports/datascrip/business_process/verified_aggregate_bpr/verified-bpr-receipt.json"
    ).read_text())
    if (receipt.get("producer_run_id") != expected_run
            or bpr.get("producer_run_id") != expected_run
            or receipt.get("candidate_count") != 785
            or receipt.get("indexed_candidates") != 785
            or receipt.get("accepted_checkpoints") != 32
            or receipt.get("mcp_projection_version") != 2
            or receipt.get("catalog_sha256") != digest(root / "catalog.sqlite")):
        raise ValueError("MCP catalog provenance, integrity or 785 candidate coverage mismatch")
    # The merge workspace legitimately contains internal-only worker references.
    # Only the deployment artifact must exclude that directory.
    if mcp_only and (root / "internal").exists():
        raise ValueError("Internal worker references must not be packaged for MCP")
    if sorted(bpr.get("reports", {})) != sorted(PROCESSES):
        raise ValueError("Missing verified BPR reports")
    with sqlite3.connect((root / "catalog.sqlite").as_uri() + "?mode=ro", uri=True) as db:
        if db.execute("PRAGMA integrity_check").fetchone() != ("ok",):
            raise ValueError("Global native catalog integrity failure")
        rows = db.execute(
            "SELECT candidate_id,detail_path,detail_sha256,detail_bytes,"
            "source_sha,analysis_fingerprint FROM candidates ORDER BY candidate_id"
        ).fetchall()
        if len(rows) != 785:
            raise ValueError("Native catalog missing candidates")
        if not set(SAMPLES) <= {r[0] for r in rows}:
            raise ValueError("Required native samples missing")
        for cid, relative, expected, size, source, analysis in rows:
            rel = Path(relative)
            if rel.is_absolute() or ".." in rel.parts:
                raise ValueError("Unsafe candidate path " + cid)
            path = (root / rel).resolve()
            if not path.is_relative_to(root) or not path.is_file():
                raise ValueError("Missing native projection: " + cid)
            if path.stat().st_size != size or digest(path) != expected:
                raise ValueError("Native projection checksum mismatch: " + cid)
            if (source, analysis) != (bpr["source_sha"], bpr["analysis_fingerprint"]):
                raise ValueError("Mixed BPR/native source: " + cid)
            with sqlite3.connect(path.as_uri() + "?mode=ro", uri=True) as native:
                if native.execute("PRAGMA user_version").fetchone() != (2,):
                    raise ValueError("Non-MCP projection schema: " + cid)
                if native.execute("SELECT 1 FROM fields WHERE name='traversal_checkpoint'").fetchone():
                    raise ValueError("Internal checkpoint leaked: " + cid)
    print("MCP_STAGING_NATIVE_785_PROVENANCE_PASS", expected_run, receipt["catalog_sha256"], flush=True)
    return {"catalog": receipt, "bpr": bpr, "sample_digests": {
        row[0]: row[2] for row in rows if row[0] in SAMPLES}}


def request(url: str, body: dict | None, key: str | None):
    headers = {"Accept": "application/json", "Content-Type": "application/json"}
    if key:
        headers["Authorization"] = "Bearer " + key
    if body is None:
        headers["x-nav-mcp-health-check"] = "1"
    req = Request(url, data=json.dumps(body).encode() if body is not None else None,
                  headers=headers, method="POST" if body is not None else "GET")
    try:
        with urlopen(req, timeout=30) as response:
            return response.status, json.loads(response.read())
    except HTTPError as exc:
        return exc.code, {}


def verify_remote(url: str, proof: dict, expected_run: int) -> None:
    url = url.rstrip("/") + "/"
    token = os.environ.get("NAV_MCP_BEARER_TOKEN")
    if not token:
        raise ValueError("Missing staging MCP authenticated credential")
    for _ in range(18):
        try:
            status, health = request(url, None, token)
            if status == 200:
                break
        except (URLError, TimeoutError):
            pass
        time.sleep(10)
    else:
        raise ValueError("Authenticated Railway staging health failed")
    init = {"jsonrpc":"2.0","id":1,"method":"initialize",
            "params":{"protocolVersion":"2025-03-26","capabilities":{},
                      "clientInfo":{"name":"native-staging-acceptance","version":"1"}}}
    status, response = request(url, init, token)
    if status != 200 or response.get("error"):
        raise ValueError("MCP initialization failed")
    generation = health.get("knowledge_generation")
    counter = 2

    def tool(name, arguments):
        nonlocal counter
        call = {"jsonrpc":"2.0","id":counter,"method":"tools/call",
                "params":{"name":name,"arguments":arguments}}
        counter += 1
        status, response = request(url, call, token)
        if status != 200 or response.get("error") or response.get("result",{}).get("isError"):
            raise ValueError("MCP tool failed: "+name)
        result = response["result"]
        data = result.get("structuredContent")
        if data is None:
            data = json.loads(result["content"][0]["text"])
        if generation and data.get("knowledge_generation") != generation:
            raise ValueError("Mixed MCP knowledge generation")
        return data

    for process in PROCESSES:
        row = tool("get_reconstruction_artifact",
                   {"artifact_id": "datascrip:bpr:"+process, "max_chars": 1000})
        if (row.get("status") != "success"
                or row.get("producer") != "hardened_aggregate_bpr"
                or row.get("producer_run_id") != expected_run
                or not row.get("content")):
            raise ValueError("BPR remote mismatch: " + process)
    for cid, expected in proof["sample_digests"].items():
        row = tool("list_native_candidate_sections", {"candidate_id":cid})
        if (row.get("status") != "ok" or row.get("detail_sha256") != expected
                or any(field["section"] == "traversal_checkpoint"
                       for field in row.get("sections", []))):
            raise ValueError("Missing or mixed real native SQLite: " + cid)
        field = next((f for f in row["sections"] if f["member_count"] > 0), None)
        if field is None:
            raise ValueError("Empty native SQLite: "+cid)
        records = tool("list_native_candidate_records", {
            "candidate_id":cid,"section":field["section"],"limit":1})
        member = records.get("records", [None])[0]
        if not member or not member.get("evidence_sha256"):
            raise ValueError("No native evidence: "+cid)
        detail = tool("read_native_candidate_evidence_by_ordinal", {
            "candidate_id":cid,"section":field["section"],
            "ordinal":member["ordinal"],"max_chars":500,
            "expected_sha256":member["evidence_sha256"]})
        if (detail.get("status") != "ok" or detail.get("detail_sha256") != expected
                or detail.get("evidence_sha256") != member["evidence_sha256"]
                or detail.get("source_sha") != proof["bpr"]["source_sha"]
                or detail.get("analysis_fingerprint") != proof["bpr"]["analysis_fingerprint"]):
            raise ValueError("Native evidence provenance mismatch: "+cid)
    search = tool("search_native_candidate_catalog", {"query":"Codeunit80","limit":3})
    if search.get("status") != "ok":
        raise ValueError("Global native FTS search unavailable")
    status, _ = request(url, None, None)
    if status != 401:
        raise ValueError("Unauthenticated access accepted")
    attestation = {
        "status": "passed", "deployment_scope": "railway_staging_only",
        "hardened_run": expected_run, "bpr_reports": len(PROCESSES),
        "verified_native_candidates": list(SAMPLES),
        "native_catalog_sha256": proof["catalog"]["catalog_sha256"],
        "knowledge_generation": generation, "anonymous_http_status": status,
        "runtime_verified": False
    }
    Path("mcp-staging-attestation.json").write_text(
        json.dumps(attestation, indent=2, sort_keys=True)+"\n")
    print("MCP_STAGING_REMOTE_AUTH_NATIVE_BPR_PASS", expected_run, generation)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("root", type=Path)
    parser.add_argument("--expected-run", type=int, required=True)
    parser.add_argument("--remote")
    parser.add_argument("--mcp-only", action="store_true")
    args = parser.parse_args()
    evidence = verify(args.root, args.expected_run, mcp_only=args.mcp_only)
    if args.remote:
        verify_remote(args.remote, evidence, args.expected_run)
