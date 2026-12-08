"""Coefficient of hFFFF (and of the m's) in each row, as Laurent polynomials."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fl import *
S = Sys(consts=None, free=CONST)
names = S.names
def coeff_of(x, cname):
    num, sh = x
    i = names.index(cname)
    d = {}
    for e, c in zip(num.monoms(), num.coeffs()):
        if e[i] == 1:
            e = list(e); e[i] = 0
            d[tuple(e)] = c
    return S.norm((S.ctx.from_dict(d), sh))
def show(x):
    num, sh = x
    return "(%s) / (t^%d c^%d d^%d)" % (str(num), *sh)
for n in ROWS[1:]:
    print(n, " hFFFF:", show(coeff_of(S.rows[n], "hFFFF")))
for n in ROWS[1:3]:
    for m in ("mFFF", "mFFG", "mFGG", "mGGG"):
        cf = coeff_of(S.rows[n], m)
        print(n, m, ":", show(cf) if len(cf[0]) < 12 else "%d terms" % len(cf[0]))
