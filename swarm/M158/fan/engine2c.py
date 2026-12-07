"""M158: the quadrupole charts (refinement of the cancellation loci of a Frenet quadrupole), engine-2 style.

Chart 'c' ('d'): primary functions x (exact; D x from the canonical field D_a + (dl/2) D t), l (Euler jets) and the
quadrupole q = c (q = d) with Euler jets: q = T^-g kap0, POLE order g stored in the 4th key slot (the slot of w in
fanlib; its symbol 'w' means g here, and the limit of kap0 is called 'Z' here).  The other quadrupole is
x - l/2 - q, and z = 2(c - d) + dl t/2 is derived.  Charts 'c0', 'd0': the same with x == 0.
Every chart is complete (every place has some order g of q); a place exists only if it survives every chart.
Rows are evaluated on the FRAME (section K = 1, as engine2.py) WITH jets, and limits are taken only at the end, so
the key set is the exact one (no zero-limit artifacts).  The slope row: D x by the curve derivative
-(l/2) theta x (Euler; theta xi -> 0, symbol xi1) minus the field.
"""
import json
import re
import sys
import time
from fractions import Fraction as Fr
from pathlib import Path

from flint import fmpq, fmpq_mpoly_ctx

sys.path.insert(0, "swarm/M158/fan")
import fanlib as FL

NJ = 7
PROF = FL.PROF
V2 = ["xi", "xi1"] + [f"lam{j}" for j in range(NJ + 1)] + [f"kap{j}" for j in range(NJ + 1)] + \
    ["m", "d", "w", "dl", "hF"] + PROF
C2 = fmpq_mpoly_ctx.get(tuple(V2), "lex")
g = dict(zip(V2, C2.gens()))
ZERO, ONE = C2.constant(0), C2.constant(1)
IDX = {n: i for i, n in enumerate(V2)}


class Q:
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
        return Q({k: v for k, v in r.items() if v != 0})

    def __neg__(self):
        return Q({k: -v for k, v in self.t.items()})

    def __sub__(self, o):
        return self + (-o)

    def scale(self, s):
        return Q({k: v * s for k, v in self.t.items() if v * s != 0})

    def __mul__(self, o):
        r = {}
        for k1, v1 in self.t.items():
            for k2, v2 in o.t.items():
                k = (k1[0] + k2[0], k1[1] + k2[1], k1[2] + k2[2], k1[3] + k2[3])
                r[k] = r.get(k, ZERO) + v1 * v2
        return Q({k: v for k, v in r.items() if v != 0})


def build(chart):
    xzero = chart.endswith("0")
    t = Q.c(ONE, (-2, 0, 0, 0))
    ti = Q.c(ONE, (2, 0, 0, 0))
    x = Q({}) if xzero else Q.c(g["xi"], (0, 1, 0, 0))
    ell = Q.c(g["lam0"], (0, 0, 1, 0))
    q = Q.c(g["kap0"], (0, 0, 0, 1))
    dl = g["dl"]
    a = x - t.scale(dl * fmpq(1, 2))
    if chart.startswith("c"):
        c, d_ = q, x - ell.scale(fmpq(1, 2)) - q
    else:
        d_, c = q, x - ell.scale(fmpq(1, 2)) - q
    Dx = (a * a).scale(-1) - (c * t).scale(2 * dl) + Q.c(g["hF"]) - (ell * t).scale(dl * fmpq(1, 2))
    if xzero:
        DXI = None
    else:
        DXI = Q({(k[0], k[1] - 1, k[2], k[3]): v for k, v in Dx.t.items()}) + \
            Q.c(-g["m"] * g["lam0"] * g["xi"] * fmpq(1, 2), (0, 0, 1, 0))

    def D(qq):
        lam0 = g["lam0"]
        out = {}

        def add(k, v):
            out[k] = out.get(k, ZERO) + v
        for k, P in qq.t.items():
            s = C2.constant(fmpq(k[0])) + k[1] * g["m"] + k[2] * g["d"] + k[3] * g["w"]
            add((k[0], k[1], k[2] + 1, k[3]), s * lam0 * P * fmpq(1, 2))
            for st in ("lam", "kap"):
                for j in range(NJ + 1):
                    v = f"{st}{j}"
                    if P.degrees()[IDX[v]] > 0:
                        assert j < NJ, "jet order exceeded"
                        add((k[0], k[1], k[2] + 1, k[3]), -P.derivative(v) * lam0 * g[f"{st}{j+1}"] * fmpq(1, 2))
            if P.degrees()[IDX["xi"]] > 0:
                dP = P.derivative("xi")
                for kk, vv in DXI.t.items():
                    add((k[0] + kk[0], k[1] + kk[1], k[2] + kk[2], k[3] + kk[3]), dP * vv)
        return Q({k: v for k, v in out.items() if v != 0})

    chk = D(t) + ell * t
    assert not chk.t, "D t"
    sigma = t.scale(dl) + (c - d_).scale(2)
    CJ, EJ = [c], [d_]
    for j in range(1, 6):
        CJ.append(D(CJ[-1]) - sigma * CJ[-1])
        EJ.append(D(EJ[-1]) + sigma * EJ[-1])
    FRAME = {"K0": Q.c(ONE), "u0": Q.c(ONE), "Kb0": ti, "ub0": t, "g0": a, "gb0": (a + t.scale(dl)) * ti,
             "I": Q.c(ONE)}
    for j in range(6):
        FRAME[f"Q{j}"] = t * CJ[j]
        FRAME[f"Qb{j}"] = EJ[j] * ti
    # slope row: Euler D x - field D x
    if xzero:
        SL = -Dx
    else:
        SL = Q.c((g["m"] * g["xi"] - g["xi1"]) * g["lam0"] * fmpq(1, 2), (0, 1, 1, 0)) - Dx
    return FRAME, SL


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
                mono[mm.group(1)] = mono.get(mm.group(1), 0) + int(mm.group(3) or 1)
        out.append((co, mono))
    return out


RAW = {"C3": parse_sing(Path("swarm/X64/lane/polys/C3.txt").read_text().strip().rstrip(";"))}
for name, tl in json.loads(Path("swarm/X73/brief/res_L45.json").read_text()).items():
    RAW[name] = [(Fr(n, den), {k: e for k, e in fac}) for n, den, fac in tl]
CONSTS = set(["hF"] + PROF)
POL = {"C3": [("C3", 1)], "L4_W11": [("L4_W11", 1)], "W30": [("L5_W12", 1), ("L5_W21", 1)],
       "W31": [("L5_W12", -1), ("L5_W21", 1)]}

G1 = FL.G


def limsub():
    sub = []
    for n in V2:
        if n == "xi":
            sub.append(G1["X"])
        elif n == "lam0":
            sub.append(G1["L"])
        elif n == "kap0":
            sub.append(G1["Z"])
        elif n == "xi1" or re.fullmatch(r"(lam|kap)\d+", n):
            sub.append(FL.CTX.constant(0))
        elif n == "dl":
            sub.append(-2 * G1["b"])
        elif n == "hF":
            sub.append(G1["h"])
        else:
            sub.append(G1[n])
    return sub


def groups(chart, rows, log=print):
    """{row: {key: limit polynomial}} (exact key sets), plus 'S' and 'sgn_m'"""
    t0 = time.time()
    FRAME, SL = build(chart)
    sub = limsub()
    out = {}
    cache = {}

    def mv(keys):
        keys = tuple(sorted(keys))
        if keys in cache:
            return cache[keys]
        r = Q.c(ONE) if not keys else mv(keys[:-1]) * FRAME[keys[-1]]
        cache[keys] = r
        return r
    for r in rows:
        tot = {}
        for nm, wgt in POL[r]:
            for co, mono in RAW[nm]:
                cst = C2.constant(fmpq(co.numerator, co.denominator)) * wgt
                keys = []
                for v, e in mono.items():
                    if v in CONSTS:
                        cst = cst * g[v] ** e
                    else:
                        keys += [v] * e
                for k, P in mv(keys).t.items():
                    tot[k] = tot.get(k, ZERO) + P * cst
        tot = {k: v for k, v in tot.items() if v != 0}
        out[r] = {k: v.compose(*sub, ctx=FL.CTX) for k, v in tot.items()}
        nz = sum(1 for v in out[r].values() if v != 0)
        log(f"  [{chart}] {r}: {len(tot)} exact keys, {nz} with nonzero limit  [{time.time()-t0:.0f} s]")
        cache.clear()
    out["S"] = {k: v.compose(*sub, ctx=FL.CTX) for k, v in SL.t.items()}
    out["sgn_m"] = {(0, 1, 0, 0): FL.ONE, (0, 0, 0, 0): FL.ONE}
    return out
