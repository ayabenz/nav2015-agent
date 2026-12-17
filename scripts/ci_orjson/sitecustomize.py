"""Opt-in orjson acceleration for NAV Test -> Hardened GitHub Actions.

Enabled only when NAV_PIPELINE_ORJSON=1 and this directory is in PYTHONPATH.
Preserves stdlib JSON API and canonical hash bytes where needed; it never
changes the production NAV/MCP runtime.
"""
from __future__ import annotations

import os

if os.getenv("NAV_PIPELINE_ORJSON") == "1":
    import json as _json

    try:
        import orjson as _orjson
    except ImportError:
        # Dependency bootstrap may run before installation; verify after pip.
        pass
    else:
        _original_dumps = _json.dumps
        _original_loads = _json.loads

        def _loads(value, *, cls=None, object_hook=None, parse_float=None,
                   parse_int=None, parse_constant=None, object_pairs_hook=None, **kwargs):
            if cls is not None or object_hook is not None or parse_float is not None \
                    or parse_int is not None or parse_constant is not None \
                    or object_pairs_hook is not None or kwargs:
                return _original_loads(value, cls=cls, object_hook=object_hook,
                    parse_float=parse_float, parse_int=parse_int,
                    parse_constant=parse_constant, object_pairs_hook=object_pairs_hook,
                    **kwargs)
            try:
                return _orjson.loads(value)
            except _orjson.JSONDecodeError:
                return _original_loads(value)

        def _dumps(value, *, skipkeys=False, ensure_ascii=True, check_circular=True,
                   allow_nan=True, cls=None, indent=None, separators=None,
                   default=None, sort_keys=False, **kwargs):
            args = dict(skipkeys=skipkeys, ensure_ascii=ensure_ascii,
                check_circular=check_circular, allow_nan=allow_nan, cls=cls,
                indent=indent, separators=separators, default=default,
                sort_keys=sort_keys, **kwargs)
            # Exact fingerprint descriptors must keep their byte representation.
            if sort_keys and separators == (",", ":"):
                return _original_dumps(value, **args)
            if skipkeys or not check_circular or not allow_nan or cls is not None \
                    or default is not None or kwargs:
                return _original_dumps(value, **args)
            if indent not in (None, 2) or (indent is None and separators != (",", ":")) \
                    or separators not in (None, (",", ":")):
                return _original_dumps(value, **args)
            if indent == 2 and separators is not None:
                return _original_dumps(value, **args)
            option = _orjson.OPT_PASSTHROUGH_DATETIME
            if indent == 2:
                option |= _orjson.OPT_INDENT_2
            if sort_keys:
                option |= _orjson.OPT_SORT_KEYS
            try:
                encoded = _orjson.dumps(value, option=option)
            except (TypeError, ValueError):
                return _original_dumps(value, **args)
            if ensure_ascii and not encoded.isascii():
                return _original_dumps(value, **args)
            return encoded.decode("utf-8")

        def _load(stream, **kwargs):
            return _loads(stream.read(), **kwargs)

        def _dump(value, stream, **kwargs):
            stream.write(_dumps(value, **kwargs))
            return None

        _json.loads = _loads
        _json.dumps = _dumps
        _json.load = _load
        _json.dump = _dump
        _json._nav_pipeline_json_backend = "orjson-compatible"
