"""Degeneracy of the generations block along a line in the 2-jet (level-2 kernel coefficients), exact mod p.
Block M(tau) = rows/cols of levels n..n+2 of the stage Jacobian at the 3-jet X(tau) (quadratic in tau).  ker M is
generically K_{n+2} + J_{n+1} (dim n+12).  D(tau) = det of a bordered square selection; gcd over selections = the
intrinsic polynomial where ker M jumps.  Factors are compared with W0, G0, |S0|^2-type candidates.
usage: t2_jet2.py n [seed]"""
import sys, time, os
HERE = os.path.dirname(os.path.abspath(__file__))
import numpy as np
from flint import nmod_poly, nmod_mat
from gen21 import *

n = int(sys.argv[1]) if len(sys.argv) > 1 else 6
seed = int(sys.argv[2]) if len(sys.argv) > 2 else 0
rng = np.random.default_rng(seed)
p = int(os.environ.get("M21_P", P))
S3 = Stage(3, p)
S = Stage(n + 2, p)
lev, rlev = S.collev, S.rowlev
i2 = pow(2, p - 2, p)
r0 = np.random.default_rng(seed + 500)
while True:
    B0 = r0.integers(1, p, 3); u0 = r0.integers(1, p, 3)
    d = int(B0 @ u0 % p)
    if d:
        break
u0 = u0 * inv(d, p) % p
c2a = rng.integers(0, p, 7); c2b = rng.integers(0, p, 7); c3 = rng.integers(0, p, 8)


def jet(t):
    return random_jet(S3, 3, None, level1=(B0, u0), kernel_coeffs=lambda L, k: ((c2a + t * c2b) % p if L == 2 else c3))


Xm, X0, Xp = jet(p - 1), jet(0), jet(1)
X1 = (Xp - Xm) * i2 % p
X2 = (Xp + Xm - 2 * X0) * i2 % p
chk = jet(5)
assert not np.any((X0 + 5 * X1 + 25 * X2 - chk) % p)
cols = np.nonzero((lev >= n) & (lev <= n + 2))[0]
rows = np.nonzero((rlev >= n) & (rlev <= n + 2))[0]
Jc0 = S.jacobian(np.zeros(S.nunk, dtype=np.int64))[np.ix_(rows, cols)]      # constant part (div rows)
Js = [S.jacobian(lift(S3, Xi, S))[np.ix_(rows, cols)] for Xi in (X0, X1, X2)]
Js[1] = (Js[1] - Jc0) % p; Js[2] = (Js[2] - Jc0) % p
assert not np.any((Js[0] + 7 * Js[1] + 49 * Js[2] - S.jacobian(lift(S3, (X0 + 7 * X1 + 49 * X2) % p, S))[np.ix_(rows, cols)]) % p)
nc = len(cols)


def M(t):
    return (Js[0] + t * Js[1] % p + (t * t % p) * Js[2]) % p


kd = nullspace(M(12345), p).shape[1]
print('n', n, 'block', Js[0].shape, 'generic kernel', kd, flush=True)


def detpoly(sd, npts):
    """det of the doubly bordered matrix [[M(t), Cb], [Rb, 0]]: vanishes iff rank M(t) < generic (generic borders)"""
    r = np.random.default_rng(sd)
    nr = len(rows)
    lk = nr - (nc - kd)
    Rb = r.integers(0, p, (kd, nc)); Cb = r.integers(0, p, (nr, lk))
    Z = np.zeros((kd, lk), dtype=np.int64)
    pts, vals = [], []
    for t in range(1, npts + 1):
        A = np.block([[M(t), Cb], [Rb, Z]])
        vals.append(int(nmod_mat(A.tolist(), p).det()))
        pts.append(t)
    return pts, vals


def interp(pts, vals):
    # Newton interpolation mod p
    k = len(pts)
    coef = list(vals)
    for j in range(1, k):
        for i in range(k - 1, j - 1, -1):
            coef[i] = (coef[i] - coef[i - 1]) * pow((pts[i] - pts[i - j]) % p, p - 2, p) % p
    res = nmod_poly([0], p)
    for i in range(k - 1, -1, -1):
        res = res * nmod_poly([(-pts[i]) % p, 1], p) + coef[i]
    return res


degb = int((rlev[rows] == n + 1).sum()) + 2 * int((rlev[rows] == n + 2).sum())
npts = int(os.environ.get('M21_NPTS', min(degb, 2 * nc) + 5))
t0 = time.time()
polys = []
for sd in (11, 22, 33):
    pts, vals = detpoly(sd, npts)
    P_ = interp(pts, vals)
    polys.append(P_)
    print('selection', sd, 'degree', P_.degree(), '(npts %d)' % npts, 'time', round(time.time() - t0, 1), flush=True)
    assert P_.degree() < npts - 3, 'increase M21_NPTS'
g = polys[0].gcd(polys[1]).gcd(polys[2])
print('gcd degree', g.degree())
fac = g.factor()[1]
print('gcd factor pattern (degree, mult):', sorted([(f.degree(), m) for f, m in fac]))


# candidates as polynomials in tau (interpolated)
def cand_poly(fn, deg):
    pts = list(range(1, deg + 2))
    return interp(pts, [fn(t) % p for t in pts])


def data(t):
    X = (X0 + t * X1 + t * t % p * X2) % p
    return base_data(S3, X), X


def W0f(t):
    return data(t)[0]['W0']


def G0f(t):
    return data(t)[0]['G0']


def S2f(t):
    S0 = data(t)[0]['S0']
    return int(np.sum(S0 * S0 % p) % p)


def N1f(t):
    """discriminant of S restricted to u0-perp: (tr)^2 - 4 det, with induced metric (u0 fixed)"""
    S0 = data(t)[0]['S0']
    uu = int(u0 @ u0 % p); iu = pow(uu, p - 2, p)
    Su = S0 @ u0 % p
    uSu = int(u0 @ Su % p)
    trh = (int(np.trace(S0)) - uSu * iu) % p                       # trace of the restriction
    # tr(Shat^2) = tr(S^2) - 2 |S u|^2/|u|^2 + (uSu)^2/|u|^4
    tr2 = (int(np.sum(S0 * S0 % p)) - 2 * int(Su @ Su % p) * iu + uSu * uSu % p * iu % p * iu) % p
    # for a 2x2 form: (tr)^2 - 4 det = 2 tr(S^2) - (tr)^2
    return (2 * tr2 - trh * trh) % p


def crossf(t):
    c = data(t)[0]['cross']
    return int(c @ c % p)


def cross(a, b):
    return np.array([(a[1] * b[2] - a[2] * b[1]) % p, (a[2] * b[0] - a[0] * b[2]) % p, (a[0] * b[1] - a[1] * b[0]) % p])


def disc_perp(Mx, v):
    """(tr)^2 - 4 det of the symmetric form Mx restricted to v-perp (induced metric)"""
    vv = int(v @ v % p); iv = pow(vv, p - 2, p)
    Mv = Mx @ v % p
    vMv = int(v @ Mv % p)
    trh = (int(np.trace(Mx)) - vMv * iv) % p
    tr2 = (int(np.sum(Mx * Mx % p)) - 2 * int(Mv @ Mv % p) * iv + vMv * vMv % p * iv % p * iv) % p
    return (2 * tr2 - trh * trh) % p


def more(t):
    X = (X0 + t * X1 + t * t % p * X2) % p
    R = S3.R
    chi, u = S3.fields(X)
    h = hess(R, chi)
    Hm = np.array([[h[i][j][0] for j in range(3)] for i in range(3)])
    Sm, Am = strain(R, u)
    S0 = np.array([[Sm[i][j][0] for j in range(3)] for i in range(3)])
    A0 = np.array([[Am[i][j][0] for j in range(3)] for i in range(3)])
    nu = cross(B0, u0)
    FB = int(B0 @ B0 % p)
    gF = 2 * Hm @ B0 % p
    def bil(a_, Mx, b_):
        return int(a_ @ (Mx @ b_ % p) % p)
    Um = (S0 + A0) % p            # U[i][j] = d_i u_j
    out = {}
    out['K_F = |gF|^2|B|^2 - G^2'] = (int(gF @ gF % p) * FB - int(gF @ B0 % p) ** 2) % p
    out['S(u0,u0)'] = bil(u0, S0, u0)
    out['S(u0,nu)'] = bil(u0, S0, nu)
    out['S(nu,nu)'] = bil(nu, S0, nu)
    out['lambda = B.curl u'] = int(2 * (B0[0] * A0[1][2] + B0[1] * A0[2][0] + B0[2] * A0[0][1]) % p)
    out['H(u0,u0)'] = bil(u0, Hm, u0)
    out['H(u0,nu)'] = bil(u0, Hm, nu)
    out['H(nu,nu)'] = bil(nu, Hm, nu)
    out['gF.nu'] = int(gF @ nu % p)
    out['disc(H|B0perp)'] = disc_perp(Hm, B0)
    out['disc(H|u0perp)'] = disc_perp(Hm, u0)
    out['disc(S|B0perp)'] = disc_perp(S0, B0)
    out['disc(S|u0perp)'] = disc_perp(S0, u0)
    out['W0'] = base_data(S3, X)['W0']
    out['G0'] = base_data(S3, X)['G0']
    out['tr(H S)'] = int(np.sum(Hm * S0 % p) % p)
    out['tr(H^2)'] = int(np.sum(Hm * Hm % p) % p)
    out['tr(S^2)'] = int(np.sum(S0 * S0 % p) % p)
    out['tr(A^2)'] = int(np.sum(A0 * A0 % p) % p)
    out['|gF|^2'] = int(gF @ gF % p)
    Hu = Hm @ u0 % p
    out['|H u0|^2'] = int(Hu @ Hu % p)
    out['gF.S.gF'] = bil(gF, S0, gF)
    out['gF.S.nu'] = bil(gF, S0, nu)
    out['gF.H.gF'] = bil(gF, Hm, gF)
    out['gF.H.nu'] = bil(gF, Hm, nu)
    out['gF.H.u0'] = bil(gF, Hm, u0)
    return out


names = list(more(1).keys())
samples = [more(t) for t in range(1, 12)]
cands = {}
for nm in names:
    cands[nm] = interp(list(range(1, 12)), [smp[nm] for smp in samples])
print('irreducible factors of the gcd and the candidates they divide:')
for f_, m_ in sorted(fac, key=lambda fm: (fm[0].degree(), fm[1])):
    hit = [nm for nm in names if cands[nm].degree() >= f_.degree() and (cands[nm] % f_) == nmod_poly([0], p)]
    print('  degree', f_.degree(), 'mult', m_, '->', hit)
print('candidate degrees:', {nm: cands[nm].degree() for nm in names})

# ---- diagnostics at the root of the unidentified linear factor
for f_, m_ in fac:
    hit = [nm for nm in names if cands[nm].degree() >= f_.degree() and (cands[nm] % f_) == nmod_poly([0], p)]
    if f_.degree() == 1 and not hit:
        ts = (-int(f_[0])) * pow(int(f_[1]), p - 2, p) % p
        Xs = (X0 + ts * X1 + ts * ts % p * X2) % p
        assert not np.any(S3.residual(Xs) % p)
        print('root tau* =', ts, ' values there:', {k: v for k, v in more(ts).items() if v == 0})
        for g_ in (1, 2):
            Sg = Stage(n + g_, p)
            print('   gens', g_, 'surviving level-n dim, block kernel:', gen_kernel_dims(Sg, lift(S3, Xs, Sg), n, g_))
        Sg = Stage(n + 2, p)
        print('   level n+1, gens 1:', gen_kernel_dims(Sg, lift(S3, Xs, Sg), n + 1, 1))
        bd = base_data(S3, Xs)
        print('   G0', bd['G0'], 'W0', bd['W0'])
        np.save(os.path.join(HERE, 'runs', 't2_root_n%d_s%d.npy' % (n, seed)), Xs)

# ---- debug: bordered determinant and rank of M at the roots of unidentified linear factors
for f_, m_ in fac:
    hit = [nm for nm in names if cands[nm].degree() >= f_.degree() and (cands[nm] % f_) == nmod_poly([0], p)]
    if f_.degree() == 1 and not hit:
        ts = (-int(f_[0])) * pow(int(f_[1]), p - 2, p) % p
        Mt = M(ts)
        print('tau*', ts, 'rank M(tau*)', rank(Mt, p), 'generic', nc - kd, ' rank at tau*+1:', rank(M((ts + 1) % p), p))
        for sd in (11, 22):
            r = np.random.default_rng(sd)
            nr = len(rows); lk = nr - (nc - kd)
            Rb = r.integers(0, p, (kd, nc)); Cb = r.integers(0, p, (nr, lk))
            Z = np.zeros((kd, lk), dtype=np.int64)
            A = np.block([[Mt, Cb], [Rb, Z]])
            print('   bordered det at tau* (sd %d):' % sd, int(nmod_mat(A.tolist(), p).det()))
