"""M96 e1: does the solution operator Theta_y = pi o M(y)^-1 (28 right-hand sides -> (x_P, x_u11)) depend on the point
of the 5-dimensional free family (K45) through an invariant stage-9 jet?  And where does M itself change?

At each Galois orbit (degree <= maxdeg) of the slice (h, g, s) mod p with rank M = 28:
  * Theta at the base point (free coordinates 0), at unit steps of each free coordinate, and at a random fibre point;
  * the support (rows, columns) of M(base + e_free) - M(base) for each free coordinate;
  * the rows of Theta that change, per free coordinate.
usage (repository root): swarm/sw run M96 swarm/M96/e1_fibre.py p h g s [max orbit degree]
Last updated 2026-11-26 08:55 by M96 (Claude Fable 5.2)
"""
import sys, os, time, random
ROOT = os.getcwd()
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M63'))
import m63lib as L  # noqa: E402
from m63lib import mp  # noqa: E402

p = int(sys.argv[1])
h, g, s = sys.argv[2:5]
maxdeg = int(sys.argv[5]) if len(sys.argv) > 5 else 8
t0 = time.time()
sl = L.Slice(p, h, g, s)
rnd = random.Random(5)


def lab(l):
    return '%d:%s' % (l[0], ''.join(str(int(t)) for t in l[1]))


def theta_at(ob, fv):
    K = ob.K
    v0 = sl.point(ob, fv)
    labels, cols, mat = mp.odd_matrix_at(sl.B, sl.M9, {**v0, 'zz': K(0)}, K)
    nc = len(cols)
    nr = len(mat)
    iP, iu = cols.index('Pp'), cols.index('q11')
    rk = mp.rank_K(mat, K)
    if rk < nr:
        return labels, cols, mat, None
    aug = [list(mat[i]) + [K(1) if i == k else K(0) for k in range(nr)] for i in range(nr)]
    Rr, piv = mp.rref_K(aug, K, ncols=nc)
    Th = []
    for j in range(nr):
        x = [K(0)] * nc
        for i, c in enumerate(piv):
            x[c] = Rr[i][nc + j]
        Th.append((x[iP], x[iu]))
    return labels, cols, mat, Th


for ob in sorted(sl.orbits, key=lambda o: o.deg):
    if ob.deg > maxdeg:
        continue
    K = ob.K
    labels, cols, M0, Th0 = theta_at(ob, {})
    if Th0 is None:
        print('orbit deg %d: rank M < 28, skipped' % ob.deg)
        continue
    print('orbit deg %d:' % ob.deg)
    zero_rows = [lab(labels[k]) for k in range(len(labels)) if Th0[k][0].is_zero() and Th0[k][1].is_zero()]
    print('   rows k with Theta e_k = 0 at the base point: %s' % ', '.join(zero_rows))
    eq = [(lab(labels[k]), lab(labels[l])) for k in range(len(labels)) for l in range(k + 1, len(labels))
          if not Th0[k][0].is_zero() and (Th0[k][0] - Th0[l][0]).is_zero() and (Th0[k][1] - Th0[l][1]).is_zero()]
    print('   pairs of rows with equal non-zero Theta: %s' % eq)
    for n in sl.free:
        labels, cols, M1, Th1 = theta_at(ob, {n: 1})
        dr = sorted({lab(labels[i]) for i in range(len(M0)) for j in range(len(cols)) if not (M1[i][j] - M0[i][j]).is_zero()})
        dc = sorted({cols[j] for i in range(len(M0)) for j in range(len(cols)) if not (M1[i][j] - M0[i][j]).is_zero()})
        ch = [lab(labels[k]) for k in range(len(labels))
              if not ((Th1[k][0] - Th0[k][0]).is_zero() and (Th1[k][1] - Th0[k][1]).is_zero())]
        chs = [lab(labels[k]) for k in range(len(labels))
               if not (Th1[k][0] + Th1[k][1] - Th0[k][0] - Th0[k][1]).is_zero()]
        print('   free %s: M changes in rows %s, columns %s; Theta changes on rows %s; (1,1).Theta changes on rows %s'
              % (n, dr, dc, ch, chs))
    fv = {n: rnd.randrange(1, p) for n in sl.free}
    labels, cols, M1, Th1 = theta_at(ob, fv)
    ch = [lab(labels[k]) for k in range(len(labels))
          if not ((Th1[k][0] - Th0[k][0]).is_zero() and (Th1[k][1] - Th0[k][1]).is_zero())]
    print('   random fibre point: Theta changes on rows %s' % ch, flush=True)
print('done (%.1fs)' % (time.time() - t0))
