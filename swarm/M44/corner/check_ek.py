"""M44 corner: the polynomials E_k = (4 g^2 X)^k Rt used in the msolve runs (flint mpoly derivatives along the
polynomial flow X in the variables g, g1, g2, y) against an independent evaluation: exact power series in z along the
solution of the order-3 ODE in the f-variables (ord5_num.py), Rt(z) = -96 g^7 g2^2 R(z), E_k = [(4 g^2 d/dz)^k Rt](0).
Exact rationals at a random point; all k = 0..K must agree."""
import sys, pickle, random
import sympy as sp
from fractions import Fraction
from flint import fmpz_mpoly_ctx, Ordering, fmpq, ctx as fctx
import ord5_num as O

K = int(sys.argv[1]) if len(sys.argv) > 1 else 13
random.seed(int(sys.argv[2]) if len(sys.argv) > 2 else 11)
d = pickle.load(open('gy.pkl', 'rb'))
Rt = sp.sympify(d['Rt'])
names = ['g', 'g1', 'g2', 'y', 'P1', 'mu', 'kappa', 'a2', 'c2', 'P2']
ctx = fmpz_mpoly_ctx.get(names, Ordering.degrevlex)
gens = dict(zip(names, ctx.gens()))
P = sp.Poly(sp.expand(Rt), *[sp.Symbol(n) for n in names])
R = ctx.from_dict({tuple(m): int(c) for m, c in zip(P.monoms(), P.coeffs())})
g, g1, g2, y, P1, mu, kap = [gens[n] for n in names[:7]]
comp = [4 * g ** 2 * g1, 4 * g ** 2 * g2, 4 * (-2 * g2 * y - g1 ** 3 + 2 * P1 * g ** 4 * g1 + 2 * mu * g1),
        g ** 2 * (2 * g * g2 + 6 * g1 ** 2 + P1 * g ** 4 - 4 * kap)]
E = [R]
for k in range(K):
    E.append(sum(E[-1].derivative(i) * comp[i] for i in range(4)))
rq = lambda: fmpq(random.randint(1, 9), random.randint(1, 9)) * random.choice([1, -1])
f0, f1, f2, f3 = abs(rq()), rq(), rq(), rq()
a1, c1, P1v, a2v, c2v, P2v = [rq() for _ in range(6)]
pt = (f0, f1, f2, f3, a1, c1, P1v)
N = K + 14
fctx.cap = N + 2
Rser = O.R_series(pt, N, (a2v, c2v, P2v))
fs_ = O.solve_f(*pt, N)
gs = 1 / fs_
g1s = gs.derivative(); g2s = g1s.derivative()
T = -96 * gs ** 7 * g2s ** 2 * Rser
vals_series = []
for k in range(K + 1):
    vals_series.append(T[0])
    T = 4 * gs ** 2 * T.derivative()
# point in (g, y) variables
zero = fmpq(0)
js = [fs_]
for k in range(1, 9):
    js.append(js[-1].derivative())
v2 = O.ev('V2', js + [zero] * 6 + [a1, c1, P1v, zero, zero, zero])
kapv = a1 / 8 + fmpq(3, 16) * c1
muv = (2 * a1 + 2 * kapv) / 3
point = [gs[0], g1s[0], g2s[0], (v2 * gs)[0], P1v, muv, kapv, a2v, c2v, P2v]
ok = True
for k in range(K + 1):
    val = fmpq(0)
    for m, c in E[k].to_dict().items():
        t = fmpq(int(c))
        for i, e in enumerate(m):
            if e:
                t *= point[i] ** int(e)
        val += t
    same = (val == vals_series[k])
    ok &= same
    if k < 3 or not same:
        print(f'k={k}: polynomial E_k = {str(val)[:60]}...  series = {str(vals_series[k])[:60]}...  equal: {same}')
print(f'all E_k, k = 0..{K}, agree exactly at the random point:', ok)
