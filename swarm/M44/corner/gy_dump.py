"""M44 corner: dump the normalised order-5 conditions E_k (g = g1 = 1), k = 0..K, split by the affine dependence on
(a2, c2, P2), as exponent / coefficient arrays (ek.pkl) for fast numerical evaluation.  usage: gy_dump.py K"""
import sys, pickle
import sympy as sp
from flint import fmpz_mpoly_ctx, Ordering

K = int(sys.argv[1])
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
out = []
for e in E:
    parts = [dict(), dict(), dict(), dict()]      # constant, a2, c2, P2
    for m, c in e.to_dict().items():
        m = tuple(m)
        lin = m[7:]
        assert sum(lin) <= 1
        j = 0 if sum(lin) == 0 else 1 + lin.index(1)
        key = m[2:7]                                # (g2, y, P1, mu, kappa); g = g1 = 1
        parts[j][key] = parts[j].get(key, 0) + int(c)
    out.append([{k_: v for k_, v in p.items() if v != 0} for p in parts])
pickle.dump(out, open('ek.pkl', 'wb'))
print('dumped', K + 1, 'conditions; terms per part:', [[len(p) for p in o] for o in out])
