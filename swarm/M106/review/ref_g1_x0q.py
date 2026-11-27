"""Referee of M106 (batched with X44's simple_zero.py): kappa_6 = 30 g'(x0) by a second route, exactly over Q.
Last updated 2026-11-26 22:02 by the referee of M106 (Claude Opus 5.5)

Route: M40's jet map lifted to Q (swarm/M65/work/x0_Q.pkl, M65 s12: the Taylor coordinates of (chi, u) of levels
<= 8 as polynomials over Q in M40's 33 kernel coordinates and (ph, pg, ps)), NOT qslib's JetSys and NOT X44's hand
normal form. chi's non-free Taylor coefficients by the harmonic extension (Laplace chi = 0). Then, in full 3D
truncated polynomial arithmetic over Q(e, h, g, s) (no restriction to the line):
  B = grad chi, F = |B|^2, G = B . grad F, W = B . (grad F x grad G).
Prints W(0) and d_x W(0) as polynomials, with g = pg kept symbolic, and checks over Q:
  (1) W(0) = 2 g (so g = 0 is the wall W(x0) = 0);
  (2) at g = 0: 15 d_x W(0) = kappa_6 = -120 (3 e3_0 - e3_2 + 2 (h - s) e3_3 + h^2 (h - s)) (M94, 68342c39),
      i.e. kappa_6 = 30 g'(x0) with g'(x0) := d_x W(0) / 2.
chi up to degree 5 is used (degree 4 suffices: a degree-5 term of chi reaches W only in degree >= 2); the level-5
coordinates must drop out, which is checked. Exit 3 on any mismatch.
usage: swarm/sw run M106 swarm/M106/review/ref_g1_x0q.py
"""
import os, pickle, sys, time
import sympy as sp

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
t0 = time.time()
Q = pickle.load(open(os.path.join(ROOT, 'swarm/M65/work/x0_Q.pkl'), 'rb'))
names = Q['names']
SY = sp.symbols(names)
DMAX = 5


def coord(i):
    """the Taylor coordinate X0[i] as a sympy polynomial (coefficients: exact rationals)"""
    tot = sp.S.Zero
    for mon, c in Q['X0'][i].items():
        cq = sp.Rational(int(c.p), int(c.q)) if hasattr(c, 'p') else sp.Rational(c.numerator, c.denominator) \
            if hasattr(c, 'numerator') else sp.Rational(str(c))
        t = cq
        for v, e in zip(SY, mon):
            if e:
                t *= v ** e
        tot += t
    return sp.expand(tot)


chi = {}
for i, c in enumerate(Q['cols']):
    if c[0] == 'chi' and c[1] <= DMAX:
        m = tuple(Q['free'][c[2]])
        assert sum(m) == c[1], (c, m)        # level = degree of the chi monomial
        chi[m] = coord(i)
# harmonic extension: (cz)(cz-1) chi[a,b,cz] = -((a+2)(a+1) chi[a+2,b,cz-2] + (b+2)(b+1) chi[a,b+2,cz-2])
for deg in range(1, DMAX + 1):
    for cz in range(2, deg + 1):
        for a in range(deg - cz + 1):
            b = deg - cz - a
            chi[(a, b, cz)] = sp.expand(-((a + 2) * (a + 1) * chi.get((a + 2, b, cz - 2), 0)
                                          + (b + 2) * (b + 1) * chi.get((a, b + 2, cz - 2), 0)) / (cz * (cz - 1)))
print('chi coefficients of degrees 1..%d: %d (free from X0 + harmonic extension); %.1f s' % (DMAX, len(chi),
                                                                                          time.time() - t0))
lowB = {m: v for m, v in chi.items() if sum(m) <= 2}
print('chi through degree 2 (the normal form):', {m: v for m, v in lowB.items() if v != 0})


def trunc(A, n):
    return {m: v for m, v in A.items() if sum(m) <= n and v != 0}


def d(P, i):
    out = {}
    for m, v in P.items():
        if m[i]:
            mm = list(m); mm[i] -= 1
            out[tuple(mm)] = out.get(tuple(mm), 0) + m[i] * v
    return out


def mul(A, B, n):
    out = {}
    for ma, va in A.items():
        for mb, vb in B.items():
            k = (ma[0] + mb[0], ma[1] + mb[1], ma[2] + mb[2])
            if sum(k) <= n:
                out[k] = out.get(k, 0) + va * vb
    return out


def add(*Ps):
    out = {}
    for P in Ps:
        for m, v in P.items():
            out[m] = out.get(m, 0) + v
    return out


def neg(P):
    return {m: -v for m, v in P.items()}


B = [trunc(d(chi, i), DMAX - 1) for i in range(3)]
F = trunc(add(*[mul(B[i], B[i], DMAX - 1) for i in range(3)]), DMAX - 1)
dF = [trunc(d(F, i), DMAX - 2) for i in range(3)]
G = trunc(add(*[mul(B[i], dF[i], DMAX - 2) for i in range(3)]), DMAX - 2)
dG = [trunc(d(G, i), DMAX - 3) for i in range(3)]
N = [add(mul(dF[(i + 1) % 3], dG[(i + 2) % 3], DMAX - 3), neg(mul(dF[(i + 2) % 3], dG[(i + 1) % 3], DMAX - 3)))
     for i in range(3)]
W = add(*[mul(N[i], B[i], DMAX - 3) for i in range(3)])
W0 = sp.factor(sp.expand(W.get((0, 0, 0), 0)))
W1 = sp.expand(W.get((1, 0, 0), 0))
print('W(0) =', W0)
print('d_x W(0) (g symbolic) =', sp.factor(W1))
ph, pg, ps = sp.symbols('ph pg ps')
e30, e32, e33 = sp.symbols('e3_0 e3_2 e3_3')
ok = True
if sp.expand(W0 - 2 * pg) != 0:
    print('MISMATCH: W(0) != 2 g'); ok = False
W1g0 = sp.expand(W1.subs(pg, 0))
lev5 = [v for v in W1g0.free_symbols if str(v).startswith(('e5', 'e6', 'e7', 'e8'))]
print("g'(x0) = d_x W(0)/2 at g = 0:", sp.expand(W1g0 / 2), '; coordinates of level >= 5 in it:', lev5)
kappa6 = -120 * (3 * e30 - e32 + 2 * (ph - ps) * e33 + ph ** 2 * (ph - ps))
diff = sp.expand(30 * W1g0 / 2 - kappa6)
print('30 g\'(x0) - kappa_6 =', diff)
if diff != 0 or lev5:
    ok = False
print('RESULT: %s (%.1f s)' % ('kappa_6 = 30 g\'(x0) = 15 d_x W(0) at g = 0, exactly over Q, all kernel coordinates free'
                               if ok else 'MISMATCH', time.time() - t0))
sys.exit(0 if ok else 3)
