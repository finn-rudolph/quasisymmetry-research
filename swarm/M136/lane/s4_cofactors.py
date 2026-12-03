"""M136: stratum 4 in detail (mod p). On S4 every equation is divisible by KC4 (N, E once, D twice); the cofactors
contain lFF, lGG only through Lam = lFF + omF^2 + gam^2 lGG (checked: not all). Then:
 (a) the cofactor system with guard gam bet only (no target): unit? (then V(cofactors) has no point with gam bet != 0)
 (b) E1' is affine in Lam with a constant coefficient: Lam eliminated, the rest in gam, bet, omF.
Usage: s4_cofactors.py EQDUMP_S4 OUTDIR  (stratum.py TOP 4 ... --dumpeqs)"""
import pickle, sys
from pathlib import Path
from flint import nmod_mpoly_ctx
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from qslib import msolve
eq = pickle.load(open(sys.argv[1], 'rb')); out = Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
names = eq['names']; p = 65537 if 'p65521' not in sys.argv[1] else 65521
ctx = nmod_mpoly_ctx.get(names, modulus=p); G = ctx.gens(); ix = {n: i for i, n in enumerate(names)}
tg = ctx.from_dict(eq['target'])
cof = {}
for lb, f in zip(eq['labels'], eq['eqs']):
    f = ctx.from_dict(f); k = 0
    while True:
        q, r = divmod(f, tg)
        if not r.is_zero():
            break
        f, k = q, k + 1
    cof[lb] = f
    print('%s: divisible by KC4^%d; cofactor %d terms, degree %d' % (lb, k, len(f), f.total_degree()))
# Lam chart: lFF := Lam - omF^2 - gam^2 lGG (Lam in lFF's slot); then lGG must disappear
ls = list(G); ls[ix['lFF']] = G[ix['lFF']] - G[ix['omF']] ** 2 - G[0] ** 2 * G[ix['lGG']]
cofL = {lb: f.compose(*ls, ctx=ctx) for lb, f in cof.items()}
tgL = tg.compose(*ls, ctx=ctx)
print('in the Lam chart, cofactors containing lGG:', [lb for lb, f in cofL.items() if f.degrees()[ix['lGG']]], '; KC4:', tgL.degrees()[ix['lGG']])
V = ('gam', 'bet', 'omF', 'Lam', 'lGG')
c4 = nmod_mpoly_ctx.get(V, modulus=p); g4 = c4.gens()
mp = [g4[0], g4[1], c4.constant(0), c4.constant(0), c4.constant(0), g4[2], g4[3], g4[4]]
assert names == ('gam', 'bet', 'rho', 'hF', 'hFF', 'omF', 'lFF', 'lGG')
P4 = {lb: f.compose(*mp, ctx=c4) for lb, f in cofL.items()}
T4 = tgL.compose(*mp, ctx=c4)
for tag, tgt in (('noTarget', None), ('targetKC4', T4)):
    path = out / ('s4cof_%s_p%d.ms' % (tag, p))
    msolve.write_input(str(path), list(P4.values()), p, V, guards=[g4[0] * g4[1]], target=tgt, guard_weight=4,
                       target_weight=4, keep_unused=True, aux_last=True)
    r = msolve.run_msolve(str(path), timeout=300, mode='g1', threads=4, linalg=2, max_rss_gb=2.6)
    print('(a) cofactors, %s, unknowns %s: %s' % (tag, V, r.summary()))
e1 = P4['E1']
print('E1\' degree in Lam: %d; coefficient of Lam: %s' % (e1.degrees()[3], e1.derivative(3)))
print('KC4 in the Lam chart:', T4)
