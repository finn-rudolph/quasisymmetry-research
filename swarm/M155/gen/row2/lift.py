#!/usr/bin/env python3
"""row 2 (alt. 3), first exponent (copy of gen/sqrt_lift.py, reads work/row2/fe_{branch}.json): eliminate to g(rho) over the k smallest minors of one branch and lift g.
usage: sqrt_lift.py R zero|nonzero|all k|rows=i,j,... [elim-only]   (reads work/sqrt_R{R}_{branch}.json from sqrt_dump.py)"""
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from qslib.singular import run, emit  # noqa: E402

LANE = Path(__file__).resolve().parents[2]
R, br, k = sys.argv[1], sys.argv[2], sys.argv[3]
elim_only = "elim" in sys.argv[4:]
xeq = [a[3:] for a in sys.argv[4:] if a.startswith("eq=")]          # branch equation  [poly=0]
xnz = [a[3:].split(":") for a in sys.argv[4:] if a.startswith("nz=")]  # branch hypothesis poly:inverse
suffix = "".join(a for a in sys.argv[4:] if a.startswith("tag=")).replace("tag=", "")
tag = R.replace("/", "_")
d = json.loads((LANE / "work" / "row2" / f"fe_{br}.json").read_text())
eqs = {n: f for n, f in d["eqs"].items() if f != "0"}
if k.startswith("rows="):   # all minors whose row indices lie in the given set
    rs = set(k[5:].split(","))
    ms = [n for n in eqs if n.startswith("M:") and set(n[2:].split(",")) <= rs]
else:                       # the k smallest minors
    ms = sorted([n for n in eqs if n.startswith("M:")], key=lambda n: (len(eqs[n]), n))[:int(k)]
gens = {n: eqs[n] for n in eqs if not n.startswith("M:")}
gens.update({n: eqs[n] for n in ms})
for key, (h, iv) in d["nonzero"].items():
    gens[f"nonzero:{key}"] = f"({h})*{iv} - 1"
for p in xeq:
    gens[f"[{p}=0]"] = p
for p, iv in xnz:
    gens[f"nonzero:{p}"] = f"({p})*{iv} - 1"
    d["vars"].append(iv)
names = list(gens)
vs = [v for v in d["vars"] if any(v in gens[n] for n in names)]
body = "ring r = 0, (" + ",".join(vs) + "), dp;\noption(redSB);\nideal I = " + ",\n".join(gens[n] for n in names) + ";\n"
body += "ideal E = eliminate(I, " + "*".join(v for v in vs if v != "rho") + ");\n" + emit("E", "E") + "\n"
if not elim_only:
    body += "poly g = E[1];\nmatrix T = lift(I, g);\n" + emit("g", "g") + "\n"
    body += ("int i; for (i = 1; i <= ncols(I); i++) { if (T[i,1] != 0) { print(\"COF \" + string(i) + \" \" + "
             "string(T[i,1])); } }\n")
    body += "poly chk = 0; for (i = 1; i <= ncols(I); i++) { chk = chk + T[i,1]*I[i]; }\n" + emit("check", "chk - g") + "\n"
t0 = time.time()
r = run(body, timeout=1500, max_rss_gb=1.5)
print(br, k, "ok" if r.ok else "FAILED", f"{time.time()-t0:.0f} s")
if not r.ok:
    print(r.reason, r.killed, r.errors[-800:] if r.errors else "", r.output[-600:])
    sys.exit(3)
E1 = r.values["E"].split(",")[0]
import flint  # noqa: E402
x = flint.fmpq_poly([0, 1])
print("E =", r.values["E"][:400])
print("factors", [(str(f), m) for f, m in eval(E1.replace("^", "**").replace("rho", "x")).factor()[1]])
if not elim_only:
    assert r.values["check"].strip() == "0"
    cof = {}
    for line in r.output.splitlines():
        if line.startswith("COF "):
            _, i, txt = line.split(" ", 2)
            cof[names[int(i) - 1]] = txt
    out = LANE / "work" / "row2" / f"fe_{br}{suffix}_lift.json"
    out.write_text(json.dumps({"target": r.values["g"].strip(), "cofactors": cof}))
    print("wrote", out, sum(map(len, cof.values())), "chars over", len(cof), "generators")
