"""Each behaviour listed under "What it does, exactly" in the README."""

from __future__ import annotations

import math
import random
import subprocess
import sys

import pytest

from pgmicrograd import MLP, Neuron, Value


def test_relu_of_a_negative_is_the_int_zero() -> None:
    r = Value(-2.0).relu()
    assert r.data == 0
    assert type(r.data) is int
    assert repr(r) == "Value(data = 0)"
    neg = -r
    assert type(neg.data) is int
    assert math.copysign(1.0, neg.data) == 1.0  # not -0.0


def test_tanh_overflows_and_infinity_gives_nan() -> None:
    assert Value(354.0).tanh().data == pytest.approx(1.0)
    with pytest.raises(OverflowError):
        Value(355.0).tanh()
    assert math.isnan(Value(math.inf).tanh().data)
    assert Value(-math.inf).tanh().data == -1.0


def test_negative_base_fractional_power_is_complex() -> None:
    assert isinstance((Value(-8.0) ** 0.5).data, complex)


def test_power_type_check_is_an_assert_skipped_by_dash_o() -> None:
    with pytest.raises(AssertionError):
        Value(2.0) ** "2"
    code = ("from pgmicrograd import Value\n"
            "try:\n    Value(2.0) ** '2'\nexcept AssertionError:\n    print('assert')\n"
            "except TypeError:\n    print('typeerror')\n")
    out = subprocess.run([sys.executable, "-O", "-c", code], capture_output=True, text=True,
                         check=True)
    assert out.stdout.strip() == "typeerror"


def test_deep_graph_raises_recursion_error() -> None:
    v = Value(0.5)
    for _ in range(sys.getrecursionlimit() + 100):
        v = v + 1.0
    with pytest.raises(RecursionError):
        v.backward()


def test_hidden_layer_of_one_breaks_the_next_layer() -> None:
    random.seed(1)
    with pytest.raises(TypeError):
        MLP(2, [1, 3])([1.0, 2.0])


def test_inputs_are_zipped_with_weights() -> None:
    random.seed(1)
    n = Neuron(3)
    short = n([1.0])
    expected = (n.b + n.w[0] * 1.0).tanh()
    assert short.data == expected.data


def test_gradients_accumulate_until_zeroed() -> None:
    random.seed(2)
    m = MLP(2, [2, 1])
    out = m([1.0, -1.0])
    out.backward()
    first = [p.grad for p in m.parameters()]
    m([1.0, -1.0]).backward()
    assert [p.grad for p in m.parameters()] == pytest.approx([2 * g for g in first])
    m.zero_grad()
    assert all(p.grad == 0.0 for p in m.parameters())


def test_zero_grad_without_parameters() -> None:
    for model in (MLP(2, []), MLP(2, [0])):
        model.zero_grad()
        assert model.parameters() == []
