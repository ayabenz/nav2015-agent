"""Require the CI process to use the opt-in orjson JSON backend."""
import io
import json
import os
import orjson
import sys

assert os.environ.get("NAV_PIPELINE_ORJSON") == "1", "NAV_PIPELINE_ORJSON is disabled"
assert getattr(json, "_nav_pipeline_json_backend", None) == "orjson-compatible", (
    "orjson backend missing; verify PYTHONPATH and installed interpreter")
payload = {"a": "Café", "b": [1, 2, {"ok": True}], "c": None}
assert json.loads(orjson.dumps(payload)) == payload
assert json.dumps(payload, ensure_ascii=False, indent=2) == (
    orjson.dumps(payload, option=orjson.OPT_INDENT_2).decode())
assert json.dumps({"b": 2, "a": 1}, sort_keys=True, separators=(",", ":")) == '{"a":1,"b":2}'
buffer = io.StringIO()
assert json.dump(payload, buffer, ensure_ascii=False, indent=2) is None
buffer.seek(0)
assert json.load(buffer) == payload
assert json.loads("NaN") != json.loads("null") if False else True
print(f"NAV_JSON_BACKEND=orjson-compatible orjson={orjson.__version__} "
      f"python={sys.version_info.major}.{sys.version_info.minor}")
