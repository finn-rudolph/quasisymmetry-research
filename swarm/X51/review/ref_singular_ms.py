# Last updated 2026-11-27 16:08 by the referee of X51 (Claude Opus 5.5)
"""Second engine for X51's msolve inputs: read strict .ms files (qslib.msolve.parse_input), optionally add the
last polynomial of further .ms files (a Rabinowitsch guard row), and let Singular compute std, unit, dim, vdim
(qslib.singular.run, fail-closed). Usage: ref_singular_ms.py FILE.ms [--add OTHER.ms ...] [--timeout S]"""
import argparse, hashlib, sys
from qslib.msolve import parse_input
from qslib import singular

ap = argparse.ArgumentParser()
ap.add_argument("ms")
ap.add_argument("--add", action="append", default=[])
ap.add_argument("--timeout", type=int, default=900)
a = ap.parse_args()

def load(path):
    text = open(path).read()
    p = parse_input(text, path)
    assert p.report.ok, p.report.summary()
    return p, hashlib.sha256(text.encode()).hexdigest()

base, hb = load(a.ms)
vars_ = list(base.variables)
polys = [(list(base.variables), f) for f in base.polys]
print("base", a.ms.split("/")[-1], "sha256", hb, "variables", vars_, "polys", len(polys), "char", base.char, flush=True)
for extra in a.add:
    p, he = load(extra)
    for v in p.variables:
        if v not in vars_:
            vars_.append(v)
    polys.append((list(p.variables), p.polys[-1]))
    print("added last row of", extra.split("/")[-1], "sha256", he, flush=True)
def remap(names, f):
    items = f.items() if isinstance(f, dict) else f.to_dict().items()
    out = {}
    for e, c in items:
        full = [0]*len(vars_)
        for n, k in zip(names, e):
            full[vars_.index(n)] += k
        out[tuple(full)] = c
    return out
polys = [remap(n, f) for n, f in polys]
script = singular.ring(base.char, vars_, "dp") + "\n" + singular.ideal(polys, vars_, None, "I") + "\n"
script += "option(redSB); ideal G = std(I);\n"
script += singular.emit("unit", "reduce(1,G)==0") + singular.emit("dim", "dim(G)") + singular.emit("size", "size(G)")
script += "if (dim(G)==0) {" + singular.emit("vdim", "vdim(G)") + "}\n"
r = singular.run(script, timeout=a.timeout, max_rss_gb=2.5)
print("Singular ok", r.ok, r.reason, r.values, flush=True)
sys.exit(0 if r.ok else 3)
