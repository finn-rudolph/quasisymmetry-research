"""Exact checks of the discrete and scaling symmetries of the chart system (all constants symbolic).

 (S)  scaling: every D(x)/x-weight and every row is weighted homogeneous for the weights
      t:2, c,d,a,u,v:-1, eta:-2, delta:-3, hF,hFF,hFFF,hFFFF:-2, omF,lFF,mFFF:0, omG,lFG,mFFG:1, lGG,mFGG:2, mGGG:3.
 (J)  mirror map j: (t,c,d,a,u,v,eta; delta) -> (t,d,c,a+delta*t,v,u,-eta; -delta), other constants fixed:
      D(x o j) = (D x) o j  for the seven coordinates, and R0 o j = R0, R1 o j = t^k R2, R3 o j = t^k R7, R4 o j = t^k R6,
      R5 o j = t^k R5  (the exponents k are printed).
Usage: pyenv/bin/python work/symmetries.py"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "rows"))
import laurent
from fractions import Fraction
L = laurent.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "rows"))
ALL, CHART, ROWS = laurent.ALL, laurent.CHART, laurent.ROWS
W = dict(t=2, c=-1, d=-1, a=-1, u=-1, v=-1, e=-2, dl=-3, hF=-2, hFF=-2, hFFF=-2, hFFFF=-2, omF=0, omG=1, lFF=0, lFG=1,
         lGG=2, mFFF=0, mFFG=1, mFGG=2, mGGG=3)
def weights(f):
    return {sum(W[n] * e for n, e in zip(ALL, ex)) for ex in f}
print("(S) weights of D(x):", {x: sorted(weights(L.field[x])) for x in CHART})
print("    expected: weight(x) - 1 :", {x: W[x] - 1 for x in CHART})
print("(S) weights of the rows:", {n: sorted(weights(L.chart[n])) for n in ROWS})

# (J): substitute x -> j(x) in a Laurent polynomial
def subst_j(f):
    """J[f](P; delta) := f(j_delta(P); -delta),  j_delta(t,c,d,a,u,v,e) = (t,d,c,a+delta*t,v,u,-e):
    swap c<->d, u<->v, e -> -e, a -> a + dl*t, and dl -> -dl in the coefficients."""
    from math import comb
    it, ic, id_, ia, iu, iv, ie, idl = [ALL.index(n) for n in ("t", "c", "d", "a", "u", "v", "e", "dl")]
    out = {}
    for ex, co in f.items():
        ea = ex[ia]
        sign = (-1) ** (ex[ie] + ex[idl])
        base = list(ex)
        base[ic], base[id_] = ex[id_], ex[ic]
        base[iu], base[iv] = ex[iv], ex[iu]
        for k in range(ea + 1):
            e2 = list(base)
            e2[ia] = ea - k; e2[idl] += k; e2[it] += k
            key = tuple(e2)
            out[key] = out.get(key, 0) + co * sign * comb(ea, k)
    return {k: v for k, v in out.items() if v}
# Claim: D(J[x]) = J[D x] for the seven coordinates (j intertwines the system at delta with the system at -delta).
ok = True
for x in CHART:
    lhs = L.D(subst_j(laurent.var(x)))
    rhs = subst_j(L.field[x])
    ok &= (laurent.add(lhs, rhs, -1) == {})
print("(J) D(x o j) = (D x) o j for all seven coordinates:", ok)
def ratio(f, g):
    """return k if f == t^k * g else None"""
    kf = min(f); kg = min(g)
    k = kf[0] - kg[0]
    sh = {tuple([ex[0] + k] + list(ex[1:])): co for ex, co in g.items()}
    return k if sh == f else None
def ratio_signed(f, g):
    for s in (1, -1):
        k = ratio(f, {e: s * c for e, c in g.items()})
        if k is not None: return (s, k)
    return None
pairs = [("R0_Xi", "R0_Xi"), ("R1_W12", "R2_W21"), ("R3_H04", "R7_H40"), ("R4_H13", "R6_H31"), ("R5_H22", "R5_H22")]
for p, q in pairs:
    print("(J) %s o j = (sign, power of t) * %s :" % (p, q), ratio_signed(subst_j(L.chart[p]), L.chart[q]))
