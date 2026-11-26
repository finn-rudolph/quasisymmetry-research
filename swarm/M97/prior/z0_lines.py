"""M97 prior-art check: Z_0 on h-lines, a census of (AX0)'s stage-9 jets with F1..F4 evaluated at every jet.

Input: z0_build.py's pickle; the core of z0lib.load (6 equations in e3_1, e3_2, e3_3, e4_2, e4_4 and h, s, valid on
h s kappa_6 != 0), with F1..F4, kappa_6 (68342c39; = 30 g'(x0)) and e3_3 = -(q + 4hs)/2 carried along.  For each h0
in the list (default: all h0 in 1..p-1) the core at hh = h0, with ss an unknown and the guards s != 0, kappa_6 != 0,
is solved by msolve (solve mode, m40_point.solve_points: Galois orbits over F_p, verified by substitution); at each
orbit F1..F4 and e3_3 are evaluated exactly in the orbit's residue field.  So every (AX0) stage-9 jet with h = h0,
s != 0 over the closure of F_p is seen (orbits on which msolve's parametrisation is not valid, multiple roots, are
counted separately).  CLAIM mod p (census).  Run one sw run per line when memory is tight (one line took 3-4 GB).
Output: one line per h0 and a tally (points = sum of orbit degrees).
usage: swarm/sw run M97 swarm/M97/prior/z0_lines.py IN.pkl [H0LIST|all] [--threads T]
Last updated 2026-11-26 by M97's prior-art check (Claude Opus 5.5)
"""
import sys, os, time, pickle
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M40'))
from flint import nmod_mpoly_ctx, Ordering
sys.path.insert(0, HERE)
import z0lib
import m40_point as mp

args = sys.argv[1:]
src = args[0]
hl = args[1] if len(args) > 1 and not args[1].startswith('--') else 'all'
THR = int(args[args.index('--threads') + 1]) if '--threads' in args else 2
t0 = time.time()
C = z0lib.load(src)
p, ctx, names, core, FUN = C['p'], C['ctx'], C['names'], C['core'], C['FUN']
LAB = z0lib.LAB
WORK = os.path.join(ROOT, 'swarm', 'M97', 'scratch', 'ms')
os.makedirs(WORK, exist_ok=True)
H0 = list(range(1, p)) if hl == 'all' else [int(x) % p for x in hl.split(',')]
ihh = names.index('hh')
tot = dict(lines=0, empty=0, posdim=0, noans=0, orbits=0, points=0, bad=0)
zc = {k: 0 for k in ['F1', 'F2', 'F3', 'F4', 'kap', 'e33', 'pairF', 'allF', 'e33&F1']}
for h0 in H0:
    t1 = time.time()
    sub = list(ctx.gens()); sub[ihh] = ctx.from_dict({(0,) * len(names): h0})
    polys = [f.compose(*sub) for f in core]
    polys = [f for f in polys if not f.is_zero()]
    funs = [f.compose(*sub) for f in FUN]
    zz = None
    vs = [n for n in names if any(f.degrees()[names.index(n)] for f in polys)]
    # guard s != 0: msolve variable zz with zz*ss - 1 (zz not in the context: use extra name via a new context)
    # guards s != 0 and kappa_6 != 0 ((AX0)'s simple zero g_1 != 0; on kappa_6 = 0 the fibres are
    # positive-dimensional: e6_2 drops out): variables zz, zk with zz s - 1, zk kappa_6 - 1
    ctx2 = nmod_mpoly_ctx.get(tuple(vs) + ('zz', 'zk'), p, Ordering.degrevlex)
    idx = [names.index(n) for n in vs]

    def to2(f):
        d = {}
        for mon, c in f.to_dict().items():
            assert all(mon[i] == 0 for i in range(len(names)) if i not in idx)
            d[tuple(mon[i] for i in idx) + (0, 0)] = c
        return ctx2.from_dict(d)
    P2 = [to2(f) for f in polys]
    zz, zk = ctx2.gens()[-2:]
    P2.append(zz * ctx2.gens()[vs.index('ss')] - 1)
    P2.append(zk * to2(funs[4]) - 1)
    path = os.path.join(WORK, 'line_%d_%d_%d.ms' % (p, h0, os.getpid()))
    status, orbits = mp.solve_points(P2, list(vs) + ['zz', 'zk'], p, path, timeout=600, threads=THR)
    tot['lines'] += 1
    if status == 'empty':
        tot['empty'] += 1
        print('h0=%d: empty (%.1fs)' % (h0, time.time() - t1), flush=True)
        continue
    if status != 'ok':
        tot['posdim' if status.startswith('positive') else 'noans'] += 1
        print('h0=%d: %s (%.1fs)' % (h0, status, time.time() - t1), flush=True)
        continue
    desc = []
    for ob in orbits:
        tot['orbits'] += 1
        tot['points'] += ob.deg
        if ob.coords is None:
            tot['bad'] += ob.deg
            desc.append('%d:mult' % ob.deg)
            continue
        K = ob.K
        vals = {n: ob.coords[n] for n in vs}
        vals['hh'] = K(h0)
        for n in names:
            vals.setdefault(n, K(0))
        cache = {}
        ev = [mp.eval_poly(f, names, vals, K, cache) for f in funs]
        zero = {LAB[i]: ev[i].is_zero() for i in range(6)}
        for k in LAB:
            zc[k] += ob.deg * zero[k]
        nF = sum(zero[k] for k in LAB[:4])
        zc['pairF'] += ob.deg * (nF >= 2)
        zc['allF'] += ob.deg * (nF == 4)
        zc['e33&F1'] += ob.deg * (zero['e33'] and zero['F1'])
        desc.append('%d:%s' % (ob.deg, ''.join(k[0:2] if zero[k] else '' for k in LAB) or '-'))
    print('h0=%d: %d points in %d orbits [%s] (%.1fs)'
          % (h0, sum(o.deg for o in orbits), len(orbits), ' '.join(desc), time.time() - t1), flush=True)
print('TALLY p=%d: %s; zeros (points): %s (%.1fs)' % (p, tot, zc, time.time() - t0), flush=True)
