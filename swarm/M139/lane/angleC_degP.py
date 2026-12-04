"""Branch P = N_t(F)/2F = p_z + c0 p_y = 0 of Theorem C (c0 = -p_z/p_y): Newton data of the reduced Z_a, Z_b.
Usage: python3 angleC_degP.py [tmode]  (uses angleC_sym_<tmode>.pkl)"""
import pickle, sys
from lp import *
from angleC import p_, c_, t_, dpl
tmode = int(sys.argv[1]) if len(sys.argv) > 1 else 1
Za, ea, Zb, eb, Delta, Wn, Kn = pickle.load(open("angleC_sym_%d.pkl" % tmode, "rb"))
base = -p_(0, 1) * p_(1, 0)**-1
def rule(i, j):
    r = base
    for _ in range(i): r = dpl(r, 0)
    for _ in range(j): r = dpl(r, 1)
    return r
def reduce(pol):
    bad = [vr for vr in pol.vars() if vr[0] == "c0"]
    return pol.subs({vr: rule(*vr[1]) for vr in bad}) if bad else pol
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
print("Delta reduced:", reduce(Delta))
for nm, Z in (("Za", Za), ("Zb", Zb)):
    Zr = clear_neg(reduce(Z))[0]
    cs = split(Zr)
    degv = max(i for i, j in cs)
    print(nm, "reduced:", len(Zr.d), "terms, deg_v", degv)
    for i in range(degv, -1, -1):
        js = sorted(j for (ii, j) in cs if ii == i)
        print("   v^%d: m-degrees %s" % (i, js))
        for j in (js[-1], js[0]):
            pol = clear_neg(cs[(i, j)])[0]; allv |= pol.vars()
            lines.append('"%s v^%d m^%d:"; factorize(%s);' % (nm, i, j, to_singular(pol, ren)))
with open("angleC_degP.sing", "w") as fh:
    fh.write("ring R = 0,(%s),dp;\nshort=0;\n" % ",".join(sorted(ren(x) for x in allv)))
    fh.write("\n".join(lines) + "\nquit;\n")
