"""Cartesian jets (tj.Jet) of the translation-invariant counterexample family (M14, counterexample.md).

zjet(N, prm) -> Jet with u, n as series in (x, y, z) at the base point X(0,0) = 0 (z-independent).
prm = dict(c=(c0,c1,c2), h=(h0,h1), G=(G0,G1), b=(b0,b1), F0=..., th0=0); h0 must make h0^2 - 1 a rational square.
"""
from fractions import Fraction as Fr
import numpy as np
from tj import S3, P, inv_mod, Jet, solve_affine
from families import q, sin_cos_series

DEF = dict(c=(Fr(1, 3), Fr(-2, 5), Fr(1)), h=(Fr(5, 4), Fr(1, 2)), G=(Fr(1, 2), Fr(-1, 3)), b=(Fr(2), Fr(1, 7)),
           F0=Fr(1, 2), g0=Fr(3, 4))


def integ(f, ax):
    a = np.zeros_like(f.a)
    n = f.n
    k = np.arange(1, n + 1, dtype=np.int64)
    inv = np.array([inv_mod(int(x)) for x in k], dtype=np.int64)
    sl_to = [slice(None)] * 3
    sl_from = [slice(None)] * 3
    sl_to[ax] = slice(1, n + 1)
    sl_from[ax] = slice(0, n)
    shape = [1, 1, 1]
    shape[ax] = n
    a[tuple(sl_to)] = f.a[tuple(sl_from)] * inv.reshape(shape) % P
    a[~S3.mask(n)] = 0
    return S3(a, n)


def chart_fields(N, prm=DEF):
    c0, c1, c2 = prm['c']
    h0, h1 = prm['h']
    G0, G1 = prm['G']
    b0, b1 = prm['b']
    g0 = prm['g0']
    assert g0 * g0 == h0 * h0 - 1

    def ser(c):
        return S3.const(q(c), N)

    def c1get(f, k):
        return int(f.a[0, k, 0]) % P

    def c1set(f, k, v):
        f.a[0, k, 0] = v % P

    t = S3.var(1, N)

    def odes(h, G, be):
        g = (h * h - 1).sqrt(q(g0))
        hp, Gp, bp = h.d(1), G.d(1), be.d(1)
        gp = g.d(1)
        E1 = (h * h * hp * be).d(1) - gp * be * q(c2)
        E2 = ((g * G).d(1) * h * be).d(1) - gp * be * q(c1)
        E3 = ((G * Gp * be - bp * (be * be).inv()) * h).d(1) - gp * be * q(c0)
        return (E1, E2, E3), g

    h = ser(h0) + t * q(h1)
    G = ser(G0) + t * q(G1)
    be = ser(Fr(1) / b0) + t * q(-b1 / b0 ** 2)
    rng = np.random.default_rng(0)
    for k in range(0, N - 1):
        E = odes(h, G, be)[0]
        r = np.array([c1get(e, k) for e in E], dtype=np.int64)
        A = np.zeros((3, 3), dtype=np.int64)
        for j, f in enumerate([h, G, be]):
            old = c1get(f, k + 2)
            c1set(f, k + 2, old + 1)
            Ej = odes(h, G, be)[0]
            A[:, j] = [(c1get(e, k) - r[i]) % P for i, e in enumerate(Ej)]
            c1set(f, k + 2, old)
        x, rk, nf = solve_affine(A, (-r) % P, rng, particular_only=True)
        assert x is not None and rk == 3
        for j, f in enumerate([h, G, be]):
            c1set(f, k + 2, c1get(f, k + 2) + int(x[j]))
    _, g = odes(h, G, be)
    F = ser(prm['F0'])
    for _ in range(N + 2):
        F = ser(prm['F0']) + integ(F * F * q(c2) + F * q(c1) + q(c0), 0)
    b = be.inv()
    a = F * g + G
    tht = (F * g.d(1) + G.d(1)) * be
    ths = (a * tht + b.d(1)) * h
    ths0 = S3(ths.a.copy(), N)
    ths0.a[:, 1:, :] = 0
    th = integ(ths0, 0) + integ(tht, 1)
    sn, cs = sin_cos_series(th, N)
    hinv = h.inv()
    Xt = [cs * hinv, sn * hinv]
    Xs = [a * cs - b * sn, a * sn + b * cs]
    X = []
    for i in range(2):
        Xs0 = S3(Xs[i].a.copy(), N)
        Xs0.a[:, 1:, :] = 0
        X.append(integ(Xs0, 0) + integ(Xt[i], 1))
    u = [Xs[0], Xs[1], (-1) * F]
    n = [Xt[0], Xt[1], g * hinv]
    return X, u, n


def reversion(X, N):
    """(s,t) = Y(x,y) with X(Y(x,y)) = (x,y); X(0,0) = 0; series in axes (0,1)."""
    x = S3.var(0, N)
    y = S3.var(1, N)
    zero = S3.const(0, N)
    # linear part
    A = np.array([[int(X[i].a[1, 0, 0]), int(X[i].a[0, 1, 0])] for i in range(2)], dtype=np.int64)
    det = (A[0, 0] * A[1, 1] - A[0, 1] * A[1, 0]) % P
    di = inv_mod(int(det))
    Ai = np.array([[A[1, 1], -A[0, 1]], [-A[1, 0], A[0, 0]]], dtype=np.int64) * di % P
    Y = [x * int(Ai[0, 0]) + y * int(Ai[0, 1]), x * int(Ai[1, 0]) + y * int(Ai[1, 1])]
    for _ in range(N + 1):
        XY = [Xi.comp([Y[0], Y[1], zero]) for Xi in X]
        r = [XY[0] - x, XY[1] - y]
        Y = [Y[0] - (r[0] * int(Ai[0, 0]) + r[1] * int(Ai[0, 1])), Y[1] - (r[0] * int(Ai[1, 0]) + r[1] * int(Ai[1, 1]))]
    return Y


def zjet(N, prm=DEF):
    X, u, n = chart_fields(N, prm)
    Y = reversion(X, N)
    zero = S3.const(0, N)
    J = Jet(N)
    J.u = [c.comp([Y[0], Y[1], zero]) for c in u]
    J.n = [c.comp([Y[0], Y[1], zero]) for c in n]
    return J


if __name__ == '__main__':
    import sys
    from tj import Rows, residual, invariants0
    L = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    J = zjet(L + 2)
    res = residual(J, Rows(range(0, L + 1)))
    print('residual nonzero entries up to level', L, ':', int(np.count_nonzero(res)))
    print('invariants (twist, kappa.kappa, div n):', invariants0(J)[:3])
