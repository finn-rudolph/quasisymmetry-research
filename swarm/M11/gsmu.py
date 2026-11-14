"""Theta~ (closed-form accident scalar, theta.py) on general axisymmetric equilibria (L3's GS jets), mod p (M11).
(1) M6's seed-11 jet: Theta~ as a function of g_2 (affine?), its root vs M6's exact accident t* = 56229855.
(2) rank of M8's A_8 (= P1's M_6) at the root and at a random g_2.
(3) d Theta~ / d f_3 and d Theta~ / d g_2 (the free third-order Cauchy data) at the root.
usage: gsmu.py [seed]
"""
import sys, os
sys.path.insert(0, 'swarm/M8')
sys.path.insert(0, 'swarm/L3')
sys.path.insert(0, 'swarm/P1')
import numpy as np
from gs_seed import gs_phi, q as q3
from serp import Ser, P as P1P
from zj import build, Layout, rank, split_strain, P, inv_mod, S3
from seeds import axi
from theta import jets_from_arrays, theta, shear
assert P == P1P

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 11
rng = np.random.default_rng(seed)
r = lambda: int(rng.integers(1, P))
par = [r(), r(), [r() for _ in range(8)], [r() for _ in range(8)], [r() for _ in range(6)], [r() for _ in range(6)], r()]
L, n = 8, 10


def field(pp):
    R0, Z0, fco, gco, pco, qco, f0 = pp
    Phi = gs_phi(n, R0, fco, gco, pco, qco)
    I = Ser.const(0, n)
    for k in reversed(range(len(qco))):
        I = I * Phi + Ser.const(q3(qco[k]) * inv_mod(k + 1) % P, n)
    I = I * Phi
    f0q = q3(f0)
    F = (Ser.const(f0q * f0q % P, n) + I * 2).sqrt(f0q)
    return axi(L - 1, R0, Z0, Phi.a % P, F.a % P)


def th(pp):
    B = field(pp)
    B0, D1, D2 = jets_from_arrays([b.a for b in B], P)
    return theta(B0, D1, D2, P), B, (B0, D1, D2)


def with_(pp, slot, idx, v):
    q = [list(x) if isinstance(x, list) else x for x in pp]
    q[slot][idx] = int(v) % P
    return q


def main():
    vals = [th(with_(par, 3, 2, t))[0] for t in (0, 1, 2)]
    aff = (vals[2] - 2 * vals[1] + vals[0]) % P == 0
    c1 = (vals[1] - vals[0]) % P
    root = (-vals[0]) * inv_mod(c1) % P if c1 else None
    print('seed %d: Theta~ affine in g_2: %s; d/dg_2 = %d; root g_2* = %s (M6 seed 11: 56229855)' % (seed, aff, c1, root),
          flush=True)
    tf = [th(with_(with_(par, 3, 2, root), 2, 2, t))[0] for t in (0, 1)]
    print('d Theta~/d f_3 at the root: %d' % ((tf[1] - tf[0]) % P), flush=True)
    lay = Layout(L)
    for lab, g2 in (('root', root), ('random', (root + 12345) % P)):
        t_, B, (B0, D1, D2) = th(with_(par, 3, 2, g2))
        M, _ = build([b.a for b in B], L, lay)
        A2, _, _ = split_strain(M, lay, [int(v) for v in B0])
        sg = shear(B0, D1, P, inv_mod)
        print('  %-6s g_2=%d: Theta~=%d, shear=%s, rank A_8 %d, rank A_8\'\' %d'
              % (lab, g2, t_, sg.flatten().tolist(), rank(M), rank(A2)), flush=True)


if __name__ == "__main__":
    main()
