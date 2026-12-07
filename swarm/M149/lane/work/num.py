"""Float/complex evaluator for the chart field and rows (exploration only, not part of any proof)."""
import sys, pickle, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "rows"))
import numpy as np
import laurent
ALL = laurent.ALL; CH = laurent.CHART; CONST = laurent.CONST
NV = len(ALL)
class Poly:
    def __init__(self, f):
        self.E = np.array(list(f.keys()), dtype=np.int64).reshape(-1, NV)
        self.c = np.array([float(v) for v in f.values()])
    def __call__(self, x):
        # x: complex vector length NV
        lx = np.power(x[None, :], self.E)
        return np.dot(self.c, np.prod(lx, axis=1))
    def grad(self, x):
        # gradient wrt all NV variables (safe at zero entries)
        g = np.zeros(NV, dtype=complex)
        for j in range(NV):
            m = self.E[:, j] != 0
            if not m.any():
                continue
            E2 = self.E[m].copy(); ej = E2[:, j].copy(); E2[:, j] -= 1
            g[j] = np.dot(self.c[m] * ej, np.prod(np.power(x[None, :], E2), axis=1))
        return g
def load():
    cache = os.path.join(os.path.dirname(__file__), "chart.pkl")
    if os.path.exists(cache):
        with open(cache, "rb") as fh:
            return pickle.load(fh)
    L = laurent.load(os.path.join(os.path.dirname(__file__), "..", "rows"))
    out = {"field": {k: L.field[k] for k in CH}, "A": L.A, "rows": {k: L.chart[k] for k in laurent.ROWS}}
    with open(cache, "wb") as fh:
        pickle.dump(out, fh)
    return out
RAW = load()
FIELD = [Poly(RAW["field"][k]) for k in CH]
ROWS = [Poly(RAW["rows"][k]) for k in laurent.ROWS]
APOLY = Poly(RAW["A"])
def pack(P, consts):
    return np.array(list(P) + [consts[k] for k in CONST], dtype=complex)
def Dvec(x):
    return np.array([f(x) for f in FIELD])
def Jac(x):
    return np.array([f.grad(x)[:7] for f in FIELD])
def rows(x):
    return np.array([r(x) for r in ROWS])
def rowgrads(x):
    return np.array([r.grad(x) for r in ROWS])

IDX5 = [ALL.index(k) for k in ("hFFFF", "mFFF", "mFFG", "mFGG", "mGGG")]
def affine5(x):
    """Level-5 rows R1..R7 as M c5 + N (exact split, since the rows are affine in the five constants)."""
    x0 = x.copy(); x0[IDX5] = 0
    N = rows(x0)[1:]
    M = np.zeros((7, 5), dtype=complex)
    for k, j in enumerate(IDX5):
        xk = x0.copy(); xk[j] = 1
        M[:, k] = rows(xk)[1:] - N
    return M, N
def chartgrad(poly, x):
    g = np.zeros(7, dtype=complex)
    for j in range(7):
        m = poly.E[:, j] != 0
        if not m.any():
            continue
        E2 = poly.E[m].copy(); ej = E2[:, j].copy(); E2[:, j] -= 1
        g[j] = np.dot(poly.c[m] * ej, np.prod(np.power(x[None, :], E2), axis=1))
    return g
