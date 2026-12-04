# Release testing: pgmicrograd 0.1.0

Port of micrograd (github.com/Pushkal-Gupta/micrograd) a0e1b7a to python. Verdict: **pass**, 2026-12-04.

| Technique | Family | Result | Cases | Passed | Measure |
|---|---|---|---:|---:|---|
| ep | black | ok | 138 | 138 | cases matching the original: 138 of 138 |
| bva | black | ok | 109 | 109 | cases matching the original: 109 of 109 |
| decision | black | ok | 14 | 14 | cases matching the original: 14 of 14 |
| state | black | ok | 19 | 19 | transitions exercised: 7 of 7 |
| usecase | black | ok | 9 | 9 | cases matching the original: 9 of 9 |
| errorguess | black | ok | 181 | 181 | cases matching the original: 181 of 181 |
| pairwise | black | ok | 151 | 151 | value pairs covered by the rows: 922 of 922 |
| fuzz | black | ok | 1200 | 1200 | cases matching the original: 1200 of 1200 |
| statement | white | ok | 33353 | 33353 | lines of the ported functions run on the original: 110 of 110 |
| branch | white | ok | 33353 | 33353 | branches of the ported functions taken on the original: 24 of 24 |
| path | white | ok | 33353 | 33353 | basis paths taken (V = cyclomatic complexity per function): 32 of 36 |
| condition | white | ok | 33353 | 33353 | condition outcomes seen (each atomic condition true and false): 12 of 12 |
| mcc | white | ok | 33353 | 33353 | condition combinations seen (short-circuit vectors, decisions with at most 4 conditions): 12 of 12 |
| mcdc | white | ok | 33353 | 33353 | conditions shown to independently affect their decision: 6 of 6 |
| loop | white | ok | 33353 | 33353 | loop iteration classes reached (0, 1, 2, many): 25 of 28 |
| dataflow | white | ok | 33353 | 33353 | def-use pairs exercised (all-uses: c-uses, and p-uses per branch): 116 of 116 |
| mutation | white | ok | 73 | 71 | mutants killed: 71 of 71 |
| static | white | ok | 2 | 2 | open findings (of all findings): 0 of 59 |
| matrix | gray | ok | 6 | 6 | functions at the depth their risk requires: 6 of 6 |
| regression | gray | ok | 33347 | 33347 | calls matching on every tape: 33347 of 33347 |
| pattern | gray | ok | 178 | 178 | cases matching the original: 178 of 178 |
| oat | gray | ok | 81 | 81 | cases matching the original: 81 of 81 |
| artifact | gray | ok | 33349 | 33349 | tape calls and examples passing on the installed artifact: 33349 of 33349 |
| security | gray | ok | 38 | 38 | security checks passed: 4 of 4 |

## Details

### ep

Bar: every generated case runs on the original, meets any outcome the spec states, and the port gives the same answer.
Tape: `shadow/qa/ep.jsonl`. Side: both.


### bva

Bar: every generated case runs on the original, meets any outcome the spec states, and the port gives the same answer.
Tape: `shadow/qa/bva.jsonl`. Side: both.


### decision

Bar: every generated case runs on the original, meets any outcome the spec states, and the port gives the same answer.
Tape: `shadow/qa/decision.jsonl`. Side: both.


### state

Bar: every generated case runs on the original, meets any outcome the spec states, and the port gives the same answer.
Tape: `shadow/qa/state.jsonl`. Side: both.


### usecase

Bar: every generated case runs on the original, meets any outcome the spec states, and the port gives the same answer.
Tape: `shadow/qa/usecase.jsonl`. Side: both.


### errorguess

Bar: every generated case runs on the original, meets any outcome the spec states, and the port gives the same answer.
Tape: `shadow/qa/errorguess.jsonl`. Side: both.


### pairwise

Bar: every generated case runs on the original, meets any outcome the spec states, and the port gives the same answer.
Tape: `shadow/qa/pairwise.jsonl`. Side: both.

- the rows cover 922 of 922 value pairs

### fuzz

Bar: every generated case runs on the original, meets any outcome the spec states, and the port gives the same answer.
Tape: `shadow/qa/fuzz.jsonl`. Side: both.

- seed 0, 200 case(s) per function

### statement

Bar: Every reachable line of each ported function runs on the original under the tapes, or is listed with a reason; the port's unreached lines are listed.
Tape: `shadow/qa/*.jsonl`. Side: both.

- 110 of 110 lines of the ported functions run on the original. On the port (coverage.py --branch): 421 of 432 lines, 139 of 146 branches
- 11 unreached block(s) listed in the detail. Detail: qa/white/statement.json.

### branch

Bar: Every branch of each ported function is taken on the original, or listed with a reason; the port's branch coverage is reported where its tool has it.
Tape: `shadow/qa/*.jsonl`. Side: both.

- 24 of 24 branches of the ported functions taken on the original. On the port (coverage.py --branch): 421 of 432 lines, 139 of 146 branches
- 11 unreached block(s) listed in the detail. Detail: qa/white/branch.json. Nested functions (measured with sys.monitoring, qa/white/nested.json): Code/valueClass.py:105 build_topo: loop entries by iterations {'0': 399750, '1': 551099, '2': 749163, 'many': 17478}
- Visualize/visualizeGraph.py:10 build: loop entries by iterations {'0': 1254, '1': 18973, '2': 14051, 'many': 31}. Code/valueClass.py:105 build_topo: branch outcomes L106@12 left+right, L108@76 left+right
- Visualize/visualizeGraph.py:10 build: branch outcomes L11@12 left+right, L13@76 left+right.

### path

Bar: Each ported function's basis set (V linearly independent paths, McCabe) is taken, or each path not taken is listed with a reason. Full path coverage is infinite once a loop can repeat, so the basis set is the measure.
Tape: `shadow/qa/*.jsonl`. Side: original.

- 32 of 36 basis paths taken (V = cyclomatic complexity per function). Unreached, 0 without a reason: Code.valueClass:Value.backward#P2, Code.neuralNet:MLP.zero_grad#P2, Visualize.visualizeGraph:draw_dot#P3, Visualize.visualizeGraph:draw_dot#P4. 11035 call(s) left through an exception or a finally block and are not counted as paths. Detail: qa/white/path.json.

### condition

Bar: Every atomic condition in the ported functions is seen both true and false on the original, or listed with a reason.
Tape: `shadow/qa/*.jsonl`. Side: original.

- 12 of 12 condition outcomes seen (each atomic condition true and false). Detail: qa/white/condition.json. Nested functions (measured with sys.monitoring, qa/white/nested.json): Code/valueClass.py:105 build_topo: loop entries by iterations {'0': 399750, '1': 551099, '2': 749163, 'many': 17478}
- Visualize/visualizeGraph.py:10 build: loop entries by iterations {'0': 1254, '1': 18973, '2': 14051, 'many': 31}. Code/valueClass.py:105 build_topo: branch outcomes L106@12 left+right, L108@76 left+right
- Visualize/visualizeGraph.py:10 build: branch outcomes L11@12 left+right, L13@76 left+right.

### mcc

Bar: Every feasible combination of condition values (as Python's short-circuit evaluation can produce them) is seen for each decision with at most 4 conditions, or listed with a reason; larger decisions are reported.
Tape: `shadow/qa/*.jsonl`. Side: original.

- 12 of 12 condition combinations seen (short-circuit vectors, decisions with at most 4 conditions). A vector shows T, F or - (not evaluated) per condition. Detail: qa/white/mcc.json.

### mcdc

Bar: Each atomic condition has an independence pair on the original: unique-cause MC/DC (other conditions equal, short-circuited ones as don't-care), else masking MC/DC; or it is listed with a reason. Measured on the original only.
Tape: `shadow/qa/*.jsonl`. Side: original.

- 6 of 6 conditions shown to independently affect their decision. 6 unique-cause, 0 masking. Measured on the original only: no MC/DC tool for the port's language is wired in. Detail: qa/white/mcdc.json.

### loop

Bar: Each for and while loop in the ported functions runs 0, 1, 2 and many (3 or more) times on the original where feasible; an infeasible class is listed with a reason. Comprehensions are not counted as loops.
Tape: `shadow/qa/*.jsonl`. Side: original.

- 25 of 28 loop iteration classes reached (0, 1, 2, many). Unreached, 0 without a reason: Code.valueClass:Value.backward@L113:0, Code.neuralNet:MLP.zero_grad@L63:0, Visualize.visualizeGraph:draw_dot@L23:0. Most iterations seen in one entry: 65918. Detail: qa/white/loop.json. Nested functions (measured with sys.monitoring, qa/white/nested.json): Code/valueClass.py:105 build_topo: loop entries by iterations {'0': 399750, '1': 551099, '2': 749163, 'many': 17478}
- Visualize/visualizeGraph.py:10 build: loop entries by iterations {'0': 1254, '1': 18973, '2': 14051, 'many': 31}. Code/valueClass.py:105 build_topo: branch outcomes L106@12 left+right, L108@76 left+right
- Visualize/visualizeGraph.py:10 build: branch outcomes L11@12 left+right, L13@76 left+right.

### dataflow

Bar: All-uses: every def-use pair of a local variable in the ported functions is exercised on the original, or listed with a reason (all-defs follows).
Tape: `shadow/qa/*.jsonl`. Side: original.

- 116 of 116 def-use pairs exercised (all-uses: c-uses, and p-uses per branch). All-defs: 84 of 84 definitions reach a use. Definitions never used: Code.valueClass:Value.backward:visited@L104. Detail: qa/white/dataflow.json.

### mutation

Bar: the mutation score is reported and every surviving mutant is classified as equivalent or unreachable with a reason.
Tape: `shadow/*.jsonl`. Side: port.

- 73 mutant(s) of src/pgmicrograd: 71 killed, 0 survived, 0 unviable, 2 timed out; score 100.0%
- driven by every tape (shadow/*.jsonl and shadow/qa/*.jsonl), 120 s per answer (qa/mutate.sh); kills by tape: {'shadow/edge.jsonl': 72, 'shadow/holdout.jsonl': 73, 'shadow/qa/bva.jsonl': 53, 'shadow/qa/decision.jsonl': 15, 'shadow/qa/ep.jsonl': 68, 'shadow/qa/errorguess.jsonl': 53, 'shadow/qa/fuzz.jsonl': 55, 'shadow/qa/oat.jsonl': 62, 'shadow/qa/pairwise.jsonl': 64, 'shadow/qa/pattern.jsonl': 58, 'shadow/qa/state.jsonl': 49, 'shadow/qa/usecase.jsonl': 63, 'shadow/random.jsonl': 73, 'shadow/suite.jsonl': 65}
- timed-out mutants count as neither killed nor survived

### static

Bar: Zero findings at the strict setting on the port, or each one suppressed with a reason; every tool ran.

- 0 open finding(s) of 59. Tools: ruff ruff 0.17.6, mypy mypy 2.4.1 (compiled: yes). Detail: qa/white/static.json.

### matrix

Bar: each function has at least the cases its risk level requires (low 5, medium 20, high 40), and every one of them matches.

- micrograd_calls:expr risk 3x3=9 high: needs 40, has 22317, 22317 match
- micrograd_calls:neuron risk 2x3=6 high: needs 40, has 2226, 2226 match
- micrograd_calls:layer risk 2x2=4 medium: needs 20, has 1706, 1706 match
- micrograd_calls:mlp_forward risk 3x3=9 high: needs 40, has 3053, 3053 match
- micrograd_calls:mlp_train risk 3x3=9 high: needs 40, has 2781, 2781 match
- micrograd_calls:draw risk 2x1=2 low: needs 5, has 1264, 1264 match

### regression

Bar: the impacted functions' calls replay first, then every tape replays, and every call matches.
Tape: `shadow/qa/*.jsonl`. Side: both.

- no release tag yet: every function counts as impacted
- impacted: micrograd_calls:expr, micrograd_calls:neuron, micrograd_calls:layer, micrograd_calls:mlp_forward, micrograd_calls:mlp_train, micrograd_calls:draw
- impacted first: 33347 of 33347 call(s) match
- then everything: 33347 of 33347 call(s) on 14 tape(s) match

### pattern

Bar: every generated case runs on the original and the port gives the same answer.
Tape: `shadow/qa/pattern.jsonl`. Side: both.

- float from LOG.md: '2. A float half-way between two shortest strings (`642427059382234.25`) prints as'
- bigint from LOG.md: '3. A complex power whose size overflows raises `OverflowError` rather than returning a'

### oat

Bar: every generated case runs on the original, meets any outcome the spec states, and the port gives the same answer.
Tape: `shadow/qa/oat.jsonl`. Side: both.

- micrograd_calls:expr: L9, 9 runs for levels [3, 3, 3, 3]
- micrograd_calls:neuron: L9, 9 runs for levels [3, 3, 3, 2]
- micrograd_calls:layer: L9, 9 runs for levels [3, 3, 3, 3]
- micrograd_calls:mlp_forward: L18, 18 runs for levels [3, 3, 3, 3, 3, 2]
- micrograd_calls:mlp_train: L27, 27 runs for levels [3, 3, 3, 3, 3, 3, 3, 1, 2]
- micrograd_calls:draw: L9, 9 runs for levels [3, 3, 3]

### artifact

Bar: the release artifact builds, installs in a fresh environment, and the installed copy passes every tape and README example.
Tape: `shadow/qa/*.jsonl`. Side: artifact.

- build: uv build --out-dir "{dist}" . -> exit 0
- install into a fresh environment -> exit 0
- prepare: cp -R "$QA_ROOT/fuzz" . && uv pip install --quiet --python ../env/bin/python "graphviz==0.21" -> exit 0
- tapes on the installed copy: 33347 of 33347 call(s) match
- README examples: 2 of 2 pass

### security

Bar: no known vulnerable dependency, no input taking over 1 s on a 100 KB adversarial string, no crash or hang on a 10 MB input within the time and memory limits, no secret or stray file in the package.

- pip-audit on 1 dependency(ies) -> exit 0
- micrograd_calls:expr leaves at about 10 MB: answered in 4.9s, peak 1993 MiB
- micrograd_calls:expr ops at about 10 MB: answered in 0.2s, peak 64 MiB
- micrograd_calls:expr backward at about 10 MB: answered in 0.0s, peak 17 MiB
- micrograd_calls:expr root at about 10 MB: answered in 0.0s, peak 17 MiB
- micrograd_calls:neuron seed at about 10 MB: answered in 0.0s, peak 15 MiB
- micrograd_calls:neuron nin at about 10 MB: answered in 0.0s, peak 16 MiB
- micrograd_calls:neuron x at about 10 MB: answered in 0.4s, peak 174 MiB
- micrograd_calls:layer seed at about 10 MB: answered in 0.0s, peak 15 MiB
- micrograd_calls:layer nin at about 10 MB: answered in 0.0s, peak 15 MiB
- micrograd_calls:layer nout at about 10 MB: answered in 0.0s, peak 15 MiB
- micrograd_calls:layer x at about 10 MB: answered in 0.4s, peak 186 MiB
- micrograd_calls:mlp_forward seed at about 10 MB: answered in 0.0s, peak 17 MiB
- micrograd_calls:mlp_forward nin at about 10 MB: answered in 0.0s, peak 16 MiB
- micrograd_calls:mlp_forward nouts at about 10 MB: answered in 0.3s, peak 94 MiB
- micrograd_calls:mlp_forward x at about 10 MB: answered in 0.4s, peak 178 MiB
- micrograd_calls:mlp_forward params at about 10 MB: answered in 0.2s, peak 65 MiB
- micrograd_calls:mlp_train seed at about 10 MB: answered in 0.0s, peak 18 MiB
- micrograd_calls:mlp_train nin at about 10 MB: answered in 0.0s, peak 17 MiB
- micrograd_calls:mlp_train nouts at about 10 MB: answered in 0.3s, peak 102 MiB
- micrograd_calls:mlp_train xs at about 10 MB: answered in 0.1s, peak 64 MiB
- micrograd_calls:mlp_train ys at about 10 MB: answered in 0.5s, peak 186 MiB
- micrograd_calls:mlp_train steps at about 10 MB: answered in 0.0s, peak 17 MiB
- micrograd_calls:mlp_train loss at about 10 MB: answered in 0.0s, peak 65 MiB
- micrograd_calls:draw leaves at about 10 MB: answered in 4.1s, peak 1717 MiB
- micrograd_calls:draw ops at about 10 MB: answered in 0.1s, peak 63 MiB
- micrograd_calls:draw labels at about 10 MB: answered in 0.2s, peak 65 MiB
- backtracking probe: 8 of 8 adversarial 100 KB input(s) answered within 1s
- scanned pgmicrograd-0.1.0-py3-none-any.whl and pgmicrograd-0.1.0.tar.gz: no secrets or stray files

## Tools

- coverage: 7.18.0
- coverage.py: coverage.py --branch
- git: git version 2.50.1 (Apple Git-155)
- mypy: mypy 2.4.1 (compiled: yes)
- pgchangeling: 0.3.0
- pip-audit: 2.9.0
- pydantic: 2.14.4
- python: 3.11.4
- ruff: ruff 0.17.6
- uv: uv 0.13.6 (329bf9448 2026-10-26 aarch64-apple-darwin)
