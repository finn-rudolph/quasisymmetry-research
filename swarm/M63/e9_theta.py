"""M63 e9: check of H2 (NOTES.md) inside M40's engine: the 9 z-type even stage-10 conditions are the 9 stage-9 rows
of the linearised odd system M(y) applied to the re-centring vector xi(y).
Test that needs no formula for xi: at an invariant stage-9 jet y with rank M = 28 solve
        M(y) x = (0 on the rows of stages <= 8;  c [Phi_6]_(x^a y^b z^c) on the stage-9 row x^a y^b z^(c-1)),
with Phi_6 evaluated at y, at random values of the free coordinates and of the level-9 coordinates.  If H2 holds,
x = xi(y) modulo ker M, and its second-jet part must be M40's velocity (Lemma 1):
        (x_P, x_u11) = v(y) = (q + 4hs, -q + (g - 4h)s).
usage: swarm/sw run M63 swarm/M63/e9_theta.py p h g s [max orbit degree]
Last updated 2026-11-21 by M63 (Claude Fable 5.2)
"""
import sys, time, random
import m63lib as L
from m63lib import mp, modp

p = int(sys.argv[1])
h, g, s = sys.argv[2:5]
maxdeg = int(sys.argv[5]) if len(sys.argv) > 5 else 100
t0 = time.time()
sl = L.Slice(p, h, g, s)
hh, gg, ss = [modp(a, p) for a in sl.hgs]
mons = sl.mons10
row10 = {m: i for i, m in enumerate(mons)}
rnd = random.Random(3)
names9 = sl.B['names']
allok = True
for ob in sorted(sl.orbits, key=lambda o: o.deg):
    if ob.deg > maxdeg:
        continue
    K = ob.K
    for rep in range(2):
        fv = {n: rnd.randrange(1, p) for n in sl.free}
        ev = {n: rnd.randrange(1, p) for n in sl.e9}
        v9 = sl.point(ob, fv)
        Phi = sl.F10(ob, v9, ev)
        labels, cols, mat = mp.odd_matrix_at(sl.B, sl.M9, {**v9, 'zz': K(0)}, K)
        rhs = []
        for st, mon in labels:
            mon = tuple(int(a) for a in mon)
            if st == 9:
                m10 = (mon[0], mon[1], mon[2] + 1)
                rhs.append(K(mon[2] + 1) * Phi[row10[m10]])
            else:
                rhs.append(K(0))
        rkM = mp.rank_K(mat, K)
        Rr, piv = mp.rref_K([r_ + [b_] for r_, b_ in zip(mat, rhs)], K)
        nc = len(cols)
        consistent = nc not in piv
        x = [K(0)] * nc
        for i, c in enumerate(piv):
            if c < nc:
                x[c] = Rr[i][nc]
        q = mp.eval_poly(sl.q, names9, {**v9, 'zz': K(0)}, K)
        vP = q + K(4 * hh * ss)
        vu = K((gg - 4 * hh) * ss) - q
        okP = (x[cols.index('Pp')] - vP).is_zero()
        oku = (x[cols.index('q11')] - vu).is_zero()
        n9 = sum(1 for st, mon in labels if st == 9)
        allok &= consistent and okP and oku and rkM == 28
        print('orbit deg %3d, random fibre point %d: M is %d x %d (stage-9 rows %d), rank %d; system consistent %s; '
              'x_P = q + 4hs: %s; x_u11 = -q + (g-4h)s: %s (%.1fs)'
              % (ob.deg, rep, len(mat), nc, n9, rkM, consistent, okP, oku, time.time() - t0), flush=True)
print('H2 CHECK PASSED at all tested jets' if allok else 'H2 CHECK: some test failed')
