#!/usr/bin/env python3
"""Authenticate source Hardened and all candidate artifact identities once per run."""
import json
import os
from pathlib import Path

from download_current_run_candidate_zips import verify_recovery_run_with_github, collect_candidate_artifacts, _fetch_artifact_page

def main():
    env=os.environ
    env["CANDIDATE_ARTIFACT_RUN_ID"]="50268998858"
    env["SOURCE_SHA"]="79c09836866bd2e68fd27e1cf2d9cb5d28ed04e4"
    env["EXPECTED_GLOBAL_FINGERPRINT"]="17ea0762a4044544cf038cd4587efe45f3598480ae7151307581e32233f2d25b"
    env["ANALYSIS_FINGERPRINT"]="e348cd5396eeaeb3449e8d2533adfe3f559a4d0bd67b41516f1a8263590f9e2d"
    env["EXPECTED_PENDING_COUNT"]="785"
    env["RECOVERY_PINNED_GLOBAL_MANIFEST_PATH"]="global-analysis/manifest.json"
    verify_recovery_run_with_github(env)
    artifacts=collect_candidate_artifacts(_fetch_artifact_page)
    if len(artifacts)!=785: raise ValueError("Incomplete candidate source artifact set")
    catalog=json.loads(Path("global-analysis/candidate_catalog.json").read_text())
    names={"candidate-result-"+str(c["object"]).replace(" ","_") for c in catalog["candidates"]}
    if len(names)!=785 or names!={a["name"] for a in artifacts}:
        raise ValueError("Authenticated source artifact names differ from catalog")
    record={
        "schema":"authenticated-hardened-sqlite-source-artifacts-v1",
        "source_run_id":50268998858,
        "source_commit_sha":env["SOURCE_SHA"],
        "global_analysis_fingerprint":env["EXPECTED_GLOBAL_FINGERPRINT"],
        "analysis_fingerprint":env["ANALYSIS_FINGERPRINT"],
        "candidate_count":785,
        "artifacts":[{"id":int(a["id"]),"name":a["name"],"digest":a["digest"],"size_in_bytes":int(a["size_in_bytes"])} for a in artifacts],
    }
    Path("attested-candidate-artifacts.json").write_text(json.dumps(record,sort_keys=True,indent=2)+"\n")
    print("Authenticated exactly 785 source ZIP artifact identities and all manifests",flush=True)

if __name__=="__main__":main()
