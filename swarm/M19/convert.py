"""M19: convert a chart (p, b, s) s-gauge jet (M2/M9/M15 sfix layout, rho = 1) into a Cartesian jet of the one-system
and evaluate the Cartesian rows by level and Phi by degree (float64).

Chart stage N gives X(q) to degree N, beta, C, D to degree N-1.  Inverting x = X(q) gives q(x) = (p, b, s)(x) to degree N,
B(x) = (beta X_b + nu X_s)(q(x)) to degree N-1, C(p) = sum c_k p^k, D(p) = sum d_k p^k: a Cartesian stage-N jet
(levels <= N).  Prints max |row| per Cartesian level, |u - u_chart| and max |[Phi]_d| for d <= N-4 (level-(d+4)
conditions; d = N-3 is the Cartesian stage-(N+1) condition, computable from levels <= N).
usage: convert.py file.npy N [free=0|1] [rho=1]"""
import os
import sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
for d in ('M9', 'M2', 'L5'):
    sys.path.insert(0, os.path.join(HERE, '..', d))
from m9lib import Alg, chart_parts  # noqa: E402
from m2lib import make_chart  # noqa: E402
from cart import Cart, hom  # noqa: E402


def load(path):
    y = np.load(path, allow_pickle=True)
    if y.dtype.kind in 'USO':
        y = np.array([float(v) for v in y])
    return np.asarray(y, dtype=float)


def chart_to_cart(Sc, y, N):
    """Sc: chart of any N' >= N and any rho (coefficients of (xi/rho)^m); the stage-N part is converted."""
    Ab = Alg(Sc.N)
    rho = float(Sc.A.rho)
    sc = rho ** (-Ab.deg.astype(float))
    raw = chart_parts(Sc, y)
    Ac = Alg(N)
    parts = {}
    for k_, v in raw.items():
        if k_ == 'X':
            parts['X'] = [Ac.transfer(np.asarray(x_) * sc, Ab) for x_ in v]
        else:
            parts[k_] = Ac.transfer(np.asarray(v) * sc, Ab)
    X = parts['X']
    A = Ac
    Jm = np.array([[X[k][Ac.index[tuple(np.eye(3, dtype=int)[a])]] for a in range(3)] for k in range(3)])
    Ji = np.linalg.inv(Jm)
    xv = [A.var(k) for k in range(3)]
    lin = [np.zeros(A.n) for _ in range(3)]          # A q (linear part of X), as series in q
    for k in range(3):
        for a in range(3):
            lin[k] = lin[k] + Jm[k, a] * A.var(a)
    nl = [X[k] - lin[k] for k in range(3)]           # nonlinear part of X(q)
    q = [sum(Ji[a, k] * xv[k] for k in range(3)) for a in range(3)]
    for _ in range(N + 1):
        r = [A.compose(nl[k], Ac, q) for k in range(3)]
        q = [sum(Ji[a, k] * (xv[k] - r[k]) for k in range(3)) for a in range(3)]
    chk = max(np.max(np.abs(A.compose(X[k], Ac, q) - xv[k])) for k in range(3))
    beta, nu, mu = parts['beta'], parts['nu'], parts['mu']
    Bq = [Ac.mul(beta, Ac.d(X[k], 1)) + Ac.mul(nu, Ac.d(X[k], 2)) for k in range(3)]
    uq = [Ac.mul(mu, Ac.d(X[k], 2)) for k in range(3)]
    Bx = [A.compose(Bq[k], Ac, q) for k in range(3)]
    ux = [A.compose(uq[k], Ac, q) for k in range(3)]
    cv = np.array([parts['C'][Ac.index[(k, 0, 0)]] for k in range(N)])
    dv = np.array([parts['D'][Ac.index[(k, 0, 0)]] for k in range(N)])
    return q, Bx, ux, cv, dv, A, chk


def to_cart(S, A, q, Bx, cv, dv):
    R = S.R
    p_ = R.zero()
    B = [R.zero() for _ in range(3)]
    for i, m in enumerate(R.mons):
        j = A.index.get(m)
        if j is None:
            continue
        p_[i] = q[0][j]
        for k in range(3):
            B[k][i] = Bx[k][j]
    cvv = np.zeros(S.L + 1)
    dvv = np.zeros(S.L + 1)
    cvv[:len(cv)] = cv[:S.L + 1]
    dvv[:len(dv)] = dv[:S.L + 1]
    p_[0] = 0.0
    return S.pack(p_, B, cvv, dvv)


if __name__ == '__main__':
    f, N = sys.argv[1], int(sys.argv[2])
    kw = dict(a.split('=') for a in sys.argv[3:] if '=' in a)
    free = kw.get('free', '0') == '1'
    if 'unit' in kw:            # X11 unit chart: sfix_chart(Nc, rho, fix_Xe=rho, fix_C=None, fix_es=None)
        from m2lib import sfix_chart
        Nc, rho = int(kw['unit']), float(kw.get('rho', 0.3))
        Sc = sfix_chart(Nc, rho=rho, fix_Xe=rho, fix_C=None, fix_es=None)
    else:
        Sc = make_chart(N, gauge='s', free=free, sfix=True, es=None)
    if f.endswith('.txt'):
        y = np.array([float(v) for v in open(f).read().split()])
    else:
        y = load(f)
    q, Bx, ux, cv, dv, A, chk = chart_to_cart(Sc, y, N)
    print(f"{f}: chart stage {N}, inversion check {chk:.1e}; c0={cv[0]:.4f} d0={dv[0]:.4f}; "
          f"B0={[round(float(Bx[k][0]), 4) for k in range(3)]}", flush=True)
    S = Cart(N, p=None)
    Xc = to_cart(S, A, q, Bx, cv, dv)
    fl = S.fields(Xc)
    res = S.residual(Xc, fl)
    scale = max(1.0, np.max(np.abs(Xc)))
    for L in range(1, N + 1):
        ii = S.level_rows(L)
        by = {}
        for i in ii:
            nm = S.rows[i][0]
            by[nm] = max(by.get(nm, 0.0), abs(res[i]))
        print(f"  Cartesian level {L:2d}: max|row| {np.max(np.abs(res[ii])):.2e}  " +
              " ".join(f"{k}:{v:.1e}" for k, v in sorted(by.items())), flush=True)
    R = S.R
    du = max(np.max(np.abs(fl['u'][k][R.deg <= N - 2] -
                           np.array([ux[k][A.index[m]] for m in R.mons])[R.deg <= N - 2])) for k in range(3))
    print(f"  |u(one-system) - u(chart, X_s)| through degree {N - 2}: {du:.2e}  (max |coef| {scale:.1e})")
    ph = S.phi(Xc, fl)
    for dd in range(0, N - 2):
        part = S.deg_part(ph, dd)
        tag = "(stage-%d condition)" % (dd + 4)
        print(f"  [Phi]_{dd}: max {np.max(np.abs(part)):.3e}, norm {np.linalg.norm(part):.3e}  {tag}", flush=True)
