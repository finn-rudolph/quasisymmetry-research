"""Initial forms (top weight) of the six generators under a weight on the chart variables; all constants symbolic.
Usage: pyenv/bin/python work/initforms.py wt wc wd wa wu wv we"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fl import *
from zdim import six
w = [int(x) for x in sys.argv[1:8]] if len(sys.argv) > 7 else [0, 0, 0, 0, 1, 1, 2]
S = Sys(consts=None, free=CONST); R = six(S)
names = S.names
def top(x):
    num, sh = x
    wt = lambda e: sum(w[i] * e[i] for i in range(7))
    mx = max(wt(e) for e in num.monoms())
    d = {tuple(e): c for e, c in zip(num.monoms(), num.coeffs()) if wt(e) == mx}
    return S.ctx.from_dict(d), mx - (w[0]*sh[0] + w[1]*sh[1] + w[2]*sh[2])
for k in ("R0", "R1", "R2", "R3", "DR1", "DR2"):
    f, mx = top(R[k])
    used = sorted({names[i] for e in f.monoms() for i in range(7, len(names)) if e[i]})
    fac = f.factor()
    print("%4s: top weight %d, %d terms, constants in it: %s" % (k, mx, len(f), used))
    s = str(fac[0]) + " * " + " * ".join("(%s)^%d" % (str(g), m) for g, m in fac[1])
    print("      = %s / (t^%d c^%d d^%d)" % (s[:900], *R[k][1]))
