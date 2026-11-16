"""Numpy model of the reduced third-order vacuum system with analytic sensitivities (no jax: fits a 2 GB limit).

State y = (k0, k1, P0, P1, P2, T0, T1); constants c = (nu, b20, b11, b02, c30, c21, c12, c03, j2).
"""
import numpy as np
from xi_load import load

E, polys = load()
STATE = ['k0', 'k1', 'P0', 'P1', 'P2', 'T0', 'T1']
CONST = ['nu', 'b20', 'b11', 'b02', 'c30', 'c21', 'c12', 'c03', 'j2']
VARS = ['L', 'nui', 'Ti'] + STATE + CONST
NV = len(VARS)

def to_arrays(p):
    d = p.to_dict()
    co = np.array([float(c.p) / float(c.q) for c in d.values()])
    ex = np.zeros((len(d), NV), dtype=np.int64)
    for r, m in enumerate(d.keys()):
        for i, e in enumerate(m):
            if e:
                ex[r, VARS.index(E.names[i])] = e
    return co, ex, np.maximum(ex - 1, 0)

iP3 = E.idx['P3']
lead, rest = {}, {}
for m, c in polys['C3hat'].to_dict().items():
    if m[iP3] == 1:
        mm = list(m); mm[iP3] = 0; lead[tuple(mm)] = c
    else:
        rest[m] = c
ARR = {'T2': to_arrays(polys['T2expr']), 'S': to_arrays(E.ctx.from_dict(lead)),
       'Cb': to_arrays(E.ctx.from_dict(rest)), 'Xi': to_arrays(polys['Xihat'])}
MAXDEG = int(max(int(a[1].max()) for a in ARR.values()))
IDX = np.arange(NV)[None, :]

def peval(arr, x, grad=True):
    """value and gradient w.r.t. the 16 variables (state, const), with L = 1/k0, nui = 1/nu, Ti = 1/T0."""
    co, ex, exm = arr
    tab = x[:, None] ** np.arange(MAXDEG + 1)[None, :]
    fac = tab[IDX, ex]
    if not grad:
        return np.sum(co * np.prod(fac, axis=1))
    pre = np.ones_like(fac); suf = np.ones_like(fac)
    pre[:, 1:] = np.cumprod(fac[:, :-1], axis=1)
    suf[:, :-1] = np.cumprod(fac[:, :0:-1], axis=1)[:, ::-1]
    val = np.sum(co * pre[:, -1] * fac[:, -1])
    g = np.sum((co[:, None] * ex) * tab[IDX, exm] * pre * suf, axis=0)      # d/d VARS
    gy = g[3:].copy()
    gy[0] += -x[0] ** 2 * g[0]          # L = 1/k0
    gy[5] += -x[2] ** 2 * g[2]          # Ti = 1/T0
    gy[7] += -x[1] ** 2 * g[1]          # nui = 1/nu
    return val, gy

def full(y, c):
    return np.concatenate([[1.0 / y[0], 1.0 / c[0], 1.0 / y[5]], y, c])

def rhs(y, c, grad=True):
    x = full(y, c)
    k0, k1, P0, P1, P2, T0, T1 = y
    nu = c[0]; L = 1.0 / k0
    pin = 2 * P0 * k1 - (P0 * P0 - P1 + nu * nu) * k0 + nu * nu * L ** 3 - 2 * nu * T0 * L
    if not grad:
        P3 = -peval(ARR['Cb'], x, False) / peval(ARR['S'], x, False)
        T2 = peval(ARR['T2'], x, False)
        return np.array([k1, pin, P1, P2, P3, T1, T2])
    Cb, gCb = peval(ARR['Cb'], x); S, gS = peval(ARR['S'], x); T2, gT2 = peval(ARR['T2'], x)
    P3 = -Cb / S
    f = np.array([k1, pin, P1, P2, P3, T1, T2])
    J = np.zeros((7, 16))
    J[0, 1] = 1.0
    J[1, 0] = -(P0 * P0 - P1 + nu * nu) - 3 * nu * nu * L ** 4 + 2 * nu * T0 * L * L
    J[1, 1] = 2 * P0
    J[1, 2] = 2 * k1 - 2 * P0 * k0
    J[1, 3] = k0
    J[1, 5] = -2 * nu * L
    J[1, 7] = -2 * nu * k0 + 2 * nu * L ** 3 - 2 * T0 * L
    J[2, 3] = 1.0; J[3, 4] = 1.0; J[5, 6] = 1.0
    J[4] = -gCb / S + Cb * gS / S ** 2
    J[6] = gT2
    return f, J

def xi(y, c, grad=True):
    return peval(ARR['Xi'], full(y, c), grad)

def orbit(y0, c, h, n, sens=True):
    """RK4; returns states [n+1, 7] and sensitivities [n+1, 7, 16] w.r.t. (y0, c)."""
    ys = np.zeros((n + 1, 7)); ys[0] = y0
    if not sens:
        y = y0.copy()
        for i in range(n):
            k1 = rhs(y, c, False); k2 = rhs(y + 0.5 * h * k1, c, False)
            k3 = rhs(y + 0.5 * h * k2, c, False); k4 = rhs(y + h * k3, c, False)
            y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4); ys[i + 1] = y
        return ys, None
    Ys = np.zeros((n + 1, 7, 16)); Y = np.zeros((7, 16)); Y[:, :7] = np.eye(7); Ys[0] = Y
    y = y0.copy()
    def fY(y, Y):
        f, J = rhs(y, c)
        dY = J[:, :7] @ Y
        dY[:, 7:] += J[:, 7:]
        return f, dY
    for i in range(n):
        k1, K1 = fY(y, Y); k2, K2 = fY(y + 0.5 * h * k1, Y + 0.5 * h * K1)
        k3, K3 = fY(y + 0.5 * h * k2, Y + 0.5 * h * K2); k4, K4 = fY(y + h * k3, Y + h * K3)
        y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4); Y = Y + h / 6 * (K1 + 2 * K2 + 2 * K3 + K4)
        ys[i + 1] = y; Ys[i + 1] = Y
    return ys, Ys

def residual(y0, c, delta=0.5, nstep=48, every=4, jac=True):
    h = delta / nstep
    out = []; J = []
    for sgn in (1, -1):
        ys, Ys = orbit(y0, c, sgn * h, nstep, sens=jac)
        idx = range(0 if sgn == 1 else every, nstep + 1, every)
        for i in idx:
            if jac:
                v, g = xi(ys[i], c)
                row = g[:7] @ Ys[i]
                row[7:] += g[7:]
                out.append(v); J.append(row)
            else:
                out.append(xi(ys[i], c, False))
    return (np.array(out), np.array(J)) if jac else np.array(out)

if __name__ == '__main__':
    from helix_lin import helix_point
    from fractions import Fraction as Fr
    import time
    free = {'b11': Fr(2), 'b02': Fr(1, 4), 'c21': Fr(4), 'c12': Fr(2, 3), 'c03': Fr(-2)}
    vals = helix_point(Fr(3, 2), Fr(1, 3), Fr(2, 5), free)
    f = lambda n: float(vals[n].p) / float(vals[n].q)
    kap, sig, nu, tau = f('k0'), f('s'), f('nu'), f('t0')
    y = np.array([kap, 0.0, -nu * sig, 0.0, 0.0, tau + nu / kap ** 2, 0.0])
    c = np.array([f(n) for n in CONST])
    print('helix: |rhs| =', np.linalg.norm(rhs(y, c, False)), ' xi =', xi(y, c, False))
    yp = y + 1e-2 * np.array([1.0, 0.5, -0.3, 0.2, 0.1, -0.4, 0.7])
    t0 = time.time()
    r, J = residual(yp, c)
    print('residual+jac time %.2fs, n=%d' % (time.time() - t0, len(r)))
    # finite-difference check of the Jacobian
    eps = 1e-6
    err = 0.0
    for k in range(16):
        yy = yp.copy(); cc = c.copy()
        if k < 7: yy[k] += eps
        else: cc[k - 7] += eps
        r2 = residual(yy, cc, jac=False)
        err = max(err, np.max(np.abs((r2 - r) / eps - J[:, k])) / (1e-12 + np.max(np.abs(J[:, k]))))
    print('max relative FD error of Jacobian columns: %.1e' % err)
