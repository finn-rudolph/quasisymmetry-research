#!/usr/bin/env python3
"""Referee of M155: from review/fe_<CASE>.json (my engine), the ideal of clause P in Singular:
(i) equations, all 3x3 minors of the first-variation matrix, hypotheses h*ih - 1; eliminate all variables except
the kept ones (rho, and W in the square-root cases).  Also: is the lane's g in my ideal (target list on the command
line)?  usage: fe_elim.py CASE [rows=R0_Xi,...] [g=...] [extra=eq1;eq2] [hyp2=h1;h2 (extra nonzero hypotheses)]
"""
import json, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from engine import CONSTS, NAMES
from fe import CASES
from qslib import singular

HERE = Path(__file__).resolve().parent


def main(argv):
    case = argv[0]
    opts = dict(a.split("=", 1) for a in argv[1:] if "=" in a)
    cfg = CASES[case]
    res = json.loads((HERE / f"fe_{case}.json").read_text())
    rows = opts.get("rows", ",".join(NAMES)).split(",")
    syms = cfg["syms"]
    inv = [f"i{h}" for h in cfg["hyp"]]
    keep = cfg["keep"]
    hyp2 = [h for h in opts.get("hyp2", "").split(";") if h]      # extra hypotheses h != 0 (inverse symbols jz0..)
    inv2 = [f"jz{i}" for i in range(len(hyp2))]
    allv = [v for v in CONSTS + syms + inv + inv2 if v not in keep] + keep + ["AX", "AL", "AW"]
    lines = [f"ring r = 0, ({','.join(allv)}), dp;", "option(redSB);"]
    leads = [res[n]["lead"] for n in NAMES if res[n]["lead"] != "0"]
    lines.append("ideal L = " + ",\n ".join(leads) + ";")
    mat = []
    for n in rows:
        mat.extend(res[n]["row"])
    lines.append(f"matrix Mx[{len(rows)}][3] = " + ",\n ".join(mat) + ";")
    lines.append("ideal Mi = minor(Mx, 3);")
    hyps = [f"{h}*i{h} - 1" for h in cfg["hyp"]] + [f"({h})*{v} - 1" for h, v in zip(hyp2, inv2)]
    extra = [x for x in opts.get("extra", "").split(";") if x]
    lines.append("ideal H = " + ", ".join(hyps + extra) + ";")
    lines.append("ideal I = L, Mi, H;")
    elim = "*".join(v for v in allv if v not in keep)
    if opts.get("member"):      # membership only: std of I in dp, then reduce the targets (no elimination)
        lines.append("ideal Es = std(I);")
    else:
        lines.append(f"ideal E = eliminate(I, {elim});")
        lines.append("ideal Es = std(E);")
    out = [singular.emit("nmin", "size(Mi)")] + ([] if opts.get("member") else [singular.emit("E", "Es")])
    for i, g in enumerate([x for x in opts.get("g", "").split(";") if x]):
        lines.append(f"poly g{i} = {g};")
        out.append(singular.emit(f"g{i}_in", f"reduce(g{i}, Es)"))
    lines.append(singular.emit("fac", "factorize(Es[1])") if len(keep) == 1 and not opts.get("member") else "")
    script = "\n".join(lines + out)
    t0 = time.time()
    run = singular.run(script, timeout=3000, max_rss_gb=4, cores="0-11")
    print(run.summary())
    if not run.ok:
        print("NOT OK:", run.reason)
        return 3
    for k, v in run.values.items():
        print(f"{k}: {v}")
    print(f"{time.time()-t0:.1f} s")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
