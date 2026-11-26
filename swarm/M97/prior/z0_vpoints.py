"""M97 prior-art check: the (AX0) stage-9 jets with q + 4hs = 0 (e3_3 = 0, i.e. v(y) = 0), all of them mod p, with
F1..F4 evaluated at each.  M96's prediction N1 (`swarm/M96/result.md` Sec. 0, unrefereed): its identity S v = L F,
read at g = 0, would force q + 4hs = 0 at any common zero of F1..F4 off H.  So this computes Z_0 intersected with
{q + 4hs = 0} exactly mod p, and the size of that set, without using N1 (N1 only says why this piece matters).

Core: z0lib.load (6 equations in e3_1, e3_2, e3_3, e4_2, e4_4, h, s on h s kappa_6 != 0) with e3_3 = 0: 6 equations in
6 unknowns (e3_1, e3_2, e4_2, e4_4, h, s), guards h, s, kappa_6; solved by msolve (m40_point.solve_points: Galois
orbits, verified by substitution); F1..F4 evaluated in each orbit's field.  CLAIM mod p.
usage: swarm/sw run M97 swarm/M97/prior/z0_vpoints.py IN.pkl [--threads T]
Last updated 2026-11-26 by M97's prior-art check (Claude Opus 5.5)
"""
import sys, os, time
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M40'))
from flint import nmod_mpoly_ctx, Ordering
import z0lib
import m40_point as mp

args = sys.argv[1:]
src = args[0]
THR = int(args[args.index('--threads') + 1]) if '--threads' in args else 2
t0 = time.time()
C = z0lib.load(src)
p, ctx, names, core, FUN = C['p'], C['ctx'], C['names'], C['core'], C['FUN']
LAB = z0lib.LAB
sub = list(ctx.gens()); sub[names.index('e3_3')] = ctx.from_dict({})
polys = [f.compose(*sub) for f in core]
polys = [f for f in polys if not f.is_zero()]
funs = [f.compose(*sub) for f in FUN]
vs = [n for n in names if any(f.degrees()[names.index(n)] for f in polys)]
ctx2 = nmod_mpoly_ctx.get(tuple(vs) + ('zg', 'zk'), p, Ordering.degrevlex)
idx = [names.index(n) for n in vs]


def to2(f):
    d = {}
    for mon, c in f.to_dict().items():
        assert all(mon[i] == 0 for i in range(len(names)) if i not in idx)
        d[tuple(mon[i] for i in idx) + (0, 0)] = c
    return ctx2.from_dict(d)


P2 = [to2(f) for f in polys]
zg, zk = ctx2.gens()[-2:]
g2 = dict(zip(vs, ctx2.gens()))
P2.append(zg * g2['hh'] * g2['ss'] - 1)
P2.append(zk * to2(funs[4]) - 1)
print('system: %d equations in %s (+ zg, zk); degrees %s' % (len(polys), vs, [f.total_degree() for f in polys]),
      flush=True)
WORK = os.path.join(ROOT, 'swarm', 'M97', 'scratch', 'ms')
os.makedirs(WORK, exist_ok=True)
status, orbits = mp.solve_points(P2, list(vs) + ['zg', 'zk'], p, os.path.join(WORK, 'v_%d.ms' % p), timeout=1500,
                                 threads=THR)
print('msolve: %s, %d points in %d orbits (degrees %s) (%.1fs)'
      % (status, sum(o.deg for o in orbits), len(orbits), sorted(o.deg for o in orbits), time.time() - t0), flush=True)
zc = {k: 0 for k in LAB[:4] + ['pair', 'all']}
for ob in orbits:
    if ob.coords is None:
        print('orbit of degree %d: multiple root, not evaluated' % ob.deg)
        continue
    K = ob.K
    vals = {n: ob.coords[n] for n in vs}
    for n in names:
        vals.setdefault(n, K(0))
    cache = {}
    ev = [mp.eval_poly(f, names, vals, K, cache) for f in funs]
    z = [ev[i].is_zero() for i in range(4)]
    for i in range(4):
        zc[LAB[i]] += ob.deg * z[i]
    zc['pair'] += ob.deg * (sum(z) >= 2)
    zc['all'] += ob.deg * (sum(z) == 4)
    hs = (ob.coords['hh'], ob.coords['ss'])
    print('orbit of degree %d: F1..F4 zero: %s%s' % (ob.deg, ''.join('Z' if x else '.' for x in z),
          ('; (h, s) = (%s, %s)' % hs) if ob.deg == 1 else ''), flush=True)
print('TALLY p=%d: %d points with q + 4hs = 0; zeros (points): %s (%.1fs)'
      % (p, sum(o.deg for o in orbits), zc, time.time() - t0), flush=True)
