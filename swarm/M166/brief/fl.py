# Copy of swarm/M163/lane/work/fl.py (M163, exact toolkit), unchanged except that the rows are read from the tracked
# swarm/M146/attach/rows/ (identical to swarm/M163/lane/rows/ up to comment lines; checked 8 Dec), so that it runs on a
# clean checkout (the cluster).
"""Exact toolkit with python-flint: Laurent polynomials in t,c,d (as N / t^i c^j d^k), constants optionally numeric."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "M146", "attach", "rows"))
import laurent
from fractions import Fraction
import flint
from flint import fmpq_mpoly_ctx, fmpq, Ordering

ROWDIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "M146", "attach", "rows")
LD = laurent.load(ROWDIR)
CHART, CONST, ALL, ROWS = laurent.CHART, laurent.CONST, laurent.ALL, laurent.ROWS

class Sys:
    """Ring Q[chart + free constants]; Laurent elements are pairs (num, (i,j,k)) meaning num / (t^i c^j d^k)."""
    def __init__(self, consts=None, free=()):
        """consts: dict of numeric values for the constants not in `free`; free: tuple of constant names kept symbolic."""
        self.free = tuple(free)
        self.consts = {k: Fraction(v) for k, v in (consts or {}).items() if k not in self.free}
        assert set(self.consts) | set(self.free) == set(CONST), "all constants must be numeric or free"
        self.names = CHART + self.free
        self.ctx = fmpq_mpoly_ctx.get(self.names, Ordering.degrevlex)
        self.g = dict(zip(self.names, self.ctx.gens()))
        self.field = {x: self.conv(LD.field[x]) for x in CHART}
        self.A = self.conv(LD.A)
        self.rows = {n: self.conv(LD.chart[n]) for n in ROWS}

    def conv(self, f):
        """laurent dict (over ALL) -> (num, shift)"""
        f = laurent.specialize(f, self.consts) if self.consts else f
        idx = [ALL.index(n) for n in self.names]
        sh = [0, 0, 0]
        for ex in f:
            for q in range(3):
                sh[q] = max(sh[q], -ex[q])
        d = {}
        for ex, co in f.items():
            key = [ex[i] for i in idx]
            for q in range(3):
                key[q] += sh[q]
            key = tuple(key)
            d[key] = d.get(key, 0) + fmpq(co.numerator, co.denominator)
        return self.norm((self.ctx.from_dict(d), tuple(sh)))

    def norm(self, x):
        num, sh = x
        if num == 0:
            return (num, (0, 0, 0))
        sh = list(sh)
        # cancel common powers of t,c,d
        for q, nm in enumerate(("t", "c", "d")):
            if sh[q] > 0:
                m = min(e[q] for e in num.monoms())
                k = min(m, sh[q])
                if k > 0:
                    num = self.div_mono(num, q, k)
                    sh[q] -= k
        return (num, tuple(sh))

    def div_mono(self, num, q, k):
        d = {}
        for e, c in zip(num.monoms(), num.coeffs()):
            e = list(e); e[q] -= k
            d[tuple(e)] = c
        return self.ctx.from_dict(d)

    def mono(self, sh):
        return self.g["t"] ** sh[0] * self.g["c"] ** sh[1] * self.g["d"] ** sh[2]

    def add(self, x, y, s=1):
        (n1, s1), (n2, s2) = x, y
        sh = tuple(max(a, b) for a, b in zip(s1, s2))
        m1 = self.mono(tuple(a - b for a, b in zip(sh, s1)))
        m2 = self.mono(tuple(a - b for a, b in zip(sh, s2)))
        return self.norm((n1 * m1 + s * n2 * m2, sh))

    def mul(self, x, y):
        return self.norm((x[0] * y[0], tuple(a + b for a, b in zip(x[1], y[1]))))

    def D(self, x):
        num, sh = x
        out = (self.ctx.from_dict({}), (0, 0, 0))
        for i, v in enumerate(CHART):
            dn = num.derivative(i)
            if dn != 0:
                out = self.add(out, self.mul((dn, sh), self.field[v]))
        # - num * D(M)/M / M,  D(M)/M = i Dt/t + j Dc/c + k Dd/d
        for q, v in enumerate(("t", "c", "d")):
            if sh[q]:
                logd = self.mul(self.field[v], (self.ctx.from_dict({tuple([0]*len(self.names)): 1}), tuple(1 if r == q else 0 for r in range(3))))
                out = self.add(out, self.mul((num * sh[q], sh), logd), -1)
        return out

    def const(self, c):
        return (self.ctx.from_dict({tuple([0]*len(self.names)): fmpq(Fraction(c).numerator, Fraction(c).denominator)}), (0, 0, 0))

    def var(self, n):
        return (self.g[n], (0, 0, 0))

def random_consts(seed):
    import random
    rnd = random.Random(seed)
    return {k: Fraction(rnd.randint(-9, 9) or 1, rnd.randint(1, 5)) for k in CONST}

if __name__ == "__main__":
    import time
    c = random_consts(1)
    S = Sys(c)
    t0 = time.time()
    x = S.rows["R0_Xi"]
    print("R0 terms", len(x[0]), x[1])
    for k in range(1, 5):
        x = S.D(x)
        print("D^%d R0: terms %d, shift %s, total deg %d, time %.1f" % (k, len(x[0]), x[1], x[0].total_degree(), time.time() - t0))
        if k <= 2:
            t1 = time.time()
            fac = x[0].factor()
            print("   factor:", [(len(f), m) for f, m in fac[1]], "time %.1f" % (time.time() - t1))
