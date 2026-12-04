"""Draw the notebook's neuron, as Visualize/demoVisualize.py in the original does.

    pip install "pgmicrograd[viz]"   # and the Graphviz program (dot)
    python examples/visualize.py     # writes computation_graph.svg here

Adapted from the original's demo: the import paths are the package's, and the file is
written next to this script without opening a viewer.
"""

from pathlib import Path

from pgmicrograd import Value
from pgmicrograd.visualizeGraph import draw_dot

x1 = Value(2.0, label="x1")
x2 = Value(0.0, label="x2")

w1 = Value(-3.0, label="w1")
w2 = Value(1.0, label="w2")
b = Value(6.881373587, label="b")

n = x1 * w1 + x2 * w2 + b
o = n.tanh()
o.label = "o"

o.backward()

dot = draw_dot(o)
dot.render(str(Path(__file__).parent / "computation_graph"), view=False, cleanup=True)
print(f"o = {o.data:.4f}; wrote computation_graph.svg")
