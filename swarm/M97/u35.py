"""M97: U35 as an identity.  M63's F1..F4 (f306189d; M63's e4_functions.py) as polynomials on the jet space of M40's
model with (h, g, s) symbolic, mod p, and their derivative along M94's chain vector (68342c39):
    kappa_6 k(g) = kappa_6 k0 - 30 g k1 + 3 h g kappa_6 e8_3,
    k0 = e7_1 - (6 e3_3 + 3 h^2) e8_3,
    k1 = e6_2 - (5/2) L e7_2 + c83 e8_3 + (5/2) L^2 e8_4,   L = 2 e3_3 + h^2,
    c83 = (72 e3_0 (h - s) + 12 e3_2 h + 24 e3_3^2 + 48 e3_3 h^2 - 12 e4_4 + 18 h^4 - 5 h^2) / 2,
    kappa_6 = -120 (3 e3_0 - e3_2 + 2 (h - s) e3_3 + h^2 (h - s))           (as in swarm/M94/review/ref_kg.py).
U35 (the brief): d F_i . k(g) = O(g^2), i = 1..4.  Here F_i are the raw stage-10 row combinations (no stage-9
substitution: the rows of Model(p, 10).build with params hh, gg, ss), the representative whose derivative the chain
expansion F_i(y_b + (c/g) k(g)) = F_i(y_b) + (c/g) dF_i . k(g) uses when F_i is affine in levels 6-8 (checked here).
Printed: variables of F_i (level-9 coordinates?), degree of F_i in each level >= 6 coordinate, and for D_i =
kappa_6 dF_i . k(g) the lowest power of g (an identity in all coordinates and h, s), also with the free coordinates
e7_4, e8_0, e8_2, e8_5, e8_6 at 0 (68342c39's reduced model).  Also F5's l5o and R3 for comparison (M99: F5 sees k(g)
at first order).  Exact mod p; several primes = an identity over Q up to the usual CRT caveat (CLAIM).
usage: swarm/sw run M97 swarm/M97/u35.py P
Last updated 2026-11-26 12:15 by M97 (Claude Opus 5.5)
"""
import sys, os, time
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M40'))
from m40_engine import Model

p = int(sys.argv[1])
t0 = time.time()
PAR = {'hh': (1, 0, 0), 'gg': (0, 1, 0), 'ss': (0, 0, 1)}
M10 = Model(p, 10, verbose=False)
B = M10.build(0, 0, 0, params=PAR, verbose=False)
assert M10.validate(B, verbose=False)
ctx, names = B['ctx'], list(B['ctx'].names())
G = dict(zip(names, ctx.gens()))
print('stage 10 built, %d names (%.1fs)' % (len(names), time.time() - t0), flush=True)
rows = {tuple(int(x) for x in mon): f for stg, mon, f in B['inv'] if stg == 10}
hh, gg, ss = G['hh'], G['gg'], G['ss']
R3 = rows[(3, 0, 3)]
F = {'F1': rows[(1, 0, 5)], 'F2': rows[(1, 1, 4)], 'F3': 3 * R3 + rows[(1, 2, 3)],
     'F4': rows[(3, 1, 2)] + rows[(1, 3, 2)] - 12 * (hh + 2 * ss) * R3,
     'l5o': rows[(3, 2, 1)] + 2 * rows[(1, 4, 1)] - 2 * (hh + 2 * ss) * (rows[(3, 1, 2)] - rows[(1, 3, 2)]),
     'R3': R3}
lev = lambda n: int(n[1]) if n[0] == 'e' and n[1].isdigit() else None
inv2 = pow(2, -1, p)
e30, e32, e33, e44 = G['e3_0'], G['e3_2'], G['e3_3'], G['e4_4']
Lq = 2 * e33 + hh * hh
kap = -120 * (3 * e30 - e32 + 2 * (hh - ss) * e33 + hh * hh * (hh - ss))
c83 = (72 * e30 * hh - 72 * e30 * ss + 12 * e32 * hh + 24 * e33 ** 2 + 48 * e33 * hh ** 2 - 12 * e44 + 18 * hh ** 4
       - 5 * hh ** 2) * inv2
k0 = {'e7_1': ctx.from_dict({(0,) * len(names): 1}), 'e8_3': -(6 * e33 + 3 * hh ** 2)}
k1 = {'e6_2': ctx.from_dict({(0,) * len(names): 1}), 'e7_2': -5 * inv2 * Lq, 'e8_3': c83, 'e8_4': 5 * inv2 * Lq ** 2}
kk = {}
for n, c in k0.items():
    kk[n] = kk.get(n, 0) + kap * c
for n, c in k1.items():
    kk[n] = kk.get(n, 0) - 30 * gg * c
kk['e8_3'] = kk['e8_3'] + 3 * hh * gg * kap
FREE = ('e7_4', 'e8_0', 'e8_2', 'e8_5', 'e8_6')
zsub = list(ctx.gens())
for n in FREE:
    zsub[names.index(n)] = ctx.from_dict({})
ig = names.index('gg')


def gparts(f):
    """{power of g: number of terms}"""
    out = {}
    for m in f.monoms():
        out[m[ig]] = out.get(m[ig], 0) + 1
    return dict(sorted(out.items()))


for lab, f in F.items():
    used = [n for n, d in zip(names, f.degrees()) if d]
    hi = {n: f.degrees()[names.index(n)] for n in used if lev(n) is not None and lev(n) >= 6}
    l9 = [n for n in used if lev(n) == 9]
    D = 0
    for n, c in kk.items():
        D = D + c * f.derivative(names.index(n))
    D0 = D.compose(*zsub) if not D.is_zero() else D
    print('%s: %d terms; level-9 coordinates %s; degrees in levels >= 6: %s; g-degree %d'
          % (lab, len(f), l9 or 'none', hi, f.degrees()[ig]), flush=True)
    print('   kappa_6 dF.k(g): %s; g-powers (terms): %s; with the free coordinates at 0: %s'
          % ('identically 0' if D.is_zero() else 'lowest g-power %d' % min(gparts(D)), gparts(D) if not D.is_zero()
             else {}, gparts(D0) if not D0.is_zero() else 'identically 0'), flush=True)


def gcoef(D, k):
    out = {}
    for m, c in D.to_dict().items():
        if m[ig] == k:
            m2 = list(m); m2[ig] = 0; out[tuple(m2)] = c
    return ctx.from_dict(out)


print('per row and functional: the g^0 and g^1 coefficients of kappa_6 d(.) . k(g), factored', flush=True)
for m in [(1, 0, 5), (1, 1, 4), (3, 0, 3), (1, 2, 3), (3, 1, 2), (1, 3, 2), (3, 2, 1), (1, 4, 1), (5, 0, 1)] + list(F):
    f = rows[m] if isinstance(m, tuple) else F[m]
    D = 0
    for n, c in kk.items():
        D = D + c * f.derivative(names.index(n))
    out = []
    for k in (0, 1):
        Dk = gcoef(D, k) if not D.is_zero() else D
        if Dk.is_zero():
            out.append('g^%d: 0' % k)
            continue
        c0, fac = Dk.factor()
        out.append('g^%d: %d terms = %s x %s' % (k, len(Dk), c0, ' x '.join(
            ('(%s)' % a if len(a) <= 40 else '(%d terms, degree %d)' % (len(a), a.total_degree()))
            + ('^%d' % e if e > 1 else '') for a, e in fac)))
    print('  %-10s %s' % (m, '; '.join(out)), flush=True)
print('done (%.1fs)' % (time.time() - t0), flush=True)
