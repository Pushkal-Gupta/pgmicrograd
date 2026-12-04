#!/bin/sh
# Run every release-testing technique for pgmicrograd and write qa/report.json and
# qa/REPORT.md, with the pgchangeling qa engine (PGCHANGELING: its checkout, default the one
# next to this repository).
#
#   qa/run.sh            everything
#   qa/run.sh --only ep  the techniques named (comma-separated)
#
# The black-box and gray-box techniques run in `pgchangeling qa run`, mutation in
# qa/mutate.sh (recorded by qa/record_mutation.py), the white-box ones in
# qa/white_original.py (see each file for why); then `qa check` gates.
set -eu
cd "$(dirname "$0")/.."
export QA_ROOT="$PWD"
harness="${PGCHANGELING:-$PWD/../pgchangeling}"
[ -d qa/work/micrograd ] || {
    git clone -q https://github.com/Pushkal-Gupta/micrograd.git qa/work/micrograd
    git -C qa/work/micrograd checkout -q a0e1b7a93d08778015e2577c84dbb982d0638a95
}
run() { uv run -q --project "$harness" --with-editable . --with graphviz==0.21 "$@"; }
# The harness starts the adapter with a scrubbed environment, so the port runs in its own
# virtual environment that holds graphviz (the viz extra) itself, on the harness's Python;
# fuzz/adapter.py puts this checkout's src/ first. qa/mutate.sh uses the same one.
port="$PWD/qa/work/port/bin/python"
[ -x "$port" ] || {
    uv venv -q --python "$(uv run -q --project "$harness" python -c 'import sys; print(sys.executable)')" qa/work/port
    uv pip install -q --python "$port" graphviz==0.21
}
export QA_PORT_PYTHON="$port"
only="ep,bva,decision,state,usecase,errorguess,pairwise,oat,fuzz,pattern,regression,matrix,artifact,security"
if [ "${1:-}" = "--only" ]; then only=$2; fi
run pgchangeling qa run --only "$only" -j 8 --install-tools --port-cmd "$port fuzz/adapter.py"
# mutation: see qa/record_mutation.py for why it runs outside `qa run`
qa/mutate.sh > qa/work/mutation.txt
run python qa/record_mutation.py
case ",$only," in *,ep,*)
    uv run -q --no-project --python 3.14 --with-editable "$harness" --with-editable . \
        --with graphviz==0.21 --with coverage==7.18.0 --with ruff==0.17.6 --with mypy==2.4.1 \
        python qa/white_original.py ;;
esac
run pgchangeling qa check
