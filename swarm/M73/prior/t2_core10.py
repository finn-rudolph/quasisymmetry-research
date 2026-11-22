"""M73 prior-art check, test 2 (second engine at the branch points): CORE10's stage-10 rows core[5..18] (cluster
CORE10, sha256-pinned in swarm/M46/m46lib.py) at the CORE10 jet that M40's engine calls the E_T jet, identified through
nr2 = -e3_3 - 2hs, ni2 = -e3_1 (M70 REVIEW verdict 3). On the stage-9 points core[8] and core[5] are constant multiples
of F1 = [x z^5]Phi_6 and F2 = [x y z^4]Phi_6, and core[5], core[6], core[8], core[9], core[17] span F1..F4 and a version
of the fifth (M63 `result.md` Sec. 6; fact c6e4bc52, CLAIM).
Solves CORE10's stage-9 core core[0..4] at the slice together with nr2 = a, ni2 = b (msolve through qslib) and
evaluates the 14 stage-10 rows at every solution.
usage (from the root of a scratch copy of the repository): t2_core10.py p h g s nr2 ni2
Last updated 2026-11-22 15:36 by the prior-art checker of M73 (Claude Opus 5.5)
"""
import sys, os, time
ROOT = os.getcwd()
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M46')); sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M40'))
sys.path.insert(0, ROOT)
import m46lib
import m40_point as mp
from flint import nmod_mpoly_ctx, Ordering

p = int(sys.argv[1]); h, g, s, a, b = [int(x) % p for x in sys.argv[2:7]]
t0 = time.time()
core = m46lib.load_core('stage10')
X = list(m46lib.X)                                  # s1v, s2v, nr2, nr3, ni2
C = nmod_mpoly_ctx.get(tuple(X), p, Ordering.degrevlex)
G = dict(zip(X, C.gens()))


def at(f):
    d = {}
    for e, v in f.items():
        c = sum(cc * pow(h, k[0], p) * pow(g, k[1], p) * pow(s, k[2], p) for k, cc in v.items()) % p
        if c:
            d[tuple(e)] = (d.get(tuple(e), 0) + c) % p
    return C.from_dict({k: v for k, v in d.items() if v})


F = [at(f) for f in core]
polys = F[:5] + [G['nr2'] - a, G['ni2'] - b]
st, orbits = mp.solve_points(polys, X, p, os.path.join(os.environ.get('M73_TMP', '/tmp'), 'm73t2_%d.ms' % os.getpid()),
                             threads=1)
print('CORE10 at (%d,%d,%d) mod %d with nr2 = %d, ni2 = %d: %s, %d point(s) (%.1fs)'
      % (h, g, s, p, a, b, st, sum(o.deg for o in orbits), time.time() - t0))
for ob in orbits:
    K = ob.K
    vals = {n: ob.coords[n] for n in X}
    print('  orbit degree %d, mult %d: %s' % (ob.deg, ob.mult, {n: str(vals[n]) for n in X}))
    out = []
    for j in range(5, 19):
        out.append((j, mp.eval_poly(F[j], X, vals, K, {})))
    print('    core[5..18] at the point: ' + ', '.join('%d: %s' % (j, '0' if v.is_zero() else str(v)) for j, v in out))
    print('    zero pattern (rows 5..18): ' + ''.join('Z' if v.is_zero() else '.' for j, v in out))
print('done (%.1fs)' % (time.time() - t0))
