import gc
import io
import json
import statistics
import sys
import time
import zipfile
from pathlib import Path

import msgspec
import orjson

with zipfile.ZipFile(sys.argv[1]) as outer:
    nested = [n for n in outer.namelist() if n.endswith(".zip")]
    assert len(nested) == 1, nested
    with zipfile.ZipFile(io.BytesIO(outer.read(nested[0]))) as archive:
        entries = sorted((i for i in archive.infolist() if i.filename.endswith(".json")), key=lambda i: i.file_size, reverse=True)
        assert entries
        print("Largest JSON entries:", [(i.filename, i.file_size) for i in entries[:10]])
        selected = next(i for i in entries if i.filename == sys.argv[2]) if len(sys.argv) > 2 else entries[0]
        data = json.loads(archive.read(selected))

methods = {
    "stdlib_pretty": lambda: json.dumps(data, ensure_ascii=False, indent=2, default=str).encode(),
    "stdlib_compact": lambda: json.dumps(data, ensure_ascii=False, separators=(",", ":"), default=str).encode(),
    "orjson_pretty": lambda: orjson.dumps(data, option=orjson.OPT_INDENT_2),
    "orjson_compact": lambda: orjson.dumps(data),
    "msgspec": lambda: msgspec.json.encode(data),
}
results = []
for name, encode in methods.items():
    timings = []
    decode_timings = []
    try:
        for _ in range(3):
            gc.collect()
            start = time.perf_counter()
            output = encode()
            timings.append(time.perf_counter() - start)
            size = len(output)
            start = time.perf_counter()
            decoded = orjson.loads(output) if name.startswith("orjson") else msgspec.json.decode(output) if name == "msgspec" else json.loads(output)
            decode_timings.append(time.perf_counter() - start)
            assert decoded == data, "Round-trip mismatch"
            del decoded
            del output
        row = {"method": name, "seconds": timings, "median_seconds": statistics.median(timings), "bytes": size, "median_decode_seconds": statistics.median(decode_timings), "equivalent": True}
    except (ValueError, TypeError, AssertionError) as exc:
        row = {"method": name, "equivalent": False, "error": str(exc)}
    results.append(row)
    print(row, flush=True)
Path("json-benchmark-results.json").write_text(json.dumps({"dataset": selected.filename, "original_bytes": selected.file_size, "results": results}, indent=2))
