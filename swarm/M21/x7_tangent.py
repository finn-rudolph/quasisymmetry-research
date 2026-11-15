"""Linearised test at X7's magnetically symmetric, non-Killing vacuum germs (rank one, W = 0, G != 0, S != 0):
is there a tangent direction of Z_L (L large) that leaves the rank-one stratum to first order (delta W0 != 0)?
Seed (X7 Lemma 3, general form): chi = a log r + dd phi + c z about (R0, 0, 0);
u = f0 d_phi + g0 d_z + Fq(v) (c d_phi - dd d_z), dd f0 + c g0 = 1, v = dd (phi - (dd/a) log r) + c (z - c r^2/(2a)) - v(base).
Exact mod p.  usage: x7_tangent.py [Lmax] [dd]"""
import sys
import numpy as np
import sympy as sp
from gen21 import *
sys.path.insert(0, os.path.join(HERE, '..', 'M16'))
from seeds import phi_series

Lmax = int(sys.argv[1]) if len(sys.argv) > 1 else 10
dd = int(sys.argv[2]) if len(sys.argv) > 2 else 0
p = P
a_, c_, R0 = 1, 1, 1
Fco = [3, 2, 5, 7, 1, 4, 6, 2, 3, 5, 1, 2]            # Taylor coefficients of F(v) (non-constant: non-Killing witness)
xs, ys, zs = sp.symbols('x y z')


def seed(L):
    S = Stage(L, p)
    R = S.R
    phi = phi_series(R, R0)                            # atan2(y, R0 + x)
    r2 = R.from_poly((xs + R0)**2 + ys**2)
    # log r = (1/2) log(r2): series via d/dx, integrate:  log r2 = log R0^2 + sum ... use  log(1+e), e = r2/R0^2 - 1
    e = R.red(r2 * inv(R0 * R0, p)); e[0] = (e[0] - 1) % p
    logr2 = R.zero(); pw = R.zero(); pw[0] = 1
    for k in range(1, L + 2):
        pw = R.mul(pw, e)
        logr2 = R.red(logr2 + (pow(-1, k + 1) * inv(k, p)) % p * pw)
    logr = R.red(logr2 * inv(2, p))
    zser = R.from_poly(zs)
    chi = R.red(a_ * logr + dd * phi + c_ * zser)
    chi[0] = 0
    v = R.red(dd * (phi - dd * inv(a_, p) * logr) + c_ * (zser - c_ * inv(2 * a_, p) * r2))
    v[0] = 0
    Fv = R.zero(); pw = R.zero(); pw[0] = 1
    for k, fk in enumerate(Fco[:L]):
        if k > 0:
            pw = R.mul(pw, v)
        Fv = R.red(Fv + fk * pw)
    # f0, g0 with dd f0 + c g0 = 1
    f0, g0 = (0, inv(c_, p)) if dd == 0 else (1, (1 - dd) * inv(c_, p) % p)
    dphi = [R.from_poly(-ys), R.from_poly(xs + R0), R.zero()]      # d_phi = (-y, R0 + x, 0)
    coefphi = R.red(c_ * Fv); coefphi[0] = (coefphi[0] + f0) % p
    coefz = R.red(-dd * Fv); coefz[0] = (coefz[0] + g0) % p
    u = [R.mul(coefphi, dphi[0]), R.mul(coefphi, dphi[1]), coefz]
    for k in range(3):
        u[k][R.deg > L - 1] = 0
    return S, S.pack(chi, u)


S3 = Stage(3, p)
for L in range(6, Lmax + 1):
    S, X = seed(L)
    res = S.residual(X)
    assert not np.any(res % p), 'seed is not a stage-%d jet' % L
    J = S.jacobian(X)
    N = nullspace(J, p)
    lev = S.collev
    low = np.nonzero(lev <= 3)[0]
    N3 = N[low]
    r3 = rank(N3, p)
    # derivative of W0, G0, |dF x dG|^2 along each kernel vector (3-jet part), by interpolation in t
    X3 = X[low]
    def w0(t, v3):
        return base_data(S3, (X3 + t * v3) % p)
    ts = list(range(-3, 4))
    V = np.array([[pow(t % p, k, p) for k in range(7)] for t in ts], dtype=object)
    def deriv(vals):
        # solve Vandermonde for the linear coefficient
        M = sp.Matrix(V.tolist()); b = sp.Matrix([int(x) for x in vals])
        sol = M.inv_mod(p) * b
        return int(sol[1]) % p
    dW = []
    for j in range(N3.shape[1]):
        v3 = N3[:, j]
        if not np.any(v3):
            dW.append(0); continue
        dW.append(deriv([w0(t, v3)['W0'] for t in ts]))
    bd = base_data(S3, X3)
    print('L', L, 'nullity', N.shape[1], ' rank of projection to 3-jets', r3, ' W0', bd['W0'], 'G0 != 0', bd['G0'] != 0,
          'S0 != 0', bool(np.any(bd['S0'])), ' kernel vectors with dW0 != 0:', int(np.count_nonzero(dW)), flush=True)
