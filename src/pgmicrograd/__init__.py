"""pgmicrograd: a scalar autograd engine (Value) and a small neural network library
(Neuron, Layer, MLP), packaged from github.com/Pushkal-Gupta/micrograd.

The drawing helper needs the optional extra: `pip install "pgmicrograd[viz]"`, then
`from pgmicrograd.visualizeGraph import draw_dot`.
"""

from pgmicrograd.neuralNet import MLP, Layer, Neuron
from pgmicrograd.valueClass import Value

__version__ = "0.1.0"
__all__ = ["MLP", "Layer", "Neuron", "Value", "__version__"]
