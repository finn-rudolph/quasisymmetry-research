"""X78 brief writer, first test (part 2): does level 6 add a pointwise condition beyond new first integrals?

Along a level-6 solution the quartic n = (n_FFFF, ..., n_GGGG) of log w is constant. The three mixed level-6 W rows
(L6_W13, L6_W22, L6_W31 of res_L6.json, from export_L6.py) are affine in n, with coefficients
binom(4,k) K^(4-k) Kb^k n(A^(4-k), B^k) up to normalisation (fibers.md notation A = (1,a), B = (1,b)). With n frozen,
the rows and their first arclength derivatives give six affine equations in the five components of n. The derivative
of the middle row involves only mixed components, D n(A,A,B,B) = 2 alpha (n(A,B,B,B) - n(A,A,B,B))
+ 2 eta (n(A,A,B,B) - n(A,A,A,B)), so the six equations have coefficient rank at most 5 and carry one consistency
condition Psi = 0 free of n. This script measures, at random complex points of the chart (barred variables
independent, all coordinates and the seven lower constants random mod p), the coefficient rank and the augmented rank
of these six equations, with all upper constants frozen at their recovered values (h_FFF = Xi_4(x); m, h_FFFF = M(x),
L(x) by X73's recipe: m from the two mixed level-5 W rows and their frozen first derivatives, h_FFFF from H22).
Augmented rank 6 at a point means Psi(x) != 0 there.

Controls: X73's pointwise consistency of the seven level-5 rows with (Xi_4, M, L) at x (all seven vanish at s = 0);
the level-6 W rows contain no h_FFFFF.
Usage: swarm/sw run X78 swarm/X78/brief/level6_consistency.py [npoints] [seed] [prime = 1 mod 4]
"""
import json
import random
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / 'swarm' / 'X73' / 'brief'))
import rank_test as rt

RES6 = json.loads((HERE.parent / 'scratch' / 'res_L6.json').read_text())   # from export_L6.py
NEW6N = ['nFFFF', 'nFFFG', 'nFFGG', 'nFGGG', 'nGGGG']


def const_series(v, T):
    a = np.zeros((T + 1, rt.DIM), dtype=np.int64)
    a[0, 0] = v % rt.p
    return a


def point(rng, N=12, T=1):
    x0 = [rng.randrange(1, rt.p) for _ in range(rt.NV)]
    consts = {c: rng.randrange(rt.p) for c in rt.CONSTS4}
    Y = rt.orbit(x0, consts, N)
    env0 = {v: rt.trunc(Y[v], 0) for v in rt.STATE}
    env0['u0'] = rt.sinv(env0['K0'], 0)
    env0['ub0'] = rt.sinv(env0['Kb0'], 0)
    env0['q0'] = rt.sinv(env0['Q0'], 0)
    env0['qb0'] = rt.sinv(env0['Qb0'], 0)
    xi = int(rt.peval(rt.parse(rt.DATA['Xi'], consts), env0, 0, {})[0][0])
    env = {'K0': rt.trunc(Y['K0'], T), 'Kb0': rt.trunc(Y['Kb0'], T), 'g0': rt.trunc(Y['g0'], T),
           'gb0': rt.trunc(Y['gb0'], T)}
    env['u0'] = rt.sinv(env['K0'], T)
    env['ub0'] = rt.sinv(env['Kb0'], T)
    for j in range(10):
        env['Q%d' % j] = rt.deriv_series(Y['Q0'], j, T)
        env['Qb%d' % j] = rt.deriv_series(Y['Qb0'], j, T)
    sc = dict(consts, hFFF=xi)
    cache = {}
    # level-5 constants at x, X73's recipe (value parts only)
    R5 = {}
    for k in ('L5_W12', 'L5_W21', 'L5_H04', 'L5_H13', 'L5_H22', 'L5_H31', 'L5_H40'):
        parts = rt.split_linear(rt.parse(rt.RES[k], sc), rt.NEW)
        R5[k] = {u: rt.peval(parts[u], env, T, cache) for u in parts}
    wrows = [('L5_W12', 0), ('L5_W21', 0), ('L5_W12', 1), ('L5_W21', 1)]
    A0 = [[int(R5[k][u][o, 0]) for u in rt.NEW_W] for k, o in wrows]
    b0 = [(-int(R5[k][None][o, 0])) % rt.p for k, o in wrows]
    assert rt.rank_mod(A0) == 4
    m = rt.solve_mod(A0, b0)
    H = R5['L5_H22']
    acc = (int(H[None][0, 0]) + sum(int(H[u][0, 0]) * m[c] for c, u in enumerate(rt.NEW_W))) % rt.p
    hffff = (-acc * pow(int(H['hFFFF'][0, 0]), -1, rt.p)) % rt.p
    up = dict(zip(rt.NEW_W, m), hFFFF=hffff)
    # control: all seven level-5 rows vanish at s = 0 with these values
    ctrl = []
    for k, parts in R5.items():
        val = (int(parts[None][0, 0]) + sum(int(parts[u][0, 0]) * up[u] for u in rt.NEW)) % rt.p
        ctrl.append(val)
    # level 6: the three mixed W rows with all upper constants frozen, n unknown
    sc6 = dict(sc, **up)
    rows = []
    for k in ('L6_W13', 'L6_W22', 'L6_W31'):
        poly = rt.parse(RES6[k], sc6)
        assert not any(v == 'hFFFFF' for _, mono in poly for v, _ in mono), 'hFFFFF in a W row'
        parts = rt.split_linear(poly, NEW6N)
        ser = {u: rt.peval(parts[u], env, T, cache) for u in parts}
        for o in range(T + 1):
            rows.append([int(ser[u][o, 0]) for u in NEW6N] + [int(ser[None][o, 0])])
    und = [rows[0], rows[2], rows[4]]
    return dict(ctrl=ctrl, rank_und=(rt.rank_mod([r[:-1] for r in und]), rt.rank_mod(und)),
                rank_all=(rt.rank_mod([r[:-1] for r in rows]), rt.rank_mod(rows)))


def main():
    npts = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 78
    if len(sys.argv) > 3:
        rt.set_prime(int(sys.argv[3]))
    rng = random.Random(seed)
    print('p =', rt.p, 'seed =', seed, flush=True)
    for i in range(npts):
        t0 = time.time()
        r = point(rng)
        print('point %d: level-5 rows at x with (Xi_4, M, L): %s (all zero = X73 pointwise consistency); '
              'level-6 mixed W rows: undifferentiated (coefficient rank, augmented rank) = %s; with first derivatives '
              '= %s (%.1fs)' % (i, 'all zero' if not any(r['ctrl']) else r['ctrl'], r['rank_und'], r['rank_all'],
                                time.time() - t0), flush=True)


if __name__ == '__main__':
    main()
