"""M151 check: total degrees of D and the rows on the chart, made polynomial.

Two polynomial models of the chart U = {tcd != 0}:
 (A) C^10 with ti, ci, di as extra coordinates (D(ti) = -ti^2 Dt etc.): degree of each monomial counts
     positive and negative exponents separately (|exponent|).
 (B) C^7 after multiplying by (tcd)^N: report the minimal N making each component polynomial and the degree.
Constants are treated as numbers (degree 0). Used only to evaluate Gabrielov's multiplicity bound (result.md, group 1).
"""
import sys
sys.path.insert(0, "swarm/M146/attach/rows")
import laurent

L = laurent.load("swarm/M146/attach/rows")
nchart = 7


def degA(p):
    return max(sum(abs(e) for e in k[:nchart]) for k in p)


def negmax(p):
    return [max(0, -min(k[i] for k in p)) for i in range(3)]


def degB(p, N):
    return max(sum(k[:nchart]) + 3 * N for k in p)


for name in ("t", "c", "d", "a", "u", "v", "e"):
    p = L.field[name]
    print("D_" + name, "terms", len(p), "degA", degA(p), "neg(t,c,d)", negmax(p))
for name in laurent.ROWS:
    p = L.chart[name]
    print(name, "terms", len(p), "degA", degA(p), "neg(t,c,d)", negmax(p))
