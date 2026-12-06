from __future__ import annotations

import importlib
import sys

_module_name = (__spec__.name.rsplit(".", 1)[-1] if __spec__ else __name__.rsplit(".", 1)[-1])
_implementation = importlib.import_module(f".analysis.{_module_name}", package=__package__)

if __name__ == "__main__":
    raise SystemExit(_implementation.main())

sys.modules[__name__] = _implementation
