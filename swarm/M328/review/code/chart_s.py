"""M297 referee. Independent chart at a divergent full-speed end, on X161's complex-disk rows (rows161.py).

Chart: s = 1/k exactly (so k = 1/s, L = s).  X161's variables: X = x = -n sigma, P0 = D log k, T0 = tau - I2.
  X  = j n (1 + x1 s + ... ),   P0 = -j n (1 + p1 s + ...),   Y = T0 + n s^2 = (T + v1 s + ...)/s.
  D = (D log s) s d/ds = -P0 * theta,  theta = s d/ds;  P_i = D^i P0, T_i = D^i T0.
Oscillators (index m, rates D co = -m n si, D si = m n co): w_g = co - j si = s^-m W_g, w_o = co + j si = s^m W_o,
  with theta W_g = m W_g pi/(1+pi), theta W_o = -m W_o pi/(1+pi), pi = P0/(-jn) - 1, W_g(0) = G_m, W_o(0) = O_m.
Riccati (X161): D X = X^2 + n^2 (1 + L^4) + 2 n L^2 T0.
Each row f is multiplied by s^w (w = 2,3,2,4,6,6 for Q,C,M,N,A,B); every monomial must then have order >= 0.
All arithmetic over F_p with j a square root of -1; n a fixed value.  No code from M297 is used.
"""
import pickle, re
from flint import nmod_mpoly_ctx

WEIGHT = dict(Q=2, C=3, M=2, N=4, A=6, B=6)
PROF = "b20 b11 b02 c30 c21 c12 e40 e31 e22 e13 e04 I2 I4 pp pp2".split()
PAIRS = [("a", "b", 1, "G1", "O1"), ("c", "d", 2, "G2", "O2"), ("a3", "b3", 1, "G3", "O3"), ("c3", "d3", 3, "G4", "O4")]


def sqrtm1(P):
    return next(x for x in range(2, P) if x * x % P == P - 1)


class Ser:
    """s^v * (c_0 + c_1 s + ... + c_R s^R), coefficients exact through relative order R."""
    __slots__ = ("v", "c")

    def __init__(self, v, c):
        self.v, self.c = v, c


class Chart:
    def __init__(self, ring, gens, N, jval, nval, Tval, suffix="", pairs=False, P=65537, subset="1234"):
        self.R, self.G, self.N, self.P = ring, gens, N, P
        self.j = jval % P
        self.zero, self.one = ring.constant(0), ring.constant(1)
        if nval == "sym":
            self.n_el, self.h_el = gens["n"], gens["h"]
            self.n = None
        else:
            self.n = nval % P
            self.n_el, self.h_el = ring.constant(self.n), ring.constant(pow(self.n, -1, P))
        jn = self.n_el * self.j
        G = gens
        sx = [self.one] + [G[f"x{i}{suffix}"] for i in range(1, N + 1)]
        sp = [self.one] + [G[f"p{i}{suffix}"] for i in range(1, N + 1)]
        sv = [ring.constant(Tval % P) if not isinstance(Tval, type(self.one)) else Tval] + \
             [G[f"v{i}{suffix}"] for i in range(1, N + 1)]
        self.X = Ser(0, [jn * c for c in sx])
        self.P0 = Ser(0, [-jn * c for c in sp])
        self.pi = [self.zero] + sp[1:]                       # pi = P0/(-jn) - 1
        Y = Ser(-1, sv)
        ns3 = [self.zero] * (N + 1)
        if 3 <= N:
            ns3[3] = self.n_el
        self.T0 = Ser(-1, [a - b for a, b in zip(sv, ns3)])   # T0 = Y - n s^2
        self.jets = {"P0": self.P0, "T0": self.T0}
        for i in range(1, 9):
            self.jets[f"P{i}"] = self.D(self.jets[f"P{i-1}"])
            self.jets[f"T{i}"] = self.D(self.jets[f"T{i-1}"])
        self.osc = {}
        if pairs:
            q = self.mul(Ser(0, self.pi), self.inv1(self.pi))   # pi/(1+pi)
            for co, si, m, gname, oname in PAIRS:
                if gname[1] not in subset:
                    continue
                Wg = self.solve_theta(G[gname + suffix], m, q.c)
                Wo = self.solve_theta(G[oname + suffix], -m, q.c)
                # co = (w_g + w_o)/2, si = j (w_g - w_o)/2 ; w_g = s^-m Wg, w_o = s^m Wo
                half = pow(2, -1, P)
                cc = [self.zero] * (N + 1)
                ss = [self.zero] * (N + 1)
                for i in range(N + 1):
                    cc[i] += half * Wg[i]
                    ss[i] += (self.j * half % P) * Wg[i]
                    if i + 2 * m <= N:
                        cc[i + 2 * m] += half * Wo[i]
                        ss[i + 2 * m] -= (self.j * half % P) * Wo[i]
                self.osc[co] = Ser(-m, cc)
                self.osc[si] = Ser(-m, ss)
        self.k = Ser(-1, [self.one] + [self.zero] * N)
        self.L = Ser(1, [self.one] + [self.zero] * N)

    def solve_theta(self, a0, m, q):
        """theta W = m W q (q = pi/(1+pi), q_0 = 0), W_0 = a0."""
        N, P = self.N, self.P
        W = [a0] + [self.zero] * N
        for r in range(1, N + 1):
            acc = self.zero
            for i in range(1, r + 1):
                acc += q[i] * W[r - i]
            W[r] = acc * (m * pow(r, -1, P) % P)
        return W

    def inv1(self, pi):
        """1/(1+pi) as a power series."""
        N = self.N
        out = [self.one] + [self.zero] * N
        for r in range(1, N + 1):
            acc = self.zero
            for i in range(1, r + 1):
                acc -= pi[i] * out[r - i]
            out[r] = acc
        return Ser(0, out)

    def mul(self, A, B):
        N = self.N
        out = [self.zero] * (N + 1)
        for i, a in enumerate(A.c):
            if a == 0:
                continue
            for k in range(N + 1 - i):
                if B.c[k] != 0:
                    out[i + k] += a * B.c[k]
        return Ser(A.v + B.v, out)

    def theta(self, A):
        return Ser(A.v, [((A.v + i) % self.P) * c for i, c in enumerate(A.c)])

    def D(self, A):
        t = self.mul(self.P0, self.theta(A))
        return Ser(t.v, [-c for c in t.c])

    def add(self, A, B):
        v = min(A.v, B.v)
        out = [self.zero] * (self.N + 1)
        for S in (A, B):
            for i, c in enumerate(S.c):
                if i + S.v - v <= self.N:
                    out[i + S.v - v] += c
        # truncation: exact through relative order N - (S.v - v) only for the higher-valuation summand
        return Ser(v, out)

    def riccati(self):
        """coefficients 0..N of D X - X^2 - n^2 (1 + L^4) - 2 n L^2 T0  (valuation 0)."""
        N, P, n = self.N, self.P, self.n_el
        lhs = self.D(self.X)
        X2 = self.mul(self.X, self.X)
        out = [a - b for a, b in zip(lhs.c, X2.c)]
        out[0] -= n * n
        if 4 <= N:
            out[4] -= n * n
        # 2 n L^2 T0 = 2 n s * (T0 s^{+1} series): L^2 T0 has valuation 1
        for i, c in enumerate(self.T0.c):
            if i + 1 <= N:
                out[i + 1] -= 2 * n * c
        return out


def load_rows(path="scratch/M328R_rows161.pkl"):
    return pickle.load(open(path, "rb"))


def evaluate(ch, poly_dict, names, w, pairs):
    """Series coefficients 0..N of s^w * f.  poly_dict: exponent tuple -> int coefficient mod p."""
    N, P = ch.N, ch.P
    idx = {nm: i for i, nm in enumerate(names)}
    total = [ch.zero] * (N + 1)
    cache = {}

    def power(name, e):
        key = (name, e)
        if key not in cache:
            base = series_of(name)
            cache[key] = base if e == 1 else ch.mul(power(name, e - 1), base)
        return cache[key]

    def series_of(name):
        if name in ch.jets:
            return ch.jets[name]
        if name == "X":
            return ch.X
        if name in ch.osc:
            return ch.osc[name]
        raise KeyError(name)

    nel, hel = ch.n_el, ch.h_el
    for mono, c in poly_dict.items():
        coef = c
        npow = 0
        v = w
        factors = []
        dead = False
        for i, e in enumerate(mono):
            if not e:
                continue
            nm = names[i]
            if nm == "k":
                v -= e
            elif nm == "L":
                v += e
            elif nm == "n":
                npow += e
            elif nm == "h":
                npow -= e
            elif nm in PROF:
                factors.append(("prof", nm, e))
            elif nm in ("a", "b", "c", "d", "a3", "b3", "c3", "d3"):
                if not pairs or nm not in ch.osc:
                    dead = True
                    break
                factors.append(("ser", nm, e))
            else:
                factors.append(("ser", nm, e))
        if dead or coef == 0:
            continue
        mon = ch.R.constant(coef) * (nel ** npow if npow >= 0 else hel ** (-npow))
        ser = None
        for kind, nm, e in factors:
            if kind == "prof":
                mon = mon * ch.G[nm] ** e
            else:
                sp_ = power(nm, e)
                ser = sp_ if ser is None else ch.mul(ser, sp_)
        if ser is None:
            ser = Ser(0, [ch.one] + [ch.zero] * N)
        order = v + ser.v
        assert order >= 0, ("negative order", order, mono)
        for i, cc in enumerate(ser.c):
            if order + i > N:
                break
            if cc != 0:
                total[order + i] += mon * cc
    return total
