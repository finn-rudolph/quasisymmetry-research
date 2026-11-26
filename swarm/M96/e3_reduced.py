"""M96 e3: the dimensions behind the 4 x 4 form of stage 10 (result.md Sec. 4), at the orbits of one slice.

cols7 = the 26 columns of M of levels <= 7 (24 odd kernel coordinates, Pp, q11); rows8 = the 19 rows of stages <= 8;
rows9z = the six stage-9 rows with z (311, 131, 302, 122, 113, 104).
  X0' = kernel of M[rows8, cols7]                       (odd tangent vectors of stage 8, levels <= 7): expected dim 7
  M0  = M[rows9z, cols7] on X0'                          expected rank 6 off H, 5 on H; kernel 1 off H (the idle
                                                         level-7 direction), 2 on H
  pi(X0')                                                expected rank 2
  the stage-10 columns of the free directions on the rows c >= 2, moved to stage-9 rows by R: a 2-dimensional space
  V; expected: V lies in M0(X0' with pi = 0)             (the motions of the free family are odd vectors of stage 8
                                                         with zero 2-jet part)
  Mbar = M0 modulo V on X0' modulo (ker, preimage of V)  expected 4 x 4, rank 4 off H, 3 on H
usage (repository root): swarm/sw run M96 swarm/M96/e3_reduced.py p h g s [maxdeg]
Last updated 2026-11-26 09:30 by M96 (Claude Fable 5.2)
"""
import sys, os, time
sys.path.insert(0, os.path.join(os.getcwd(), 'swarm', 'M96'))
import m96lib as m  # noqa: E402
from m96lib import L, mp  # noqa: E402

p = int(sys.argv[1]); h, g, s = sys.argv[2:5]
maxdeg = int(sys.argv[5]) if len(sys.argv) > 5 else 600
t0 = time.time()
sl = L.Slice(p, h, g, s)
cx = m.Ctx(sl)
allok = True
for ob in sorted(sl.orbits, key=lambda o: o.deg):
    if ob.deg > maxdeg or ob.coords is None:
        continue
    K = ob.K
    J = cx.jet(ob)
    labels, cols, mat, idx = J['labels'], J['cols'], J['mat'], J['idx']
    c7 = [j for j, n in enumerate(cols) if not n.startswith('o8_')]
    r8 = [i for i, l in enumerate(labels) if l[0] <= 8]
    r9z = [idx[k] for k in ('311', '131', '302', '122', '113', '104')]
    iP, iu = c7.index(J['iP']), c7.index(J['iu'])
    X0, _ = mp.kernel_K([[mat[i][j] for j in c7] for i in r8], K)          # basis of X0' (vectors of length 26)
    img = [[m.dot([mat[i][j] for j in c7], x, K) for i in r9z] for x in X0]   # M0 on the basis: rows = images
    rk0 = mp.rank_K(img, K)
    rkpi = mp.rank_K([[x[iP], x[iu]] for x in X0], K)
    # X0' with pi = 0
    lk, _ = mp.kernel_K([list(r) for r in zip(*[[x[iP], x[iu]] for x in X0])], K)   # combinations with pi = 0
    img_pi0 = [[sum((c * v for c, v in zip(comb, colv)), K(0)) for colv in zip(*img)] for comb in lk]
    # V: the columns of the free directions on the rows c >= 2 of Phi_6, moved by R
    A = J['A']
    V = []
    for jf in range(len(sl.free)):
        vec = []
        for k in ('311', '131', '302', '122', '113', '104'):
            a_, b_, c_ = int(k[0]), int(k[1]), int(k[2])
            vec.append(K(c_ + 1) * A[cx.row10[(a_, b_, c_ + 1)]][jf])
        V.append(vec)
    rkV = mp.rank_K(V, K)
    V_in = mp.rank_K(img_pi0 + V, K) == mp.rank_K(img_pi0, K)
    rk_bar = mp.rank_K(img + V, K) - rkV                       # rank of M0 modulo V
    onH = J['rkS'] < 2
    exp0, expbar = (5, 3) if onH else (6, 4)
    ok = (len(X0) == 7 and rk0 == exp0 and rkpi == 2 and rkV == 2 and V_in and rk_bar == expbar)
    allok &= ok
    print('orbit deg %3d%s: dim X0\' = %d; rank M0 = %d (kernel %d); rank pi = %d; dim V = %d, V inside '
          'M0(X0\' with pi = 0): %s; rank of M0 modulo V = %d  => %s'
          % (ob.deg, ' (on H)' if onH else '', len(X0), rk0, len(X0) - rk0, rkpi, rkV, V_in, rk_bar,
             'as expected' if ok else 'NOT as expected'), flush=True)
print('ALL AS EXPECTED' if allok else 'SOMETHING DIFFERS')
print('done (%.1fs)' % (time.time() - t0))
sys.exit(0 if allok else 3)
