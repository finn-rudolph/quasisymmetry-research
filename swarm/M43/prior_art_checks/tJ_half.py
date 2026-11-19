"""prior M43, test J: weighted initial system at O*(p) with weights sigma: 2, tangent coords (a, b): 1 (t ~ sigma^1/2).
Chart nr2 = 1, y = (s1, s2, nr3, ni2); free coords of ker J0 = (s2, ni2) -> (a, b); pivot coords solved from the two
image rows by Newton iteration, truncated at weighted degree 4.  psi_i = c_i . phi; report lowest weighted parts and,
for the weight-4 part, the common solutions of psi_1, psi_2 (sigma = 1) and the value of psi_3 there.  Exact at rational p."""
import sys, os, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'm42'))
from m42lib import *
import sympy as sp
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tG_newton.py')).read().split('def run(pt):')[0].split('t0 = time.time()')[1])
t0 = time.time()
sg, a, b = sp.symbols('sigma a b')
W = {sg: 2, a: 1, b: 1}
def trunc(e, d):
    P = sp.Poly(sp.expand(e), sg, a, b)
    return sum(c * sg**m[0] * a**m[1] * b**m[2] for m, c in P.terms() if 2 * m[0] + m[1] + m[2] <= d)
def wparts(e):
    P = sp.Poly(sp.expand(e), sg, a, b); out = {}
    for m, c in P.terms():
        w = 2 * m[0] + m[1] + m[2]; out[w] = out.get(w, 0) + c * sg**m[0] * a**m[1] * b**m[2]
    return out
def run(pt, D=4):
    g = sp.Rational(pt[1].numerator, pt[1].denominator)
    yst = sp.Matrix([-32 / g, 0, 0, 32 / g]); ystar = dict(zip(ys, yst))
    Ls = layers_at(pt)
    phi = sp.Matrix([l[0] + sg * l[1] + sg**2 * l[2] for l in Ls])
    J0 = sp.Matrix([l[0] for l in Ls]).jacobian(ys).subs(ystar)
    C = J0.T.nullspace()
    rref, piv = J0.rref(); free = [i for i in range(4) if i not in piv]
    assert free == [1, 3], free          # (s2, ni2) free
    rows = []                              # two independent rows of J0
    for j in range(5):
        if sp.Matrix([J0.row(r) for r in rows + [j]]).rank() == len(rows) + 1: rows.append(j)
        if len(rows) == 2: break
    A = sp.Matrix([[J0[r, i] for i in piv] for r in rows]); Ai = A.inv()
    n = sp.zeros(2, 1)
    for it in range(4):
        y = list(yst)
        y[1] += a; y[3] += b
        for k, i in enumerate(piv): y[i] += n[k]
        sub = dict(zip(ys, y))
        res = sp.Matrix([trunc(phi[r].subs(sub, simultaneous=True), D) for r in rows])
        n = (n - Ai * res).applyfunc(lambda e: trunc(e, D))
    y = list(yst); y[1] += a; y[3] += b
    for k, i in enumerate(piv): y[i] += n[k]
    sub = dict(zip(ys, y))
    chk = [trunc(phi[r].subs(sub, simultaneous=True), D) for r in rows]
    psis = [trunc(sum(ci * phi[j].subs(sub, simultaneous=True) for j, ci in enumerate(c) if ci != 0), D) for c in C]
    return chk, psis
for name, pt in (('p0', P0), ('h=s (1,-2,1)', (Fraction(1), Fraction(-2), Fraction(1))), ('random (3,5,7)', (Fraction(3), Fraction(5), Fraction(7)))):
    chk, psis = run(pt)
    print(name, ' image rows residual (should be 0):', [sp.simplify(c) for c in chk], '%.1fs' % (time.time() - t0), flush=True)
    tops = []
    for i, ps in enumerate(psis):
        wp = wparts(ps)
        print('   psi_%d weighted parts:' % (i + 1), {w: sp.factor(v) for w, v in sorted(wp.items())}, flush=True)
        tops.append(wp.get(4, 0).subs(sg, 1))
    # common solutions of the weight-4 parts of psi_1, psi_2 (sigma = 1), value of psi_3 there
    G = sp.groebner([sp.expand(tops[0]), sp.expand(tops[1])], a, b, order='lex')
    print('   GB(psi1^(4), psi2^(4)) at sigma = 1:', [sp.factor(gg) for gg in G.exprs][:4], flush=True)
    G3 = sp.groebner([sp.expand(t) for t in tops], a, b, order='lex')
    print('   GB of all three weight-4 parts:', G3.exprs if len(str(G3.exprs)) < 400 else '%d elements' % len(G3.exprs), flush=True)
