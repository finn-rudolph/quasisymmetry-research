"""Referee of M73: at the two triple-hit points whose CORE10 stage-9 fibre has a double F_p-rational point
((29, 33, 50) mod 71, tripB; (45, 52, 8) mod 107, tripA; ref_mismatch.txt), is the triple jet that double point?
CORE10's stage-9 core core[0..4] with nr2, ni2 fixed at the triple jet's values (from t3_triples.txt) gives the jet P;
P is a simple (reduced) point of the stage-9 fibre iff the 5 x 5 Jacobian of core[0..4] at P has rank 5 (flint).
Control: the E_T jet (23, 26, 11) mod 43 (reduced fibre: rank 5 expected).
usage (from the root of a scratch copy): ref_double_point.py p h g s nr2 ni2 [...]
Last updated 2026-11-22 16:14 by the referee of M73 (Claude Opus 5.5)"""
import sys, os
ROOT = os.getcwd()
for d in ('M46', 'M40'):
    sys.path.insert(0, os.path.join(ROOT, 'swarm', d))
sys.path.insert(0, ROOT)
import m46lib
import m40_point as mp
from flint import nmod_mpoly_ctx, nmod_mat, Ordering

TMP = os.environ.get('M73_TMP', '/tmp')
core = m46lib.load_core('stage10')
X = list(m46lib.X)
a = sys.argv[1:]
for k in range(0, len(a), 6):
    p, h, g, s, n2, i2 = [int(x) for x in a[k:k + 6]]
    h, g, s = h % p, g % p, s % p
    C = nmod_mpoly_ctx.get(tuple(X), p, Ordering.degrevlex)
    G = dict(zip(X, C.gens()))

    def at(f):
        d = {}
        for e, v in f.items():
            c = sum(cc * pow(h, kk[0], p) * pow(g, kk[1], p) * pow(s, kk[2], p) for kk, cc in v.items()) % p
            if c:
                d[tuple(e)] = c
        return C.from_dict(d)
    F = [at(core[j]) for j in range(5)]
    st, obs = mp.solve_points(F + [G['nr2'] - n2, G['ni2'] - i2], X, p, os.path.join(TMP, 'refdp_%d.ms' % os.getpid()),
                              threads=1)
    ob = [o for o in obs if o.deg == 1][0]
    P = ob.coords
    pt = {x: int(str(P[x])) % p for x in X}
    J = [[int(str(mp.eval_poly(f.derivative(i), X, P, ob.K))) for i, x in enumerate(X)] for f in F]
    rk = nmod_mat(5, 5, [c % p for row in J for c in row], p).rank()
    print('(%d,%d,%d) mod %d: CORE10 jet with nr2 = %d, ni2 = %d: %s (%s); Jacobian of core[0..4] there: rank %d of 5 '
          '(%s)' % (h, g, s, p, n2, i2, pt, st, rk, 'simple point' if rk == 5 else 'NOT a simple point of the fibre'),
          flush=True)
