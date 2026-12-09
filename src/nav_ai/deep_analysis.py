"""On-demand source-backed analysis, independent of inventory generation."""
from pathlib import Path
from typing import Any

from .source_audit import _resolve_object, _identity
from .analysis.control_flow import analyze_control_flow
from .analysis.assignment_flow import analyze_assignment_flow


def analyze_procedure_source(company: str, target: str, data_dir: Path) -> dict[str, Any]:
    """Analyze a complete procedure directly from the original source export."""
    _, _, name = _identity(target)
    if not name:
        raise ValueError("Expected an object.procedure target")
    resolved = _resolve_object(data_dir, company, target)
    parsed = resolved["parsed"]
    matches = [p for p in parsed.get("procedures", []) if p["name"].casefold() == name]
    if len(matches) != 1:
        raise ValueError(f"Expected one procedure for {target}; found {len(matches)}")
    procedure = matches[0]
    lines = procedure["raw"].splitlines()
    begin = next((i for i, line in enumerate(lines) if line.strip().upper() == "BEGIN"), None)
    if begin is None:
        raise ValueError(f"No BEGIN block for {target}")
    obj = parsed["object"]
    start = resolved["object_line_start"] + procedure["line_start"] - 1
    end = resolved["object_line_start"] + procedure["line_end"] - 1
    filename = resolved["source_file"]
    flow = analyze_control_flow(
        "\n".join(lines[begin:]), obj["type"], obj["id"], obj["name"],
        procedure["name"], filename, line_offset=start + begin - 1,
    )
    assignments = analyze_assignment_flow(flow["nodes"], filename)
    return {
        "schema_version": 1,
        "target": target,
        "object": obj,
        "procedure": {k: procedure[k] for k in ("name", "signature", "parameters", "return_type")},
        "source": {"file": filename, "sha256": resolved["source_sha256"],
                   "line_start": start, "line_end": end,
                   "citation": f"{filename}:{start}-{end}"},
        "control_flow": flow,
        "assignment_flow_analysis": assignments,
        "runtime_executed": False,
        "limitations": [
            "Static source evidence; branch feasibility and runtime values are not established.",
            "Interprocedural effects and dynamic dispatch are not resolved by this procedure-local analysis.",
        ],
    }
