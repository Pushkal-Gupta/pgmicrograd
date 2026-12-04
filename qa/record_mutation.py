"""Record qa/work/mutation.json (from qa/mutate.sh) as the mutation entry of qa/report.json.

The engine's own mutation run waits 10 seconds for each answer, and the suite's 20
training steps take Python longer than that, so qa/mutate.sh runs `pgchangeling mutate`
with a 120-second limit and this records the result by the engine's rule: the score is
reported and every survivor is classified ([[survivor]] in qa/spec.toml).
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from pgchangeling.qa import cli as qa_cli
from pgchangeling.qa.model import Metric, QAContext, TechniqueResult
from pgchangeling.qa.spec import load_spec

ROOT = Path(__file__).resolve().parent.parent


def main() -> int:
    m = json.loads((ROOT / "qa/work/mutation.json").read_text(encoding="utf-8"))["mutation"]
    spec = load_spec(ROOT / "qa/spec.toml")
    known = {(s.where, s.change) for s in spec.survivors}
    unclassified = [f"{s['where']} {s['change']}" for s in m["survivors"]
                    if (s["where"], s["change"]) not in known]
    judged = m["killed"] + m["survived"]
    notes = [f"{m['mutants']} mutant(s) of src/pgmicrograd: {m['killed']} killed, "
             f"{m['survived']} survived, {m['unviable']} unviable, {m['timeout']} timed out; "
             f"score {m['score'] * 100:.1f}%",
             f"driven by every tape (shadow/*.jsonl and shadow/qa/*.jsonl), 120 s per answer "
             f"(qa/mutate.sh); kills by tape: {m['by_tape']}",
             "timed-out mutants count as neither killed nor survived"]
    notes += [f"UNCLASSIFIED survivor {u}" for u in unclassified]
    res = TechniqueResult(
        id="mutation", family="white", side="port", cases=m["mutants"], passed=m["killed"],
        tape="shadow/*.jsonl", metric=Metric(name="mutants killed", hit=m["killed"],
                                             total=judged),
        bar="the mutation score is reported and every surviving mutant is classified as "
            "equivalent or unreachable with a reason",
        ok=judged > 0 and not unclassified, notes="\n".join(notes))
    ctx = QAContext(root=ROOT)
    old = qa_cli.load_report(ctx.qa_dir)
    rep = qa_cli.build_report(spec, qa_cli.merge(old, [res]), dict(old.tools) if old else {})
    qa_cli.write_report(ctx.qa_dir, rep)
    print("\n".join(notes))
    return 0 if res.ok else 1


if __name__ == "__main__":
    sys.exit(main())
