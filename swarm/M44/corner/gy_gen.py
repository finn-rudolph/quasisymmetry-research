"""M44 corner, order 5: the conditions E_k = (4 g^2 X)^k Rt, k = 0..K, on the state space of the order-3 flow,
normalised to g = g1 = 1, as polynomials in (g2, y, P1, mu, kappa, a2, c2, P2), and the msolve run.

A non-constant base profile has a point with g' != 0; the two scalings (z -> lambda z, g -> nu g) put it at
g = g' = 1.  An order-5 solution with g'' not identically zero exists iff the E_k have a common zero there with
g2 != 0 (and some a2, c2, P2).  So:  <E_0..E_K, g2 t - 1> = [1]  =>  no first-order (W) bending survives order 5.

usage: gy_gen.py K prime [timeout] [noguard]
"""
import sys, pickle, time
import sympy as sp
from flint import fmpz_mpoly_ctx, Ordering
from qslib import msolve

K = int(sys.argv[1]); prime = int(sys.argv[2])
timeout = int(sys.argv[3]) if len(sys.argv) > 3 else 600
noguard = len(sys.argv) > 4 and sys.argv[4] == 'noguard'
t0 = time.time()
d = pickle.load(open('swarm/M44/corner/gy.pkl', 'rb'))
Rt = sp.sympify(d['Rt'])
names = ['g', 'g1', 'g2', 'y', 'P1', 'mu', 'kappa', 'a2', 'c2', 'P2']
ctx = fmpz_mpoly_ctx.get(names, Ordering.degrevlex)
gens = dict(zip(names, ctx.gens()))
P = sp.Poly(sp.expand(Rt), *[sp.Symbol(n) for n in names])
assert all(c.is_Integer for c in P.coeffs())
R = ctx.from_dict({tuple(m): int(c) for m, c in zip(P.monoms(), P.coeffs())})
g, g1, g2, y, P1, mu, kap = [gens[n] for n in names[:7]]
comp = [4 * g ** 2 * g1, 4 * g ** 2 * g2, 4 * (-2 * g2 * y - g1 ** 3 + 2 * P1 * g ** 4 * g1 + 2 * mu * g1),
        g ** 2 * (2 * g * g2 + 6 * g1 ** 2 + P1 * g ** 4 - 4 * kap)]


def Xh(h):
    return sum(h.derivative(i) * comp[i] for i in range(4))


E = [R]
for k in range(K):
    E.append(Xh(E[-1]))
    print(f'E_{k + 1}: {len(E[-1])} terms, total degree {E[-1].total_degree()}, t={time.time() - t0:.1f}s', flush=True)
# normalise g = g1 = 1
names2 = names[2:]
ctx2 = fmpz_mpoly_ctx.get(names2, Ordering.degrevlex)
En = []
for e in E:
    dd = {}
    for m, c in e.to_dict().items():
        key = tuple(m[2:])
        dd[key] = dd.get(key, 0) + int(c)
    En.append(ctx2.from_dict({k_: v for k_, v in dd.items() if v != 0}))
print('normalised:', [(len(e), e.total_degree()) for e in En], flush=True)
tag = f'K{K}_p{prime}' + ('_noguard' if noguard else '')
path = f'swarm/M44/corner/runs/o5_{tag}.ms'
import os
os.makedirs('swarm/M44/corner/runs', exist_ok=True)
gd = [] if noguard else [ctx2.gens()[0]]
info = msolve.write_input(path, En, prime, guards=gd)
print('written', path, 'variables', info.variables, 'polys', info.n_polys, 'sha', info.sha256[:12], flush=True)
run = msolve.run_msolve(info.path, timeout=timeout, mode='g2', threads=4)
ans = run.answer
print(f'msolve: rc={run.returncode} seconds={run.seconds:.1f} maxrss={run.max_rss_kb / 1e6:.2f} GB timed_out={run.timed_out}')
if not ans.ok:
    print('NO ANSWER:', ans.reason)
elif ans.is_unit:
    print(f'[1]: unit ideal mod {prime} (K={K}, guard g2: {not noguard})')
else:
    print('NOT unit: basis size', len(ans.basis), 'vdim', ans.vdim())
    print('leading monomials:', ans.leading_monomials()[:40])
