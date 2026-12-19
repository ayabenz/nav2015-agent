#!/usr/bin/env python3
"""Independently attest nine incremental native checkpoint resumes and 776 unchanged objects.

Never retraces source or downloads reused candidate ZIPs. Reads only the
old/new consolidated metadata and nine newly generated candidate ZIPs.
"""
import hashlib
import io
import json
import os
from pathlib import Path
import re
import tempfile
import urllib.request
import zipfile

from inventory_utils import download_artifact
from native_candidate_sqlite import read_detail

OLD_RUN = 50503376438
NEW_RUN = 50504606182
TEN = {
    "Codeunit 2", "Codeunit 12", "Codeunit 22", "Codeunit 103",
    "Codeunit 5704", "Codeunit 5705", "Page 403", "Page 5753",
    "Page 50205", "Report 121",
}
GRAPH = TEN - {"Codeunit 103"}
PREFIXES = (
    "candidate-result-", "candidate-manifest-",
    "nav-internal-candidate-references-", "nav-mcp-candidate-evidence-",
)


def main():
    old = json.loads(Path("previous/consolidated-candidate-manifest.json").read_text())
    current = json.loads(Path("current/consolidated-candidate-manifest.json").read_text())
    def index(doc):
        if doc.get("schema_version") != 3 or len(doc.get("entries", {})) != 785:
            raise ValueError("Incomplete metadata-only consolidated candidate manifest")
        result = {}
        for entry in doc["entries"].values():
            row = entry.get("validated_record")
            cid = row.get("candidate_id")
            if not cid or cid in result:
                raise ValueError("Duplicate candidate")
            result[cid] = row
        return result
    before, after = index(old), index(current)
    if set(before) != set(after):
        raise ValueError("Catalog identities have changed")
    if not TEN <= set(before):
        raise ValueError("Target objects missing")
    reused = set(before) - GRAPH
    identity_fields = [
        "zip_sha256", "result_artifact_id", "manifest_artifact_id",
        "mcp_evidence_artifact_id", "internal_artifact_id",
        "mcp_evidence_sha256", "internal_sqlite_sha256",
        "run_policy",
    ]
    for cid in reused:
        for field in identity_fields:
            if before[cid].get(field) != after[cid].get(field):
                raise ValueError(f"Unexpected retrace of reused candidate {cid} field={field}")
    for cid in GRAPH:
        old_record, new_record = before[cid], after[cid]
        assert old_record["run_policy"]["requested_max_depth"] == 5
        assert old_record["run_policy"]["max_nodes"] == 1000
        assert old_record.get("checkpoint_schema_version") == 1
        assert old_record.get("checkpoint_file", "").endswith(".sqlite")
        if (new_record["run_policy"]["requested_max_depth"] != 7 or
                new_record["run_policy"]["max_nodes"] != 2000 or
                new_record["result_artifact_id"] == old_record["result_artifact_id"]):
            raise ValueError("Missing new 7/2000 result for " + cid)

    repo = os.environ["GH_REPOSITORY"]
    token = os.environ["GH_TOKEN"]
    base = f"https://api.github.com/repos/{repo}/actions"
    headers = {"Authorization": "Bearer " + token, "Accept": "application/vnd.github+json"}
    def get(url):
        with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=90) as response:
            return json.load(response)
    run = get(f"{base}/runs/{NEW_RUN}")
    if run["status"] != "completed" or run["conclusion"] != "success" or run["head_branch"] != "integrate-metadata-aggregate-datascrip-20261219":
        raise ValueError("Unsuccessful or unexpected new run")
    artifacts = []
    for page in range(1, 10):
        part = get(f"{base}/runs/{NEW_RUN}/artifacts?per_page=100&page={page}")["artifacts"]
        artifacts.extend(part)
        if len(part) < 100:
            break
    groups = {}
    for prefix in PREFIXES:
        groups[prefix] = {
            artifact["name"][len(prefix):]: artifact for artifact in artifacts
            if artifact["name"].startswith(prefix)
        }
        if len(groups[prefix]) != len(GRAPH):
            raise ValueError(f"Wrong artifact count for {prefix}: {len(groups[prefix])}")
    expected_slugs = {re.sub(r"[^A-Za-z0-9._-]+", "_", cid) for cid in GRAPH}
    if any(set(group) != expected_slugs for group in groups.values()):
        raise ValueError("New artifacts include unexpected candidate(s)")

    verified = {}
    for cid in sorted(GRAPH):
        slug = re.sub(r"[^A-Za-z0-9._-]+", "_", cid)
        a = groups["candidate-result-"][slug]
        if a["id"] != after[cid]["result_artifact_id"]:
            raise ValueError("Wrong current candidate artifact identity: " + cid)
        outer = download_artifact(a["id"])
        if (len(outer) != a["size_in_bytes"] or
                "sha256:" + hashlib.sha256(outer).hexdigest() != a["digest"]):
            raise ValueError("GitHub artifact digest mismatch " + cid)
        with zipfile.ZipFile(io.BytesIO(outer)) as zip_outer:
            members = [name for name in zip_outer.namelist() if name.endswith(".zip")]
            if len(members) != 1:
                raise ValueError("Unexpected candidate-result archive shape " + cid)
            inner = zip_outer.read(members[0])
        if hashlib.sha256(inner).hexdigest() != after[cid]["zip_sha256"]:
            raise ValueError("Canonical candidate ZIP mismatch " + cid)
        with zipfile.ZipFile(io.BytesIO(inner)) as archive:
            native_member = f"objects/{slug}.sqlite"
            if native_member not in archive.namelist():
                raise ValueError("No native graph SQLite in candidate ZIP " + cid)
            db_bytes = archive.read(native_member)
        if hashlib.sha256(db_bytes).hexdigest() != after[cid]["internal_sqlite_sha256"]:
            raise ValueError("New internal native SQLite digest mismatch " + cid)
        with tempfile.TemporaryDirectory() as folder:
            native = Path(folder) / "candidate.sqlite"
            native.write_bytes(db_bytes)
            trace = read_detail(native)
        resumed = trace.get("resumed_from_depth")
        previous = before[cid].get("completed_depth")
        checkpoint = trace.get("traversal_checkpoint", {})
        if (type(resumed) is not int or resumed != previous
                or trace.get("start") != cid
                or checkpoint.get("requested_max_depth") != 7
                or checkpoint.get("node_budget") != 2000
                or checkpoint.get("identity") != before[cid]["semantic_fingerprint"]
                or trace.get("visited_node_count", 0) < before[cid].get("visited_node_count", 0)):
            raise ValueError(f"Checkpoint resume identity/policy/depth mismatch: {cid}, resumed={resumed}, previous={previous}")
        verified[cid] = {"resumed_from_depth": resumed, "completed_depth": trace.get("completed_depth"),
                         "visited_nodes": trace.get("visited_node_count")}
    print("NINE_NATIVE_CHECKPOINT_RESUMES_776_EXACT_REUSE_PASS " + json.dumps({
        "old_run": OLD_RUN, "new_run": NEW_RUN, "reused": len(reused),
        "resumed": len(verified), "structural_reused": "Codeunit 103",
        "verified_candidates": verified,
    }, sort_keys=True), flush=True)


if __name__ == "__main__":
    main()
