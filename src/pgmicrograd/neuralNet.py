from __future__ import annotations

import random
from typing import Any

from pgmicrograd.valueClass import Value
class Neuron:

    def __init__(self,nin: int) -> None: #nin -> (n)umber of (in)puts
        #Creating nin Value objects as weights with random value between  -1 and 1
        self.w = [Value(random.uniform(-1,1)) for _ in range(nin)]

        #Creating a bias for the neuron
        self.b = Value(random.uniform(-1,1))

    def __call__(self,x: Any) -> Value:
        # ∑w*x + b
        act = sum((wi*xi for wi,xi in zip(self.w,x)),self.b)
        output = act.tanh()
        return output

    def parameters(self) -> list[Value]:
        return self.w + [self.b]

class Layer:

    def __init__(self,nin: int,nout: int) -> None: #nout -> (n)umber of (out)puts
        #Creating nout number of neurons per layer
        self.neurons = [Neuron(nin) for _ in range(nout)]

    def __call__(self,x: Any) -> Any:
        #Initializing the neurons as done earlier
        outputs = [n(x) for n in self.neurons]
        return outputs[0] if len(outputs)==1 else outputs

    def parameters(self) -> list[Value]:
        params = []
        for neuron in self.neurons:
            ps = neuron.parameters()
            params.extend(ps)
        return params

class MLP:

    def __init__(self,nin: int,nouts: list[int]) -> None: #nouts -> number of outputs per layer(is an array)
        #Adding input layer size also
        sz = [nin]+nouts
        
        #Creates layer by layer, taking sizes one by one
        self.layers = [Layer(sz[i],sz[i+1]) for i in range(len(nouts))]

    def __call__(self,x: Any) -> Any:
        #Calling these layers sequentially
        for layer in self.layers:
            x = layer(x)
        return x

    def parameters(self) -> list[Value]:
        params = []
        for layer in self.layers:
            ps = layer.parameters()
            params.extend(ps)
        return params
    
    #Resetting the gradients otherwise they keep accumulating
    def zero_grad(self) -> None:
        for p in self.parameters():
            p.grad = 0.0
