"""The README's first Python block runs and its assertions hold."""

from __future__ import annotations

import re
from pathlib import Path

README = Path(__file__).parent.parent / "README.md"


def blocks() -> list[str]:
    return re.findall(r"```python\n(.*?)```", README.read_text(encoding="utf-8"), re.DOTALL)


def test_readme_example_runs() -> None:
    code = blocks()[0]
    assert "backward()" in code
    exec(compile(code, str(README), "exec"), {})


def test_drawing_example_runs() -> None:
    namespace: dict[str, object] = {}
    exec(compile(blocks()[1], str(README), "exec"), namespace)
    assert "rankdir=LR" in str(getattr(namespace["dot"], "source", ""))


def test_links_are_absolute() -> None:
    # PyPI renders the README without the repository, so a relative link there breaks.
    targets = re.findall(r"\]\(([^)]+)\)", README.read_text(encoding="utf-8"))
    assert targets
    assert [t for t in targets if not t.startswith("https://")] == []
