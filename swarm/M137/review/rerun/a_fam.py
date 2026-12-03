"""(A) X73's pole table, recomputed by faces in the Frenet section: families of exponents.

Place over k = oo, beta = 1, hF a free symbol.  Exact orders: x = k^m xi (xi -> X != 0) or x bounded,
l = k^d la (la -> L != 0), z = k^q ze (ze -> Z != 0) or z == 0.

  U   x unbounded (m > 0); z := k (x^2 + l E x - hF) dependent (xi carries corrections).  Exponents (m, d).
      Its nominal leading coefficient is X^2 (d < m), m L X (d > m), X (X + m L) (d = m); it vanishes only on
      d = m, X + m L = 0, which is family U1.
  U1  d = m > 0, L = -X/m, z independent of order q < 1 + 2m (xi without corrections, D xi from the slope eq).
  B   x bounded: x = xi -> a0 (upper order 0, a0 = 0 allowed, xi without corrections); z independent, (d, q).
      Slope equation z/k = xi^2 - hF + l E xi with E xi -> 0:  d <= 0: q = 1 and Z = a0^2 - hF, or q < 1 and
      a0^2 = hF;  d > 0: q < 1 + d.
  *0  the same with z == 0 (one exponent).

    swarm/sw run M137 swarm/M137/a_fam.py U|U1|B|U10|B0 > swarm/M137/a_<fam>.txt
"""
import sys
import time
from fractions import Fraction as F
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parent))
from engine import Engine  # noqa: E402
from slice2d import Family  # noqa: E402

t0 = time.time()
fam = sys.argv[1]
NC = 8
X, L, Z, m, d, q, hF = sp.symbols("X L Z m d q hF")
WANT = ["C3", "L4_W11", "L5_W12", "L5_W21", "L4_H03", "L5_H04"]
ROWS = ["C3", "L4_W11", "P", "N", "L4_H03", "L5_H04"]


def build_U(G, eng):
    mu, La, kap, kapi = G["mu"], G["Lam"], G["kap"], G["kapi"]
    xi, xi1, la, mm = G["xi"], G["xi1"], G["la"], G["m"]
    x = mu * xi
    l = La * la
    Ex = mu * (mm * xi + xi1)
    z = kap ** 2 * (x * x + l * Ex - G["hF"])
    return {"x": x, "l": l, "z": z, "Drules": {}}


def build_U1(G, eng, zero=False):
    mu, mui, Ze, kapi = G["mu"], G["mui"], G["Ze"], G["kapi"]
    xi, la, mm = G["xi"], G["la"], G["m"]
    z = eng.R.constant(0) if zero else Ze * G["ze"]
    Dxi = mui * (G["hF"] - mu * mu * xi * xi + z * kapi ** 2) - mm * mu * la * xi
    return {"x": mu * xi, "l": mu * la, "z": z, "Drules": {"xi": Dxi}}


def build_B(G, eng, zero=False):
    La, Ze, kapi = G["Lam"], G["Ze"], G["kapi"]
    xi, la = G["xi"], G["la"]
    z = eng.R.constant(0) if zero else Ze * G["ze"]
    return {"x": xi, "l": La * la, "z": z, "Drules": {"xi": G["hF"] - xi * xi + z * kapi ** 2}}


def build_U2(G, eng, barred, zero=False):
    mu, mui, Th, kapi = G["mu"], G["mui"], G["Th"], G["kapi"]
    xi, la, mm = G["xi"], G["la"], G["m"]
    x, l = mu * xi, mu * la
    small = eng.R.constant(0) if zero else Th * G["nu"]
    z = (2 * x - l - kapi ** 2 - 4 * small) if barred else (4 * small - 2 * x + l - kapi ** 2)
    Dxi = mui * (G["hF"] - mu * mu * xi * xi + z * kapi ** 2) - mm * mu * la * xi
    return {"x": x, "l": l, "z": z, "Drules": {"xi": Dxi}}


def build_B2(G, eng, barred, zero=False):
    La, Th, kapi = G["Lam"], G["Th"], G["kapi"]
    xi, la = G["xi"], G["la"]
    x, l = xi, La * la
    small = eng.R.constant(0) if zero else Th * G["nu"]
    z = (2 * x - l - kapi ** 2 - 4 * small) if barred else (4 * small - 2 * x + l - kapi ** 2)
    return {"x": x, "l": l, "z": z, "Drules": {"xi": G["hF"] - xi * xi + z * kapi ** 2}}


if fam in ("B2b", "B2u", "B2b0", "B2u0"):
    barred = fam.startswith("B2b")
    zero = fam.endswith("0")
    E = Engine([("Lam", "d"), ("Th", "t")], [("xi", 0), ("la", NC)] + ([] if zero else [("nu", NC)]),
               ["d", "t"], lambda G, e: build_B2(G, e, barred, zero))
    e1, e2 = d, sp.Symbol("t")
    tris = [[(F(1, 2), F(1, 2), 1), (1, 1, 0), (0, -1, 0)]]

    def domain(a, b, kind):
        return a > F(1, 2) and b < a

    def branches(info):
        return [("x bdd", {}, [L] + ([] if zero else [sp.Symbol("V")]))]
    subsets = [("C3", "L4_W11"), ("C3", "L4_W11", "P"), ("L4_W11", "P", "N"), ("C3", "L4_W11", "P", "N")]
elif fam in ("U2b", "U2u", "U2b0", "U2u0"):
    barred = fam.startswith("U2b")
    zero = fam.endswith("0")
    E = Engine([("mu", "m"), ("Th", "t")], [("xi", 0), ("la", NC)] + ([] if zero else [("nu", NC)]),
               ["m", "t"], lambda G, e: build_U2(G, e, barred, zero))
    e1, e2 = m, sp.Symbol("t")
    tris = [[(F(1, 2), F(1, 2), 1), (1, 1, 0), (0, -1, 0)]]

    def domain(a, b, kind):
        return a > F(1, 2) and b < a

    def branches(info):
        return [("L=-X/m", {L: -X / m}, [X] + ([] if zero else [sp.Symbol("V")]))]
    subsets = [("C3", "L4_W11"), ("C3", "L4_W11", "P"), ("L4_W11", "P", "N"), ("C3", "L4_W11", "P", "N")]
elif fam == "U":
    E = Engine([("mu", "m"), ("Lam", "d")], [("xi", NC), ("la", NC)], ["m", "d"], build_U)
    e1, e2 = m, d
    tris = [[(0, 0, 1), (1, 0, 0), (0, 1, 0)], [(0, 0, 1), (1, 0, 0), (0, -1, 0)]]

    def domain(a, b, kind):
        return a > 0

    def branches(info):
        out = [("XL", {}, [X, L])]
        mv, dv = info["rep"]
        if mv == dv:  # the stratum d = m: the nominal z coefficient X (X + m L) is nonzero off U1
            out.append(("X+mL!=0", {}, [X, L, X + m * L]))
        return out
    subsets = [("C3", "L4_W11"), ("C3", "L4_W11", "P"), ("L4_W11", "P", "N"), ("C3", "L4_W11", "P", "N")]
elif fam in ("U1", "U10"):
    zero = fam == "U10"
    E = Engine([("mu", "m"), ("Ze", "q")], [("xi", 0), ("la", NC)] + ([] if zero else [("ze", NC)]),
               ["m", "q"], lambda G, e: build_U1(G, e, zero))
    e1, e2 = m, q
    tris = [[(0, 1, 1), (1, 2, 0), (0, -1, 0)]]

    def domain(a, b, kind):
        return a > 0 and b < 1 + 2 * a

    def branches(info):
        return [("L=-X/m", {L: -X / m}, [X] + ([] if zero else [Z]))]
    subsets = [("C3", "L4_W11"), ("C3", "L4_W11", "P"), ("L4_W11", "P", "N"), ("C3", "L4_W11", "P", "N")]
elif fam in ("B", "B0"):
    zero = fam == "B0"
    E = Engine([("Lam", "d"), ("Ze", "q")], [("xi", 0), ("la", NC)] + ([] if zero else [("ze", NC)]),
               ["d", "q"], lambda G, e: build_B(G, e, zero))
    e1, e2 = d, q
    tris = [[(0, 1, 1), (-1, 0, 0), (0, -1, 0)], [(0, 1, 1), (0, -1, 0), (1, 1, 0)]]

    def domain(a, b, kind):
        return b <= 1 if a <= 0 else b < 1 + a

    def branches(info):
        dv, qv = info["rep"]
        g = [L] + ([] if zero else [Z])
        if dv <= 0 and (zero or qv < 1):  # z == 0: z/k -> 0, so a0^2 = hF
            return [("hF=X^2", {hF: X ** 2}, g)]
        if dv <= 0:
            return [("hF=X^2-Z", {hF: X ** 2 - Z}, g)]
        return [("free", {}, g)]
    subsets = [("C3", "L4_W11"), ("C3", "L4_W11", "P"), ("L4_W11", "P", "N"), ("C3", "L4_W11", "P", "N")]
else:
    raise SystemExit("family?")

S = E.all_rows(want=WANT, contractions=False)
print(f"[{fam}] rows {time.time() - t0:.1f}s", {n: len(S[n]) for n in ROWS}, flush=True)
syms = {n: sp.Symbol(n) for n in E.names}
syms.update(xi=X, la=L, ze=Z, nu=sp.Symbol("V"))
if len(sys.argv) > 2 and sys.argv[2] == "--explore":
    subsets = []
F_ = Family(fam, E, ROWS, S, e1, e2, syms, tris, branches, subsets, domain)
F_.run(log=lambda s: print(s, flush=True))
print(f"total {time.time() - t0:.1f}s")
