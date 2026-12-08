"""Numeric/series toolkit for the chart system. Uses rows/laurent.py (exact loader) and numpy.
Trajectory Taylor series: P(s) through a point; rows along the trajectory as truncated series."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "rows"))
import laurent
import numpy as np
from fractions import Fraction

ROWDIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "rows")
L = laurent.load(ROWDIR)
CHART, CONST, ALL, JETS, ROWS = laurent.CHART, laurent.CONST, laurent.ALL, laurent.JETS, laurent.ROWS
LOWER = ("dl", "hF", "hFF", "omF", "omG", "lFF", "lFG", "lGG")
LEVEL5 = ("hFFFF", "mFFF", "mFFG", "mFGG", "mGGG")

def compile_poly(f, names):
    """dict poly -> (coeff array, exponent int array) restricted to given names order"""
    exps = np.array(list(f.keys()), dtype=np.int64).reshape(len(f), len(names))
    cos = np.array([float(v) for v in f.values()])
    return cos, exps

class SeriesEval:
    """Evaluate Laurent polynomials on truncated power series (numpy complex), batched over terms."""
    def __init__(self, N):
        self.N = N
    def mul(self, a, b):
        N = self.N
        out = np.zeros(np.broadcast_shapes(a.shape, b.shape), dtype=complex)
        for k in range(N):
            for i in range(k + 1):
                out[..., k] += a[..., i] * b[..., k - i]
        return out
    def inv(self, a):
        N = self.N
        out = np.zeros(N, dtype=complex)
        out[0] = 1 / a[0]
        for k in range(1, N):
            out[k] = -out[0] * sum(a[i] * out[k - i] for i in range(1, k + 1))
        return out
    def powers(self, a, emin, emax):
        """dict e -> series a^e for e in [emin, emax]"""
        N = self.N
        one = np.zeros(N, dtype=complex); one[0] = 1
        P = {0: one}
        for e in range(1, emax + 1):
            P[e] = self.mul(P[e - 1], a)
        if emin < 0:
            ai = self.inv(a)
            for e in range(-1, emin - 1, -1):
                P[e] = self.mul(P[e + 1], ai)
        return P
    def evalpoly(self, cos, exps, series):
        """series: list of series (one per variable). returns series"""
        N = self.N
        nt = len(cos)
        acc = np.zeros((nt, N), dtype=complex); acc[:, 0] = cos
        for j, s in enumerate(series):
            col = exps[:, j]
            emin, emax = int(col.min()), int(col.max())
            if emin == 0 and emax == 0:
                continue
            P = self.powers(s, emin, emax)
            tab = np.array([P[e] for e in range(emin, emax + 1)])
            acc = self.mul(acc, tab[col - emin])
        return acc.sum(axis=0)

def specialize_consts(f, consts, names=ALL):
    return laurent.specialize(f, consts, names)

class System:
    def __init__(self, consts, N=16):
        """consts: dict name->number for all 14 constants (float/Fraction)."""
        self.consts = dict(consts)
        self.N = N
        self.S = SeriesEval(N)
        nch = len(CHART)
        # field specialized: keep only chart exponents
        self.field = {}
        for k in CHART:
            f = laurent.specialize(L.field[k], {c: Fraction(consts[c]) for c in CONST})
            self.field[k] = compile_poly({ex[:nch]: co for ex, co in f.items()}, CHART)
        fA = laurent.specialize(L.A, {c: Fraction(consts[c]) for c in CONST})
        self.A = compile_poly({ex[:nch]: co for ex, co in fA.items()}, CHART)
        self.jet = {}
        names = ALL + JETS
        keep = [names.index(n) for n in CHART + JETS]
        for name in ROWS:
            f = laurent.specialize(L.jet[name], {c: Fraction(consts[c]) for c in CONST}, names)
            g = {}
            for ex, co in f.items():
                key = tuple(ex[i] for i in keep)
                g[key] = g.get(key, 0) + co
            self.jet[name] = compile_poly(g, CHART + JETS)

    def traj(self, P0, N=None):
        """Taylor series of the trajectory through P0 (array of 7 complex), order N."""
        N = N or self.N
        S = self.S
        ser = np.zeros((7, self.N), dtype=complex)
        ser[:, 0] = P0
        for k in range(N - 1):
            # compute D(P) to order k using current series, set coefficient k+1
            vals = [S.evalpoly(*self.field[x], list(ser)) for x in CHART]
            for i in range(7):
                ser[i, k + 1] = vals[i][k] / (k + 1)
        return ser

    def rows_series(self, P0, names=ROWS):
        """Series (in s) of the rows along the trajectory through P0. Valid to order N-1-4 (jets cost orders)."""
        S = self.S; N = self.N
        ser = self.traj(P0)
        u, v, e = ser[4], ser[5], ser[6]
        A = S.evalpoly(*self.A, list(ser))
        r = {2: A + e}; s = {2: A - e}
        def der(x):
            out = np.zeros(N, dtype=complex)
            out[:-1] = x[1:] * np.arange(1, N)
            return out
        for j in range(2, 6):
            r[j + 1] = der(r[j]) + S.mul(u, r[j])
            s[j + 1] = der(s[j]) + S.mul(v, s[j])
        jets = []
        for j in range(2, 7):
            jets += [r[j], s[j]]
        out = {}
        for name in names:
            out[name] = S.evalpoly(*self.jet[name], list(ser) + jets)
        return out   # valid coefficients: indices 0 .. N-6

def random_consts(seed, real=True):
    rng = np.random.default_rng(seed)
    c = {}
    for k in CONST:
        c[k] = Fraction(int(rng.integers(-9, 10)) or 1, int(rng.integers(1, 6)))
    return c

if __name__ == "__main__":
    import time
    c = random_consts(1)
    t0 = time.time()
    sysm = System(c, N=12)
    print("setup", time.time() - t0)
    rng = np.random.default_rng(0)
    P0 = rng.normal(size=7) + 0.3j * rng.normal(size=7)
    t0 = time.time()
    rs = sysm.rows_series(P0)
    print("rows eval", time.time() - t0)
    # check against exact evaluation at P0 (use rational point)
    Pq = [Fraction(int(rng.integers(-9, 10)) or 1, int(rng.integers(1, 6))) for _ in range(7)]
    pt = dict(zip(CHART, Pq)); pt.update(c)
    rs = sysm.rows_series(np.array([complex(x) for x in Pq]))
    for name in ROWS:
        ex = float(laurent.ev(L.chart[name], pt))
        print(name, ex, rs[name][0], abs(ex - rs[name][0]) / max(1, abs(ex)))
    # check derivative: D R0 exact vs series coeff 1
    DR0 = L.D(L.chart["R0_Xi"])
    print("DR0 terms", len(DR0), float(laurent.ev(DR0, pt)), rs["R0_Xi"][1])
