"""prior M43, test B: B-faces of the exact symbolic stage-9 core; Jacobian rank at O* and at generic points of C5;
which B-faces' lower (sigma^1, sigma^2) parts vanish at O*.  Exact over Q (sympy)."""
import sys, os, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'm42'))
from m42lib import *
import sympy as sp
t0 = time.time()
h0, g0, s0 = sp.symbols('h0 g0 s0')
xs = sp.symbols('s1 s2 nr2 nr3 ni2')
s1, s2, nr2, nr3, ni2 = xs
B = (2, 4, 1, 3, 2)
sym = load_sym()
def cpoly(cp):
    return sum(sp.Rational(v.numerator, v.denominator) * h0**a * g0**b * s0**c for (a, b, c), v in cp.items())
def layer(q, k):
    """B-homogeneous part of B-degree (top - k)"""
    m = max(dot(B, e) for e in q)
    return sum(cpoly(cp) * sp.prod([v**ee for v, ee in zip(xs, e)]) for e, cp in q.items() if dot(B, e) == m - k), m
tops = [layer(q, 0) for q in sym]
print('B-degrees', [m for f, m in tops], '%.1fs' % (time.time() - t0), flush=True)
F = [f for f, m in tops]
J = sp.Matrix([[sp.diff(f, v) for v in xs] for f in F])
def rank_at(subs):
    M = J.subs(subs)
    M = M.applyfunc(sp.simplify)
    return M.rank(simplify=True), M
# O* at p0: nr2 = 1, ni2 = -16 (nr2^2 = g0 ni2/32 = -ni2/16), s1 = 16, s2 = 0, nr3 = 0
for P, pt in ((P0, None), ((Fraction(3), Fraction(5), Fraction(7)), None), ((Fraction(2,3), Fraction(-7,5), Fraction(11,4)), None)):
    hp, gp, sp_ = [sp.Rational(v.numerator, v.denominator) for v in P]
    ni = sp.Rational(32) / gp            # nr2 = 1  -> ni2 = 32/g0
    Ostar = {h0: hp, g0: gp, s0: sp_, nr2: 1, ni2: ni, s1: -ni, s2: 0, nr3: 0}
    vals = [sp.simplify(f.subs(Ostar)) for f in F]
    r, M = rank_at(Ostar)
    print('p =', P, ' B-faces at O*:', vals, ' Jacobian rank at O*:', r, flush=True)
    # generic point of C5 with nr2 = 1: ni2 = c, s1 = -c, nr3 = 0, s2 = (3 g0 c^2 - 96 c)/(4 g0 s0)
    for c in (sp.Rational(5, 7), sp.Rational(-3, 11)):
        pt5 = {h0: hp, g0: gp, s0: sp_, nr2: 1, ni2: c, s1: -c, nr3: 0, s2: (3*gp*c**2 - 96*c) / (4*gp*sp_)}
        vals = [sp.simplify(f.subs(pt5)) for f in F]
        r5, _ = rank_at(pt5)
        print('    C5 point ni2 =', c, ': faces', vals, ' rank', r5, flush=True)
    # next layers (sigma^1, sigma^2) at O*
    for k in (1, 2, 3):
        lay = [layer(q, k)[0] for q in sym]
        print('    layer top-%d at O*:' % k, [sp.factor(sp.simplify(l.subs(Ostar))) for l in lay], flush=True)
print('done %.1fs' % (time.time() - t0))
