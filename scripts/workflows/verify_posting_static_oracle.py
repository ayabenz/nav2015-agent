#!/usr/bin/env python3
"""Independent *static* Sales Order dispatch oracle over pinned original C/AL.

No source text is printed/published. This does not prove runtime reachability,
ledger effects, rollback, or business outcome.
"""
import hashlib
import json
import re
from pathlib import Path
from zipfile import ZipFile


SOURCE = Path("data/input/datascrip/datascrip.zip")
EXPECTED_SHA256 = "d448bdcbd167f8fbd906f1e4823d2ed7cf6ee42757f75b18be7f186f82005e86"


def main():
    with SOURCE.open("rb") as stream:
        digest = hashlib.file_digest(stream, "sha256").hexdigest()
    if digest != EXPECTED_SHA256:
        raise RuntimeError("oracle source ZIP generation mismatch")
    with ZipFile(SOURCE) as archive:
        def read(member):
            info = archive.getinfo(member)
            if info.file_size > 15 * 1024 * 1024:
                raise RuntimeError("source object too large")
            return archive.read(member).decode("utf-8-sig", errors="replace").splitlines()
        page = read("page/Page42.txt")
        wrapper = read("codeunit/Codeunit50081.txt")
        core = read("codeunit/Codeunit80.txt")
    if min(len(page), len(wrapper), len(core)) < 50:
        raise RuntimeError("required posting source object missing or truncated")
    action = page[2136].strip() if len(page) >= 2137 else ""
    declaration = "\n".join(wrapper[26:29])
    invocation = "\n".join(wrapper[94:101])
    if not re.search(r'CODEUNIT\.RUN\(CODEUNIT::"Sales-Post \(Y/N\) Ship"', action, re.I):
        raise RuntimeError("Page42 live posting dispatch differs from pinned source")
    if not re.search(r"\bCodeunit\s+80\b", declaration, re.I):
        raise RuntimeError("custom wrapper does not declare Codeunit80")
    if not re.search(r"\bSalesPost\.RUN\(SalesHeader\)", invocation, re.I):
        raise RuntimeError("custom wrapper does not call SalesPost.RUN")
    if not re.search(r"(?mi)^\s*OnRun\s*=", "\n".join(core)):
        raise RuntimeError("Codeunit80 OnRun trigger missing")
    report = {
        "status": "pass",
        "source_sha256": digest,
        "scope": "static_page42_wrapper_codeunit80_dispatch_only",
        "claims": [
            {"name": "Page42 selected Sales-Post (Y/N) Ship dispatcher",
             "source": "page/Page42.txt:2137", "verified": True},
            {"name": "Codeunit50081 declares Codeunit80 and calls SalesPost.RUN",
             "source": "codeunit/Codeunit50081.txt:27-29,95-101", "verified": True},
            {"name": "Codeunit80 defines OnRun",
             "source": "codeunit/Codeunit80.txt", "verified": True},
        ],
        "control_flow_branch_completeness": False,
        "interprocedural_condition_semantics_verified": False,
        "inventory_ledger_semantics_verified": False,
        "financial_ledger_semantics_verified": False,
        "runtime_executed": False,
    }
    Path("mcp-staging-posting-static-oracle.json").write_text(
        json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print("SALES_POSTING_STATIC_DISPATCH_ORACLE_PASS source_sha256=" + digest)


if __name__ == "__main__":
    main()
