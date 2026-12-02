"""M132: EXACT check of the candidate over the number field Q(sqrt D, i) (no prime, no rounding).
The point (exact_point.json: every coordinate a + b sqrt(D), k = 1 chart; gam, bet themselves lie in
Q(sqrt D)(sqrt(gam^2)) -- see below) is plugged into the level-<=4 field (X64 export r4_exact.json, via hz.Model) and
X^j Xi_4 is computed exactly by Hurwitz series for j = 0..N.

gam and bet: only gam^2, bet^2, gam*bet are in Q(sqrt D). The conditions on Fix are invariant under the sign group,
so they are polynomials in (gam^2, bet^2, gam*bet, ...) -- but the state K, g, Q needs gam, bet themselves. We use the
dilation instead: k = gam/ (gam*bet) * bet ... simpler: choose the chart bet' = 1 by the dilation lambda = 1/bet
(k -> k/bet, gam -> gam/bet^2, bet -> 1, rho -> rho/bet^2, constants by weight). Then all state values are
k = 1/bet (still not in the field) ... so instead we use the weight-invariant chart k^2 = X, gam*k*bet = Z:
the dilation lambda = mu with mu^2 = 1/(k^2) is not available either. We therefore work in the field
L = Q(sqrt D, i, s) with s = gam (s^2 = gam^2 in Q(sqrt D)), bet = (gam*bet)/s. L has degree 8; elements are
fmpq_poly in a primitive element. To keep it simple we represent L = F(s) with F = Q(sqrt D, i) as pairs
(u, v) = u + v s, s^2 = G in F, and F elements as fmpq_poly mod the quartic minimal polynomial of theta = sqrt(D) + i.
Usage: python exact_check.py N [EMB=1]   (EMB: which sqrt(D) the exact_point.json formulas use; both conjugates
are checked if EMB=0)
"""
import json, sys, time
from fractions import Fraction
from math import comb
from pathlib import Path
from flint import fmpq_poly, fmpq

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import hz

N = int(sys.argv[1]) if len(sys.argv) > 1 else 20
EMBS = [int(sys.argv[2])] if len(sys.argv) > 2 and sys.argv[2] != '0' else [1, -1]
ex = json.loads((HERE / 'exact_point.json').read_text())
D = ex['D']
# F = Q(theta), theta = sqrt(D) + i, min poly m(t) = t^4 - 2(D-1) t^2 + (D+1)^2
m = fmpq_poly([(D + 1) ** 2, 0, -2 * (D - 1), 0, 1])
th = fmpq_poly([0, 1])
th3 = fmpq_poly([0, 0, 0, 1])
Ielt = (th3 - (D - 3) * th) / (2 * D + 2)
assert (Ielt * Ielt + 1) % m == 0
SQ = th - Ielt
assert (SQ * SQ - D) % m == 0
ZERO = fmpq_poly([])
ONE = fmpq_poly([1])


class L:
    """u + v s, s^2 = G; u, v in F = Q[t]/m"""
    __slots__ = ('u', 'v')
    G = None

    def __init__(self, u, v=ZERO):
        self.u, self.v = u, v

    def __add__(a, b):
        return L(a.u + b.u, a.v + b.v)

    def __sub__(a, b):
        return L(a.u - b.u, a.v - b.v)

    def __mul__(a, b):
        if isinstance(b, L):
            uu = a.u * b.u
            vv = a.v * b.v
            if vv:
                uu = uu + vv * L.G
            return L(uu % m, (a.u * b.v + a.v * b.u) % m)
        return L(a.u * b, a.v * b)

    def iszero(a):
        return a.u == 0 and a.v == 0

    def inv(a):
        # 1/(u + v s) = (u - v s)/(u^2 - v^2 G); invert in F by xgcd with m
        n = (a.u * a.u - a.v * a.v * L.G) % m
        g, x, y = n.xgcd(m)
        assert g == 1
        x = x % m
        return L((a.u * x) % m, (-a.v * x) % m)


def Fval(name, emb):
    a, b, _ = ex['coords'][name]
    return fmpq_poly([fmpq(Fraction(a).numerator, Fraction(a).denominator)]) + \
        SQ * fmpq(emb * Fraction(b).numerator, Fraction(b).denominator)


def run(emb):
    t0 = time.time()
    G = Fval('gam*gam', emb) % m
    L.G = G
    s = L(ZERO, ONE)                       # gam
    gb = L(Fval('gam*bet', emb) % m)
    # bet = (gam*bet)/gam = (gam*bet) * gam / gam^2
    Ginv = L(G).inv()
    bet = gb * s * Ginv
    assert ((bet * bet) - L(Fval('bet*bet', emb) % m)).iszero(), 'bet^2 mismatch'
    I = L(Ielt % m)
    rho = L(Fval('rho', emb) % m)
    cons = [Fval(k, emb) % m for k in ('hF', 'hFF', 'omF', 'lFF', 'lGG')]
    x0 = [L(ONE), L(ONE), I * s, I * s * fmpq(-1), I * bet, I * bet * fmpq(-1), rho, rho, L(ZERO)]
    # specialise polynomial coefficients exactly
    mdl = hz.Model()
    spec = []
    for P in mdl.polys:
        rows = []
        for mono, d in P.items():
            v = ZERO
            for ce, (a, b) in d.items():
                w = ONE
                for ci, e in zip(cons, ce):
                    for _ in range(e):
                        w = (w * ci) % m
                cf = fmpq(a.numerator, a.denominator) + 0 * Ielt
                v = v + w * (fmpq_poly([fmpq(a.numerator, a.denominator)]) + Ielt * fmpq(b.numerator, b.denominator))
            v = v % m
            if v != 0:
                rows.append((mdl.index[mono] if mono != mdl.one else -1, L(v)))
        spec.append(rows)
    nodes = [(mdl.index[par] if par != mdl.one else -1, a) for (par, a) in (mdl._parent(mm) for mm in mdl.order)]
    A = [[v] for v in x0] + [[] for _ in range(4)]
    S = [[] for _ in nodes]
    xi = []
    for n in range(N + 1):
        Cn = [comb(n, j) for j in range(n + 1)]
        for a, b in hz.INVBASE.items():
            base = A[b]
            if n == 0:
                A[a].append(base[0].inv())
            else:
                r = A[a]
                acc = L(ZERO)
                for j in range(1, n + 1):
                    acc = acc + base[j] * r[n - j] * Cn[j]
                r.append((r[0] * acc) * (-1))
        for k, (pi, a) in enumerate(nodes):
            Aa = A[a]
            if pi < 0:
                S[k].append(Aa[n])
            else:
                P = S[pi]
                acc = L(ZERO)
                for j in range(n + 1):
                    if not P[j].iszero() and not Aa[n - j].iszero():
                        acc = acc + (P[j] * Aa[n - j]) * Cn[j]
                S[k].append(acc)
        vals = []
        for rows in spec:
            t = L(ZERO)
            for idx, v in rows:
                if idx >= 0:
                    if not S[idx][n].iszero():
                        t = t + v * S[idx][n]
                elif n == 0:
                    t = t + v
            vals.append(t)
        xi.append(vals[9])
        if n < N:
            for i in range(9):
                A[i].append(vals[i])
        print('  emb %+d: order %d done, X^%d Xi_4 %s (%.0fs)' % (emb, n, n, 'ZERO' if vals[9].iszero() else 'nonzero',
                                                                  time.time() - t0), flush=True)
    return xi


for emb in EMBS:
    xi = run(emb)
    zeros = [j for j in range(N + 1) if xi[j].iszero()]
    print('embedding %+d: X^j Xi_4 exactly zero for j in %s; nonzero for j in %s' % (
        emb, zeros, [j for j in range(N + 1) if j not in zeros]))
    if not xi[0].iszero():
        print('  Xi_4 itself =', xi[0].u, '+ s*(', xi[0].v, ')  [t = sqrt(D)+i]')
