"""M297. Local series of the six P5 rows at a divergent full-speed end.

Chart (as X312 shared.py / onephase.md): partial = D/(j n) = t d/dt, H = 1/k = t Z,
x = j n X, p = j n U, V = H Y.  Full speed: X -> 1, U -> 0, V -> T (T^2 = g).
Rows from X162's Cartesian exporter (reduced, width 6): Q,C,M,N,A,B with
maximal k-weights 2,3,2,4,6,6; each is multiplied by H^w.
Pairs: each pair (a,b) etc. is given as its t-lift a*t^s (s = growth in k).
"""
import sys
sys.path.insert(0, "swarm/X162")
from cartesian import raw, reduced, names
from flint import fmpq_mpoly_ctx, fmpq

WEIGHT = dict(Q=2, C=3, M=2, N=4, A=6, B=6)
_TAB = None


def table():
    global _TAB
    if _TAB is None:
        _TAB = reduced(raw(), width=6)
    return _TAB


class Series:
    """Truncated series in t with coefficients in a flint mpoly ring, reduced by rules."""

    def __init__(self, ring, N, rules):
        self.r, self.N, self.rules = ring, N, rules
        self.zero, self.one = ring.constant(0), ring.constant(1)

    def red(self, f):
        for p in self.rules:
            f = f % p
        return f

    def mul(self, A, B):
        N = self.N
        out = [self.zero] * (N + 1)
        for i, a in enumerate(A):
            if not a:
                continue
            for k in range(0, N + 1 - i):
                b = B[k]
                if b:
                    out[i + k] += a * b
        return [self.red(c) for c in out]

    def add(self, A, B):
        return [self.red(a + b) for a, b in zip(A, B)]

    def scal(self, c, A):
        return [self.red(c * a) for a in A]

    def d(self, A):  # t d/dt
        return [self.red(i * a) for i, a in enumerate(A)]

    def const(self, c):
        return [self.red(self.r.constant(0) + c)] + [self.zero] * self.N

    def shift(self, A, s):  # multiply by t^s, s >= 0
        return ([self.zero] * s + list(A))[: self.N + 1]


def build_chart(S, X, U, V, njet=8):
    """Return Z, H and jet series: P_i = (jn)^{i+1} d^i U,  H*T_i = (jn)^i V_i."""
    N = S.N
    alpha = S.add(S.add(X, S.scal(-1, U)), S.const(-1))  # X-U-1
    Z = [S.one] + [S.zero] * N
    for m in range(1, N + 1):
        acc = S.zero
        for i in range(1, m + 1):
            acc += alpha[i] * Z[m - i]
        Z[m] = S.red(acc * fmpq(1, m))
    Ui, Vi = [U], [V]
    XU = S.add(X, S.scal(-1, U))
    for i in range(njet):
        Ui.append(S.d(Ui[-1]))
        Vi.append(S.add(S.d(Vi[-1]), S.scal(-1, S.mul(XU, Vi[-1]))))
    return Z, Ui, Vi, alpha


def evaluate(S, f, w, mp, Zpow, shift=0, growth=None):
    """Series of t^shift * H^w * f, with H = t Z.  mp: name -> series (k,ki,T-jets handled by weight).

    growth: name -> s, the substituted series for that name is (value * t^s)."""
    growth = growth or {}
    ik, iki = names.index("k"), names.index("ki")
    cache = {}

    def power(name, e):
        key = (name, e)
        if key not in cache:
            if e == 1:
                cache[key] = mp[name]
            else:
                cache[key] = S.mul(power(name, e - 1), mp[name])
        return cache[key]

    total = [S.zero] * (S.N + 1)
    for mono, c in f.to_dict().items():
        e = dict((names[i], q) for i, q in enumerate(mono) if q)
        d = w + e.pop("ki", 0) - e.pop("k", 0) - sum(q for s, q in e.items() if s.startswith("T"))
        assert d >= 0, (d, e)
        order = d + shift - sum(growth.get(s, 0) * q for s, q in e.items())
        assert order >= 0, ("negative order", order, e)
        if order > S.N:
            continue
        val = S.shift(Zpow[d], order)
        dead = False
        for s, q in e.items():
            if s not in mp:
                raise KeyError(s)
            ser = mp[s]
            if ser is None:
                dead = True
                break
            val = S.mul(val, power(s, q))
            if not any(val):
                dead = True
                break
        if dead:
            continue
        total = [S.red(a + c * b) for a, b in zip(total, val)]
    return total
