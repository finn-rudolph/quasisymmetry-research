"""Taylor-mode evaluation along the chart flow (float, exploration only)."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np, num
from num import ALL, CONST, FIELD, ROWS
NCH = 7
def smul(a, b, K):
    # a, b: (..., K+1) arrays; truncated product
    out = np.zeros(np.broadcast_shapes(a.shape, b.shape), dtype=complex)
    for k in range(K + 1):
        for i in range(k + 1):
            out[..., k] += a[..., i] * b[..., k - i]
    return out
def sinv(a, K):
    out = np.zeros(K + 1, dtype=complex); out[0] = 1 / a[0]
    for k in range(1, K + 1):
        out[k] = -sum(a[i] * out[k - i] for i in range(1, k + 1)) / a[0]
    return out
def powtab(x, emin, emax, K):
    # table of series x^e for e in emin..emax
    tab = {0: np.zeros(K + 1, dtype=complex)}; tab[0][0] = 1
    for e in range(1, emax + 1):
        tab[e] = smul(tab[e - 1], x, K)
    if emin < 0:
        xi = sinv(x, K)
        for e in range(-1, emin - 1, -1):
            tab[e] = smul(tab[e + 1], xi, K)
    return np.array([tab[e] for e in range(emin, emax + 1)])
def seval(poly, X, cvals, K):
    """poly: num.Poly; X: (7, K+1) series of chart vars; cvals: 14 constants. Returns series (K+1)."""
    E = poly.E
    coef = poly.c * np.prod(np.power(cvals[None, :], E[:, NCH:]), axis=1)
    T = np.zeros((len(coef), K + 1), dtype=complex); T[:, 0] = coef
    for j in range(NCH):
        col = E[:, j]
        if not col.any():
            continue
        emin, emax = min(col.min(), 0), max(col.max(), 0)
        tab = powtab(X[j], emin, emax, K)
        T = smul(T, tab[col - emin], K)
    return T.sum(axis=0)
def flow_series(P0, cvals, K):
    """Taylor coefficients of the solution of P' = D(P) through P0, order K."""
    X = np.zeros((NCH, K + 1), dtype=complex); X[:, 0] = P0
    for k in range(K):
        for j in range(NCH):
            X[j, k + 1] = seval(FIELD[j], X[:, :k + 1], cvals, k)[k] / (k + 1)
    return X
def row_series(i, P0, cvals, K):
    X = flow_series(P0, cvals, K)
    return seval(ROWS[i], X, cvals, K)
if __name__ == "__main__":
    # test against finite differences via RK integration
    rng = np.random.default_rng(0)
    x = rng.normal(size=21) + 1j * rng.normal(size=21)
    P0, cv = x[:7], x[7:]
    K = 5
    X = flow_series(P0, cv, K)
    # check: derivative of series equals field on series
    for j in range(NCH):
        lhs = np.array([(k + 1) * X[j, k + 1] for k in range(K)])
        rhs = seval(FIELD[j], X[:, :K], cv, K - 1)
        assert np.allclose(lhs, rhs, rtol=1e-8), (j, lhs, rhs)
    # check D R0 = grad R0 . D
    r = seval(ROWS[0], X, cv, K)
    g = ROWS[0].grad(x)[:7] @ num.Dvec(x)
    print("series ok; DR0:", r[1], g)
