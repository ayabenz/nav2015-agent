#!/usr/bin/env python3
"""Upload the SHA-bound MCP-only native catalog + BPR to Trial staging.

The public GHCR image has no NAV data. Existing Github Actions artifacts are
downloaded with the workflow token and streamed to staging in small HTTPS
chunks authenticated with the existing NAV_MCP_BEARER_TOKEN. No Railway CLI
upload, GHCR knowledge layer, GitHub PAT at Railway, or production endpoint.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import time
import urllib.error
import urllib.request
import zipfile
from pathlib import Path

CHUNK = 2 * 1024 * 1024
EXPECTED_CATALOG = "0d5ca5b0f4af10fc87edc51fb89faaa24387fa53f4898a9f55f33935809272ee"
EXPECTED_SOURCE = "d448bdcbd167f8fbd906f1e4823d2ed7cf6ee42757f75b18be7f186f82005e86"


def sha256(path: Path) -> str:
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def bundle(root: Path, output: Path) -> tuple[str, int]:
    native = root / "knowledge/native-candidates"
    receipt = json.loads((native / "receipt.json").read_text())
    bpr = json.loads((root / "reports/datascrip/business_process/verified_aggregate_bpr/verified-bpr-receipt.json").read_text())
    if (receipt["producer_run_id"] != 50504606182
            or receipt["candidate_count"] != 785
            or receipt["catalog_sha256"] != EXPECTED_CATALOG
            or sha256(native / "catalog.sqlite") != EXPECTED_CATALOG
            or bpr["producer_run_id"] != 50504606182
            or bpr["source_zip_sha256"] != EXPECTED_SOURCE
            or sha256(root / "data/input/datascrip/datascrip.zip") != EXPECTED_SOURCE):
        raise ValueError("source/BPR/catalog generation mismatch")
    # Include the source-bound graph and independently generated source index.
    # Without these, BPR retrieval works but graph/source answer gates fail.
    graph = root / "data/depgraph/datascrip/depgraph.db"
    graph_manifest = root / "data/depgraph/datascrip/depgraph_manifest.json"
    search = root / "data/search/datascrip/search.db"
    index_manifest = root / "data/search/datascrip/knowledge_index_manifest.json"
    proof = json.loads(graph_manifest.read_text())
    if (proof.get("schema_version") != 1
            or proof.get("source_zip_sha256") != EXPECTED_SOURCE
            or sha256(graph) != proof.get("graph_sha256")):
        raise ValueError("graph is not bound to canonical source")
    index = json.loads(index_manifest.read_text())
    if index.get("source_zip_sha256") != EXPECTED_SOURCE or sha256(search) != index.get("index_sha256"):
        raise ValueError("symbol index is not bound to canonical source")
    paths = [graph, graph_manifest, search, index_manifest]
    for folder in (native,root / "reports/datascrip/business_process/verified_aggregate_bpr"):
        paths.extend(p for p in folder.rglob("*") if p.is_file())
    paths.append(root / "data/input/datascrip/datascrip.zip")
    if any(not p.resolve().is_relative_to(root.resolve()) for p in paths):
        raise ValueError("unsafe package path")
    with zipfile.ZipFile(output,"w",compression=zipfile.ZIP_DEFLATED,compresslevel=1,allowZip64=True) as archive:
        for path in sorted(paths):
            relative=path.relative_to(root)
            if "internal" in relative.parts:
                raise ValueError("internal worker artifact must never be sent to MCP")
            archive.write(path,relative.as_posix())
    digest=sha256(output)
    print("NAV_TRIAL_ARCHIVE_PREPARED",len(paths),output.stat().st_size,digest,flush=True)
    return digest,output.stat().st_size


def request(url,token,method,headers=None,data=None):
    req=urllib.request.Request(url,data=data,method=method,
                               headers={"Authorization":"Bearer "+token,
                                        "Accept":"application/json",
                                        **(headers or {})})
    try:
        with urllib.request.urlopen(req,timeout=90) as response:
            raw=response.read(16384)
            return response.status,json.loads(raw)
    except urllib.error.HTTPError as e:
        raw=e.read(16384)
        try:
            message=json.loads(raw)
        except (ValueError,UnicodeDecodeError):
            message={"error":"http_"+str(e.code)}
        return e.code,message


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--root",type=Path,default=Path("."))
    parser.add_argument("--endpoint",default="https://nav2015-agent-staging.up.railway.app")
    parser.add_argument("--archive",type=Path,default=Path("mcp-staging-upload.zip"))
    parser.add_argument("--require-persistent-cache",action="store_true")
    args=parser.parse_args()
    token=os.environ.get("NAV_MCP_BEARER_TOKEN","")
    if len(token)<24:
        raise SystemExit("NAV_MCP_BEARER_TOKEN missing or too short")
    if args.endpoint.rstrip("/")!="https://nav2015-agent-staging.up.railway.app":
        raise SystemExit("upload prohibited to non-staging host")
    digest,size=bundle(args.root.resolve(),args.archive)
    endpoint=args.endpoint.rstrip("/")+"/_nav/staging/"
    headers={"X-Nav-Archive-Sha256":digest,"X-Nav-Archive-Size":str(size)}
    for cycle in range(4):
        status,result=request(endpoint+"status",token,"GET",headers)
        if status!=200:
            raise RuntimeError("staging import not ready: HTTP "+str(status))
        if args.require_persistent_cache:
            if result.get("persistent_archive_mounted") is not True:
                raise RuntimeError("staging persistent archive volume not mounted")
            if (not result.get("persistent_archive_cached") and
                    not result.get("legacy_transfer_candidates") and
                    (result.get("persistent_archive_free_bytes") or 0)
                    < size + 30 * 1024 * 1024):
                raise RuntimeError("existing volume has insufficient free bytes for sealed archive")
        offset=result["offset"]
        if not 0<=offset<=size:
            raise RuntimeError("invalid staged offset")
        with args.archive.open("rb") as file:
            file.seek(offset)
            while offset<size:
                block=file.read(min(CHUNK,size-offset))
                if not block:
                    raise RuntimeError("unexpected archive EOF")
                step_headers={**headers,"X-Nav-Offset":str(offset),
                              "Content-Type":"application/octet-stream"}
                try:
                    code,message=request(endpoint+"chunk",token,"POST",step_headers,block)
                except (OSError,TimeoutError):
                    break  # re-query server offset; never blindly repeat data
                if code==409:
                    offset=message["offset"]
                    file.seek(offset)
                    continue
                if code!=200 or message.get("offset")!=offset+len(block):
                    raise RuntimeError("staging chunk rejected: "+str(code)+" "+str(message))
                offset+=len(block)
                if offset%(40*1024*1024)<CHUNK or offset==size:
                    print("NAV_TRIAL_TRANSFER_BYTES",offset,size,flush=True)
            else:
                code,done=request(endpoint+"finalize",token,"POST",headers,b"")
                if code!=200 or done.get("active")!=True or done.get("candidate_count")!=785:
                    raise RuntimeError("staging generation rejected: "+str(code))
                if (args.require_persistent_cache and done.get("persistent_cache") not in (
                        "sealed_archive_persisted","verified_existing_exact_generation",
                        "legacy_verified_archive_adopted")):
                    raise RuntimeError("staging generation not sealed to persistent archive volume")
                print("NAV_TRIAL_STAGING_IMPORT_ACCEPTED",json.dumps(done,sort_keys=True),flush=True)
                return
        time.sleep(cycle+1)
    raise RuntimeError("staging transfer retries exhausted")


if __name__=="__main__":
    main()
