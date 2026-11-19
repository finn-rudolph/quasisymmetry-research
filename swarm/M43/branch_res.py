"""M43: residual equations near the boundary branch C_0 through O* tangent to a = 0, in the regime
sigma = b^ws s, at = b^wa t (a = b^2 A(b) + at): solve psi_3 = 0 for t as a b-series, substitute into psi_1, psi_2,
print their leading b-orders and leading coefficients as polynomials in s, and the common roots.  Exact at rational p.
usage: branch_res.py h,g,s T ws wa"""
import sys, os, time
from fractions import Fraction
from math import comb
import sympy as sp
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from ostar import local
from branch_w import branch_A, subst

s, t, bb = sp.symbols('s t b')


def to_st(q, ws, wa, W):
    """dict {(k, l, m): c} in (sigma, at, b) -> sympy poly in s, t, b with sigma = b^ws s, at = b^wa t, b-order <= W"""
    e = 0
    for (k, l, m), c in q.items():
        o = ws * k + wa * l + m
        if o <= W:
            e += sp.Rational(c.numerator, c.denominator) * s**k * t**l * bb**o
    return sp.expand(e)


def run(pt, T, ws, wa):
    L = local(pt, T)
    psi = L['psi']
    A = branch_A(psi, T)
    Q = [subst(ps, A, T) for ps in psi]
    W = T
    P = [to_st(q, ws, wa, W) for q in Q]
    o3 = min(sp.Poly(P[2], bb).monoms())[0] if P[2] != 0 else None
    # t as a b-series: P3 / b^o3 = alpha t + beta s + O(b)
    P3 = sp.expand(P[2] / bb**o3)
    lead3 = P3.subs(bb, 0)
    tsol = sp.solve(lead3, t)
    assert len(tsol) == 1, lead3
    tser = tsol[0]
    dP3 = sp.diff(P3, t)
    for it in range(W - o3):
        r = sp.expand(sp.series(P3.subs(t, tser), bb, 0, W - o3 + 1).removeO())
        if r == 0:
            break
        tser = sp.expand(tser - sp.series(r / dP3.subs({t: tser, bb: 0}), bb, 0, W - o3 + 1).removeO())
    out = []
    for i in (0, 1):
        R = sp.expand(sp.series(P[i].subs(t, tser), bb, 0, W + 1).removeO())
        if R == 0:
            out.append((None, 0)); continue
        o = min(m[0] for m in sp.Poly(R, bb).monoms())
        lead = sp.factor(sp.expand(R).coeff(bb, o))
        out.append((o, lead))
    return o3, tser, out


if __name__ == '__main__':
    t0 = time.time()
    pt = tuple(Fraction(v) for v in sys.argv[1].split(','))
    T = int(sys.argv[2]); ws = int(sys.argv[3]); wa = int(sys.argv[4])
    o3, tser, out = run(pt, T, ws, wa)
    print('p', [str(v) for v in pt], 'regime sigma = b^%d s, at = b^%d t; psi_3 order %d; t0(s) = %s' % (ws, wa, o3, sp.factor(tser.subs(bb, 0))))
    for i, (o, lead) in enumerate(out):
        print('   residual %d: b-order %s, leading coefficient %s' % (i + 1, o, lead))
    if all(o is not None for o, l in out):
        g = sp.gcd(out[0][1], out[1][1])
        print('   gcd of the two leading coefficients (common roots in s):', sp.factor(g), ' %.1fs' % (time.time() - t0))
