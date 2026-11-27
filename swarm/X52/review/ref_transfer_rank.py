"""Referee of X52: check mechanism.md (2) and the rank formula rank L = dim coker C - dim coker C_8 at rational
invariant stage-9 jets of M40's engine (through M63's m63lib.Slice, as M96's referee did).

At every rational orbit (free coordinates 0) and at one random point of its free family:
  - the level-8 odd columns vanish on the rows of stages 4-8 (so C restricted to those rows is the stage-8 block C_8);
  - R (z-derivative of the stage-10 rows into the stage-9 rows) is onto the stage-9 row summand;
  - dim Q_9 = 28 - rank C, dim coker C_8 = 19 - rank C_8;
  - rank L (M96's 2 x 4 matrix (5 k_104, 4 k_113, 3 k_122, 2 k_311) over a basis of the left kernel K of C)
    = rank of K restricted to the stage-9 rows = dim Q_9 - dim coker C_8   (mechanism.md (2));
  - image of p_9 R = (stage-9 summand + im C)/im C has dimension dim Q_9 - dim coker C_8 (rank [C | E_9] - rank C).
usage (repository root): swarm/sw run X52 swarm/X52/review/ref_transfer_rank.py p h,g,s [h,g,s ...]
Written 2026-11-27 by the referee of X52 (Claude Opus 5.5).
"""
import sys, os, time, random
sys.path.insert(0, os.path.join(os.getcwd(), 'swarm', 'M63'))
import m63lib as L  # noqa: E402
from m63lib import mp  # noqa: E402
from flint import nmod_mat  # noqa: E402

p = int(sys.argv[1])
slices = [tuple(int(t) for t in a.split(',')) for a in sys.argv[2:]]
t0 = time.time()
rnd = random.Random(20261127)
fail = 0


def I(x):
    return int(str(x)) % p


def rank(rows):
    return nmod_mat(rows, p).rank() if rows and rows[0] else 0


def left_kernel(Mrows):
    T = nmod_mat([list(r) for r in zip(*Mrows)], p)
    X, nullity = T.nullspace()
    return [[int(X[i, j]) for i in range(X.nrows())] for j in range(nullity)]


def check(sl, vals, K, tag):
    global fail
    labels, cols, mat = mp.odd_matrix_at(sl.B, sl.M9, {**vals, 'zz': K(0)}, K)
    Mi = [[I(x) for x in r] for r in mat]
    iP, iu = cols.index('Pp'), cols.index('q11')
    kc = [j for j in range(len(cols)) if j not in (iP, iu)]
    C = [[r[j] for j in kc] for r in Mi]
    ccols = [cols[j] for j in kc]
    early = [i for i, (st, mon) in enumerate(labels) if st <= 8]
    late = [i for i, (st, mon) in enumerate(labels) if st == 9]
    lev8 = [j for j, n in enumerate(ccols) if n.startswith('o8_')]
    lev8_ok = all(C[i][j] == 0 for i in early for j in lev8)
    # R onto the stage-9 rows: every stage-9 odd monomial (a,b,c) is (c+1)^-1 d_z of x^a y^b z^(c+1), a stage-10 row
    row10 = set(sl.mons10)
    R_onto = all((mon[0], mon[1], mon[2] + 1) in row10 for (st, mon) in labels if st == 9)
    rC = rank(C)
    C8 = [C[i] for i in early]
    rC8 = rank(C8)
    dQ9, dco8 = len(labels) - rC, len(early) - rC8
    Kc = left_kernel(C)
    lab = {(st, tuple(int(t) for t in mon)): i for i, (st, mon) in enumerate(labels)}
    r9 = lambda a, bb, c: lab[(9, (a, bb, c))]                          # noqa: E731
    Lm = [[5 * k[r9(1, 0, 4)] % p, 4 * k[r9(1, 1, 3)] % p, 3 * k[r9(1, 2, 2)] % p, 2 * k[r9(3, 1, 1)] % p]
          for k in Kc]
    rL = rank(Lm) if Lm else 0
    K9 = [[k[i] for i in late] for k in Kc]
    rK9 = rank(K9) if K9 else 0
    # image of p_9 restricted to the stage-9 summand: rank [C | E_9] - rank C
    E9 = [[1 if i == late[t] else 0 for t in range(len(late))] for i in range(len(labels))]
    rimg = rank([C[i] + E9[i] for i in range(len(labels))]) - rC
    ok = lev8_ok and R_onto and rL == rK9 == rimg == dQ9 - dco8
    fail += not ok
    print('%s: rows %d (early %d, stage 9 %d), C cols %d (level 8: %d, zero on early rows: %s), R onto stage 9: %s; '
          'rank C %d, rank C_8 %d -> dim Q9 %d, dim coker C8 %d; rank L %d, rank K|9 %d, dim im p9R %d  [%s] (%.0fs)'
          % (tag, len(labels), len(early), len(late), len(ccols), len(lev8), lev8_ok, R_onto, rC, rC8, dQ9, dco8,
             rL, rK9, rimg, 'ok' if ok else 'FAIL', time.time() - t0), flush=True)


for (h, g, s) in slices:
    sl = L.Slice(p, str(h), str(g), str(s), verbose=False)
    nrat = 0
    for ob in sl.orbits:
        if ob.deg != 1 or ob.coords is None:
            continue
        nrat += 1
        K = ob.K
        sy = sl.system(ob)
        check(sl, sy['v0'], K, '(%d,%d,%d) p=%d orbit' % (h, g, s, p))
        fv = {n: rnd.randrange(1, p) for n in sl.free}
        check(sl, sl.point(ob, fv), K, '(%d,%d,%d) p=%d family point' % (h, g, s, p))
    if nrat == 0:
        print('(%d,%d,%d) p=%d: no rational orbit (%s)' % (h, g, s, p, sl.status), flush=True)
print('FAILURES: %d  (%.0fs)' % (fail, time.time() - t0))
sys.exit(3 if fail else 0)
