"""Gradients checked two ways: against values derived by hand, and against central
finite differences of the forward pass."""

from __future__ import annotations

import math
import random
from collections.abc import Callable

import pytest

from pgmicrograd import MLP, Value

# --- derived by hand -----------------------------------------------------------------


def test_notebook_neuron() -> None:
    # o = tanh(n), n = x1*w1 + x2*w2 + b with n = 0.8814 so that o = 1/sqrt(2):
    # do/dn = 1 - o**2 = 0.5, then each product passes on the other factor.
    x1, x2, w1, w2 = Value(2.0), Value(0.0), Value(-3.0), Value(1.0)
    b = Value(6.8813735870195432)
    o = (x1 * w1 + x2 * w2 + b).tanh()
    o.backward()
    assert o.data == pytest.approx(math.sqrt(0.5))
    assert x1.grad == pytest.approx(-1.5)
    assert w1.grad == pytest.approx(1.0)
    assert x2.grad == pytest.approx(0.5)
    assert w2.grad == 0.0
    assert b.grad == pytest.approx(0.5)


def test_loss_l() -> None:
    # L = (a*b + c) * f: dL/da = b*f, dL/db = a*f, dL/dc = f, dL/df = a*b + c
    a, b, c, f = Value(2.0), Value(-3.0), Value(10.0), Value(-2.0)
    loss = (a * b + c) * f
    loss.backward()
    assert loss.data == -8.0
    assert (a.grad, b.grad, c.grad, f.grad) == (6.0, -4.0, -2.0, 4.0)


def test_reused_nodes() -> None:
    a = Value(3.0)
    b = a + a
    b.backward()
    assert a.grad == 2.0
    # f = (a*b) * (a+b): df/da = b*(a+b) + a*b, df/db = a*(a+b) + a*b
    a, b = Value(-2.0), Value(3.0)
    f = (a * b) * (a + b)
    f.backward()
    assert (a.grad, b.grad) == (-3.0, -8.0)


def test_each_operation() -> None:
    x = Value(1.5)
    (x**3).backward()
    assert x.grad == pytest.approx(3 * 1.5**2)
    a, b = Value(3.0), Value(4.0)
    (a / b).backward()
    assert a.grad == pytest.approx(0.25)
    assert b.grad == pytest.approx(-3.0 / 16)
    x = Value(0.7)
    x.exp().backward()
    assert x.grad == pytest.approx(math.exp(0.7))
    x = Value(0.3)
    x.tanh().backward()
    assert x.grad == pytest.approx(1 - math.tanh(0.3) ** 2)
    x = Value(-2.0)
    x.relu().backward()
    assert x.grad == 0.0
    x = Value(2.0)
    x.relu().backward()
    assert x.grad == 1.0
    x = Value(5.0)
    (2.0 - x).backward()
    assert x.grad == -1.0
    x = Value(4.0)
    (2.0 / x).backward()
    assert x.grad == pytest.approx(-2.0 / 16)


def test_backward_adds_to_existing_gradients() -> None:
    x = Value(2.0)
    y = x * 3.0
    y.backward()
    y.backward()
    assert x.grad == 6.0


# --- finite differences ------------------------------------------------------------------

Fn = Callable[[list[Value]], Value]

FUNCTIONS: list[tuple[str, int, Fn]] = [
    ("poly", 1, lambda v: 3 * v[0] ** 2 - 4 * v[0] + 5),
    ("neuron", 5, lambda v: (v[0] * v[2] + v[1] * v[3] + v[4]).tanh()),
    ("ratio", 2, lambda v: (v[0] * v[1] + 1.0) / (v[1] ** 2 + 1.0)),
    ("exp-tanh", 2, lambda v: ((2 * v[0]).exp() - 1) / ((2 * v[0]).exp() + 1) * v[1]),
    ("relu-mix", 3, lambda v: (v[0] * v[1] - v[2]).relu() + v[0].relu() * v[2]),
    ("powers", 2, lambda v: v[0] ** 0.5 * v[1] ** -2 + v[0] ** 3),
    ("reuse", 2, lambda v: (v[0] * v[0] * v[1] + v[0]).tanh() * v[0]),
    ("chain", 1, lambda v: ((v[0] * 0.5).tanh() * 2 + 1).exp() - v[0]),
]


def numeric_grad(fn: Fn, xs: list[float], i: int, h: float = 1e-6) -> float:
    up = [Value(x + (h if j == i else 0.0)) for j, x in enumerate(xs)]
    down = [Value(x - (h if j == i else 0.0)) for j, x in enumerate(xs)]
    return float((fn(up).data - fn(down).data) / (2 * h))


@pytest.mark.parametrize(("name", "n", "fn"), FUNCTIONS, ids=[f[0] for f in FUNCTIONS])
def test_matches_finite_differences(name: str, n: int, fn: Fn) -> None:
    rng = random.Random(name)  # noqa: S311 - test inputs, not secrets
    for _ in range(25):
        xs = [rng.uniform(0.2, 2.0) for _ in range(n)]  # away from relu's kink at 0
        vs = [Value(x) for x in xs]
        fn(vs).backward()
        for i in range(n):
            assert vs[i].grad == pytest.approx(numeric_grad(fn, xs, i), rel=1e-5, abs=1e-6)


def test_mlp_parameter_gradients_match_finite_differences() -> None:
    random.seed(7)
    model = MLP(3, [4, 4, 1])
    xs = [[2.0, 3.0, -1.0], [3.0, -1.0, 0.5], [0.5, 1.0, 1.0]]
    ys = [1.0, -1.0, -1.0]

    def loss() -> Value:
        out: Value = sum((model(x) - y) ** 2 for x, y in zip(xs, ys, strict=True))
        return out

    model.zero_grad()
    loss().backward()
    h = 1e-6
    for p in model.parameters():
        p.data += h
        up = loss().data
        p.data -= 2 * h
        down = loss().data
        p.data += h
        assert p.grad == pytest.approx((up - down) / (2 * h), rel=1e-5, abs=1e-6)
