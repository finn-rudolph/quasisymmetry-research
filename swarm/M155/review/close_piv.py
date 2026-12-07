#!/usr/bin/env python3
"""Referee of M155: Singular std over Q of review/piv_<CASE>.json (equations after my unit pivots) with the
hypotheses h*i - 1.  usage: close_piv.py CASE [timeout=s] [gb=G] [alg=std|slimgb] [extra=p1;p2] [hyp=h1;h2] [vars=v1,v2]"""
import json, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from qslib import singular

HERE = Path(__file__).resolve().parent


def main(argv):
    case = argv[0]
    opts = dict(a.split("=", 1) for a in argv[1:] if "=" in a)
    d = json.loads((HERE / f"piv_{case}.json").read_text())
    if d.get("unit"):
        print(case, "UNIT (a nonzero constant after the pivots)")
        return 0
    hyps = d["hyps"] + [h for h in opts.get("hyp", "").split(";") if h]
    extra = [e for e in opts.get("extra", "").split(";") if e]
    iv = [f"ih{j}" for j in range(len(hyps))]
    allv = d["vars"] + [v for v in opts.get("vars", "").split(",") if v and v not in d["vars"]] + iv
    gens = [s.replace(" ", "") for s in d["eqs"]] + extra + [f"({h.replace(' ', '')})*ih{j}-1" for j, h in enumerate(hyps)]
    alg = opts.get("alg", "std")
    script = "\n".join([f"ring r = 0, ({','.join(allv)}), dp;", "option(redSB);",
                        "ideal I = " + ",\n".join(gens) + ";", f"ideal G = {alg}(I);",
                        singular.emit("G1", "G[1]"), singular.emit("n", "size(G)")])
    t0 = time.time()
    run = singular.run(script, timeout=float(opts.get("timeout", 3000)), max_rss_gb=float(opts.get("gb", 3)),
                       cores="0-11")
    print(run.summary())
    if not run.ok:
        print("NOT OK:", run.reason)
        return 3
    unit = run.values["G1"] == "1"
    print(f"{case}: {len(d['eqs'])} equations after {len(d['pivots'])} pivots, hypotheses {hyps}, extra {extra}: "
          f"{'UNIT IDEAL' if unit else 'NOT the unit ideal: ' + run.values['G1'][:200]} ({time.time()-t0:.1f} s)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
