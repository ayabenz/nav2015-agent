#!/usr/bin/env python3
"""Authenticated staging WMS tools contract test, no NAV rows logged."""
import json
import os
from pathlib import Path
from evaluate_staging_mcp_answers import request, tool

def main():
    token = os.environ.get("NAV_MCP_BEARER_TOKEN", "")
    if len(token) < 24:
        raise RuntimeError("missing staging bearer auth")
    anonymous, _ = request(None, "GET", health=True)
    authorized, health = request(token, "GET", health=True)
    if anonymous != 401 or authorized != 200 or health.get("status") != "ok":
        raise RuntimeError("staging health/auth not ready")
    checks = {}
    for label, name, args in [
        ("wms_inventory", "inspect_wms_locations", {"company": "datascrip"}),
        ("location_metadata", "get_object_details", {"company": "datascrip", "target": "Table 14"}),
        ("location_source", "get_object_source",
         {"company": "datascrip", "target": "Table 14", "start_line": 250, "end_line": 270,
          "max_chars": 16000}),
        ("invalid_limit", "get_object_source",
         {"company": "datascrip", "target": "Table 14", "max_chars": 26000}),
    ]:
        result = tool(token, name, args, 2000+len(checks))
        data = result.get("data") or {}
        if label == "wms_inventory":
            ok = (data.get("status") == "master_data_required"
                  and data.get("warehouse_list_verified") is False
                  and data.get("locations") == []
                  and data.get("schema_fields", {}).get("Directed Put-away and Pick", {}).get("field_id") == 5733
                  and data.get("runtime_verified") is False)
        elif label == "location_metadata":
            ok = data.get("status") in ("answered", "success") and data.get("error") is None
        elif label == "location_source":
            ok = data.get("status") in ("answered", "success") and "source" in (data.get("result") or data)
        else:
            ok = (data.get("status") == "invalid_limit"
                  and (data.get("error") or {}).get("code") == "INVALID_MAX_CHARS")
        checks[label] = {"pass": bool(ok), "latency_ms": result.get("latency_ms"),
                         "status": data.get("status"), "error": result.get("error")}
        print("WMS_TOOL_SMOKE", label, "PASS" if ok else "FAIL", flush=True)
    report = {"checks": checks, "passed": sum(x["pass"] for x in checks.values()),
              "total": len(checks), "runtime_verified": False}
    Path("mcp-staging-wms-tool-smoke.json").write_text(json.dumps(report, indent=2))
    if report["passed"] != report["total"]:
        raise RuntimeError("WMS MCP smoke failed")
if __name__ == "__main__":
    main()
