"""M97 prior-art check: (AX0)'s stage-9 jets at given parameter points (h, s) mod p in M40's engine at g = 0, with
M63's F1..F4 (and kappa_6 = 30 g'(x0), e3_3 = -(q + 4hs)/2) evaluated exactly at every jet.

Input: z0_build.py's pickle; the core of z0lib.load (6 equations in e3_1, e3_2, e3_3, e4_2, e4_4 on
h s kappa_6 != 0), F1..F4 carried through the same substitutions.  At each point the core is specialised and solved,
with the guard kappa_6 != 0, by msolve (m40_point.solve_points: Galois orbits, verified by substitution); the functions
are evaluated in each orbit's residue field.  A point with no jet prints 'empty'.
Points: a list 'h:s,h:s,...', or 'file:PATH' (lines 'h s'), or 'plane:H1-H2' (all s in 1..p-1 for h in H1..H2).
CLAIM mod p (exact arithmetic in F_p and its extensions; one engine: M40's).
usage: swarm/sw run M97 swarm/M97/prior/z0_points.py IN.pkl POINTS [--threads T] [--quiet]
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
src, spec = args[0], args[1]
THR = int(args[args.index('--threads') + 1]) if '--threads' in args else 1
QUIET = '--quiet' in args
t0 = time.time()
C = z0lib.load(src, verbose=not QUIET)
p, ctx, names, core, FUN = C['p'], C['ctx'], C['names'], C['core'], C['FUN']
LAB = z0lib.LAB
WORK = os.path.join(ROOT, 'swarm', 'M97', 'scratch', 'ms')
os.makedirs(WORK, exist_ok=True)
ih, is_ = names.index('hh'), names.index('ss')
if spec.startswith('file:'):
    PTS = [tuple(int(x) for x in ln.split()[:2]) for ln in open(spec[5:]) if ln.strip() and not ln.startswith('#')]
elif spec.startswith('plane:'):
    a, b = [int(x) for x in spec[6:].split('-')]
    PTS = [(h, s) for h in range(a, b + 1) for s in range(1, p)]
else:
    PTS = [tuple(int(x) for x in t.split(':')) for t in spec.split(',')]
tot = dict(points=0, empty=0, other=0, jets=0, mult=0)
zc = {k: 0 for k in LAB + ['pairF', 'allF']}
hits = []
for h0, s0 in PTS:
    h0, s0 = h0 % p, s0 % p
    assert h0 and s0
    t1 = time.time()
    sub = list(ctx.gens())
    sub[ih] = ctx.from_dict({(0,) * len(names): h0})
    sub[is_] = ctx.from_dict({(0,) * len(names): s0})
    polys = [f.compose(*sub) for f in core]
    polys = [f for f in polys if not f.is_zero()]
    funs = [f.compose(*sub) for f in FUN]
    vs = [n for n in names if any(f.degrees()[names.index(n)] for f in polys)]
    # guard kappa_6 != 0 ((AX0)'s simple zero; on kappa_6 = 0 the fibres are positive-dimensional)
    ctx2 = nmod_mpoly_ctx.get(tuple(vs) + ('zk',), p, Ordering.degrevlex)
    idx = [names.index(n) for n in vs]

    def to2(f):
        d = {}
        for mon, c in f.to_dict().items():
            d[tuple(mon[i] for i in idx) + (0,)] = c
        return ctx2.from_dict(d)
    P2 = [to2(f) for f in polys] + [ctx2.gens()[-1] * to2(funs[4]) - 1]
    path = os.path.join(WORK, 'pt_%d_%d.ms' % (p, os.getpid()))
    status, orbits = mp.solve_points(P2, vs + ['zk'], p, path, timeout=300, threads=THR)
    tot['points'] += 1
    if status == 'empty':
        tot['empty'] += 1
        if not QUIET:
            print('(%d,%d): empty (%.2fs)' % (h0, s0, time.time() - t1), flush=True)
        continue
    if status != 'ok':
        tot['other'] += 1
        print('(%d,%d): %s (%.1fs)' % (h0, s0, status, time.time() - t1), flush=True)
        continue
    desc = []
    for ob in orbits:
        tot['jets'] += ob.deg
        if ob.coords is None:
            tot['mult'] += ob.deg
            desc.append('deg %d: multiple root' % ob.deg)
            continue
        K = ob.K
        vals = {n: ob.coords[n] for n in vs}
        vals['hh'], vals['ss'] = K(h0), K(s0)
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
        vals_str = ' '.join('%s=%s' % (LAB[i], str(ev[i]) if ob.deg == 1 else ('0' if zero[LAB[i]] else '*'))
                            for i in range(6))
        desc.append('deg %d: %s' % (ob.deg, vals_str))
    hits.append((h0, s0))
    print('(%d,%d): %d jet(s) in %d orbit(s): %s (%.2fs)'
          % (h0, s0, sum(o.deg for o in orbits), len(orbits), '; '.join(desc), time.time() - t1), flush=True)
print('TALLY p=%d: %s; zeros (jets): %s; points with jets: %s (%.1fs)' % (p, tot, zc, hits, time.time() - t0),
      flush=True)
