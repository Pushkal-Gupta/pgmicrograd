#!/bin/sh
# Mutation testing of pgmicrograd's three modules, driven by every tape, with a timeout
# long enough for the suite's 20 training steps in Python. qa/run.sh sets QA_PORT_PYTHON to
# the adapter's environment (with graphviz).
set -eu
cd "$(dirname "$0")/.."
set --
for t in shadow/*.jsonl shadow/qa/*.jsonl; do set -- "$@" --tape "$t"; done
uv run -q --project "${PGCHANGELING:-../pgchangeling}" --with graphviz==0.21 \
    pgchangeling mutate --src src/pgmicrograd/valueClass.py --src src/pgmicrograd/neuralNet.py \
    --src src/pgmicrograd/visualizeGraph.py --ignore .git --ignore .venv --ignore qa \
    --ignore dist "$@" -j 8 --timeout 120 --out qa/work/mutation.json \
    -- "${QA_PORT_PYTHON:-python}" -B fuzz/adapter.py
