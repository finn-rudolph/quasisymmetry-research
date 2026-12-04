"""Degenerate branch S = sigma_t = c0_y + 2(p_z + c0 p_y) = 0 of the constant-angle relations (constant t):
substitute c0_y = -2(p_z + c0 p_y) and its derivatives into the symbolic Z_a, Z_b; print the Newton data."""
import pickle, sys
from lp import *
import angleC as AC
from angleC import p_, c_, t_, dpl
Za, ea, Zb, eb, Delta, Wn, Kn = pickle.load(open("angleC_sym_1.pkl", "rb"))
base = -2 * (p_(0, 1) + c_(0, 0) * p_(1, 0))
cache = {}
def rule(i, j):
    """c0_{i,j} for i >= 1 in terms of c0_{0,*} and p-jets"""
    if (i, j) in cache: return cache[(i, j)]
    r = base
    for _ in range(j): r = dpl(r, 1)
    for _ in range(i - 1): r = dpl(r, 0)
    r = reduce(r)
    cache[(i, j)] = r
    return r
def reduce(pol):
    while True:
        bad = [vr for vr in pol.vars() if vr[0] == "c0" and vr[1][0] >= 1]
        if not bad: return pol
        pol = pol.subs({vr: rule(*vr[1]) for vr in bad})
vv, mv = ("v", ()), ("m", ())
def split(pol):
    out = {}
    for mono, c in pol.d.items():
        d = dict(mono)
        key = (d.get(vv, 0), d.get(mv, 0))
        rest = tuple((x, e) for x, e in mono if x not in (vv, mv))
        out.setdefault(key, LP()); out[key] = out[key] + LP({rest: c})
    return out
ren = lambda var: var[0] + "".join(str(i) for i in var[1])
lines, allv = [], set()
for nm, Z in (("Za", Za), ("Zb", Zb)):
    Zr = clear_neg(reduce(Z))[0]
    cs = split(Zr)
    degv = max(i for i, j in cs)
    print(nm, "reduced:", len(Zr.d), "terms, deg_v", degv)
    for i in range(degv, -1, -1):
        js = sorted(j for (ii, j) in cs if ii == i)
        print("   v^%d: m-degrees %s" % (i, js))
        for j in js:
            pol = clear_neg(cs[(i, j)])[0]; allv |= pol.vars()
            lines.append('"%s v^%d m^%d:"; factorize(%s);' % (nm, i, j, to_singular(pol, ren)))
print("Delta reduced:", reduce(Delta))
with open("angleC_deg.sing", "w") as fh:
    fh.write("ring R = 0,(%s),dp;\nshort=0;\n" % ",".join(sorted(ren(x) for x in allv)))
    fh.write("\n".join(lines) + "\nquit;\n")
