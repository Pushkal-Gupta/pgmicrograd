"""The package's code is the original's code: only packaging and type hints differ.

The hints come with two kinds of lines the original lacks, both removed before comparing:
`from __future__ import annotations` and `from typing import ...`.

tests/upstream/ holds the original files from github.com/Pushkal-Gupta/micrograd at commit
a0e1b7a (Code/valueClass.py, Code/neuralNet.py, Visualize/visualizeGraph.py). Each module
here, with its annotations and the `from __future__ import annotations` line removed and
the original's absolute imports (`from Code.valueClass import Value`) put back, must
parse to the same syntax tree as the original.
"""

from __future__ import annotations

import ast
import hashlib
from pathlib import Path

import pytest

import pgmicrograd

HERE = Path(__file__).parent
PKG = Path(pgmicrograd.__file__).parent  # the source tree, or the installed copy

PAIRS = [
    ("valueClass.py", "valueClass.py"),
    ("neuralNet.py", "neuralNet.py"),
    ("visualizeGraph.py", "visualizeGraph.py"),
]

UPSTREAM_SHA256 = {
    "valueClass.py": "7211c4963086d5ea9b87f930f1be2a05cf87330a4eb9dc3d361ecef18d276c0f",
    "neuralNet.py": "688acb95d827015223f8b402a1de479af94762836561debc9b8b48cb4448dfe3",
    "visualizeGraph.py": "91d89cba061e699f6810e743a1a04c7cbe269453e4ef203baedbcabb31928644",
}

IMPORTS = {"pgmicrograd.valueClass": "Code.valueClass"}


class Strip(ast.NodeTransformer):
    """Remove annotations and the __future__ import; map the package's imports back."""

    def visit_ImportFrom(self, node: ast.ImportFrom) -> ast.AST | None:
        if node.module in ("__future__", "typing"):
            return None
        if node.module in IMPORTS:
            node.module = IMPORTS[node.module]
        return node

    def visit_FunctionDef(self, node: ast.FunctionDef) -> ast.AST:
        node.returns = None
        for a in node.args.args + node.args.kwonlyargs + node.args.posonlyargs:
            a.annotation = None
        if node.args.vararg:
            node.args.vararg.annotation = None
        if node.args.kwarg:
            node.args.kwarg.annotation = None
        self.generic_visit(node)
        return node

    def visit_AnnAssign(self, node: ast.AnnAssign) -> ast.AST | None:
        if node.value is None:
            return None
        return ast.copy_location(ast.Assign(targets=[node.target], value=node.value), node)


def tree(path: Path) -> str:
    t = Strip().visit(ast.parse(path.read_text(encoding="utf-8")))
    return ast.dump(ast.fix_missing_locations(t), include_attributes=False)


@pytest.mark.parametrize(("ours", "theirs"), PAIRS)
def test_same_syntax_tree_as_the_original(ours: str, theirs: str) -> None:
    upstream = HERE / "upstream" / theirs
    assert hashlib.sha256(upstream.read_bytes()).hexdigest() == UPSTREAM_SHA256[theirs]
    assert tree(PKG / ours) == tree(upstream)
