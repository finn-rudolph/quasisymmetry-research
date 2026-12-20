"""M297. Factor the univariate elimination polynomial of a resms run mod p; print coefficient lists (low..high)."""
import sys, re
from flint import nmod_poly
import os
P = int(os.environ.get('QP', '65537'))
txt = open(sys.argv[1]).read()
m = re.search(r"basis=\('([^']*)'", txt)
s = m.group(1)
co = {}
for term in s.replace("-", "+-").split("+"):
    term = term.strip()
    if not term:
        continue
    mm = re.fullmatch(r"(-?\d+)\*?(?:T\^?(\d+)?)?", term)
    c = int(mm.group(1)); e = 0 if "T" not in term else int(mm.group(2) or 1)
    co[e] = (co.get(e, 0) + c) % P
deg = max(co)
f = nmod_poly([co.get(i, 0) for i in range(deg + 1)], P)
c, facs = f.factor()
print("degree", deg, "factors", [(g.degree(), e) for g, e in facs])
for g, e in facs:
    print(",".join(str(int(x)) for x in g.coeffs()))
