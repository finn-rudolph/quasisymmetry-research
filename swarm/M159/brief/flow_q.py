"""M159 brief (REVIEW Next step 2): the referee's order-by-order coordinate-flow test, at the collision point q.
Chart a = 1, local (u, v, eta, h), q = 0; jets through degree n = 5 (126 monomials; X89 uses T_5 at q). F(z) =
sum_k z^k P_k (P_k = depth-k part at a general position, mod p). Seek h-preserving psi_k in m*Der with every z^k
coefficient (k <= K) of F_i(x + psi(z)) in I0 + m^(n+1), I0 = state limit. Particular solutions (free directions 0):
a failure after a solved order is only "not with these lower psi"; a failure at the first non-trivial order is a true
obstruction. Profiles: g = k = 0 (omF = 4, lFG = -2 omG, others random); g = 0, k != 0; g != 0 (random); zero.
Usage: flow_q.py <rowdir> [seed] [move]
"""
import random
import sys
from collections import Counter
from itertools import product
from math import factorial
from pathlib import Path

from flint import nmod_mat

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import radial_jets as RJ  # noqa: E402

n = 5
K = 7
MOVE = False  # allow fields with constant coefficients (the point moves along h = 0): argv[3] == 'move'
P = RJ.P
RJ.N = n
RJ.COLS = sorted((e for e in product(range(n + 1), repeat=4) if sum(e) <= n), key=lambda e: (sum(e), e))
RJ.IDX = {m: j for j, m in enumerate(RJ.COLS)}
COLS, IDX = RJ.COLS, RJ.IDX


def local_q(i, R, pos, prof):
    t, c, d = pos
    inv = lambda x: pow(x, P - 2, P)
    tp = lambda x, e: pow(x, e, P) if e >= 0 else pow(inv(x), -e, P)
    out = {}
    for ex, num, den in R:
        a, u, v, e = ex[3:7]
        h = RJ.DEG[i] - (a + u + v + 2 * e)
        m = (u, v, e, h)
        if sum(m) > n:
            continue
        val = num % P * inv(den % P) % P * tp(t, ex[0]) % P * tp(c, ex[1]) % P * tp(d, ex[2]) % P
        for k, x in enumerate(ex[7:]):
            if x:
                val = val * pow(prof[k], x, P) % P
        dp = RJ.depth(i, ex)
        f = out.setdefault(dp, {})
        f[m] = (f.get(m, 0) + val) % P
    return {dp: {m: x for m, x in f.items() if x} for dp, f in out.items()}


class Quot:
    def __init__(self, fs):
        M = RJ.matrix(RJ.multiples(fs))
        R, rk = M.rref()
        self.rows = []
        for r in range(rk):
            row = [int(R[r, c]) for c in range(len(COLS))]
            self.rows.append((next(c for c, x in enumerate(row) if x), row))
        piv = {p for p, _ in self.rows}
        self.free = [c for c in range(len(COLS)) if c not in piv]

    def red(self, f):
        vec = [0] * len(COLS)
        for m, x in f.items():
            vec[IDX[m]] = (vec[IDX[m]] + x) % P
        for pc, row in self.rows:
            x = vec[pc]
            if x:
                for c in range(pc, len(COLS)):
                    if row[c]:
                        vec[c] = (vec[c] - x * row[c]) % P
        return [vec[c] for c in self.free]


def deriv(f, j):
    o = {}
    for m, x in f.items():
        if m[j]:
            mm = list(m)
            mm[j] -= 1
            o[tuple(mm)] = x * m[j] % P
    return o


def mul(f, g):
    o = {}
    for m, x in f.items():
        for k, y in g.items():
            s = tuple(a + b for a, b in zip(m, k))
            if sum(s) <= n:
                o[s] = (o.get(s, 0) + x * y) % P
    return {k: v for k, v in o.items() if v}


def taylor(Pf, psis):
    terms = [(Pf, {(0, 0, 0, 0): 1})]
    for psi in psis:
        new = []
        for Qf, coef in terms:
            for j in range(4):
                if psi[j]:
                    new.append((deriv(Qf, j), mul(coef, psi[j])))
        terms = new
    o = {}
    for Qf, coef in terms:
        for m, x in mul(Qf, coef).items():
            o[m] = (o.get(m, 0) + x) % P
    return o


def run(rows, pos, prof, label):
    L = [local_q(i, R, pos, prof) for i, R in enumerate(rows)]
    Pk = {k: [l.get(k, {}) for l in L] for k in range(K + 1)}
    P0 = Pk[0]
    assert all((0, 0, 0, 0) not in f for f in P0), "state limit does not vanish at q"
    Q = Quot(P0)
    labels, V = [], []
    for j in range(4):
        dP = [deriv(f, j) for f in P0]
        for al in COLS:
            if (j == 3 and al[3] == 0) or (sum(al) == 0 and not MOVE):
                continue
            vec = []
            for g in dP:
                vec += Q.red(RJ.mul_trunc(g, al))
            V.append(vec)
            labels.append((j, al))
    Vm = nmod_mat(len(V[0]), len(V), P)
    for c, vec in enumerate(V):
        for r, x in enumerate(vec):
            if x:
                Vm[r, c] = x
    orbit = Vm.rank()
    psi, log = {}, []
    inv = lambda x: pow(x, P - 2, P)
    for k in range(1, K + 1):
        known = []
        for i in range(24):
            o = dict(Pk[k][i])
            for l in range(k):
                rest = k - l

                def comps(r, mn):
                    if r == 0:
                        yield []
                        return
                    for a in range(mn, r + 1):
                        if a in psi:
                            for c in comps(r - a, a):
                                yield [a] + c
                for parts in comps(rest, 1):
                    if not parts:
                        continue
                    den = 1
                    for v in Counter(parts).values():
                        den *= factorial(v)
                    for m, x in taylor(Pk[l][i], [psi[a] for a in parts]).items():
                        o[m] = (o.get(m, 0) + x * inv(den)) % P
            known.append(o)
        tgt = []
        for f in known:
            tgt += [(-x) % P for x in Q.red(f)]
        if not any(tgt):
            psi[k] = [{} for _ in range(4)]
            log.append(f"{k}:0")
            continue
        M = nmod_mat(len(tgt), len(V) + 1, P)
        for c, vec in enumerate(V):
            for r, x in enumerate(vec):
                if x:
                    M[r, c] = x
        for r, x in enumerate(tgt):
            if x:
                M[r, len(V)] = x
        R, rk = M.rref()
        s = [{} for _ in range(4)]
        ok = True
        for r in range(rk):
            row = [int(R[r, c]) for c in range(len(V) + 1)]
            piv = next(c for c, x in enumerate(row) if x)
            if piv == len(V):
                ok = False
                break
            if row[len(V)]:
                j, al = labels[piv]
                s[j][al] = row[len(V)]
        if not ok:
            const = any((0, 0, 0, 0) in f for f in known)
            log.append(f"{k}:OBSTRUCTED{' (constant term: the point moves)' if const else ''}")
            break
        psi[k] = s
        log.append(f"{k}:solved")
    print(f"[{label}] q: orbit tangent rank {orbit}; flow through z^{K}: {' '.join(log)}", flush=True)


if __name__ == "__main__":
    rows = [RJ.load(sys.argv[1], i) for i in range(24)]
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 11
    MOVE = len(sys.argv) > 3 and sys.argv[3] == "move"
    print(f"fields with constant coefficients allowed: {MOVE}", flush=True)
    rng = random.Random(seed)
    q = lambda: rng.randint(2, P - 2)
    pos = (q(), q(), q())
    rnd = [q() for _ in RJ.PROF]
    iF, iFG, iG = RJ.PROF.index("omF"), RJ.PROF.index("lFG"), RJ.PROF.index("omG")
    g0 = list(rnd)
    g0[iF] = 4
    gk0 = list(g0)
    gk0[iFG] = (-2 * gk0[iG]) % P
    for label, prof in (("g = k = 0", gk0), ("g = 0, k != 0", g0), ("random (g != 0)", rnd), ("zero profile (g = -4)", [0] * 13)):
        run(rows, pos, prof, label)
