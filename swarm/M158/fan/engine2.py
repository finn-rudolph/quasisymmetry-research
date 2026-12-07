"""M158 engine 2: the same groups from the FRAME rows at the section K = 1 (canonical chart t, c, d, a), with
symbolic exponents and Euler jets.  Independent of own_engine.py (engine 1) from the raw rows on: own parser of
swarm/X64/lane/polys/C3.txt and swarm/X73/brief/res_L45.json, the section of M157's fj.py (K0 = u0 = 1, Kb0 = 1/t,
ub0 = t, g0 = a, gb0 = (a + dl t)/t, Q_j = t c_[j], Qb_j = d_[j]/t, I = 1, twisted jets c_[j+1] = D c_[j] - sigma c_[j],
d_[j+1] = D d_[j] + sigma d_[j], sigma = dl t + 2(c - d)), and its own derivation:
  curve place, T = sqrt t, D T = -(l/2) T (from D t = -l t), POLE orders (m, d, w) of x, l, z;
  x = T^-m xi with D x = h - a^2 - 2 c dl t - (dl/2) l t (the canonical field D_a plus (dl/2) D t; xi has no jets),
  l = T^-d lam0, z = T^-w zet0 with Euler jets lam_j = theta^j lam0, zet_j (theta = T d/dT), D = -(1/2) T^-d lam0 theta;
  a = x - dl t/2, c + d = x - l/2, c - d = (z - dl t/2)/2.
Every quantity is a finite sum of T^-(c0 + cm m + cd d + cw w) * polynomial; the FRAME quantities are computed
exactly with jets, then their limits are taken per key (jets -> 0, xi -> X, lam0 -> L, zet0 -> Z, dl -> -2b) and KEPT
even when zero; rows are products of limits (the limit of a product is the product of the limits, key by key).
Output: {row: {key: limit polynomial}} in the variables of fanlib (X L Z m d w b h profiles), pickled to
scratch/M158/engine2_groups.pkl, and a comparison with engine 1: for each row, an offset of c0 and a constant factor
such that the two group dictionaries agree exactly.
Usage: swarm/sw run M158 swarm/M158/fan/engine2.py [rows]
"""
import json
import pickle
import re
import sys
import time
from fractions import Fraction as Fr
from pathlib import Path

from flint import fmpq, fmpq_mpoly_ctx

sys.path.insert(0, "swarm/M158/fan")
import fanlib as FL

T0 = time.time()
NJ = 8
PROF = FL.PROF
V2 = ["xi"] + [f"lam{j}" for j in range(NJ + 1)] + [f"zet{j}" for j in range(NJ + 1)] + ["m", "d", "w", "dl", "hF"] + PROF
C2 = fmpq_mpoly_ctx.get(tuple(V2), "lex")
g = dict(zip(V2, C2.gens()))
ZERO, ONE = C2.constant(0), C2.constant(1)
IDX = {n: i for i, n in enumerate(V2)}


class Q:
    """sum over keys (c0, cm, cd, cw) of T^-(c0 + cm m + cd d + cw w) * poly"""
    __slots__ = ("t",)

    def __init__(self, t=None):
        self.t = t or {}

    @staticmethod
    def c(p, key=(0, 0, 0, 0)):
        return Q({key: p})

    def __add__(self, o):
        r = dict(self.t)
        for k, v in o.t.items():
            r[k] = r.get(k, ZERO) + v
        return Q(r)

    def __neg__(self):
        return Q({k: -v for k, v in self.t.items()})

    def __sub__(self, o):
        return self + (-o)

    def scale(self, s):
        return Q({k: v * s for k, v in self.t.items()})

    def __mul__(self, o):
        r = {}
        for k1, v1 in self.t.items():
            for k2, v2 in o.t.items():
                k = (k1[0] + k2[0], k1[1] + k2[1], k1[2] + k2[2], k1[3] + k2[3])
                r[k] = r.get(k, ZERO) + v1 * v2
        return Q(r)


def kd(k):  # key + d
    return (k[0], k[1], k[2] + 1, k[3])


def D(q):
    lam0 = g["lam0"]
    # D xi = T^m h - T^-m xi^2 - 2 T^m c_dl t... : from D x = h - a^2 - 2 c dl t - (dl/2) l t, x = T^-m xi:
    # D xi = T^m (D x) - (m/2) T^-d lam0 xi
    out = {}

    def add(k, v):
        out[k] = out.get(k, ZERO) + v
    for k, P in q.t.items():
        s = C2.constant(fmpq(k[0])) + k[1] * g["m"] + k[2] * g["d"] + k[3] * g["w"]
        add(kd(k), s * lam0 * P * fmpq(1, 2))
        for st in ("lam", "zet"):
            for j in range(NJ + 1):
                v = f"{st}{j}"
                if P.degrees()[IDX[v]] > 0:
                    assert j < NJ, "jet order exceeded"
                    add(kd(k), -P.derivative(v) * lam0 * g[f"{st}{j+1}"] * fmpq(1, 2))
        if P.degrees()[IDX["xi"]] > 0:
            dP = P.derivative("xi")
            for kk, vv in DXI.t.items():
                add((k[0] + kk[0], k[1] + kk[1], k[2] + kk[2], k[3] + kk[3]), dP * vv)
    return Q(out)


# basic quantities
t = Q.c(ONE, (-2, 0, 0, 0))
ti = Q.c(ONE, (2, 0, 0, 0))
x = Q.c(g["xi"], (0, 1, 0, 0))
ell = Q.c(g["lam0"], (0, 0, 1, 0))
z = Q.c(g["zet0"], (0, 0, 0, 1))
dl = g["dl"]
a = x - t.scale(dl * fmpq(1, 2))
S_ = x - ell.scale(fmpq(1, 2))
Y = (z - t.scale(dl * fmpq(1, 2))).scale(fmpq(1, 2))
c = S_.scale(fmpq(1, 2)) + Y.scale(fmpq(1, 2))
d_ = S_.scale(fmpq(1, 2)) - Y.scale(fmpq(1, 2))
assert ((c + d_) - (x - ell.scale(fmpq(1, 2)))).t == {k: ZERO for k in ((c + d_) - (x - ell.scale(fmpq(1, 2)))).t}
# D x from the canonical field: D_a = -a^2 - 2 c dl t + hF, D t = -l t
Dx = (a * a).scale(-1) - (c * t).scale(2 * dl) + Q.c(g["hF"]) - (ell * t).scale(dl * fmpq(1, 2))
# D xi = T^m D x - (m/2) T^-d lam0 xi
DXI = Q({(k[0], k[1] - 1, k[2], k[3]): v for k, v in Dx.t.items()}) + Q.c(-g["m"] * g["lam0"] * g["xi"] * fmpq(1, 2),
                                                                           (0, 0, 1, 0))
# checks: D t = -l t exactly
chk = D(t) + ell * t
assert all(v == 0 for v in chk.t.values()), "D t"
sigma = t.scale(dl) + (c - d_).scale(2)
CJ, EJ = [c], [d_]
for j in range(1, 7):
    CJ.append(D(CJ[-1]) - sigma * CJ[-1])
    EJ.append(D(EJ[-1]) + sigma * EJ[-1])
print(f"jets built {time.time()-T0:.1f} s", flush=True)

FRAME = {"K0": Q.c(ONE), "u0": Q.c(ONE), "Kb0": ti, "ub0": t, "g0": a, "gb0": (a + t.scale(dl)) * ti, "I": Q.c(ONE)}
for j in range(7):
    FRAME[f"Q{j}"] = t * CJ[j]
    FRAME[f"Qb{j}"] = EJ[j] * ti

# limits into the fanlib context
G1 = FL.G
LIMSUB = []
for n in V2:
    if n == "xi":
        LIMSUB.append(G1["X"])
    elif n == "lam0":
        LIMSUB.append(G1["L"])
    elif n == "zet0":
        LIMSUB.append(G1["Z"])
    elif re.fullmatch(r"(lam|zet)\d+", n):
        LIMSUB.append(FL.CTX.constant(0))
    elif n == "dl":
        LIMSUB.append(-2 * G1["b"])
    elif n == "hF":
        LIMSUB.append(G1["h"])
    else:
        LIMSUB.append(G1[n])


def lim(q):
    return {k: v.compose(*LIMSUB, ctx=FL.CTX) for k, v in q.t.items()}


LF = {n: lim(q) for n, q in FRAME.items()}
print(f"frame limits {time.time()-T0:.1f} s; keys per Q4: {len(LF['Q4'])}", flush=True)


def lmul(A, B):
    r = {}
    for k1, v1 in A.items():
        for k2, v2 in B.items():
            k = (k1[0] + k2[0], k1[1] + k2[1], k1[2] + k2[2], k1[3] + k2[3])
            r[k] = r.get(k, FL.CTX.constant(0)) + v1 * v2
    return r


_TERM = re.compile(r"([+-]?)([^+-]+)")


def parse_sing(s):
    s = s.replace(" ", "").replace("\n", "")
    out = []
    for sign, body in _TERM.findall(s):
        co = Fr(-1 if sign == "-" else 1)
        mono = {}
        for f in body.split("*"):
            if re.fullmatch(r"\d+(/\d+)?", f):
                co *= Fr(f)
            else:
                mm = re.fullmatch(r"([A-Za-z][A-Za-z0-9_]*)(\^(\d+))?", f)
                assert mm, f
                mono[mm.group(1)] = mono.get(mm.group(1), 0) + int(mm.group(3) or 1)
        out.append((co, mono))
    return out


RAW = {"C3": parse_sing(Path("swarm/X64/lane/polys/C3.txt").read_text().strip().rstrip(";"))}
for name, tl in json.loads(Path("swarm/X73/brief/res_L45.json").read_text()).items():
    RAW[name] = [(Fr(n, den), {k: e for k, e in fac}) for n, den, fac in tl]
CONSTS = set(["hF"] + PROF)
_cache = {}


def mono_val(keys):
    keys = tuple(sorted(keys))
    if keys in _cache:
        return _cache[keys]
    if not keys:
        r = {(0, 0, 0, 0): FL.CTX.constant(1)}
    else:
        r = lmul(mono_val(keys[:-1]), LF[keys[-1]])
    _cache[keys] = r
    return r


def eval_row(name):
    tot = {}
    for co, mono in RAW[name]:
        cst = FL.CTX.constant(fmpq(co.numerator, co.denominator))
        keys = []
        for v, e in mono.items():
            if v in CONSTS:
                cst = cst * (G1["h"] if v == "hF" else G1[v]) ** e
            else:
                keys += [v] * e
        for k, p in mono_val(keys).items():
            tot[k] = tot.get(k, FL.CTX.constant(0)) + p * cst
    return tot


def polar(n, j, v):
    from math import comb
    return sum(comb(j, i) * comb(n - j, v - i) * (-1) ** (v - i) for i in range(0, v + 1) if i <= j and v - i <= n - j)


def combine(parts):
    tot = {}
    for nm, wgt in parts:
        for k, p in eval_row(nm).items():
            tot[k] = tot.get(k, FL.CTX.constant(0)) + p * wgt
    return tot


POL = {"C3": [("C3", 1)], "L4_W11": [("L4_W11", 1)], "W30": [("L5_W12", 1), ("L5_W21", 1)],
       "W31": [("L5_W12", -1), ("L5_W21", 1)]}
for n in (3, 4):
    for v in range(n + 1):
        POL[f"H{n}{v}"] = [(f"L{n+1}_H{j}{n-j}", polar(n, j, v)) for j in range(n + 1) if polar(n, j, v)]


def compare(G1d, G2d):
    """find offset o (c0) and constant k with G2[key + (o,0,0,0)] = k * G1[key] for all keys (zero keys allowed)"""
    nz1 = {k: v for k, v in G1d.items() if v != 0}
    nz2 = {k: v for k, v in G2d.items() if v != 0}
    if not nz1 or not nz2:
        return False, "empty"
    k1 = max(nz1)
    cands = [k for k in nz2 if k[1:] == k1[1:]]
    for k2 in cands:
        o = k2[0] - k1[0]
        p1, p2 = nz1[k1], nz2[k2]
        # constant ratio?
        q = None
        c1, c2 = p1.coeffs()[0], None
        mon = p1.monoms()[0]
        dd = dict(zip(p2.monoms(), p2.coeffs()))
        if mon not in dd:
            continue
        kappa = dd[mon] / c1
        ok = all((nz2.get((k[0] + o,) + k[1:], FL.CTX.constant(0)) == v * kappa) for k, v in nz1.items()) and \
            all(((k[0] - o,) + k[1:]) in nz1 for k in nz2)
        if ok:
            return True, f"offset {o}, factor {kappa}"
    return False, "no offset/factor found"


if __name__ == "__main__":
    RAWMODE = len(sys.argv) > 1 and sys.argv[1] == "raw"
    if RAWMODE:          # the 13 unpolarized raw rows, against engine 1's rows_exact_raw.pkl (rows_exact.py 26 raw)
        names, raw = FL.load_rows("scratch/M158/rows_exact_raw.pkl")
        rows = list(raw)
        for r in rows:
            POL[r] = [(r, 1)]
    else:
        rows = sys.argv[1].split(",") if len(sys.argv) > 1 else FL.ROWS13
        names, raw = FL.load_rows()
    out = {}
    allok = True
    for r in rows:
        G2d = combine(POL[r])
        _cache.clear()
        out[r] = G2d
        G1d = FL.groups_of(names, raw[r], "xz")
        ok, msg = compare(G1d, G2d)
        allok &= ok
        nz = sum(1 for v in G2d.values() if v != 0)
        print(f"{r:7s} engine 2: {len(G2d)} keys ({nz} nonzero); engine 1: {len(G1d)} keys; "
              f"agree: {ok} ({msg})  [{time.time()-T0:.0f} s]", flush=True)
    Path("scratch/M158").mkdir(parents=True, exist_ok=True)
    Path("scratch/M158/engine2_groups.pkl").write_bytes(pickle.dumps({r: {k: str(v) for k, v in d.items()}
                                                                       for r, d in out.items()}))
    print("ALL ROWS AGREE" if allok else "DISAGREEMENT")
    sys.exit(0 if allok else 3)
