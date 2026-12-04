"""The replay adapter for pgmicrograd: the original's tapes, answered by this package.

    python fuzz/adapter.py        # one JSON request per line on stdin, one answer out

fuzz/micrograd_calls.py is the Rust port's wrapper, byte for byte. It imports the
original's modules (`Code.valueClass`, `Code.neuralNet`, `Visualize.visualizeGraph`);
here those names are bound to this package's modules first, so every call runs on
pgmicrograd, as installed in the interpreter that runs this script.
"""

from __future__ import annotations

import json
import math
import sys
import types
from pathlib import Path
from typing import Any

# In a checkout, the package's own src/ comes first (so a mutation test's copy of the
# tree runs its own copy); where there is no src/ next to fuzz/ (the installed-wheel
# check), the installed package is used.
_SRC = Path(__file__).resolve().parent.parent / "src"
if (_SRC / "pgmicrograd").is_dir():
    sys.path.insert(0, str(_SRC))

import pgmicrograd  # noqa: E402
import pgmicrograd.neuralNet  # noqa: E402
import pgmicrograd.valueClass  # noqa: E402

code = types.ModuleType("Code")
code.valueClass = pgmicrograd.valueClass  # type: ignore[attr-defined]
code.neuralNet = pgmicrograd.neuralNet  # type: ignore[attr-defined]
sys.modules["Code"] = code
sys.modules["Code.valueClass"] = pgmicrograd.valueClass
sys.modules["Code.neuralNet"] = pgmicrograd.neuralNet
try:
    import pgmicrograd.visualizeGraph

    viz = types.ModuleType("Visualize")
    viz.visualizeGraph = pgmicrograd.visualizeGraph  # type: ignore[attr-defined]
    sys.modules["Visualize"] = viz
    sys.modules["Visualize.visualizeGraph"] = pgmicrograd.visualizeGraph
except ImportError:  # without the viz extra, draw() raises ModuleNotFoundError
    pass

sys.path.insert(0, str(Path(__file__).resolve().parent))
import micrograd_calls  # noqa: E402

sys.setrecursionlimit(1000)


def answer(line: str) -> dict[str, Any]:
    try:
        req = json.loads(line)
    except ValueError:
        return {"unsupported": True}
    name = str(req.get("fn", "")).partition(":")[2]
    if name not in micrograd_calls.FUNCTIONS:
        return {"unsupported": True}
    fn = getattr(micrograd_calls, name)
    try:
        out = fn(*req.get("args", []), **req.get("kwargs", {}))
    except Exception as exc:  # noqa: BLE001 - every exception is an answer
        return {"error": type(exc).__name__}
    return {"result": out}


def main() -> int:
    for line in sys.stdin:
        if not line.strip():
            continue
        ans = answer(line)
        try:
            text = json.dumps(ans, allow_nan=False)
        except ValueError:
            bad = isinstance(ans.get("result"), float) and not math.isfinite(ans["result"])
            text = json.dumps({"error": "ValueError" if not bad else "OverflowError"})
        sys.stdout.write(text + "\n")
        sys.stdout.flush()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
