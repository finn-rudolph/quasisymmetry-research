"""M103 prior-art check (R11 I85): the set V = {q + 4hs = 0} = {e3_3 = 0} on (AX0)'s stage-9 curve, census by h-lines
mod a small prime, with F1..F4 at every point. Uses M97's core and functions read-only (swarm/M97/prior/z0lib.py on a
pickle of swarm/M97/prior/z0_build.py; h s kappa_6 != 0): for each h0 the core at hh = h0, e3_3 = 0, with ss an
unknown and the guards s != 0, kappa_6 != 0, solved by msolve (Galois orbits over F_p). Prints every orbit with its
degree, s (if rational) and the zero pattern of F1..F4. CLAIM mod p (census).
Why: if M96's identity holds on g = 0 (I85), w S (1, -1)^T = L F with w = q + 4hs, so at a point of V the vector
(F1..F4) lies in ker L: a sharp test of the identity (run swarm/M103/prior/g0_cramer.py at the rational points found).
usage: swarm/sw run M103 swarm/M103/prior/v_census.py IN.pkl [H0LIST|all] [--threads T] [--full]
(--full: the whole (AX0) curve on each h-line, without e3_3 = 0, to find F_p-rational jets for g0_cramer.py)
Last updated 2026-11-26 14:08 by the prior-art checker of M103 (Claude Opus 5.5)
"""
import sys, os, time
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M40'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M97', 'prior'))
from flint import nmod_mpoly_ctx, Ordering
import z0lib
import m40_point as mp

args = sys.argv[1:]
src = args[0]
hl = args[1] if len(args) > 1 and not args[1].startswith('--') else 'all'
THR = int(args[args.index('--threads') + 1]) if '--threads' in args else 2
FULL = '--full' in args          # the whole curve on the line (no e3_3 = 0): to find F_p-rational (AX0) jets
t0 = time.time()
C = z0lib.load(src, verbose=False)
p, ctx, names, core, FUN = C['p'], C['ctx'], C['names'], C['core'], C['FUN']
WORK = os.path.join(ROOT, 'swarm', 'M103', 'scratch')
os.makedirs(WORK, exist_ok=True)
H0 = list(range(1, p)) if hl == 'all' else [int(x) % p for x in hl.split(',')]
ihh, ie33 = names.index('hh'), names.index('e3_3')
tot = dict(lines=0, empty=0, other=0, orbits=0, points=0, rational=[])
for h0 in H0:
    t1 = time.time()
    sub = list(ctx.gens())
    sub[ihh] = ctx.from_dict({(0,) * len(names): h0})
    if not FULL:
        sub[ie33] = ctx.from_dict({})
    polys = [f.compose(*sub) for f in core]
    polys = [f for f in polys if not f.is_zero()]
    funs = [f.compose(*sub) for f in FUN]
    if any(f.is_constant() for f in polys):
        print('h0=%d: empty (a constant)' % h0, flush=True); tot['empty'] += 1; continue
    vs = [n for n in names if any(f.degrees()[names.index(n)] for f in polys)]
    if 'ss' not in vs:
        vs.append('ss')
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
    path = os.path.join(WORK, 'v_%d_%d_%d.ms' % (p, h0, os.getpid()))
    status, orbits = mp.solve_points(P2, list(vs) + ['zz', 'zk'], p, path, timeout=600, threads=THR)
    tot['lines'] += 1
    if status == 'empty':
        tot['empty'] += 1
        print('h0=%d: empty (%.1fs)' % (h0, time.time() - t1), flush=True)
        continue
    if status != 'ok':
        tot['other'] += 1
        print('h0=%d: %s (%.1fs)' % (h0, status, time.time() - t1), flush=True)
        continue
    desc = []
    for ob in orbits:
        tot['orbits'] += 1
        tot['points'] += ob.deg
        if ob.coords is None:
            desc.append('%d:mult' % ob.deg)
            continue
        K = ob.K
        vals = {n: ob.coords[n] for n in vs}
        vals['hh'] = K(h0)
        if not FULL:
            vals['e3_3'] = K(0)
        for n in names:
            vals.setdefault(n, K(0))
        ev = [mp.eval_poly(f, names, vals, K) for f in funs]
        zp = ''.join('Z' if x.is_zero() else '.' for x in ev[:4])
        sv = str(ob.coords['ss']) if ob.deg == 1 else '*'
        if ob.deg == 1:
            tot['rational'].append('%d:%s' % (h0, sv))
        desc.append('deg %d s=%s F1..F4 %s' % (ob.deg, sv, zp))
    print('h0=%d: %d points in %d orbits [%s] (%.1fs)' % (h0, sum(o.deg for o in orbits), len(orbits),
                                                           '; '.join(desc), time.time() - t1), flush=True)
print('TALLY p=%d: lines %d, empty %d, other %d, orbits %d, points %d; rational (h:s): %s (%.1fs)'
      % (p, tot['lines'], tot['empty'], tot['other'], tot['orbits'], tot['points'], ','.join(tot['rational']),
         time.time() - t0), flush=True)
