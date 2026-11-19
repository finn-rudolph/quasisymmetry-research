"""prior M43, test J (fast version): as tJ_half.py, but phi is first shifted to O*(p) and truncated in the weights
(pivot coords 2, free coords (s2, ni2) 1, sigma 2) at weighted degree 4.  Exact at rational p."""
import sys, os, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'm42'))
from m42lib import *
import sympy as sp
t0 = time.time()
B = (2, 4, 1, 3, 2)
sym = load_sym()
sg, a, b, u1, u3 = sp.symbols('sigma a b u1 u3')     # u1 = s1 offset, u3 = nr3 offset (pivots), a = s2, b = ni2 offset
D = 4
def wdeg(m):   # m = exponents of (sg, u1, a, u3, b)
    return 2 * m[0] + 2 * m[1] + m[2] + 2 * m[3] + m[4]
def shifted(pt):
    """phi_j(sigma, y* + u) truncated: dict j -> sympy poly expr in (sg, u1, a, u3, b)"""
    spec = specialise(sym, pt)
    g = pt[1]; ys1 = Fraction(-32) / g; yni = Fraction(32) / g
    out = []
    for q in spec:
        m = max(dot(B, e) for e in q)
        acc = {}
        for e, c in q.items():
            k = m - dot(B, e)               # sigma power
            if 2 * k > D: continue
            # monomial s1^e0 s2^e1 nr3^e3 ni2^e4 with s1 = ys1 + u1, ni2 = yni + b, s2 = a, nr3 = u3
            # expand binomially, keep weighted degree <= D
            from math import comb
            for i0 in range(e[0] + 1):
                for i4 in range(e[4] + 1):
                    mon = (k, i0, e[1], e[3], i4)
                    if wdeg(mon) > D: continue
                    coef = c * comb(e[0], i0) * ys1 ** (e[0] - i0) * comb(e[4], i4) * yni ** (e[4] - i4)
                    acc[mon] = acc.get(mon, 0) + coef
        out.append(sum(sp.Rational(v.numerator, v.denominator) * sg**mm[0] * u1**mm[1] * a**mm[2] * u3**mm[3] * b**mm[4]
                       for mm, v in acc.items() if v != 0))
    return out
def tr(e):
    P = sp.Poly(sp.expand(e), sg, u1, a, u3, b)
    return sum(c * sg**m[0] * u1**m[1] * a**m[2] * u3**m[3] * b**m[4] for m, c in P.terms() if wdeg(m) <= D)
def wparts(e):
    P = sp.Poly(sp.expand(e), sg, a, b); out = {}
    for m, c in P.terms():
        w = 2 * m[0] + m[1] + m[2]; out[w] = out.get(w, 0) + c * sg**m[0] * a**m[1] * b**m[2]
    return out
def run(pt):
    phi = shifted(pt)
    lin = sp.Matrix([[sp.Poly(f, sg, u1, a, u3, b).coeff_monomial(v) for v in (u1, a, u3, b)] for f in phi])
    C = lin.T.nullspace()
    rows = []
    for j in range(5):
        if sp.Matrix([lin.row(r) for r in rows + [j]]).rank() == len(rows) + 1: rows.append(j)
        if len(rows) == 2: break
    A = sp.Matrix([[lin[r, 0], lin[r, 2]] for r in rows]); Ai = A.inv()     # pivots u1, u3
    n = sp.zeros(2, 1)
    for it in range(3):
        sub = {u1: n[0], u3: n[1]}
        res = sp.Matrix([tr(phi[r].subs(sub, simultaneous=True)) for r in rows])
        n = (n - Ai * res).applyfunc(lambda e: tr(e))
    sub = {u1: n[0], u3: n[1]}
    chk = [tr(phi[r].subs(sub, simultaneous=True)) for r in rows]
    psis = [tr(sum(ci * phi[j].subs(sub, simultaneous=True) for j, ci in enumerate(c) if ci != 0)) for c in C]
    return lin.rank(), chk, psis
for name, pt in (('p0', P0), ('h=s (1,-2,1)', (Fraction(1), Fraction(-2), Fraction(1))), ('random (3,5,7)', (Fraction(3), Fraction(5), Fraction(7)))):
    r, chk, psis = run(pt)
    print(name, ' rank', r, ' image residual:', [sp.expand(c) for c in chk], '%.1fs' % (time.time() - t0), flush=True)
    tops = []
    for i, ps in enumerate(psis):
        wp = wparts(ps)
        print('   psi_%d weighted parts:' % (i + 1), {w: sp.factor(v) for w, v in sorted(wp.items())}, flush=True)
        tops.append(sp.expand(wp.get(4, 0).subs(sg, 1)))
    G2 = sp.groebner(tops[:2], a, b, order='lex')
    print('   GB(psi1, psi2 weight-4 parts, sigma = 1):', [sp.factor(x) for x in G2.exprs], flush=True)
    G3 = sp.groebner(tops, a, b, order='lex')
    print('   GB(all three):', [sp.factor(x) for x in G3.exprs], flush=True)
