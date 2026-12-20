"""M297. Test the two-end system (T' independent) at the roots of every guard factor of an elimp run.

usage: guardtest.py pickle N rows pairs   -> runs gbt.py logic for each guard factor f(T)."""
import sys, pickle, subprocess, re
d = pickle.load(open(sys.argv[1], "rb"))
N, rows, pk = sys.argv[2], sys.argv[3], sys.argv[4]
import os
P = int(os.environ.get('QP', '65537'))
for g in d["guards"]:
    # parse a univariate polynomial in T (n,h may appear as unit factors: set n=h=1)
    s = g.replace("^", "**")
    import sympy as sp
    T, n, h = sp.symbols("T n h")
    e = sp.expand(sp.sympify(s, locals={"T": T, "n": n, "h": h}).subs({n: 1, h: 1}))
    poly = sp.Poly(e, T)
    if poly.degree() < 1:
        continue
    co = [int(c) % P for c in reversed(poly.all_coeffs())]
    arg = ",".join(map(str, co))
    out = subprocess.run(["swarm/sw", "run", "M297", os.environ.get("GBT", "swarm/M297/review/code/gbt.py"), N, rows, pk, arg],
                         capture_output=True, text=True, timeout=600)
    line = [l for l in out.stdout.splitlines() if l.startswith("[N=")]
    print(g[:80], "->", (line[-1].split("]")[-1] if line else out.stdout[-300:] + out.stderr[-300:]), flush=True)
