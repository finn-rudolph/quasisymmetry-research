"""M154 second derivation (fork): own series engine on the STATEMENT's chart files (swarm/M146/attach/rows/).

No code of the first test's engine (swarm/X78/review/cont/wall/own_engine.py) and none of its raw rows
(X64 C3.txt, X73 res_L45.json) are used.  Source: field.txt (A, D_e) and rows_jet.txt (R0_Xi, R1_W12, ..., R7_H40).

Dictionary (statement <-> wall prime), beta = b = -dl/2:
  t = T^2,  a = x + b T^2  (x = a + dl t/2),  l = -Dt/t = 2(x - c - d),
  z = 2(c - d) - b t,  Z = T z,  sigma = dl t + 2(c - d) = z - b t = Z/T - b T^2,
  c = Z/(4T) + (x - l/2)/2 + b T^2/4,  d = -Z/(4T) + (x - l/2)/2 - b T^2/4,
  D T = -l T/2,  D x = h - x^2 + b T Z  (from D a and D t of the statement),  D l_k = l_{k+1},  D Z_k = Z_{k+1},
  Q_0 = c, Q_{j+1} = (D - sigma) Q_j,  Qb_0 = d, Qb_{j+1} = (D + sigma) Qb_j,
  u = r_1 = Q_1/c, r_j = Q_j/c, v = s_1 = Qb_1/d, s_j = Qb_j/d, eta = (r_2 - s_2)/2.
Equations evaluated (each multiplied by c^Nc d^Nd to clear the inverse powers of c, d; these are units times T^-1):
  E1 = r_2 + s_2 - 2A                      (D u + u^2 + D v + v^2 = 2A)
  E2 = (r_3 - u r_2 - s_3 + v s_2)/2 - D_e (D eta = D_e, eta = (r_2 - s_2)/2)
  R0..R7 of rows_jet.txt.
Series: truncated Laurent series in T, N+1 layers above the nominal minimum of each product (nominal orders:
  T: 1, c, d, sigma: -1, Q_j: -1-j), coefficients exact in Q[x, b, h, l_k, Z_k, profiles] (python-flint).
"""
import re
import sys
import time
from fractions import Fraction
from pathlib import Path
from flint import fmpq, fmpq_mpoly_ctx

SRC = Path("swarm/M146/attach/rows")
PROF = "hFF hFFF hFFFF omF omG lFF lFG lGG mFFF mFFG mFGG mGGG".split()
NJ = 9
NAMES = ["x", "b", "h"] + [f"l{k}" for k in range(NJ)] + [f"Z{k}" for k in range(NJ)] + PROF
RING = fmpq_mpoly_ctx.get(tuple(NAMES))
G = dict(zip(NAMES, RING.gens()))
ZERO, ONE = RING.constant(0), RING.constant(1)
IX = NAMES.index("x")


class Ser:
    __slots__ = ("m", "c")

    def __init__(self, m, c, N):
        c = list(c)[:N + 1]
        self.m, self.c = m, c + [ZERO] * (N + 1 - len(c))


class Eng:
    def __init__(self, N):
        self.N = N

    def S(self, m, c):
        return Ser(m, c, self.N)

    def add(self, a, b, sb=1):
        m = min(a.m, b.m)
        c = [ZERO] * (self.N + 1)
        for s, w in ((a, 1), (b, sb)):
            sh = s.m - m
            for i, p in enumerate(s.c):
                if p and i + sh <= self.N:
                    c[i + sh] = c[i + sh] + w * p
        return Ser(m, c, self.N)

    def scal(self, a, p):
        return Ser(a.m, [p * q for q in a.c], self.N)

    def mul(self, a, b):
        c = [ZERO] * (self.N + 1)
        for i, p in enumerate(a.c):
            if not p:
                continue
            for j in range(self.N + 1 - i):
                q = b.c[j]
                if q:
                    c[i + j] = c[i + j] + p * q
        return Ser(a.m + b.m, c, self.N)

    def D(self, s):
        """D on a series: D T = -l0 T/2, D x = h - x^2 + b T Z0, jets shift."""
        c = [ZERO] * (self.N + 2)
        for i, p in enumerate(s.c):
            if not p:
                continue
            e = s.m + i
            d0 = fmpq(-e, 2) * G["l0"] * p
            for k in range(NJ - 1):
                for st in ("l", "Z"):
                    dp = p.derivative(NAMES.index(f"{st}{k}"))
                    if dp:
                        d0 = d0 + dp * G[f"{st}{k+1}"]
            px = p.derivative(IX)
            if px:
                d0 = d0 + px * (G["h"] - G["x"] * G["x"])
                c[i + 1] = c[i + 1] + px * G["b"] * G["Z0"]
            c[i] = c[i] + d0
        return Ser(s.m, c, self.N)


def parse(txt):
    """Singular-syntax polynomial -> list of (Fraction, {var: exponent}); ti, ci, di are inverse powers."""
    out = []
    txt = txt.replace(" ", "")
    for tok in re.findall(r"[+-]?[^+-]+", txt):
        sign = -1 if tok[0] == "-" else 1
        tok = tok.lstrip("+-")
        co = Fraction(sign)
        ex = {}
        for f in tok.split("*"):
            if f[0].isdigit():
                co *= Fraction(f)
                continue
            k, _, e = f.partition("^")
            e = int(e) if e else 1
            if k in ("ti", "ci", "di"):
                k, e = k[0], -e
            ex[k] = ex.get(k, 0) + e
        out.append((co, ex))
    return out


def read(path):
    out = {}
    for line in Path(path).read_text().splitlines():
        if line.startswith("poly "):
            lhs, rhs = line.split(" = ", 1)
            out[lhs[5:].strip()] = parse(rhs.rstrip(";"))
    return out


def build(N):
    eng = Eng(N)
    x, b, l0, Z0 = G["x"], G["b"], G["l0"], G["Z0"]
    half = fmpq(1, 2)
    S_ = (x - half * l0) * half
    c = eng.S(-1, [fmpq(1, 4) * Z0, S_, ZERO, fmpq(1, 4) * b])
    d = eng.S(-1, [fmpq(-1, 4) * Z0, S_, ZERO, fmpq(-1, 4) * b])
    sig = eng.S(-1, [Z0, ZERO, ZERO, -b])
    val = {"t": eng.S(2, [ONE]), "ti": eng.S(-2, [ONE]), "a": eng.S(0, [x, ZERO, b]), "c": c, "d": d}
    q, qb = c, d
    for j in range(7):
        val[f"Q{j}"], val[f"Qb{j}"] = q, qb
        q = eng.add(eng.D(q), eng.mul(sig, q), -1)
        qb = eng.add(eng.D(qb), eng.mul(sig, qb), 1)
    # numerator of eta = (Q2 d - Qb2 c)/(2 c d)
    val["Ne"] = eng.scal(eng.add(eng.mul(val["Q2"], d), eng.mul(val["Qb2"], c), -1), ONE * half)
    return eng, val


def evaluate(eng, val, monos):
    """Row (list of (coeff, exps)) times c^Nc d^Nd as a series; returns (series, Nc, Nd)."""
    items = []
    for co, ex in monos:
        pref = ONE * fmpq(co.numerator, co.denominator)
        keys = []
        cp = dp = 0
        for k, e in ex.items():
            if k == "dl":
                pref = pref * (fmpq(-2) * G["b"]) ** e
            elif k == "hF":
                pref = pref * G["h"] ** e
            elif k in PROF:
                pref = pref * G[k] ** e
            elif k == "t":
                keys += (["t"] * e) if e > 0 else (["ti"] * (-e))
            elif k == "a":
                keys += ["a"] * e
            elif k == "c":
                cp += e
            elif k == "d":
                dp += e
            elif k == "u":
                keys += ["Q1"] * e
                cp -= e
            elif k == "v":
                keys += ["Qb1"] * e
                dp -= e
            elif k == "e":
                keys += ["Ne"] * e
                cp -= e
                dp -= e
            elif k[0] == "r":
                keys += [f"Q{k[1:]}"] * e
                cp -= e
            elif k[0] == "s":
                keys += [f"Qb{k[1:]}"] * e
                dp -= e
            else:
                raise ValueError(k)
        items.append((pref, keys, cp, dp))
    Nc = max(0, -min(i[2] for i in items))
    Nd = max(0, -min(i[3] for i in items))
    groups = {}
    for pref, keys, cp, dp in items:
        k = tuple(sorted(keys + ["c"] * (cp + Nc) + ["d"] * (dp + Nd)))
        groups[k] = groups.get(k, ZERO) + pref
    cache = {}

    def prod(k):
        if k in cache:
            return cache[k]
        r = eng.S(0, [ONE]) if not k else eng.mul(prod(k[:-1]), val[k[-1]])
        cache[k] = r
        return r
    total = None
    for k in sorted(groups):
        pref = groups[k]
        if not pref:
            continue
        s = eng.scal(prod(k), pref)
        total = s if total is None else eng.add(total, s)
    return total, Nc, Nd


def equations():
    fld = read(SRC / "field.txt")
    rows = read(SRC / "rows_jet.txt")
    eqs = {}
    eqs["E1_A"] = [(Fraction(1), {"r2": 1}), (Fraction(1), {"s2": 1})] + [(-2 * c, e) for c, e in fld["A"]]
    h = Fraction(1, 2)
    eqs["E2_De"] = [(h, {"r3": 1}), (-h, {"u": 1, "r2": 1}), (-h, {"s3": 1}), (h, {"v": 1, "s2": 1})] \
        + [(-c, e) for c, e in fld["D_e"]]
    for k in ("R0_Xi", "R1_W12", "R2_W21", "R3_H04", "R4_H13", "R5_H22", "R6_H31", "R7_H40"):
        eqs[k] = rows[k]
    return eqs


def pstr(p):
    """flint polynomial -> sympy-readable string."""
    terms = []
    for ex, co in p.to_dict().items():
        t = [f"({co.p}/{co.q})" if co.q != 1 else f"({co.p})"]
        for n, e in zip(NAMES, ex):
            if e:
                t.append(n if e == 1 else f"{n}**{e}")
        terms.append("*".join(t))
    return " + ".join(terms) if terms else "0"
