"""M97: is the guard h s needed in the Z_0 core (prior/z0lib.py)?  The core was obtained by dividing out powers of h and s
(units on h s != 0), so its zero set may contain spurious points on h s = 0.  Tests (msolve g1, exact): the core on
h = 0 (guard kappa_6), on s = 0 (guard kappa_6), each with s resp. h symbolic.  Both [1]: the core's zeros with
kappa_6 != 0 all have h s != 0, and the guard h s can be dropped from the plane inputs (one variable less).
usage: swarm/sw run M97 swarm/M97/guard_test.py PKL
Last updated 2026-11-26 12:35 by M97 (Claude Opus 5.5)
"""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..'))); sys.path.insert(0, os.path.join(HERE, 'prior'))
import z0lib
from qslib import msolve
C = z0lib.load(sys.argv[1], verbose=False)
p, ctx, names, core, FUN = C['p'], C['ctx'], C['names'], C['core'], C['FUN']
os.makedirs(os.path.join(HERE, 'scratch', 'gt'), exist_ok=True)
for var in ('hh', 'ss'):
    sub = list(ctx.gens()); sub[names.index(var)] = ctx.from_dict({})
    P = [f.compose(*sub) for f in core]
    P = [f for f in P if not f.is_zero()]
    kap = FUN[4].compose(*sub)
    vs = sorted({names[j] for f in P + [kap] for j, d in enumerate(f.degrees()) if d}, key=names.index)
    path = os.path.join(HERE, 'scratch', 'gt', 'core_%d_%s0.ms' % (p, var))
    msolve.write_input(path, P, p, variables=vs, guards=[kap])
    t = time.time()
    a = msolve.run_msolve(path, path + '.out', timeout=600, mode='g1', threads=4).answer
    print('core with %s = 0, guard kappa_6 (%d equations, %d of them zero after the substitution, variables %s): %s (%.1fs)'
          % (var, len(P), len(core) - len(P), vs, ('[1]' if a.is_unit else 'not unit, vdim %s' % a.vdim()) if a.ok
             else 'NO ANSWER (%s)' % a.reason, time.time() - t), flush=True)
