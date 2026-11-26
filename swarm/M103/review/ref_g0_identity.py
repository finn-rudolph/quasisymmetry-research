"""Referee of M103 (short referee of the prior-art check): the Cramer rule on the wall g = 0 at F_p-rational (AX0)
stage-9 jets, with the referee's own code (from the M96 referee's swarm/M96/review/ref_identity.py; no m96lib, no
g0_cramer.py): M40's engine through M63's m63lib (Model, Slice.point/system, m40_point.odd_matrix_at) supplies M(y)
and the stage-10 system Phi_6 = A z + b. The same jet engine as the prior check's T2: a check of its code and claims,
not a second engine (the second engine is ref_g0_cge2.py / ref_g0_dM.py, over Q, for the proof's inputs).

The slice (h, 0, s): M40's stage-9 model, reduce_even, guard kappa_6 != 0 (kappa_6 = -120 (3 e3_0 - e3_2 + 2 (h - s)
e3_3 + h^2 (h - s)), 68342c39), msolve. At every rational orbit:
  - rank C, left kernel K (flint nmod_mat); (RC): M x = R b solved, (x_P, x_u11) = v = (w, -w), w = q + 4hs (rank M =
    28), or (x_P, x_u11) - v in Pi (rank M < 28);
  - Lemma 2 (iii): kappa_500 = kappa_320 = kappa_140 = 0, kappa_311 = kappa_131, kappa^T M the same at two random
    points of the free family (which contains e7_1 at g = 0);
  - the rule: w (kappa.c_P - kappa.c_u) = 5 k104 F1 + 4 k113 F2 + 3 k122 F3 + 2 k311 F4; kappa_302 = 3 k122 - 8 (h+2s)
    k311; kappa^T R A = 0 on all columns of A (6 free + 7 level-9);
  - w = -2 e3_3; rank S, rank L; S (1, -1)^T != 0 (not in P); on V (w = 0): L F = 0 with F != 0;
  - left kernel of A: dimension, l1..l4 in it.
usage (repository root): swarm/sw run M103 swarm/M103/review/ref_g0_identity.py p h:s [h:s ...]
Written 2026-11-26 by the short referee of M103 (Claude Opus 5.5).
"""
import sys, os, time, random
from fractions import Fraction
sys.path.insert(0, os.path.join(os.getcwd(), 'swarm', 'M63'))
import m63lib as L  # noqa: E402
from m63lib import mp, m40_red  # noqa: E402
from flint import nmod_mat  # noqa: E402

p = int(sys.argv[1])
pts = [tuple(int(t) for t in a.split(':')) for a in sys.argv[2:]]
t0 = time.time()
rnd = random.Random(20261126103)
M9, M10 = L.Model(p, 9, verbose=False), L.Model(p, 10, verbose=False)


class WallSlice(L.Slice):
    def __init__(self, h, s):
        self.p = p
        self.hgs = (Fraction(h), Fraction(0), Fraction(s))
        self.M9, self.M10 = M9, M10
        self.B = M9.build(Fraction(h), Fraction(0), Fraction(s), verbose=False, extra_vars=['zz'])
        self.B10 = M10.build(Fraction(h), Fraction(0), Fraction(s), verbose=False)
        assert M10.validate(self.B10, verbose=False)
        self.Rd = m40_red.reduce_even(self.B, verbose=False)
        gens, esub = self.B['gens'], self.Rd['esub']
        self.q = 2 * m40_red.compose(self.B['extras']['u2_200'], esub)
        e = {n: m40_red.compose(gens[n], esub) for n in ('e3_0', 'e3_2', 'e3_3')}
        k6 = -120 * (3 * e['e3_0'] - e['e3_2'] + 2 * (h - s) * e['e3_3'] + h * h * (h - s))
        self.e33 = e['e3_3']
        path = os.path.join(L.WORK, 'refg0_%d.ms' % os.getpid())
        self.status, self.orbits = mp.solve_points(list(self.Rd['inv']) + [gens['zz'] * k6 - 1],
                                                   self.Rd['ev'] + ['zz'], p, path)
        for f in os.listdir(L.WORK):
            if f.startswith('refg0_%d.' % os.getpid()):
                os.remove(os.path.join(L.WORK, f))
        self.free = list(self.Rd['free'])
        self.e9 = [n for n in M10.enames if n.startswith('e9_')]
        self.names9 = [n for n in self.B['names'] if n.startswith('e')]
        self.names10 = self.B10['names']
        self.eqs10 = [(tuple(int(t) for t in mon), f) for stg, mon, f in self.B10['inv'] if stg == 10]
        self.mons10 = [m for m, f in self.eqs10]


def I(x):
    return int(str(x)) % p


def rank(rows):
    return nmod_mat(rows, p).rank() if rows and rows[0] else 0


def left_kernel(Mrows):
    T = nmod_mat([list(r) for r in zip(*Mrows)], p)
    X, nullity = T.nullspace()
    return [[int(X[i, j]) for i in range(X.nrows())] for j in range(nullity)]


def solve(Mrows, rhs):
    n = len(Mrows[0])
    R, rk = nmod_mat([list(r) + [c] for r, c in zip(Mrows, rhs)], p).rref()
    x = [0] * n
    for i in range(rk):
        j = next(j for j in range(n + 1) if int(R[i, j]) != 0)
        if j == n:
            return None
        x[j] = int(R[i, n])
    return x


sgn = lambda t: (t + p // 2) % p - p // 2                              # noqa: E731
fail = 0
for (h, s) in pts:
    sl = WallSlice(h, s)
    hh, ss = h % p, s % p
    row10 = {m: i for i, m in enumerate(sl.mons10)}
    nrat = 0
    for ob in sl.orbits:
        if ob.deg != 1 or ob.coords is None:
            continue
        nrat += 1
        K = ob.K
        sy = sl.system(ob)
        v0 = sy['v0']
        nf = len(sl.free)
        A = [[I(sy['Af'][i][j]) for j in range(nf)] + [I(sy['A9'][i][j]) for j in range(7)] for i in range(12)]
        b = [I(t) for t in sy['b']]
        ph = lambda m: b[row10[m]]                                    # noqa: E731
        hs2 = (hh + 2 * ss) % p
        F = [ph((1, 0, 5)), ph((1, 1, 4)), (3 * ph((3, 0, 3)) + ph((1, 2, 3))) % p,
             (ph((3, 1, 2)) + ph((1, 3, 2)) - 12 * hs2 * ph((3, 0, 3))) % p]
        vals = {**v0, 'zz': K(0)}
        q = I(mp.eval_poly(sl.q, sl.B['names'], vals, K))
        e33 = I(mp.eval_poly(sl.e33, sl.B['names'], vals, K))
        w = (q + 4 * hh * ss) % p
        v = [w, (-w) % p]
        labels, cols, mat = mp.odd_matrix_at(sl.B, sl.M9, vals, K)
        Mi = [[I(t) for t in r] for r in mat]
        iP, iu = cols.index('Pp'), cols.index('q11')
        kc = [j for j in range(len(cols)) if j not in (iP, iu)]
        C = [[r[j] for j in kc] for r in Mi]
        rC, rM = rank(C), rank(Mi)
        Kc = left_kernel(C)
        lab = {(st, tuple(int(t) for t in mon)): i for i, (st, mon) in enumerate(labels)}
        r9 = lambda a, bb, c: lab[(9, (a, bb, c))]                     # noqa: E731
        Rb = [0] * len(labels)
        Rcols = [[0] * len(A[0]) for _ in labels]
        for (st, mon), i in lab.items():
            if st == 9 and (mon[0], mon[1], mon[2] + 1) in row10:
                m10 = (mon[0], mon[1], mon[2] + 1)
                Rb[i] = (mon[2] + 1) * ph(m10) % p
                Rcols[i] = [(mon[2] + 1) * A[row10[m10]][j] % p for j in range(len(A[0]))]
        xs = solve(Mi, Rb)
        if xs is None:
            rc_ok = False
        else:
            dx = [(xs[iP] - v[0]) % p, (xs[iu] - v[1]) % p]
            rc_ok = dx == [0, 0] if rM == 28 else solve(C, [(-(dx[0] * r[iP] + dx[1] * r[iu])) % p for r in Mi]) is not None
        l2_ok = all(k[r9(5, 0, 0)] == 0 and k[r9(3, 2, 0)] == 0 and k[r9(1, 4, 0)] == 0
                    and k[r9(3, 1, 1)] == k[r9(1, 3, 1)] for k in Kc)
        kM = [[sum(k[i] * Mi[i][j] for i in range(len(k))) % p for j in range(len(cols))] for k in Kc]
        for trial in range(2):
            fv = {n: rnd.randrange(1, p) for n in sl.free}
            _, _, mat2 = mp.odd_matrix_at(sl.B, sl.M9, {**sl.point(ob, fv), 'zz': K(0)}, K)
            M2 = [[I(t) for t in r] for r in mat2]
            l2_ok &= [[sum(k[i] * M2[i][j] for i in range(len(k))) % p for j in range(len(cols))] for k in Kc] == kM
        l2_ok &= all(kM[t][j] == 0 for t in range(len(Kc)) for j in kc)
        th_ok = True
        S, Lm = [], []
        for t, k in enumerate(Kc):
            kP, ku = kM[t][iP], kM[t][iu]
            Lrow = [5 * k[r9(1, 0, 4)] % p, 4 * k[r9(1, 1, 3)] % p, 3 * k[r9(1, 2, 2)] % p, 2 * k[r9(3, 1, 1)] % p]
            th_ok &= (w * (kP - ku) - sum(a * f for a, f in zip(Lrow, F))) % p == 0
            th_ok &= (k[r9(3, 0, 2)] - 3 * k[r9(1, 2, 2)] + 8 * hs2 * k[r9(3, 1, 1)]) % p == 0
            th_ok &= all(sum(k[i] * Rcols[i][j] for i in range(len(k))) % p == 0 for j in range(len(A[0])))
            S.append([kP, ku]); Lm.append(Lrow)
        rS, rL = rank(S), rank(Lm)
        S1 = [(r[0] - r[1]) % p for r in S]
        LF = [sum(a * f for a, f in zip(r, F)) % p for r in Lm]
        LKA = left_kernel(A)
        lvec = {}
        for nm, coef in (('l1', {(1, 0, 5): 1}), ('l2', {(1, 1, 4): 1}), ('l3', {(3, 0, 3): 3, (1, 2, 3): 1}),
                         ('l4', {(3, 1, 2): 1, (1, 3, 2): 1, (3, 0, 3): -12 * hs2})):
            vv = [0] * 12
            for m, co in coef.items():
                vv[row10[m]] = co % p
            lvec[nm] = vv
        l14_in = all(rank(LKA + [lvec[nm]]) == len(LKA) for nm in lvec) if LKA else False
        onV = w == 0
        ok = (rC == 26 and len(Kc) == 2 and rc_ok and l2_ok and th_ok and w == (-2 * e33) % p and l14_in
              and (not onV or (LF == [0, 0] and any(F))))
        fail += not ok
        print('(%d,0,%d) p=%d: free %s; rank C %d, rank M %d, dim K %d; (RC): %s; Lemma 2 (iii) + 2 family points: %s; '
              'rule + kappa_302 + kappa^T R A = 0: %s; w = %d (= -2 e3_3: %s)%s; rank S %d, rank L %d; S(1,-1) = %s; '
              'L F = %s; F1..F4 = %s; left kernel of A: dim %d, l1..l4 in it: %s  [%s] (%.0fs)'
              % (h, s, p, sl.free, rC, rM, len(Kc), rc_ok, l2_ok, th_ok, sgn(w), w == (-2 * e33) % p,
                 ' ON V' if onV else '', rS, rL, [sgn(t) for t in S1], [sgn(t) for t in LF], [sgn(f) for f in F],
                 len(LKA), l14_in, 'ok' if ok else 'FAIL', time.time() - t0), flush=True)
    if nrat == 0:
        print('(%d,0,%d) p=%d: no rational orbit (%s, %d orbits)' % (h, s, p, sl.status, len(sl.orbits)), flush=True)
        fail += 1
print('FAILURES: %d  (%.0fs)' % (fail, time.time() - t0))
sys.exit(3 if fail else 0)
