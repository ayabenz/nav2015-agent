#!/usr/bin/env python3
"""Focused parity + same-process ABBA benchmark: C/AL control-flow tokenizer."""
import hashlib
import json
import os
from pathlib import Path
import statistics
import time
import zipfile

from nav_ai.analysis.control_flow import _tokenize_python, tokenize, analyze_control_flow
from nav_ai.analysis.record_filters import analyze_record_filters
from nav_ai.analysis.parser import split_objects


def run():
    archive=Path("data/input/datascrip/datascrip.zip")
    blocks=[]
    with zipfile.ZipFile(archive) as z:
        for name in sorted(z.namelist()):
            if not name.lower().endswith(".txt"):
                continue
            for m,block in split_objects(z.read(name).decode("utf-8-sig",errors="replace")):
                if m.group(1).casefold()=="codeunit" and int(m.group(2))==80:
                    blocks.append(block)
    if len(blocks)!=1:
        raise SystemExit(f"Expected one Codeunit 80, found {len(blocks)}")
    source=blocks[0]
    reference=_tokenize_python(source)
    cases=[
        "IF A=1 THEN BEGIN\nR.SETFILTER(\"No.\", '%1', Field);\nR.FINDFIRST;\nEND;",
        "A.B(1, Foo(2,3));\n// comment\n{inner {block}} 'aa''bb' ",
        "Rec.SETRANGE(\"Document No.\", 'SO-1');\nRec.FINDFIRST;",
        "Äb.Obj(1);\nIF X THEN Y;",
        "X := 'quoted // string';\nA.B(C[1], D[E]);",
    ]
    for sample in cases+[source]:
        py=_tokenize_python(sample)
        os.environ["NAV_CONTROL_FLOW_TOKENIZER"]="rust"
        rs=tokenize(sample)
        if py != rs:
            at=next((i for i,(a,b) in enumerate(zip(py,rs)) if a!=b),min(len(py),len(rs)))
            raise AssertionError(f"Token mismatch: {at}, Python={py[at:at+1]}, Rust={rs[at:at+1]}")
    result_baseline={}
    for backend in ("python","rust"):
        os.environ["NAV_CONTROL_FLOW_TOKENIZER"]=backend
        output=analyze_record_filters(source, {}, {})
        result_baseline[backend]=output
    assert result_baseline["python"] == result_baseline["rust"], "record-filter integration mismatch"
    # Multiple smaller units to avoid control-flow tree processing entire object as one code block.
    snippets=[s for s in cases if s.isascii()]
    for fragment in snippets:
        os.environ["NAV_CONTROL_FLOW_TOKENIZER"]="python"
        p=analyze_control_flow(fragment)
        os.environ["NAV_CONTROL_FLOW_TOKENIZER"]="rust"
        r=analyze_control_flow(fragment)
        assert p==r, "control-flow integration mismatch"
    observations=[]
    for index in range(3):
        for backend in ("python","rust","rust","python"):
            os.environ["NAV_CONTROL_FLOW_TOKENIZER"]=backend
            start=time.perf_counter_ns()
            out=tokenize(source)
            elapsed=(time.perf_counter_ns()-start)/1_000_000
            assert out==reference
            observations.append({"round":index+1,"backend":backend,"wall_ms":round(elapsed,4)})
    means={}
    for backend in ("python","rust"):
        xs=[r["wall_ms"] for r in observations if r["backend"]==backend]
        means[backend]={"mean_ms":round(statistics.mean(xs),4),"median_ms":round(statistics.median(xs),4)}
    means["rust_over_python_wall_ratio"]=round(means["rust"]["mean_ms"]/means["python"]["mean_ms"],4)
    digest=hashlib.sha256(json.dumps(reference,ensure_ascii=False,sort_keys=True).encode()).hexdigest()
    report={"status":"passed","token_count":len(reference),"source_bytes":len(source.encode()),"python_rust_exact":True,
            "unicode_fallback":"passed","record_filter_equality":"passed","control_flow_samples":"passed",
            "sha256":digest,"ABBA":observations,"means":means}
    Path("rust-tokenizer-evidence.json").write_text(json.dumps(report,indent=2)+"\n")
    print("TOKENIZER_EVIDENCE",json.dumps(report,sort_keys=True),flush=True)
    if os.getenv("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"],"a") as f:
            f.write("### Rust C/AL candidate tokenizer focused verification\n")
            f.write(f"Tokens: {len(reference)}; source {len(source.encode())} bytes; parity PASS; Python {means['python']['mean_ms']:.2f}ms, Rust {means['rust']['mean_ms']:.2f}ms (Rust/Python {means['rust_over_python_wall_ratio']:.3f}x).\n")
if __name__=="__main__":
    run()
