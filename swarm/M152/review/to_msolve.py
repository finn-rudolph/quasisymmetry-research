"""M152 referee: write the generators left by own_pivots.py (Singular syntax, rational coefficients) as msolve input
modulo a prime (coefficients reduced mod p).  Usage: python to_msolve.py GENS_TXT PRIME OUT_MS"""
import re, sys
from fractions import Fraction
src, pr, dst = sys.argv[1], int(sys.argv[2]), sys.argv[3]
polys = [g.strip() for g in open(src).read().strip().split(",\n") if g.strip()]
vs = sorted({v for g in polys for v in re.findall(r"[A-Za-z][A-Za-z0-9_]*", g)})
out = []
for g in polys:
    terms = []
    for t in g.split("+("):
        t = t.lstrip("(")
        co, _, mon = t.partition(")")
        c = Fraction(co)
        c = c.numerator * pow(c.denominator, -1, pr) % pr
        if c:
            terms.append(str(c) + mon)
    out.append("+".join(terms) if terms else "0")
open(dst, "w").write(",".join(vs) + "\n" + str(pr) + "\n" + ",\n".join(out) + "\n")
print(len(out), "polynomials in", vs)
