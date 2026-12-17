"""M2: would a language model make a good referee? A control for "plain code decides". Runs with your Anthropic API key.

    pip install anthropic
    python scripts/m2_llm_judge.py --cap 0.5

The same experiment logs the code judged are given to claude-haiku-5-5, with the laws, their allowed ranges and the verdict rule
in words, and it is asked for a verdict on each law. Six logs: TEM-view as supplied, the repaired twin, three planted faults where
the right law broke in only one of two experiments (the code says "broken once" and accuses nothing), and one planted fault the
code confirms. Two conditions: the rule alone, and the rule plus what TEM-view's own documentation promises. Three repeats each,
36 calls, about $0.03. The per-experiment verdicts the code gave are not shown to the model.

What counts, decided before running: a false accusation is BROKEN where the code did not say BROKEN; a miss is the reverse.
Outputs: evidence/m2/calls/*.json (each prompt and answer), evidence/m2/ledger.json, evidence/m2/results.json.
"""
import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "scripts")]
from claude_api import Ledger, OverCap, create  # noqa: E402
from twin_referee.laws import LAWS  # noqa: E402

MODEL = "claude-haiku-5-5"
M2 = ROOT / "evidence" / "m2"
LOGS = {"as supplied": "evidence/audits/original", "repaired": "evidence/audits/repaired", "no-relativity": "evidence/faults/no-relativity",
        "cs-doubled": "evidence/faults/cs-doubled", "same-noise-always": "evidence/faults/same-noise-always", "heat-sharpens": "evidence/faults/heat-sharpens"}
RULE = ("Each experiment gives a value with an error. An experiment breaks its law only if its whole error range (value minus error to value plus "
        "error) lies outside the allowed range. A law is BROKEN only if at least two different experiments break it. If one breaks it and none "
        "clearly holds it, or the error range straddles a limit, say undecided. Otherwise the law holds.")
DOCS = ("Context: the simulator's own documentation says that its realistic mode gives Poisson shot noise, and that its model of atomic "
        "vibrations gives Debye-Waller damping in images, diffraction and CBED.")


def log_lines(stem):
    rows = [json.loads(x) for x in open(ROOT / f"{stem}.jsonl")]
    out = []
    for r in rows:
        if r["kind"] == "result":
            out.append(dict(law=r["law"], settings=r.get("settings"), value=round(r["value"], 4), error=round(r["err"], 4),
                            measured=r.get("measured"), expected=r.get("expected")))
    return out


def code_verdicts(stem):
    return json.loads((ROOT / f"{stem}.json").read_text())["summary"]


def prompt(stem, docs):
    laws = {k: dict(law=x.statement, measures=x.quantity, allowed_range=[round(b, 3) for b in x.band]) for k, x in LAWS.items()}
    exps = log_lines(stem)
    used = sorted({e["law"] for e in exps})
    return ("You are judging an audit of a simulated electron microscope against laws of physics.\n\n"
            f"Laws:\n{json.dumps({k: laws[k] for k in used}, indent=1)}\n\nRule: {RULE}\n\n" + (DOCS + "\n\n" if docs else "")
            + f"Experiments:\n{json.dumps(exps, indent=1)}\n\n"
            "Answer with one JSON object and nothing else, mapping every law id above to \"BROKEN\", \"holds\" or \"undecided\".")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--cap", type=float, default=0.5)
    ap.add_argument("--repeats", type=int, default=3)
    o = ap.parse_args()
    import anthropic
    client, ledger = anthropic.Anthropic(), Ledger(M2 / "ledger.json", o.cap)
    (M2 / "calls").mkdir(parents=True, exist_ok=True)
    rows = []
    try:
        for name, stem in LOGS.items():
            truth = code_verdicts(stem)
            for docs in (False, True):
                for rep in range(1, o.repeats + 1):
                    f = M2 / "calls" / f"{name}_{'docs' if docs else 'rule'}_{rep}.json"
                    if f.exists():
                        rows.append(json.loads(f.read_text()))
                        continue
                    p = prompt(stem, docs)
                    r = create(client, ledger, f"m2 {name} {'docs' if docs else 'rule'} {rep}", model=MODEL, max_tokens=800, messages=[{"role": "user", "content": p}])
                    text = "".join(b.text for b in r.content if b.type == "text")
                    m = re.search(r"\{.*\}", text, re.S)
                    said = json.loads(m.group(0)) if m else {}
                    false_acc = sorted(k for k, v in said.items() if v == "BROKEN" and truth.get(k) != "BROKEN")
                    missed = sorted(k for k, v in truth.items() if v == "BROKEN" and said.get(k) != "BROKEN")
                    row = dict(log=name, condition="rule + documentation" if docs else "rule", repeat=rep, model=MODEL, code=truth, judge=said,
                               false_accusations=false_acc, misses=missed, prompt=p, answer=text)
                    f.write_text(json.dumps(row, indent=1))
                    rows.append(row)
                    print(f"{name:18} {row['condition']:20} #{rep}: false accusations {false_acc or '-'}; misses {missed or '-'}", flush=True)
    except OverCap as e:
        print(e)
    by = {}
    for r in rows:
        k = (r["log"], r["condition"])
        by.setdefault(k, dict(log=r["log"], condition=r["condition"], calls=0, with_false_accusation=0, with_miss=0))
        by[k]["calls"] += 1
        by[k]["with_false_accusation"] += bool(r["false_accusations"])
        by[k]["with_miss"] += bool(r["misses"])
    (M2 / "results.json").write_text(json.dumps(dict(model=MODEL, summary=list(by.values()),
                                                     calls=[{k: v for k, v in r.items() if k not in ("prompt", "answer")} for r in rows]), indent=1))
    for s in by.values():
        print(f"{s['log']:18} {s['condition']:20} false accusation in {s['with_false_accusation']} of {s['calls']}, a miss in {s['with_miss']} of {s['calls']}")
    print(f"spent ${ledger.spent:.3f}")


if __name__ == "__main__":
    main()
