# LOG

Defects and surprises met while packaging micrograd and proving it, in order. The Rust
port's log (pgchangeling-micrograd-rs, LOG.md) has the full replay history; this lists
what bears on the Python package.

1. `relu()` returns the int `0` for a negative input, so int arithmetic (exact, any size)
   enters the graph: `-relu(x)` is `0`, not `-0.0`, and `0**0` is the int `1`. Kept as is.
2. A float half-way between two shortest strings (`642427059382234.25`) prints as
   `642427059382234.2` in Python's repr; a port that rounds the tie up differs.
3. A complex power whose size overflows raises `OverflowError` rather than returning a
   complex number.
4. A DOT label with a newline spans lines in `draw_dot`'s output; anything that splits the
   DOT text into lines must split it into statements instead.
5. Gradients are summed in the order of a `set` of nodes, which follows memory addresses:
   the last bits of a gradient differ between runs, and in 5 of 30,000 random calls beyond
   a relative tolerance of 1e-9. Those are in `shadow/layouts/` with each answer. Replayed
   in 20 shifted layouts, one more call (holdout line 11254) spread to 2e-11, within 50
   times of the tolerance, and moved there too; every other call stayed under 1e-13.
6. `backward()` recurses and raises `RecursionError` at about 1,000 levels.
7. The `__pow__` type check is an `assert`, removed by `python -O`.
8. The release engine starts the adapter with a scrubbed environment and its own
   interpreter, so the drawing calls failed with `ModuleNotFoundError` for graphviz when that
   interpreter lacked it. `qa/run.sh` now serves the adapter from `qa/work/port`, a virtual
   environment with graphviz installed.
9. The suite's 20-step training call on 100 points took 15 s alone and 33 s on a loaded
   machine, past the engine's 30 s per answer; it is in `shadow/long/` with the 100-step
   demo.
