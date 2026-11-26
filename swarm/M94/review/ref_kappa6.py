"""Referee of M94: Fact 3's second vector k1 and kappa_6 symbolically (sympy over Q(y_lo, h, s)), at g = 0, in the
REDUCED model (free coordinates 0), from M56's Q-model.

Solve  A_0 x + col(e6_2) = kappa e_(9,(4,0,1))  for x in the span of the reduced level-7/8 coordinates and kappa.
Prints the rows on which the e6_2 column and the level-7/8 columns live, the solution (x mod k0) and kappa_6 as a
rational function; then verifies A_0 k1 - kappa_6 e = 0 as a polynomial identity.  Exact.
usage: ref_kappa6.py
"""
import os, sys, pickle, time
import sympy as sp
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ref_sbchain import column, labels, names, ix, HI14
t0 = time.time()
sym = {n: sp.Symbol(n) for n in names}


def poly(d):
    e = 0
    for m, c in d.items():
        if m[ix['pg']]:
            continue                      # g = 0
        t = sp.Rational(c.numerator, c.denominator)
        for i, k in enumerate(m):
            if k:
                t *= sym[names[i]] ** k
        e += t
    return sp.expand(e)


cols78 = [n for n in HI14 if n[1] in '78']
C = {n: column(n) for n in cols78 + ['e6_2']}
rows = sorted({r for n in C for r in C[n]})
r40 = labels.index((9, (4, 0, 1)))
print('# reduced level-7/8 coordinates:', ' '.join(cols78))
print('# rows touched by e6_2 or level-7/8 columns at g = 0:', [labels[r] for r in rows])
x = sp.symbols('x0:%d' % len(cols78)); kap = sp.Symbol('kappa')
eqs = []
for r in rows:
    e = poly(C['e6_2'].get(r, {})) + sum(x[j] * poly(C[n].get(r, {})) for j, n in enumerate(cols78))
    if r == r40:
        e -= kap
    if e != 0:
        eqs.append(e)
# k0 = e7_1 - (6 e3_3 + 3 h^2) e8_3 is in the kernel: fix the e7_1 component to 0
j71 = cols78.index('e7_1')
eqs = [e.subs(x[j71], 0) for e in eqs]
unk = [v for j, v in enumerate(x) if j != j71] + [kap]
sol = sp.solve(eqs, unk, dict=True)
print('# solutions found: %d  (%.1f s)' % (len(sol), time.time() - t0))
for s_ in sol:
    for v in unk:
        if v in s_:
            name = 'kappa_6' if v == kap else cols78[x.index(v)]
            print('   %s = %s' % (name, sp.factor(s_[v])))
    k1 = {cols78[j]: (0 if j == j71 else s_.get(x[j], x[j])) for j in range(len(cols78))}
    res = []
    for r in range(len(labels)):
        e = poly(C['e6_2'].get(r, {})) + sum(k1[n] * poly(C[n].get(r, {})) for n in cols78)
        if r == r40:
            e -= s_[kap]
        res.append(sp.simplify(e))
    print('# A_0 k1 - kappa_6 e_(9,(4,0,1)) == 0 identically:', all(e == 0 for e in res), ' (%.1f s)' % (time.time() - t0))
