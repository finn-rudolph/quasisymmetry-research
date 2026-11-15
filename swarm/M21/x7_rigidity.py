"""Exact ranks for the local rigidity of the rank-one family at X7's W = 0 germs (X15-type criterion).
Seed: chi = a log r + dd phi + c z, u = f0 d_phi + g0 d_z + F(v)(c d_phi - dd d_z) (x7_tangent.py), base (1,0,0).
Reports, for each L: n_L, rank J_L, nullity, the expected dimension 2L+16 of the tail-extended family
(X7's translation-invariant family V0+V1 with all witnesses: (L-2)-jets of dimension L+6; junk 5; K_L of dim L+5),
the rank of the projection of ker J_L to levels <= L-2 and to the chi-part, and the rank of the eight explicit
magnetic tangent directions (a, d, c, two axis translations, two axis tilts, and the V1 direction Re(w^2)/2,
w = (a - i d) log zeta).  usage: x7_rigidity.py [Lmax] [dd] [prime]"""
import sys, os
import numpy as np
argv = sys.argv[:]
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'x7_tangent.py')).read().split("S3 = Stage(3, p)")[0]
sys.argv = [argv[0]] + argv[1:3]
exec(src)
if len(argv) > 3:
    p = int(argv[3])
Lmin = 9


def series_funcs(R):
    """the explicit harmonic tangent directions of the magnetic family at the seed, as series"""
    phi = phi_series(R, R0)
    r2 = R.from_poly((xs + R0)**2 + ys**2)
    e = R.red(r2 * inv(R0 * R0, p)); e[0] = (e[0] - 1) % p
    logr2 = R.zero(); pw = R.zero(); pw[0] = 1
    for k in range(1, R.N + 2):
        pw = R.mul(pw, e)
        logr2 = R.red(logr2 + (pow(-1, k + 1) * inv(k, p)) % p * pw)
    logr = R.red(logr2 * inv(2, p))
    ir2 = R.inverse(r2)
    X_, Y_, Z_ = R.from_poly(xs + R0), R.from_poly(ys), R.from_poly(zs)
    xloc = R.from_poly(xs)
    chi0 = R.red(a_ * logr + dd * phi + c_ * Z_)
    dx0 = R.d(chi0, 0); dy0 = R.d(chi0, 1); dz0 = R.d(chi0, 2)
    fs = {'a: log r': logr, 'd: phi': phi, 'c: z': Z_, 'axis shift x': dx0, 'axis shift y': dy0,
          'tilt about x': R.red(R.mul(Y_, dz0) - R.mul(Z_, dy0)),
          'tilt about y': R.red(R.mul(Z_, dx0) - R.mul(xloc, dz0))}
    # V1 direction: (1/2) Re[(a - i d)^2 log^2 zeta] = ((a^2 - d^2)(log^2 r - phi^2) + 4 a d log r phi)/2
    v1 = R.red((a_ * a_ - dd * dd) % p * R.red(R.mul(logr, logr) - R.mul(phi, phi)) + 4 * a_ * dd % p * R.mul(logr, phi))
    fs['V1: Re(w^2)/2'] = R.red(v1 * inv(2, p))
    return fs


for L in range(Lmin, Lmax + 1):
    S, X = seed(L)
    assert not np.any(S.residual(X) % p)
    R = S.R
    J = S.jacobian(X)
    N = nullspace(J, p)
    lev = S.collev
    low = np.nonzero(lev <= L - 2)[0]
    rlow = rank(N[low], p)
    chi_low = np.array([i for i in low if S.cols[i][0] == 'chi'])
    rchi = rank(N[chi_low], p)
    # explicit magnetic directions: chi-jets (levels 1..L-2) in the stage layout
    H_, hdeg, free = R.harmonic_basis()
    fidx = np.array([R.idx[m] for m in free])
    fs = series_funcs(R)
    E = []
    for name, f in fs.items():
        lapf = lap(R, f)
        assert not np.any(lapf[R.deg <= L - 2] % p), name
        v = np.zeros(S.nunk, dtype=np.int64)
        v[S.chi_cols] = f[fidx][S.chi_free]
        E.append(v[chi_low])
    E = np.array(E).T % p
    rE = rank(E, p)
    inproj = rank(np.hstack([N[chi_low], E]), p) == rchi
    S3 = Stage(3, p)
    j1 = gen_kernel_dims(S, lift(S3, X[:S3.nunk], S), L - 1, 1)[0]
    print('L', L, 'p', p, ' n_L', S.nunk, 'rank J_L', S.nunk - N.shape[1], 'nullity', N.shape[1], ' 2L+16 =', 2 * L + 16,
          ' | proj to levels<=L-2:', rlow, '(L+6 =', L + 6, ') chi-part:', rchi,
          ' | explicit magnetic directions: rank', rE, 'of', len(fs), 'in projection:', inproj, ' | junk at level L-1:', j1, flush=True)
