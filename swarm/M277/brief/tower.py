"""M277 brief, first test: local dimension of the P4 variety at known real families.

P4 in X151's polar chart (swarm/X151/polar.py, X87's direct exporter): state
(k, x, p, T, a, b, b1) with the rational flow D (Riccati, Q2 solved for Da, C32 solved for
D b1) and the residual R (Q3 after these eliminations).  A P4 solution is an orbit of D on
which R vanishes identically.

At a point z of a known P4 orbit, with its profile constants c, compute modulo a prime the
Jacobian of the jets R_j = (D^j R)(z)/j!, j = 0..m, with respect to
  - the 7 state coordinates (rank r_s; tangent dimension at fixed constants = 7 - r_s,
    the orbit direction is always in the kernel, so 1 means an isolated orbit);
  - state and the 12 constants nu, b20, b11, b02, c30, c21, c12, c03, j2, I2, I4, pp
    (rank r_a; tangent dimension of the whole P4 variety = 19 - r_a).
The values R_j(z) must vanish (self-check that z and c really solve P4).
Evidence: exact mod p; a tangent dimension is an upper bound for the local dimension.
"""
import sys
import numpy as np

sys.path.insert(0, "swarm/X151")
from polar import derive  # noqa: E402

P = 1000003
STATE = ["k", "x", "p", "T", "a", "b", "b1"]
CONST = ["nu", "b20", "b11", "b02", "c30", "c21", "c12", "c03", "j2", "I2", "I4", "pp"]
DIRS = STATE + CONST
ND = len(DIRS)


def inv(a):
    return pow(int(a) % P, P - 2, P)


def fq(c):
    return int(c.p) % P * inv(int(c.q)) % P


class Engine:
    def __init__(self, m):
        self.m = m
        self.r, fs = derive()
        self.R = fs["R"]
        self.names = self.r.names
        self.flow = {s: self.r.derivatives[s] for s in
                     ["k", "ki", "x", "p", "T", "G", "gi", "a", "b", "b1"]}
        self.polys = {name: self.terms(f) for name, f in
                      list(self.flow.items()) + [("R", self.R)]}
        used = set()
        for t in self.polys.values():
            for mon, _ in t:
                used |= {i for i, e in enumerate(mon) if e}
        allowed = set(STATE + CONST + ["ki", "G", "gi", "ni"])
        bad = [self.names[i] for i in used if self.names[i] not in allowed]
        assert not bad, bad

    def terms(self, f):
        return [(mon, fq(c)) for mon, c in f.to_dict().items()]

    # dual series: array (ND+1, m+1); row 0 value series, rows 1.. gradients
    def mul(self, X, Y):
        m1 = self.m + 1
        idx = np.subtract.outer(np.arange(m1), np.arange(m1))
        mask = idx >= 0
        def toe(a):
            t = np.where(mask, a[np.clip(idx, 0, None)], 0)
            return t
        TX = toe(X[0])
        TY = toe(Y[0])
        Z = np.empty_like(X)
        Z[0] = (TX @ Y[0]) % P
        Z[1:] = ((Y[1:] @ TX.T) % P + (X[1:] @ TY.T) % P) % P
        return Z

    def evaluate(self, name, series):
        cache = {}
        def pw(i, e):
            key = (i, e)
            if key not in cache:
                v = series[self.names[i]]
                cache[key] = v if e == 1 else self.mul(pw(i, e - 1), v)
            return cache[key]
        out = np.zeros((ND + 1, self.m + 1), dtype=np.int64)
        for mon, c in self.polys[name]:
            acc = None
            for i, e in enumerate(mon):
                if e:
                    acc = pw(i, e) if acc is None else self.mul(acc, pw(i, e))
            if acc is None:
                acc = np.zeros_like(out)
                acc[0, 0] = 1
            out = (out + c * acc) % P
        return out

    def run(self, point, consts):
        """point: dict of state values (k, x, p, T, a, b, b1) mod P; consts: dict of 12 constants."""
        m = self.m
        z = lambda: np.zeros((ND + 1, m + 1), dtype=np.int64)
        S = {}
        k, p, T = point["k"], point["p"], point["T"]
        G = (p * p + T * T) % P
        aux = {"ki": inv(k), "G": G, "gi": inv(G)}
        for s in STATE + ["ki", "G", "gi"]:
            S[s] = z()
            S[s][0, 0] = point[s] if s in point else aux[s]
        for i, s in enumerate(STATE):
            S[s][1 + i, 0] = 1
        S["ki"][1 + DIRS.index("k"), 0] = (-aux["ki"] * aux["ki"]) % P
        S["G"][1 + DIRS.index("p"), 0] = 2 * p % P
        S["G"][1 + DIRS.index("T"), 0] = 2 * T % P
        for d in ("p", "T"):
            S["gi"][1 + DIRS.index(d), 0] = (-aux["gi"] * aux["gi"] % P) * S["G"][1 + DIRS.index(d), 0] % P
        for i, s in enumerate(CONST):
            S[s] = z()
            S[s][0, 0] = consts[s] % P
            S[s][1 + len(STATE) + i, 0] = 1
        nu = consts["nu"] % P
        S["ni"] = z()
        S["ni"][0, 0] = inv(nu)
        S["ni"][1 + DIRS.index("nu"), 0] = (-inv(nu) * inv(nu)) % P
        for s in self.names:
            if s not in S:
                S[s] = z()
        flowvars = list(self.flow)
        for j in range(m):
            vals = {s: self.evaluate(s, S) for s in flowvars}
            for s in flowvars:
                S[s][:, j + 1] = vals[s][:, j] * inv(j + 1) % P
        Rs = self.evaluate("R", S)
        return Rs


def rank_mod(M):
    M = [list(map(int, row)) for row in M]
    rows, cols = len(M), len(M[0])
    rk, c = 0, 0
    for c in range(cols):
        piv = next((i for i in range(rk, rows) if M[i][c] % P), None)
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        iv = inv(M[rk][c])
        M[rk] = [v * iv % P for v in M[rk]]
        for i in range(rows):
            if i != rk and M[i][c] % P:
                f = M[i][c]
                M[i] = [(vi - f * vr) % P for vi, vr in zip(M[i], M[rk])]
        rk += 1
    return rk


def report(label, Rs, mlist):
    vals = [int(v) for v in Rs[0]]
    print(label, "R_j values (must be 0):", vals, flush=True)
    for m in mlist:
        J = Rs[1:, :m + 1].T  # rows j, cols directions
        rs = rank_mod(J[:, :len(STATE)])
        ra = rank_mod(J)
        print(f"  m={m:2d}: rank state {rs} (tangent dim at fixed constants {7 - rs}); "
              f"rank all {ra} (tangent dim with constants {ND - ra})", flush=True)
