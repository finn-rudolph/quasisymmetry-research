"""X45 prior-art check, test B': the five EC9 core equations at g = 0 (no saturation), at (h, s) = (H, S) mod P.

C is 5 equations in the 5 core unknowns over F_P[g].  If C + (g) is zero-dimensional, C is a complete intersection
that is finite and flat over F_P[g] near g = 0, so the number of the d_gen branches whose core unknowns stay bounded
as g -> 0 equals vdim(C + (g)) (and sat(C, g) = C there).  If it is not zero-dimensional the test says nothing.
Also: vdim at g = g1 (the generic degree), and C + (g) + (kappa_6) (bounded limits with kappa_6 = 0).
usage: swarm/sw run X45 swarm/X45/prior/core_g0.py H S [P]
Last updated 2026-11-26 22:21 by the prior-art checker of X45 (Claude Opus 5.5)
"""
import os, sys, pickle, time
from flint import nmod_mpoly_ctx, Ordering
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, ROOT)
from qslib import singular as S_
H, Sv = int(sys.argv[1]), int(sys.argv[2])
P = int(sys.argv[3]) if len(sys.argv) > 3 else 65521
t0 = time.time()
E = pickle.load(open(os.path.join(ROOT, 'swarm/M79/scratch/tmp/evencore_q.pkl'), 'rb'))
names = E['names']
CORE = ['e3_1', 'e3_2', 'e3_3', 'e4_2', 'e4_4']
RV = ['g', 'e31', 'e32', 'e33', 'e42', 'e44']
ctx = nmod_mpoly_ctx.get(tuple(RV), P, Ordering.degrevlex)
gen = dict(zip(RV, ctx.gens()))
ih, ig, is_ = names.index('ph'), names.index('pg'), names.index('ps')
val = {n: gen[n.replace('_', '')] for n in CORE}
val['pg'] = gen['g']
one = ctx.from_dict({(0,) * len(RV): 1})
def ev(d):
    acc = ctx.from_dict({})
    for m, c in d.items():
        cc = int(c) % P * pow(H, m[ih], P) * pow(Sv, m[is_], P) % P
        if not cc:
            continue
        t = one * cc
        for i, e in enumerate(m):
            if e and i not in (ih, is_):
                t = t * val[names[i]] ** e
        acc = acc + t
    return acc
num30, cf30 = [(n, c) for v, n, c in E['elim'] if v == 'e3_0'][0]
(m30, c30), = cf30.items()
e30 = ev(num30) * pow(int(c30) * pow(Sv, m30[is_], P) % P, -1, P)
core = [ev(f) for f in E['core']]
kap = -120 * (3 * e30 - val['e3_2'] + 2 * (H - Sv) * val['e3_3'] + H * H * (H - Sv))
gdeg = [f.degrees()[0] for f in core]
c0 = [len(f.subs({'g': 0})) if hasattr(f, 'subs') else -1 for f in core]
print('(H, S) = (%d, %d) mod %d; core terms %s, g-degrees %s' % (H, Sv, P, [len(f) for f in core], gdeg))
sc = [S_.ring(P, RV), S_.ideal(core, RV, P, name='C'), 'poly kap = %s;' % S_.poly(kap, RV, P), 'option(redSB); LIB "primdec.lib";',
      'ideal C0 = std(C + ideal(g));',
      S_.emit('dim0', 'dim(C0)'), S_.emit('vdim0', 'vdim(C0)'),
      S_.emit('vdim0_red', 'vdim(std(radical(C0)))'),
      S_.emit('vdim0_kap', 'vdim(std(C0 + ideal(kap)))'),
      S_.emit('vdim_gen', 'vdim(std(C + ideal(g - 12345)))')]
R = S_.run('\n'.join(sc), timeout=1200, max_rss_gb=2.5)
print('Singular ok: %s; %.1fs' % (R.ok, time.time() - t0))
for k in ('vdim_gen', 'dim0', 'vdim0', 'vdim0_red', 'vdim0_kap'):
    print('  %-10s %s' % (k, R.values.get(k)))
sys.exit(0 if R.ok else 3)
