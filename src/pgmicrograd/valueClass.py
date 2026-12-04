from __future__ import annotations

import math
from typing import Any, Callable

class Value:

    def __init__(self,data: Any,_children: tuple[Value, ...] = (), _op: str = '',label: str = '') -> None:
        self.data = data
        self.grad = 0.0
        self._backward: Callable[[], None] = lambda : None
        self._prev = set(_children)
        self._op = _op
        self.label = label

    def __repr__(self) -> str:
        return f"Value(data = {self.data})"

    #Adding Operations allowed by micrograd
    
    def __add__(self,otherVar: Any) -> Value:
        otherVar = otherVar if isinstance(otherVar,Value) else Value(otherVar)
        output = Value(self.data + otherVar.data, (self,otherVar),'+')
        
        def _backward() -> None:
            self.grad += 1.0 * output.grad
            otherVar.grad += 1.0 * output.grad
        output._backward = _backward

        return output

    def __radd__(self,otherVar: Any) -> Value: #otherVar + self
        return self + otherVar  # type: ignore[no-any-return]  # mypy reads Value op Any as Any
    
    def __neg__(self) -> Value:
        return self * -1

    def __sub__(self,otherVar: Any) -> Value:
        return self + (-otherVar)  # type: ignore[no-any-return]  # mypy reads Value op Any as Any

    def __rsub__(self,otherVar: Any) -> Value: #OtherVar - self
        return otherVar + (-self)  # type: ignore[no-any-return]
    
    def __mul__(self,otherVar: Any) -> Value:
        otherVar = otherVar if isinstance(otherVar,Value) else Value(otherVar)
        output = Value(self.data * otherVar.data,(self,otherVar),'*')

        def _backward() -> None:
            self.grad += otherVar.data * output.grad
            otherVar.grad += self.data * output.grad  
        output._backward = _backward

        return output

    def __rmul__(self,otherVar: Any) -> Value:  #OtherVar * self
        return self * otherVar  # type: ignore[no-any-return]  # mypy reads Value op Any as Any

    def __truediv__(self,otherVar: Any) -> Value: # self/otherVar
        return self * (otherVar ** -1)  # type: ignore[no-any-return]  # mypy reads Value op Any as Any

    def __rtruediv__(self,otherVar: Any) -> Value:  #otherVar/self
        return (self ** -1) * (otherVar)  # type: ignore[no-any-return]  # mypy reads Value op Any as Any
        
    def tanh(self) -> Value:
        x = self.data
        t = ((math.exp(2*x)-1)/(math.exp(2*x)+1))
        output = Value(t,(self,),'tanh')
        
        def _backward() -> None:
            self.grad += (1 - (t**2)) * output.grad
        output._backward = _backward

        return output

    def relu(self) -> Value:
        out = Value(0 if self.data < 0 else self.data, (self,), 'ReLU')

        def _backward() -> None:
            self.grad += (out.data > 0) * out.grad
        out._backward = _backward

        return out

    def exp(self) -> Value:
        x = self.data
        output = Value(math.exp(x),(self,),'exp')

        def _backward() -> None:
            self.grad += output.data * output.grad # output.data is just math.exp(x)
        output._backward = _backward

        return output

    def __pow__(self,otherVar: Any) -> Value:
        assert isinstance(otherVar,(int,float)) # Ensuring only int or float powers are given
        output = Value(self.data**otherVar,(self,),f"**{otherVar}")

        def _backward() -> None:
            self.grad += otherVar * (self.data ** (otherVar - 1)) * output.grad
        output._backward = _backward

        return output

    def backward(self) -> None:
        self.grad = 1.0
        topo: list[Value] = []
        visited: set[Value] = set()
        def build_topo(v: Value) -> None:
            if v not in visited:
                visited.add(v)
                for child in v._prev:
                    build_topo(child)
                topo.append(v)
        build_topo(self)

        for node in reversed(topo):
            node._backward()
