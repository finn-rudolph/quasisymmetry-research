"""M132: the helical-axis ansatz for the level-<=4 field (X64 export r4_exact.json), all constants symbolic.

Ansatz (read off from the candidate's orbit, orbit_ideal.py): K = e^{i w s} (|K| = 1, helical axis), and by U(1)
covariance the state at K = 1 is
   g = u = x + i y,  gb = x - i y,  Q = q = (u - i w)/2,  Qb = (ub + i w)/2      [from K' = g - 2 Kb Q = i w K]
   Q1 = q1 = i w u + w^2 + (C - x^2)/2,  Qb1 = conj,     C = hF - y^2 + 2 w y,
with x' = C - x^2 (level 2 then holds identically) and J = j(x) (determined by level 3).
Remaining equations, identities in x:
   L3 : Q2(state) = 2 i w q1 + (i w - x)(C - x^2)       -> solved for j (Q2 = i J / Qb + R)
   L3b: Qb2(state) = -2 i w qb1 + (-i w - x)(C - x^2)
   L4 : J'(state) = j'(x) (C - x^2)
   XI : d/dx Xi_4(state) = 0
Output: the polynomial system in (w, y, hF, hFF, omF, lFF, lGG) (coefficients of x), written to helical_system.json,
and a numerical check at the candidate (exact_point.json, sigma+).
"""
import json, sys, time
from pathlib import Path
import sympy as sp

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
t0 = time.time()
data = json.loads((ROOT / 'swarm/X64/lane/r4_exact.json').read_text())
x, w, y, j = sp.symbols('x w y j')
hF, hFF, omF, lFF, lGG = sp.symbols('hF hFF omF lFF lGG')
I = sp.I
C = hF - y ** 2 + 2 * w * y
u, ub = x + I * y, x - I * y
q, qb = (u - I * w) / 2, (ub + I * w) / 2
q1 = I * w * u + w ** 2 + (C - x ** 2) / 2
qb1 = -I * w * ub + w ** 2 + (C - x ** 2) / 2
sub = {'K0': 1, 'Kb0': 1, 'u0': 1, 'ub0': 1, 'g0': u, 'gb0': ub, 'Q0': q, 'Qb0': qb, 'q0': 1 / q, 'qb0': 1 / qb,
       'Q1': q1, 'Qb1': qb1, 'J': j, 'omG': 0, 'lFG': 0, 'I': I,
       'hF': hF, 'hFF': hFF, 'omF': omF, 'lFF': lFF, 'lGG': lGG}


def build(key):
    e = 0
    for num, den, factors in data[key]:
        t = sp.Rational(num, den)
        for v, k in factors:
            t *= sub[v] ** k
        e += t
    return e


Q2, Qb2, Im3, Xi = (build(k) for k in ('Q2', 'Qb2', 'ImQQ3', 'Xi'))
print('built (%.0fs)' % (time.time() - t0), flush=True)
xd = C - x ** 2
# L3: solve for j (Q2 is affine in j)
a3 = sp.diff(Q2, j)
assert sp.simplify(sp.diff(a3, j)) == 0
b3 = Q2.subs(j, 0)
jsol = sp.together((2 * I * w * q1 + (I * w - x) * xd - b3) / a3)
jsol = sp.factor(sp.expand(jsol)) if False else sp.cancel(jsol)
print('j(x) =', sp.factor(jsol), flush=True)


def numer(e):
    n, d = sp.fraction(sp.cancel(sp.together(e)))
    return sp.expand(n), d


E = {}
E['L3b'] = numer(Qb2.subs(j, jsol) - (-2 * I * w * qb1 + (-I * w - x) * xd))
Jdot = (Q2 * qb1 - Qb2 * q1) / (2 * I) + Im3
E['L4'] = numer(Jdot.subs(j, jsol) - sp.diff(jsol, x) * xd)
E['XI'] = numer(sp.diff(Xi.subs(j, jsol), x))
print('identities built (%.0fs)' % (time.time() - t0), flush=True)
out = {'j': str(jsol), 'Xi_on_ansatz': None}
eqs = []
for k, (n, d) in E.items():
    P = sp.Poly(n, x)
    cs = P.all_coeffs()
    # split real and imaginary parts (the unknowns are real symbols in the real problem; over C keep both:
    # coefficients are Gaussian-rational polynomials, the identity needs each coefficient = 0)
    print('%s: numerator degree %d in x, denominator %s' % (k, P.degree(), sp.factor(d)), flush=True)
    for c in cs:
        c = sp.expand(c)
        re_, im_ = sp.expand((c + sp.conjugate(c).subs({sp.conjugate(s): s for s in (w, y, hF, hFF, omF, lFF, lGG)})) / 2), None
        eqs.append(str(c))
out['eqs'] = eqs
(HERE / 'helical_system.json').write_text(json.dumps(out))
print('wrote helical_system.json with %d coefficient equations (%.0fs)' % (len(eqs), time.time() - t0))

# numerical check at the candidate, sigma+ (gam real there)
import mpmath as mp
from fractions import Fraction
mp.mp.dps = 50
ex = json.loads((HERE / 'exact_point.json').read_text())
D = ex['D']


def val(name):
    a, b, _ = ex['coords'][name]
    a, b = Fraction(a), Fraction(b)
    return mp.mpf(a.numerator) / a.denominator + mp.mpf(b.numerator) / b.denominator * mp.sqrt(D)


gam = mp.sqrt(val('gam*gam'))
bet = val('gam*bet') / gam
pt = {w: gam - 2 * bet, y: gam, hF: val('hF'), hFF: val('hFF'), omF: val('omF'), lFF: val('lFF'), lGG: val('lGG')}
print('candidate: rho from ansatz q1(x=0) = %s, exact rho = %s' % (
    mp.nstr(sp.N(q1.subs(x, 0).subs(pt), 30), 20), mp.nstr(val('rho'), 20)))
print('j(0) at candidate:', sp.N(jsol.subs(x, 0).subs(pt), 20))
for k, (n, d) in E.items():
    P = sp.Poly(n.subs(pt), x)
    print('%s at candidate: max |coeff| = %s' % (k, max(abs(sp.N(c, 30)) for c in P.all_coeffs())))
