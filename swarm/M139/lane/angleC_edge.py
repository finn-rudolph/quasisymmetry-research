"""Edge data of the Newton polygons of the symbolic Z_a, Z_b (angleC_sym_<tmode>.pkl): for each power of v the
top (m -> infinity) and bottom (m -> 0) coefficient, written to a Singular script that factorizes them."""
import sys, pickle
from lp import *
tmode = int(sys.argv[1]) if len(sys.argv) > 1 else 1
Za, ea, Zb, eb, Delta, Wn, Kn = pickle.load(open("angleC_sym_%d.pkl" % tmode, "rb"))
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
allv = set()
lines = []
for nm, Z in (("Za", Za), ("Zb", Zb)):
    Z, mins = clear_neg(Z)
    cs = split(Z)
    degv = max(i for i, j in cs)
    print(nm, "cleared", {ren(k): e for k, e in mins.items()}, "deg_v", degv)
    for i in range(degv, -1, -1):
        js = sorted(j for (ii, j) in cs if ii == i)
        print("   v^%d: m-degrees %d..%d ; top coeff %d terms, bottom coeff %d terms" % (i, js[0], js[-1], len(cs[(i, js[-1])].d), len(cs[(i, js[0])].d)))
        for tag, j in (("top", js[-1]), ("bot", js[0])):
            pol = clear_neg(cs[(i, j)])[0]
            allv |= pol.vars()
            lines.append('"%s v^%d m^%d (%s):"; factorize(%s);' % (nm, i, j, tag, to_singular(pol, ren)))
with open("angleC_edge_%d.sing" % tmode, "w") as fh:
    fh.write("ring R = 0,(%s),dp;\nshort=0;\n" % ",".join(sorted(ren(x) for x in allv)))
    fh.write("\n".join(lines) + "\nquit;\n")
