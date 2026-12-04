# Changelog

## [0.1.0] - 2026-12-03

First release: micrograd (github.com/Pushkal-Gupta/micrograd, commit a0e1b7a) as an
installable package.

- `pgmicrograd.Value`, `Neuron`, `Layer` and `MLP`, from `Code/valueClass.py` and
  `Code/neuralNet.py`, unchanged apart from import paths and type hints.
- `pgmicrograd.visualizeGraph.draw_dot` and `trace`, from `Visualize/visualizeGraph.py`,
  behind the optional `viz` extra (graphviz).
- Python 3.10 or newer; no runtime dependencies.
