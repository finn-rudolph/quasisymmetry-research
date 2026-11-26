"""Referee of M101: the Cramer rule at s = 0 at the F_p-rational invariant stage-9 jets of slices (h, g, 0), with the
M96 referee's own code (swarm/M96/review/ref_identity.py, copied; no m96lib, no M101 script): M40's engine through
M63's m63lib.Slice (chart A, q != 0) supplies M(y) and Phi_6 = A z + b; the linear algebra, F1..F4, (RC) and the
tests are the referee's. Same jet engine as M101's T2 (a check of the code and the claims, not a second engine for
the jets; the second engine for the span facts is ref_s0_span.py).

Added for s = 0 (M101 PRIOR_ART item 2): kappa_311 = kappa_131 = 0 and kappa_302 = 3 kappa_122 for every kappa in
K(y); the reduced form q (kappa.c_P - kappa.c_u) = 5 k_104 F1 + 4 k_113 F2 + 3 k_122 F3; G0 = e3_1 - 3 e3_2 + 20 h e3_3
(= Omega_0 / (-13440 h)) non-zero. Everything of ref_identity.py is kept: (RC) solved, Lemma 2 (iii) at two random
family points (free set at s = 0 contains e7_0), M96's (CR) with F4 (it must hold at s = 0 with kappa_311 = 0),
kappa^T R A = 0.
usage (repository root): swarm/sw run M101 swarm/M101/review/ref_s0_identity.py p h,g,0 [h,g,0 ...]
Written 2026-11-26 by the referee of M101 (Claude Opus 5.5), from the M96 referee's ref_identity.py.
"""
import sys, os, time, random
sys.path.insert(0, os.path.join(os.getcwd(), 'swarm', 'M63'))
import m63lib as L  # noqa: E402
from m63lib import mp, modp  # noqa: E402
from flint import nmod_mat  # noqa: E402

p = int(sys.argv[1])
slices = [tuple(int(t) for t in a.split(',')) for a in sys.argv[2:]]
t0 = time.time()
rnd = random.Random(20261126)
fail = 0


def I(x):
    return int(str(x)) % p


def rank(rows):
    return nmod_mat(rows, p).rank() if rows and rows[0] else 0


def left_kernel(Mrows):
    """basis of {k : k^T Mrows = 0} as lists of ints"""
    T = nmod_mat([list(r) for r in zip(*Mrows)], p)
    X, nullity = T.nullspace()
    return [[int(X[i, j]) for i in range(X.nrows())] for j in range(nullity)]


def solve(Mrows, rhs):
    """one solution of Mrows x = rhs or None (via rref of the augmented matrix)"""
    n = len(Mrows[0])
    aug = nmod_mat([list(r) + [c] for r, c in zip(Mrows, rhs)], p)
    R, rk = aug.rref()
    x = [0] * n
    for i in range(rk):
        j = next(j for j in range(n + 1) if int(R[i, j]) != 0)
        if j == n:
            return None
        x[j] = int(R[i, n])
    return x


for (h, g, s) in slices:
    sl = L.Slice(p, str(h), str(g), str(s), verbose=False)
    hh, gg, ss = h % p, g % p, s % p
    row10 = {m: i for i, m in enumerate(sl.mons10)}
    nrat = 0
    for ob in sl.orbits:
        if ob.deg != 1 or ob.coords is None:
            continue
        nrat += 1
        K = ob.K
        sy = sl.system(ob)
        v0 = sy['v0']
        A = [[I(sy['Af'][i][j]) for j in range(5)] + [I(sy['A9'][i][j]) for j in range(7)] for i in range(12)]
        b = [I(x) for x in sy['b']]
        ph = lambda m: b[row10[m]]                                    # noqa: E731
        hs2 = (hh + 2 * ss) % p
        F = [ph((1, 0, 5)), ph((1, 1, 4)), (3 * ph((3, 0, 3)) + ph((1, 2, 3))) % p,
             (ph((3, 1, 2)) + ph((1, 3, 2)) - 12 * hs2 * ph((3, 0, 3))) % p]
        l5o = (ph((3, 2, 1)) + 2 * ph((1, 4, 1)) - 2 * hs2 * (ph((3, 1, 2)) - ph((1, 3, 2)))) % p
        q = I(mp.eval_poly(sl.q, sl.names9, {**v0, 'zz': K(0)}, K))
        v = [(q + 4 * hh * ss) % p, ((gg - 4 * hh) * ss - q) % p]
        labels, cols, mat = mp.odd_matrix_at(sl.B, sl.M9, {**v0, 'zz': K(0)}, K)
        Mi = [[I(x) for x in r] for r in mat]
        iP, iu = cols.index('Pp'), cols.index('q11')
        kc = [j for j in range(len(cols)) if j not in (iP, iu)]
        C = [[r[j] for j in kc] for r in Mi]
        rC, rM = rank(C), rank(Mi)
        Kc = left_kernel(C)
        lab = {(st, tuple(int(t) for t in mon)): i for i, (st, mon) in enumerate(labels)}
        r9 = lambda a, bb, c: lab[(9, (a, bb, c))]                     # noqa: E731
        # R b: stage-9 row (a,b,c) <- (c+1) [Phi_6]_(a,b,c+1); zero elsewhere
        Rb = [0] * len(labels)
        Rcols = [[0] * 12 for _ in labels]
        for (st, mon), i in lab.items():
            if st == 9 and mon[2] <= 4:
                m10 = (mon[0], mon[1], mon[2] + 1)
                if m10 in row10:
                    Rb[i] = (mon[2] + 1) * ph(m10) % p
                    Rcols[i] = [(mon[2] + 1) * A[row10[m10]][j] % p for j in range(12)]
        # (RC)
        x = solve(Mi, Rb)
        if x is None:
            rc = 'M x = R b NOT solvable'
            rc_ok = False
        else:
            dx = [(x[iP] - v[0]) % p, (x[iu] - v[1]) % p]
            if rM == 28:
                rc_ok = dx == [0, 0]
            else:      # (x_P, x_u) - v in Pi: (C w + dx_P c_P + dx_u c_u = 0 solvable)
                rc_ok = solve(C, [(-(dx[0] * r[iP] + dx[1] * r[iu])) % p for r in Mi]) is not None
            rc = '(x_P, x_u11) %s v' % ('=' if rM == 28 else '- v in Pi:')
        # Lemma 2 (iii) at two random family points
        l2_ok = all(k[r9(5, 0, 0)] == 0 and k[r9(3, 2, 0)] == 0 and k[r9(1, 4, 0)] == 0 and k[r9(3, 1, 1)] == k[r9(1, 3, 1)]
                    for k in Kc)
        kM = [[sum(k[i] * Mi[i][j] for i in range(len(k))) % p for j in range(len(cols))] for k in Kc]
        for trial in range(2):
            fv = {n: rnd.randrange(1, p) for n in sl.free}
            vv = sl.point(ob, fv)
            _, _, mat2 = mp.odd_matrix_at(sl.B, sl.M9, {**vv, 'zz': K(0)}, K)
            M2 = [[I(xx) for xx in r] for r in mat2]
            kM2 = [[sum(k[i] * M2[i][j] for i in range(len(k))) % p for j in range(len(cols))] for k in Kc]
            l2_ok &= kM2 == kM
        l2_ok &= all(kM[t][j] == 0 for t in range(len(Kc)) for j in kc)
        # Theorem 1
        th_ok = True
        s0_ok = ss == 0
        G0 = (I(v0['e3_1']) - 3 * I(v0['e3_2']) + 20 * hh * I(v0['e3_3'])) % p
        S, Lm = [], []
        for k in Kc:
            kP, ku = kM[Kc.index(k)][iP], kM[Kc.index(k)][iu]
            lhs = (kP * v[0] + ku * v[1]) % p
            Lrow = [5 * k[r9(1, 0, 4)] % p, 4 * k[r9(1, 1, 3)] % p, 3 * k[r9(1, 2, 2)] % p, 2 * k[r9(3, 1, 1)] % p]
            rhs = sum(a * f for a, f in zip(Lrow, F)) % p
            th_ok &= lhs == rhs
            th_ok &= (k[r9(3, 0, 2)] - 3 * k[r9(1, 2, 2)] + 8 * hs2 * k[r9(3, 1, 1)]) % p == 0
            th_ok &= all(sum(k[i] * Rcols[i][j] for i in range(len(k))) % p == 0 for j in range(12))
            # M101, s = 0: span facts and the reduced form
            s0_ok &= k[r9(3, 1, 1)] == 0 and k[r9(1, 3, 1)] == 0 and (k[r9(3, 0, 2)] - 3 * k[r9(1, 2, 2)]) % p == 0
            red = (5 * k[r9(1, 0, 4)] * F[0] + 4 * k[r9(1, 1, 3)] * F[1] + 3 * k[r9(1, 2, 2)] * F[2]) % p
            s0_ok &= (q * (kP - ku) - red) % p == 0
            S.append([kP, ku]); Lm.append(Lrow)
        rS, rL = rank(S), rank(Lm)
        Sv = [(r[0] * v[0] + r[1] * v[1]) % p for r in S]
        inET = all(t == 0 for t in Sv)
        extra = ''
        if rS == 1:
            a = left_kernel(S)[0]
            mu = [(a[0] * Lm[0][i] + a[1] * Lm[1][i]) % p for i in range(4)]
            muF = sum(m_ * f for m_, f in zip(mu, F)) % p
            j1 = 0 if any(S[0]) else 1
            sig, sigL = Sv[j1], sum(a_ * f for a_, f in zip(Lm[j1], F)) % p
            th_ok &= muF == 0 and sig == sigL and any(mu)
            extra = ('; H: mu = %s, mu.F = %d, sigma = %d = (row of L).F = %d, E_T: %s'
                     % ([(m_ + p // 2) % p - p // 2 for m_ in mu], muF, sig, sigL, inET))
        Lp = [[r[0], r[1], r[2]] for r in Lm]
        rLp = rank(Lp)
        inEA = all((r[0] - r[1]) % p == 0 for r in S)
        extra += '; M101 s = 0: kappa_311 = kappa_131 = 0, kappa_302 = 3 kappa_122, q S(1,-1) = L\' (F1,F2,F3): %s; rank L\' %d; G0 != 0: %s; E_A: %s' % (s0_ok, rLp, G0 != 0, inEA)
        ok = rC == 26 and len(Kc) == 2 and rc_ok and l2_ok and th_ok and s0_ok
        fail += not ok
        sgn = lambda t: (t + p // 2) % p - p // 2                     # noqa: E731
        print('(%d,%d,%d) p=%d rational orbit: rank C %d, rank M %d, dim K %d; %s: %s; Lemma 2 (iii) incl. 2 random '
              'family points: %s; (CR) + kappa_302 + kappa^T R A = 0: %s; rank S %d, rank L %d; F1..F4 = %s, l5o(b) = %d'
              '%s  [%s] (%.0fs)'
              % (h, g, s, p, rC, rM, len(Kc), rc, rc_ok, l2_ok, th_ok, rS, rL, [sgn(f) for f in F], sgn(l5o), extra,
                 'ok' if ok else 'FAIL', time.time() - t0), flush=True)
    if nrat == 0:
        print('(%d,%d,%d) p=%d: no rational orbit (%s)' % (h, g, s, p, sl.status), flush=True)
print('FAILURES: %d  (%.0fs)' % (fail, time.time() - t0))
sys.exit(3 if fail else 0)
