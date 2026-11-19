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
D = int(sys.argv[1]) if len(sys.argv) > 1 else 6
def wdeg(m):   # m = exponents of (sg, u1, a, u3, b)
    return 2 * m[0] + 2 * m[1] + m[2] + 2 * m[3] + m[4]
def kernel(pt):
    spec = specialise(sym, pt)
    g = sp.Rational(pt[1].numerator, pt[1].denominator)
    s1, s2, nr3, ni2 = sp.symbols('s1 s2 nr3 ni2'); ys = (s1, s2, nr3, ni2)
    L0 = []
    for q in spec:
        m = max(dot(B, e) for e in q)
        L0.append(sum(sp.Rational(c.numerator, c.denominator) * s1**e[0] * s2**e[1] * nr3**e[3] * ni2**e[4] for e, c in q.items() if dot(B, e) == m))
    J0 = sp.Matrix(L0).jacobian(ys).subs({s1: -32 / g, s2: 0, nr3: 0, ni2: 32 / g})
    K = J0.nullspace()
    assert len(K) == 2 and list(K[0][1:]) == [1, 0, 0] and list(K[1][1:]) == [0, 0, 1], K
    return K[0][0], K[1][0]
def shifted(pt):
    """phi_j(sigma, y* + u) truncated, s1 = ys1 + k1 a + k2 b + u1: sympy expr in (sg, u1, a, u3, b)"""
    spec = specialise(sym, pt)
    g = sp.Rational(pt[1].numerator, pt[1].denominator)
    k1, k2 = kernel(pt)
    S1 = sp.Poly(-32 / g + k1 * a + k2 * b + u1, u1, a, b)
    NI = sp.Poly(32 / g + b, b)
    pw1 = {0: sp.Poly(1, u1, a, b)}; pwn = {0: sp.Poly(1, b)}
    def trp(P):
        return sp.Poly(sum(c * u1**m[0] * a**m[1] * b**m[2] for m, c in P.terms() if 2 * m[0] + m[1] + m[2] <= D), u1, a, b)
    out = []
    for q in spec:
        m = max(dot(B, e) for e in q)
        tot = 0
        for e, c in q.items():
            k = m - dot(B, e)               # sigma power
            if 2 * k + e[1] + 2 * e[3] > D: continue
            if e[0] not in pw1: pw1[e[0]] = trp(pw1[max(pw1)] * S1 ** (e[0] - max(pw1))) if False else trp(S1 ** e[0])
            if e[4] not in pwn: pwn[e[4]] = NI ** e[4]
            tot += sp.Rational(c.numerator, c.denominator) * sg**k * a**e[1] * u3**e[3] * pw1[e[0]].as_expr() * pwn[e[4]].as_expr()
        out.append(tr(tot))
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
for name, pt in (('p0', P0), ('h=s (1,-2,1)', (Fraction(1), Fraction(-2), Fraction(1)))):
    r, chk, psis = run(pt)
    print(name, ' rank', r, ' image residual:', [sp.expand(c) for c in chk], '%.1fs' % (time.time() - t0), flush=True)
    tops = []
    for i, ps in enumerate(psis):
        wp = wparts(ps)
        print('   psi_%d weighted parts:' % (i + 1), {w: sp.factor(v) for w, v in sorted(wp.items())}, flush=True)
        lw = min([w for w, v in wp.items() if v != 0] or [99]); tops.append(sp.expand(sp.sympify(wp.get(lw, 0)).subs(sg, 1))); print("      lowest weight", lw, flush=True)
    G2 = sp.groebner(tops[:2], a, b, order='lex')
    print('   GB(psi1, psi2 weight-4 parts, sigma = 1):', [sp.factor(x) for x in G2.exprs], flush=True)
    G3 = sp.groebner(tops, a, b, order='lex')
    print('   GB(all three):', [sp.factor(x) for x in G3.exprs], flush=True)
