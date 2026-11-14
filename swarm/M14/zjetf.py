"""Float version of zjet (M14): Cartesian jets (u, n) of the translation-invariant Riccati family, as float arrays
(3, N+1, N+1, N+1) in the tjf conventions.  Same default parameters as zjet.DEF.
"""
import numpy as np
from tjf import mul, dif


def fmask(N):
    i = np.arange(N + 1)
    return (i[:, None, None] + i[None, :, None] + i[None, None, :]) <= N


def const(c, N):
    a = np.zeros((N + 1,) * 3)
    a[0, 0, 0] = c
    return a


def var(ax, N):
    a = np.zeros((N + 1,) * 3)
    e = [0, 0, 0]
    e[ax] = 1
    a[tuple(e)] = 1.0
    return a


def inv(a, mk):
    N = a.shape[0] - 1
    b = const(1.0 / a[0, 0, 0], N)
    for _ in range(int(np.ceil(np.log2(N + 1))) + 2):
        b = mul(b, 2 * const(1, N) - mul(a, b, mk), mk)
    return b


def sqrt(a, mk):
    N = a.shape[0] - 1
    b = const(np.sqrt(a[0, 0, 0]), N)
    for _ in range(int(np.ceil(np.log2(N + 1))) + 3):
        b = 0.5 * (b + mul(a, inv(b, mk), mk))
    return b


def integ(a, ax):
    N = a.shape[0] - 1
    out = np.zeros_like(a)
    k = np.arange(1, N + 1, dtype=float)
    sl_to = [slice(None)] * 3
    sl_from = [slice(None)] * 3
    sl_to[ax] = slice(1, N + 1)
    sl_from[ax] = slice(0, N)
    shape = [1, 1, 1]
    shape[ax] = N
    out[tuple(sl_to)] = a[tuple(sl_from)] / k.reshape(shape)
    out[~fmask(N)] = 0
    return out


def sincos(arg, mk):
    """sin, cos of a series (any constant term)."""
    N = arg.shape[0] - 1
    c0 = arg[0, 0, 0]
    d = arg.copy()
    d[0, 0, 0] = 0
    s = np.zeros_like(arg)
    c = np.zeros_like(arg)
    pw = const(1.0, N)
    fact = 1.0
    for k in range(N + 1):
        if k > 0:
            pw = mul(pw, d, mk)
            fact *= k
        term = pw / fact
        if k % 4 == 0:
            c += term
        elif k % 4 == 1:
            s += term
        elif k % 4 == 2:
            c -= term
        else:
            s -= term
    return np.sin(c0) * c + np.cos(c0) * s, np.cos(c0) * c - np.sin(c0) * s


def comp(a, X, mk):
    """a(X0, X1, X2) for series X (with zero constant terms)."""
    N = a.shape[0] - 1
    pw = []
    for ax in range(3):
        row = [const(1.0, N)]
        for _ in range(N):
            row.append(mul(row[-1], X[ax], mk))
        pw.append(row)
    out = np.zeros_like(a)
    for (i, j, k) in np.argwhere(a != 0):
        out += a[i, j, k] * mul(mul(pw[0][i], pw[1][j], mk), pw[2][k], mk)
    return out


def chart_fields(N, c=(1 / 3, -2 / 5, 1.0), h01=(1.25, 0.5), G01=(0.5, -1 / 3), b01=(2.0, 1 / 7), F0=0.5):
    mk = fmask(N)
    c0, c1, c2 = c
    t = var(1, N)

    def coef(f, k):
        return f[0, k, 0]

    def odes(h, G, be):
        g = sqrt(mul(h, h, mk) - const(1, N), mk)
        hp, Gp, bp = dif(h, 1), dif(G, 1), dif(be, 1)
        gp = dif(g, 1)
        E1 = dif(mul(mul(mul(h, h, mk), hp, mk), be, mk), 1) - c2 * mul(gp, be, mk)
        E2 = dif(mul(mul(dif(mul(g, G, mk), 1), h, mk), be, mk), 1) - c1 * mul(gp, be, mk)
        E3 = dif(mul(mul(mul(G, Gp, mk), be, mk) - mul(bp, inv(mul(be, be, mk), mk), mk), h, mk), 1) - c0 * mul(gp, be, mk)
        return (E1, E2, E3), g

    h = const(h01[0], N) + h01[1] * t
    G = const(G01[0], N) + G01[1] * t
    be = const(1 / b01[0], N) - (b01[1] / b01[0] ** 2) * t
    for k in range(0, N - 1):
        E = odes(h, G, be)[0]
        r = np.array([coef(e, k) for e in E])
        A = np.zeros((3, 3))
        for j, f in enumerate([h, G, be]):
            f[0, k + 2, 0] += 1.0
            Ej = odes(h, G, be)[0]
            A[:, j] = [coef(e, k) - r[i] for i, e in enumerate(Ej)]
            f[0, k + 2, 0] -= 1.0
        x = np.linalg.solve(A, -r)
        for j, f in enumerate([h, G, be]):
            f[0, k + 2, 0] += x[j]
    _, g = odes(h, G, be)
    F = const(F0, N)
    for _ in range(N + 2):
        F = const(F0, N) + integ(c2 * mul(F, F, mk) + c1 * F + c0 * const(1, N), 0)
    b = inv(be, mk)
    a = mul(F, g, mk) + G
    tht = mul(mul(F, dif(g, 1), mk) + dif(G, 1), be, mk)
    ths = mul(mul(a, tht, mk) + dif(b, 1), h, mk)
    ths0 = ths.copy()
    ths0[:, 1:, :] = 0
    th = integ(ths0, 0) + integ(tht, 1)
    sn, cs = sincos(th, mk)
    hinv = inv(h, mk)
    Xt = [mul(cs, hinv, mk), mul(sn, hinv, mk)]
    Xs = [mul(a, cs, mk) - mul(b, sn, mk), mul(a, sn, mk) + mul(b, cs, mk)]
    X = []
    for i in range(2):
        Xs0 = Xs[i].copy()
        Xs0[:, 1:, :] = 0
        X.append(integ(Xs0, 0) + integ(Xt[i], 1))
    u = [Xs[0], Xs[1], -F]
    n = [Xt[0], Xt[1], mul(g, hinv, mk)]
    return X, u, n


def zjetf(N, **kw):
    mk = fmask(N)
    X, u, n = chart_fields(N, **kw)
    x, y = var(0, N), var(1, N)
    zero = np.zeros((N + 1,) * 3)
    A = np.array([[X[i][1, 0, 0], X[i][0, 1, 0]] for i in range(2)])
    Ai = np.linalg.inv(A)
    Y = [Ai[0, 0] * x + Ai[0, 1] * y, Ai[1, 0] * x + Ai[1, 1] * y]
    for _ in range(N + 1):
        XY = [comp(Xi, [Y[0], Y[1], zero], mk) for Xi in X]
        r = [XY[0] - x, XY[1] - y]
        Y = [Y[0] - (Ai[0, 0] * r[0] + Ai[0, 1] * r[1]), Y[1] - (Ai[1, 0] * r[0] + Ai[1, 1] * r[1])]
    U = np.array([comp(c, [Y[0], Y[1], zero], mk) for c in u])
    Nn = np.array([comp(c, [Y[0], Y[1], zero], mk) for c in n])
    return U, Nn


if __name__ == '__main__':
    import sys
    import tjf
    M = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    lay = tjf.Layout(M)
    U, Nn = zjetf(lay.N)
    x = lay.from_arrays(U, Nn)
    r = tjf.residual(lay, x)
    print('M', M, 'float residual max', np.abs(r).max(), ' max |coef|', np.abs(x).max())
    print('invariants', tjf.invariants(lay, x)[:3])
    np.save(f'/tmp/claude-1000/-home-d92-Code-mhd/0e6a3276-44be-4af9-8274-8821eef5b649/scratchpad/zf_M{M}.npy', x)
