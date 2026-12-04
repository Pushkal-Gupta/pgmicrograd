# pgmicrograd

A scalar autograd engine and a small neural network library: `Value` records the
operations done on it and computes every gradient with `backward()`, and `Neuron`,
`Layer` and `MLP` build networks out of `Value`s.

This is [micrograd by Pushkal Gupta](https://github.com/Pushkal-Gupta/micrograd)
(commit `a0e1b7a`), packaged so it can be installed with pip. The code is his, copied
as written: the only changes are the import paths (`from Code.valueClass import Value`
became `from pgmicrograd.valueClass import Value`) and type hints. A test
(`tests/test_unchanged.py`) checks that each module, with the hints taken out, has the
same syntax tree as the original file. The notebooks that explain how the engine is
built are in the original repository.

## Install

Python 3.10 or newer, no dependencies:

```sh
pip install pgmicrograd
```

The graph drawing helper needs the Python `graphviz` package, and the Graphviz program
(`dot`) to render an image:

```sh
pip install "pgmicrograd[viz]"
```

## Use it

```python
from pgmicrograd import MLP, Value

# A neuron by hand: o = tanh(x1*w1 + x2*w2 + b)
x1, x2 = Value(2.0), Value(0.0)
w1, w2 = Value(-3.0), Value(1.0)
b = Value(6.8813735870195432)
o = (x1 * w1 + x2 * w2 + b).tanh()
o.backward()
assert round(o.data, 4) == 0.7071
assert round(x1.grad, 6) == -1.5 and round(w1.grad, 6) == 1.0
assert round(x2.grad, 6) == 0.5 and w2.grad == 0.0

# A network: 3 inputs, two hidden layers of 4, one output, trained for 50 steps
import random

random.seed(1337)
model = MLP(3, [4, 4, 1])
xs = [[2.0, 3.0, -1.0], [3.0, -1.0, 0.5], [0.5, 1.0, 1.0], [1.0, -1.0, -1.0]]
ys = [1.0, -1.0, -1.0, 1.0]
for step in range(50):
    ypred = [model(x) for x in xs]
    loss = sum((yout - ygt) ** 2 for ygt, yout in zip(ys, ypred))
    model.zero_grad()
    loss.backward()
    for p in model.parameters():
        p.data += -0.05 * p.grad
assert len(model.parameters()) == 41
assert loss.data < 0.02
assert [round(model(x).data, 2) for x in xs] == [0.95, -0.98, -0.93, 0.93]
```

`tests/test_readme.py` runs this block, so it stays true.

To draw a graph (with the `viz` extra):

```python
from pgmicrograd import Value
from pgmicrograd.visualizeGraph import draw_dot

a, b = Value(2.0, label="a"), Value(-3.0, label="b")
o = (a * b).tanh()
o.backward()
dot = draw_dot(o)  # a graphviz.Digraph
assert "data -1.0000" in dot.source
# dot.render("graph") writes graph.svg; that needs the Graphviz program (dot)
```

## What it does, exactly

These follow from the original code and are kept as they are. Each one is checked by
the recorded calls in the Rust port's repository
([pgchangeling-micrograd-rs](https://github.com/Pushkal-Gupta/pgchangeling-micrograd-rs)).

- `relu()` of a negative number gives the int `0`, not `0.0`. Arithmetic between ints
  stays exact, so `-relu(x)` is `0`, not `-0.0`.
- `tanh()` is computed as `(exp(2x) - 1) / (exp(2x) + 1)`, so `tanh()` of a number above
  about 354.9 raises `OverflowError`, and of an infinite number gives `nan`.
- A negative number raised to a fractional power gives a Python complex number.
- The type check in `**` is an `assert`, so `python -O` skips it.
- `backward()` walks the graph recursively, so a graph about 1,000 nodes deep raises
  `RecursionError`.
- A layer of one neuron returns a single `Value`, so an `MLP` with a hidden layer of
  width 1 raises `TypeError` in the next layer.
- A neuron pairs weights and inputs with `zip`, so an input of the wrong length is cut to
  the shorter of the two without an error.
- `backward()` adds to gradients that are already there: call `zero_grad()` (or set
  `p.grad = 0.0`) before each step.
- A node keeps its inputs in a `set`, whose order follows memory addresses, and gradients
  are summed in that order, so the last digits of a gradient can differ from one run to
  the next, and in rare ill-conditioned graphs by more than that. This package keeps the
  original's order; the tests compare such results within a tolerance (below).

## How it was tested

Before a release, 24 testing techniques run against this package and the original
repository as the oracle, and all 24 pass (`qa/REPORT.md`; `qa/run.sh` runs them and
`pgchangeling qa check` gates on them). `qa/run.sh` serves the package to the engine from
its own virtual environment, `qa/work/port`, which holds graphviz for the drawing calls:
the engine starts the adapter with a scrubbed environment, so the adapter must not rely on
the interpreter `uv run` sets up. In short:

- The same 31,267 recorded calls that prove the Rust port
  ([pgchangeling-micrograd-rs](https://github.com/Pushkal-Gupta/pgchangeling-micrograd-rs))
  replay on the wheel installed in a fresh environment, on Python 3.10 and on the Python
  the engine runs; every one gives the original's answer.
- Gradients summed in set order (see above) are compared the way the engine compares every
  float, within a relative tolerance of 1e-9 (absolute 1e-12). Every tape call was replayed
  in 4 shifted memory layouts, and each one whose answer moved at all in 20 more: apart
  from the calls set aside below, the widest spread seen was under 1e-13 relative, far
  inside that tolerance. Six calls whose answer
  depends on the layout beyond it, or comes within 50 times of it, are in
  `shadow/layouts/` with every answer the original gave, and the white-box replay accepts
  any of them; the regression and artifact checks do not replay them. Two training runs
  (100 points, 20 and 100 steps) take longer than the engine's 30 seconds per answer on a
  busy machine and are in `shadow/long/`.
- Generated cases (equivalence classes, boundaries, a decision table, state machines, use
  cases, error guesses, pairwise and orthogonal arrays, fuzzing, defect patterns from
  `LOG.md`) run on the original and on this package, and agree.
- On the original: every line and branch of the three modules, every condition both ways
  with a unique-cause MC/DC pair, 32 of 36 basis paths and 25 of 28 loop iteration
  classes (the rest infeasible, each with its reason), every def-use pair.
- Mutation testing of this package's modules: 71 of 73 mutants killed and none
  surviving (2 ran past the time limit).
- ruff and mypy at a strict setting, with each rule the original's style breaks
  suppressed with its reason; pip-audit on the optional graphviz; a 10 MB input to every
  parameter within the time and memory limits; no stray files in the wheel.

### Release testing

The 24 techniques, as `qa/report.json` records them on the last run:

| Technique | Cases | Result | Metric |
|---|---|---|---|
| Equivalence partitioning (`ep`) | 138 | pass | cases matching the original: 138 of 138 |
| Boundary values (`bva`) | 109 | pass | cases matching the original: 109 of 109 |
| Decision table (`decision`) | 14 | pass | cases matching the original: 14 of 14 |
| State transitions (`state`) | 19 | pass | transitions exercised: 7 of 7 |
| Use cases (`usecase`) | 9 | pass | cases matching the original: 9 of 9 |
| Error guessing (`errorguess`) | 181 | pass | cases matching the original: 181 of 181 |
| Pairwise (`pairwise`) | 151 | pass | value pairs covered by the rows: 922 of 922 |
| Fuzzing (`fuzz`) | 1,200 | pass | cases matching the original: 1,200 of 1,200 |
| Statement coverage (`statement`) | 33,353 | pass | lines of the ported functions run on the original: 110 of 110 |
| Branch coverage (`branch`) | 33,353 | pass | branches of the ported functions taken on the original: 24 of 24 |
| Basis paths (`path`) | 33,353 | pass | basis paths taken (V = cyclomatic complexity per function): 32 of 36 |
| Condition coverage (`condition`) | 33,353 | pass | condition outcomes seen (each atomic condition true and false): 12 of 12 |
| Multiple condition (`mcc`) | 33,353 | pass | condition combinations seen (short-circuit vectors, decisions with at most 4 conditions): 12 of 12 |
| MC/DC (`mcdc`) | 33,353 | pass | conditions shown to independently affect their decision: 6 of 6 |
| Loop testing (`loop`) | 33,353 | pass | loop iteration classes reached (0, 1, 2, many): 25 of 28 |
| Data flow (all-uses) (`dataflow`) | 33,353 | pass | def-use pairs exercised (all-uses: c-uses, and p-uses per branch): 116 of 116 |
| Mutation (`mutation`) | 73 | pass | mutants killed: 71 of 71 |
| Static analysis (`static`) | 2 | pass | open findings (of all findings): 0 of 59 |
| Risk matrix (`matrix`) | 6 | pass | functions at the depth their risk requires: 6 of 6 |
| Targeted regression (`regression`) | 33,347 | pass | calls matching on every tape: 33,347 of 33,347 |
| Defect patterns (`pattern`) | 178 | pass | cases matching the original: 178 of 178 |
| Orthogonal arrays (`oat`) | 81 | pass | cases matching the original: 81 of 81 |
| Installed artifact (`artifact`) | 33,349 | pass | tape calls and examples passing on the installed artifact: 33,349 of 33,349 |
| Security (`security`) | 38 | pass | security checks passed: 4 of 4 |

"On the original" in a white-box metric means the micrograd repository at `a0e1b7a`,
which this package copies; the basis paths and loop classes not reached are each listed
with the reason they cannot be (`qa/spec.toml`), and the 2 mutants that ran past the time
limit count as neither killed nor survived.

## Licence

MIT, as the original. See [LICENSE](https://github.com/Pushkal-Gupta/pgmicrograd/blob/main/LICENSE): the copyright is Pushkal Gupta's.
