"""Command line.

python -m twin_referee audit --twin original            every law's standard experiments on one twin
python -m twin_referee faults                           the same on every planted fault, to measure the referee itself
python -m twin_referee laws                             the laws, their limits and their sources
python -m twin_referee verify                           checks every log, every limit and every sealed answer
python -m twin_referee trust                            what the referee knows about the twin, for another agent to read
python -m twin_referee build --twin repaired            prints the folder of a prepared twin, for use with other tools
"""
import argparse
import json
import time
from pathlib import Path
from .laws import LAWS
from .referee import Ledger, Referee


def audit(twin, out, quiet=False):
    from .twin import connect
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    log = out / f"{twin}.jsonl"
    log.unlink(missing_ok=True)
    t, tem = time.time(), connect(twin)
    try:
        s = Referee(tem, Ledger(log)).standard(say=lambda x: None if quiet else print(x, flush=True))
    finally:
        tem.close()
    bad = [k for k, v in s.items() if v == "BROKEN"]
    (out / f"{twin}.json").write_text(json.dumps(dict(twin=twin, summary=s, broken=bad, seconds=round(time.time() - t)), indent=1))
    print(f"{twin}: {len(bad)} of {len(s)} laws broken {bad}; others not clean: { {k: v for k, v in s.items() if v not in ('holds', 'BROKEN')} } ({time.time() - t:.0f} s)", flush=True)
    return s


def main():
    ap = argparse.ArgumentParser(prog="twin_referee", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("audit")
    a.add_argument("--twin", default="original")
    a.add_argument("--out", default="evidence/audits")
    f = sub.add_parser("faults")
    f.add_argument("--out", default="evidence/faults")
    f.add_argument("--only", nargs="*")
    f.add_argument("--part", default="1/1", help="e.g. 1/2 and 2/2 in two terminals")
    sub.add_parser("laws")
    sub.add_parser("verify")
    sub.add_parser("trust")
    b = sub.add_parser("build")
    b.add_argument("--twin", default="repaired", help="original, repaired, noise-only, or a planted fault")
    o = ap.parse_args()
    if o.cmd == "audit":
        audit(o.twin, o.out)
    elif o.cmd == "verify":
        from .verify import main as verify
        raise SystemExit(verify())
    elif o.cmd == "trust":
        from .trust import report
        print(report())
    elif o.cmd == "build":
        from .faults import FAULTS
        from .twin import build
        print(build("noise-only", fixes=["02"]) if o.twin == "noise-only" else build(o.twin, fixes=o.twin != "original", edits=FAULTS[o.twin].edits if o.twin in FAULTS else ()))
    elif o.cmd == "laws":
        for x in LAWS.values():
            print(f"{x.id}: {x.statement}\n   measures {x.quantity}, allowed {x.band[0]:.2f} to {x.band[1]:.2f}. {x.why_band}\n   " + "; ".join(f"{q['text']} {q['url']}" for q in x.cites))
    else:
        from .faults import FAULTS
        i, n = map(int, o.part.split("/"))
        for k in (o.only or list(FAULTS))[i - 1::n]:
            audit(k, o.out, quiet=True)


if __name__ == "__main__":
    main()
