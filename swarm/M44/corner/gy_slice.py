"""M44 corner, order 5 at an extremum of the base profile.

Every non-constant periodic profile g = B0^(-1/2) has a minimum (and a maximum): g' = 0, g'' != 0 there (g' = g'' = 0
at one point forces g = const by uniqueness for the order-3 flow).  The two scalings normalise g = 1, |g''| = 1.
So an order-5 solution on a periodic profile needs a common zero of
    E_k = (4 g^2 X)^k Rt,  k = 0..K,   at (g, g1, g2) = (1, 0, +1)  [mode min]  or (1, 0, -1)  [mode max]
in the 7 variables (y, P1, mu, kappa, a2, c2, P2).   [1] => no periodic base profile admits a first-order (W) bending
through order r^5 (unit ideal modulo the prime: a CLAIM).  No guard is needed: the conical component has g1 != 0.

usage: gy_slice.py K prime timeout min|max [fix=name:value,...]   (fix: optional rational values, for calibration)
"""
import sys, pickle, time, os
import sympy as sp
from fractions import Fraction
from flint import fmpz_mpoly_ctx, fmpq_mpoly_ctx, Ordering
from qslib import msolve

K = int(sys.argv[1]); prime = int(sys.argv[2]); timeout = int(sys.argv[3]); mode = sys.argv[4]
fix = {}
guard_spec = sys.argv[6] if len(sys.argv) > 6 else ''
if len(sys.argv) > 5 and sys.argv[5] not in ('', '-'):
    for it in sys.argv[5].split(','):
        nm, val = it.split(':')
        fix[nm] = Fraction(val)
t0 = time.time()
d = pickle.load(open('swarm/M44/corner/gy.pkl', 'rb'))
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
if mode.startswith('pt='):
    vals = [Fraction(v) for v in mode[3:].split(';')]
    point = {'g': vals[0], 'g1': vals[1], 'g2': vals[2]}
    mode = 'pt_' + '_'.join(f'{v.numerator}o{v.denominator}' for v in vals)
else:
    point = {'g': Fraction(1), 'g1': Fraction(0), 'g2': Fraction(1 if mode == 'min' else -1)}
point.update(fix)
keep = [n for n in names if n not in point]
ctx2 = fmpq_mpoly_ctx.get(keep, Ordering.degrevlex)
idx = [names.index(n) for n in keep]
En = []
for e in E:
    dd = {}
    for m, c in e.to_dict().items():
        val = Fraction(int(c))
        for n_, v in point.items():
            ex = m[names.index(n_)]
            if ex:
                val *= v ** int(ex)
        if val != 0:
            key = tuple(int(m[i]) for i in idx)
            dd[key] = dd.get(key, 0) + val
    from flint import fmpq
    En.append(ctx2.from_dict({k_: fmpq(v.numerator, v.denominator) for k_, v in dd.items() if v != 0}))
En = [e for e in En if len(e) > 0]
print(f'mode {mode}, fixed {dict((k_, str(v)) for k_, v in point.items())}: {len(En)} conditions, (terms, degree):',
      [(len(e), e.total_degree()) for e in En], flush=True)
tag = f'{mode}_K{K}_p{prime}' + ('_' + '_'.join(f'{k_}{v.numerator}o{v.denominator}' for k_, v in fix.items()) if fix else '')
os.makedirs('swarm/M44/corner/runs', exist_ok=True)
path = f'swarm/M44/corner/runs/o5_{tag}.ms'
guards = []
if guard_spec:
    gv = dict(zip(keep, ctx2.gens()))
    for gs_ in guard_spec.split(','):
        guards.append(eval(gs_, {}, gv))
    tag += '_guard_' + guard_spec.replace('*', '').replace('-', 'm').replace(',', '_')
    path = f'swarm/M44/corner/runs/o5_{tag}.ms'
info = msolve.write_input(path, En, prime, guards=guards)
print('written', path, 'variables', info.variables, 'polys', info.n_polys, 'sha', info.sha256[:12], flush=True)
run = msolve.run_msolve(info.path, timeout=timeout, mode='g2', threads=4)
ans = run.answer
print(f'msolve: rc={run.returncode} seconds={run.seconds:.1f} maxrss={run.max_rss_kb / 1e6:.2f} GB timed_out={run.timed_out}')
if not ans.ok:
    print('NO ANSWER:', ans.reason)
elif ans.is_unit:
    print(f'[1]: unit ideal mod {prime} (mode {mode}, K={K})')
else:
    print('NOT unit: basis size', len(ans.basis), 'vdim', ans.vdim())
    print('leading monomials:', ans.leading_monomials()[:60])
    for b in ans.basis[:6]:
        print('   ', str(b)[:300])
