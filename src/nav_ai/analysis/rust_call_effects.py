"""Optional native CALL effect mapping; Python remains the explicit baseline."""
from __future__ import annotations

import os
from typing import Any

from .interprocedural import build_caller_var_effect_map as _python_map


def build_caller_var_effect_map(binding: dict[str, Any]) -> dict[int, list[dict[str, Any]]]:
    backend = os.environ.get("NAV_CALL_EFFECTS_BACKEND", "python").lower()
    if backend == "python":
        return _python_map(binding)
    if backend != "rust":
        raise ValueError(f"Unknown NAV_CALL_EFFECTS_BACKEND: {backend}")
    try:
        import orjson
        from nav_ai import _nav_call_effects
    except ImportError as exc:
        raise RuntimeError("Rust CALL effects requested but native wheel is unavailable") from exc
    # Preserve the Python semantics for non-ASCII formal names and casefolding.
    # The native fast path currently implements the ASCII NAV identifier subset.
    if any(not str(item.get("parameter", "")).isascii()
           for site in binding.get("call_sites", [])
           for item in site.get("arguments", [])):
        return _python_map(binding)
    encoded = orjson.dumps(binding).decode("utf-8")
    raw = _nav_call_effects.map_call_effects(encoded)
    return {int(line): effects for line, effects in orjson.loads(raw).items()}
