"""M96 prior-art check, test 1: M40's re-centring mechanism of (AX)(i) as an identity among M63's five stage-10
functionals, and its degeneration on the pitchfork surface H = {rank M < 28} (E_T inside it).

At an invariant stage-9 jet y over (h, g, s) mod p (M40's engine through M63's m63lib, unchanged):
  * M(y): M40's linearised odd system (28 x 32: 30 odd kernel coordinates, P, u11); A, b: M63's invariant stage-10
    system (12 x 12, rank 7) with Phi_6 = A z + b, z = (free fibre coordinates, level-9 coordinates);
  * F1..F5 = L_i . b with M63's functionals (fact f306189d; formulas as in swarm/M73/prior/t1_points.py);
  * re-centring identity (d23b8cb5, M63's e9_theta.py): M(y) xi = (0 on the rows of stages <= 8; (c+1) [Phi_6]_(a,b,c+1)
    on the stage-9 row x^a y^b z^c), and (xi_P, xi_u11) = v(y) = (q + 4hs, -q + (g - 4h)s), so xi_P + xi_u11 = g s.
Test A (rank M = 28, rigid): rho_k := (x_P + x_u11) of a solution of M x = e_k (stage-9 row k); f := the functional
  Phi -> sum_k rho_k (c_k + 1) [Phi_6]_k. Prediction: f A = 0 (f lies in span(L_1..L_5)), so f = sum nu_i L_i and
  CRAMER IDENTITY  sum_i nu_i F_i = g s  (nu = a row of M^-1: det M * g s is a combination of F1..F5 on the cover).
Test B (rank M = 27, on H): lambda := the left null vector of M; f_lam := Phi -> sum_k lambda_k (c_k+1) [Phi_6]_k.
  Prediction: f_lam A = 0 and f_lam b = 0: ONE combination sum mu_i F_i vanishes identically on H (M65 Sec. 4.4, N1,
  a hand count there). Also reported: Pi = pi(ker M) and whether v(y) lies in it (E_T).
usage (from the repository root): swarm/sw run M96 swarm/M96/prior/cramer.py p h g s [max orbit degree]
Last updated 2026-11-26 08:46 by the prior-art checker of M96 (Claude Opus 5.5)
"""
import sys, os, time, random
ROOT = os.getcwd()
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M63'))
import m63lib as L  # noqa: E402
from m63lib import mp, modp  # noqa: E402

p = int(sys.argv[1])
h, g, s = sys.argv[2:5]
maxdeg = int(sys.argv[5]) if len(sys.argv) > 5 else 20
t0 = time.time()
sl = L.Slice(p, h, g, s)
hh, gg, ss = [modp(a, p) for a in sl.hgs]
row10 = {m: i for i, m in enumerate(sl.mons10)}
n10 = len(sl.mons10)
M10 = sl.M10
names3, Tm3 = L.to_canon(M10, 3, 'even')
names9 = sl.B['names']
e3 = [n for n in sl.names9 if n.startswith('e3_')]
rnd = random.Random(7)


def Lfun(K, Om):
    """the 12-vectors L_1..L_5 with F_i = L_i . Phi (M63's l_i; F5 = 2240 h s l5 - Omega [x^3 z^3])"""
    def e(m, c=1):
        v = [K(0)] * n10
        v[row10[m]] = K(c)
        return v

    def lin(*terms):
        out = [K(0)] * n10
        for c, v in terms:
            out = [o + c * x for o, x in zip(out, v)]
        return out
    one = K(1)
    R3 = e((3, 0, 3))
    F1 = e((1, 0, 5))
    F2 = e((1, 1, 4))
    F3 = lin((K(3), R3), (one, e((1, 2, 3))))
    F4 = lin((one, e((3, 1, 2))), (one, e((1, 3, 2))), (K(-12 * (hh + 2 * ss)), R3))
    l5o = lin((one, e((3, 2, 1))), (K(2), e((1, 4, 1))), (K(-2 * (hh + 2 * ss)), e((3, 1, 2))),
              (K(2 * (hh + 2 * ss)), e((1, 3, 2))))
    F5 = lin((K(2240 * hh * ss), l5o), (-Om, R3))
    return [F1, F2, F3, F4, F5]


def dot(u, v, K):
    out = K(0)
    for a, b in zip(u, v):
        out += a * b
    return out


def solve_comb(Ls, f, K):
    """nu with sum nu_i Ls[i] = f, or None"""
    A = [[Ls[i][r] for i in range(len(Ls))] + [f[r]] for r in range(len(f))]
    Rr, piv = mp.rref_K(A, K)
    nc = len(Ls)
    if nc in piv:
        return None
    nu = [K(0)] * nc
    for i, c in enumerate(piv):
        nu[c] = Rr[i][nc]
    return nu


allok = True
for ob in sorted(sl.orbits, key=lambda o: o.deg):
    if ob.deg > maxdeg:
        continue
    K = ob.K
    sy = sl.system(ob)
    A = [sy['Af'][i] + sy['A9'][i] for i in range(n10)]
    b = sy['b']
    v0 = sy['v0']
    # Omega (M63 Sec. 5), as in M73's t1_points.py
    c3 = L.kmul(L.kmat(Tm3, K), [[v0[n]] for n in e3], K)
    s03, s23, g3, k3 = [c[0] for c in c3]
    q = mp.eval_poly(sl.q, names9, {**v0, 'zz': K(0)}, K)
    Om = (K(40320 * hh) * (s03 - s23) + K(161280 * ss) * g3
          + q * K(134400 * hh * hh + 134400 * hh * ss - 107520 * ss * ss)
          + K(967680 * hh ** 3 * ss - 436800 * hh * hh * gg * ss + 322560 * hh * hh * ss * ss
              - 430080 * hh * gg * ss * ss - 967680 * hh * ss ** 3 + 13440 * hh * ss - 10080 * gg * ss))
    Ls = Lfun(K, Om)
    F = [dot(Li, b, K) for Li in Ls]
    rkA = mp.rank_K(A, K)
    # the L_i annihilate A (M63): sanity check of the formulas at this orbit
    LA_ok = all(dot(Li, [A[r][j] for r in range(n10)], K).is_zero() for Li in Ls for j in range(len(A[0])))
    labels, cols, mat = mp.odd_matrix_at(sl.B, sl.M9, {**v0, 'zz': K(0)}, K)
    iP, iu = cols.index('Pp'), cols.index('q11')
    kcols = [j for j in range(len(cols)) if j not in (iP, iu)]
    rkC = mp.rank_K([[r[j] for j in kcols] for r in mat], K)
    rkM = mp.rank_K(mat, K)
    k9 = [i for i, (st, mon) in enumerate(labels) if st == 9]
    vP = q + K(4 * hh * ss)
    vu = K((gg - 4 * hh) * ss) - q
    gs = K(gg * ss)
    # Pi = pi(ker M)
    kb, _ = mp.kernel_K(mat, K)
    Pi = [[x[iP], x[iu]] for x in kb if not (x[iP].is_zero() and x[iu].is_zero())]
    dimPi = mp.rank_K(Pi, K) if Pi else 0
    vinPi = mp.in_span(Pi, [vP, vu], K) if Pi else False
    head = ('orbit deg %3d: rank A %d (L.A = 0: %s), rank C %d, rank M %d, dim Pi %d, v in Pi: %s; F zero: %s'
            % (ob.deg, rkA, LA_ok, rkC, rkM, dimPi, vinPi, ''.join('Z' if x.is_zero() else '.' for x in F)))
    if rkM == 28:
        nc = len(cols)
        aug = [list(mat[i]) + [K(1) if i == k else K(0) for k in k9] for i in range(len(mat))]
        Rr, piv = mp.rref_K(aug, K, ncols=nc)
        rho = []
        for j, k in enumerate(k9):
            x = [K(0)] * nc
            for i, c in enumerate(piv):
                x[c] = Rr[i][nc + j]
            rho.append(x[iP] + x[iu])
        # rho is well defined: ker M has zero (P, u11)-part (Pi = 0)
        f = [K(0)] * n10
        for j, k in enumerate(k9):
            a_, b_, c_ = (int(t) for t in labels[k][1])
            f[row10[(a_, b_, c_ + 1)]] += rho[j] * K(c_ + 1)
        fA = all(dot(f, [A[r][jj] for r in range(n10)], K).is_zero() for jj in range(len(A[0])))
        fb = dot(f, b, K)
        nu = solve_comb(Ls, f, K)
        if ob.deg == 1:
            print('   rho by stage-9 odd row x^a y^b z^c (coefficient of x_P + x_u11 per unit right-hand side): '
                  + ', '.join('%s: %s' % (''.join(str(int(t)) for t in labels[k][1]), L.kstr(rho[j], p))
                              for j, k in enumerate(k9)))
        ok = (dimPi == 0 and fA and (fb - gs).is_zero() and nu is not None
              and (dot(nu, F, K) - gs).is_zero())
        allok &= ok and LA_ok
        print(head + '\n   rigid: f.A = 0: %s; f.b = g s: %s; f in span(L1..L5): %s; sum nu_i F_i = g s: %s; '
              'nu = (%s)  => %s' % (fA, (fb - gs).is_zero(), nu is not None,
                                     nu is not None and (dot(nu, F, K) - gs).is_zero(),
                                     ', '.join(L.kstr(x, p) for x in nu) if nu else '-',
                                     'CRAMER IDENTITY OK' if ok else 'CRAMER IDENTITY FAILS'), flush=True)
    else:
        matT = [list(r) for r in zip(*mat)]
        lk, _ = mp.kernel_K(matT, K)
        res = []
        for lam in lk:
            f = [K(0)] * n10
            for k in k9:
                a_, b_, c_ = (int(t) for t in labels[k][1])
                f[row10[(a_, b_, c_ + 1)]] += lam[k] * K(c_ + 1)
            fA = all(dot(f, [A[r][jj] for r in range(n10)], K).is_zero() for jj in range(len(A[0])))
            fb = dot(f, b, K)
            mu = solve_comb(Ls, f, K)
            nonzero = any(not x.is_zero() for x in f)
            res.append('f_lam nonzero on Phi: %s, f_lam.A = 0: %s, f_lam.b = 0: %s, mu = (%s), sum mu_i F_i = 0: %s'
                       % (nonzero, fA, fb.is_zero(), ', '.join(L.kstr(x, p) for x in mu) if mu else '-',
                          mu is not None and dot(mu, F, K).is_zero()))
            allok &= nonzero and fA and fb.is_zero() and mu is not None
        # Test C (on H, Pi = <pi(n)> one-dimensional): w := the functional on (P, u11) that kills pi(n);
        # f' : Phi -> w . pi(x), M x = rhs(Phi), defined on ker f_lam (extended by 0 on one basis vector).
        # Prediction: f' A = 0, f' b = w . v = det[pi(n), v] (M40's (R_A) function sigma), so a second identity
        # sum nu'_i F_i = sigma on H; on E_T (sigma = 0) a second vanishing combination, independent of mu.
        if len(lk) == 1 and dimPi == 1:
            lam = lk[0]
            nvec = [x for x in kb if not (x[iP].is_zero() and x[iu].is_zero())][0]
            wP, wu = nvec[iu], -nvec[iP]
            nc = len(cols)

            def rhs_of(Phi):
                r = [K(0)] * len(mat)
                for k in k9:
                    a_, b_, c_ = (int(t) for t in labels[k][1])
                    r[k] = K(c_ + 1) * Phi[row10[(a_, b_, c_ + 1)]]
                return r

            def wpix(r):
                Rr, piv = mp.rref_K([list(mat[i]) + [r[i]] for i in range(len(mat))], K)
                assert nc not in piv, 'inconsistent'
                x = [K(0)] * nc
                for i, c in enumerate(piv):
                    x[c] = Rr[i][nc]
                return wP * x[iP] + wu * x[iu]
            flam = [K(0)] * n10
            for k in k9:
                a_, b_, c_ = (int(t) for t in labels[k][1])
                flam[row10[(a_, b_, c_ + 1)]] += lam[k] * K(c_ + 1)
            m0 = [m for m in range(n10) if not flam[m].is_zero()][0]
            fp = [K(0)] * n10
            for m in range(n10):
                if m == m0:
                    continue
                Em = [K(1) if j == m else K(0) for j in range(n10)]
                fac = flam[m] / flam[m0]
                Em[m0] = -fac
                fp[m] = wpix(rhs_of(Em))
            fpA = all(dot(fp, [A[r][jj] for r in range(n10)], K).is_zero() for jj in range(len(A[0])))
            sig = wP * vP + wu * vu
            fpb = dot(fp, b, K)
            nup = solve_comb(Ls, fp, K)
            indep = nup is not None and mu is not None and mp.rank_K([nup, mu], K) == 2
            okC = fpA and (fpb - sig).is_zero() and nup is not None and (dot(nup, F, K) - sig).is_zero()
            allok &= okC
            res.append("Test C: f'.A = 0: %s; f'.b = sigma: %s (sigma = %s); nu' = (%s); sum nu'_i F_i = sigma: %s; "
                       "nu' independent of mu: %s" % (fpA, (fpb - sig).is_zero(), L.kstr(sig, p),
                                                       ', '.join(L.kstr(x, p) for x in nup) if nup else '-',
                                                       nup is not None and (dot(nup, F, K) - sig).is_zero(), indep))
        print(head + '\n   on H: %d left null vector(s) of M; ' % len(lk) + '\n   '.join(res)
              + '\n   F = (%s), g s = %s, v = (%s, %s)' % (', '.join(L.kstr(x, p) for x in F), L.kstr(gs, p),
                                                       L.kstr(vP, p), L.kstr(vu, p)), flush=True)
print('ALL PREDICTIONS HOLD at the tested orbits' if allok else 'SOME PREDICTION FAILS (see above)')
print('done (%.1fs)' % (time.time() - t0))
sys.exit(0 if allok else 3)
