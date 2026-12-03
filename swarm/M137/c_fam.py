"""(C) X73's zeros of k (small_curvature.md), recomputed by faces in the Frenet section.

Place over k = 0, rho = 1/k -> oo, beta = 1, hF free.  Orders are in rho; the face of a row is the group of largest
rho-order.  E = k d/dk, so E rho^e = -e rho^e.  The slope equation reads z = k (x^2 + l E x - hF).

  CU   x of exact rho-order m > 1 (corrections), l exact d, z dependent.  Nominal z coefficient: X^2 (d < m),
       -m L X (d > m), X (X - m L) (d = m); it vanishes only on d = m, X = m L: family CU1.
  CU1  d = m > 1, L = X/m, z independent of exact rho-order q < 2m - 1 (or == 0: CU10).
  CU2b/CU2u  the barred / unbarred Frenet quadrupole small, of exact rho-order t < m (== 0: CU2b0/CU2u0).
  CB   x = rho xi (upper order 1, xi -> A, no corrections), l exact d > 1, z independent exact q (== 0: CB0).
       Slope: z / rho^d -> -L A, so q <= d, with q = d <=> Z = -L A, A != 0; q < d or z == 0 => A = 0.
  CB2b/CB2u  q = d with the barred / unbarred quadrupole small (A = 1 / A = -1), exact t < d (== 0: ...0).
  C1   x = rho xi, l = rho la (upper orders 1, corrections), z dependent: the finite normalized equations.

    swarm/sw run M137 swarm/M137/c_fam.py <family> > swarm/M137/c_<family>.txt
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
G0 = "--omG0" in sys.argv  # stage 2: omega_G = 0 (forced by stage-1 faces) substituted in the ring
NC = 8
X, L, Z, m, d, q, t, V = sp.symbols("X L Z m d q t V")
WANT = ["C3", "L4_W11", "L5_W12", "L5_W21", "L4_H03", "L5_H04"]
ROWS = ["C3", "L4_W11", "P", "N", "L4_H03", "L5_H04"]
SUBSETS = [("C3", "L4_W11"), ("C3", "L4_W11", "P"), ("L4_W11", "P", "N"), ("C3", "L4_W11", "P", "N"),
           ("C3", "L4_W11", "L4_H03")]


class Eng(Engine):
    def __init__(self, monos, funcs, params, build, NJ=7):
        if G0:
            b0 = build

            def build(G, e):
                spec = b0(G, e)
                spec.setdefault("fix", {})["omG"] = e.R.constant(0)
                return spec
        super().__init__(monos, funcs, params, build, NJ)


def small_z(G, eng, x, l, barred, zero):
    small = eng.R.constant(0) if zero else G["Th"] * G["nu"]
    kapi = G["kapi"]
    return (2 * x - l - kapi ** 2 - 4 * small) if barred else (4 * small - 2 * x + l - kapi ** 2)


def build_CU(G, eng):
    mu, La, kap = G["mu"], G["Lam"], G["kap"]
    xi, xi1, la, mm = G["xi"], G["xi1"], G["la"], G["m"]
    x, l = mu * xi, La * la
    Ex = mu * (-mm * xi + xi1)
    return {"x": x, "l": l, "z": kap ** 2 * (x * x + l * Ex - G["hF"]), "Drules": {}}


def build_CU1(G, eng, zero=False, small=None):
    mu, mui, kapi = G["mu"], G["mui"], G["kapi"]
    xi, la, mm = G["xi"], G["la"], G["m"]
    x, l = mu * xi, mu * la
    if small is not None:
        z = small_z(G, eng, x, l, *small)
    else:
        z = eng.R.constant(0) if zero else G["Ze"] * G["ze"]
    Dxi = mui * (G["hF"] - mu * mu * xi * xi + z * kapi ** 2) + mm * mu * la * xi
    return {"x": x, "l": l, "z": z, "Drules": {"xi": Dxi}}


def build_CB(G, eng, zero=False, small=None):
    La, kap, kapi = G["Lam"], G["kap"], G["kapi"]
    xi, la = G["xi"], G["la"]
    x, l = kapi ** 2 * xi, La * la
    if small is not None:
        z = small_z(G, eng, x, l, *small)
    else:
        z = eng.R.constant(0) if zero else G["Ze"] * G["ze"]
    Dxi = kap ** 2 * G["hF"] - kapi ** 2 * xi * xi + z + l * xi
    return {"x": x, "l": l, "z": z, "Drules": {"xi": Dxi}}


def build_CB3(G, eng, barred):
    """x = +-rho + rho^n beta (beta exact, corrections), 0 < n < 1; the small quadrupole is dependent:
    barred: D b = hF - b^2 - 4 rho Qb (b = x - rho); unbarred: D a = hF - a^2 + 4 rho Q (a = x + rho)."""
    La, Be, kap, kapi = G["Lam"], G["Be"], G["kap"], G["kapi"]
    be, be1, la, n = G["be"], G["be1"], G["la"], G["n"]
    l = La * la
    c = Be * be  # b (barred) or a (unbarred)
    Dc = l * Be * (-n * be + be1)
    if barred:
        x = kapi ** 2 + c
        small = kap ** 2 * (G["hF"] - c * c - Dc) * eng.C(F(1, 4))
        z = 2 * x - l - kapi ** 2 - 4 * small
    else:
        x = -kapi ** 2 + c
        small = kap ** 2 * (Dc - G["hF"] + c * c) * eng.C(F(1, 4))
        z = 4 * small - 2 * x + l - kapi ** 2
    return {"x": x, "l": l, "z": z, "Drules": {}}


def build_CB4(G, eng, barred, zero):
    """x = +-rho + beta, beta bounded (upper order 0, no corrections, D beta from the Riccati equation),
    the small quadrupole independent of exact order t (or == 0)."""
    La, kapi = G["Lam"], G["kapi"]
    be, la = G["be"], G["la"]
    l = La * la
    small = eng.R.constant(0) if zero else G["Th"] * G["nu"]
    if barred:
        x = kapi ** 2 + be
        z = 2 * x - l - kapi ** 2 - 4 * small
        Dbe = G["hF"] - be * be - 4 * kapi ** 2 * small
    else:
        x = -kapi ** 2 + be
        z = 4 * small - 2 * x + l - kapi ** 2
        Dbe = G["hF"] - be * be + 4 * kapi ** 2 * small
    return {"x": x, "l": l, "z": z, "Drules": {"be": Dbe}}


def build_C1(G, eng):
    kap, kapi = G["kap"], G["kapi"]
    xi, xi1, la = G["xi"], G["xi1"], G["la"]
    x, l = kapi ** 2 * xi, kapi ** 2 * la
    Ex = kapi ** 2 * (-xi + xi1)
    return {"x": x, "l": l, "z": kap ** 2 * (x * x + l * Ex - G["hF"]), "Drules": {}}


if fam == "C1":
    E = Eng([], [("xi", NC), ("la", NC)], [], build_C1)
    S = E.all_rows(want=WANT, contractions=False)
    syms = {n: sp.Symbol(n) for n in E.names}
    A, B, inv = sp.symbols("A B inv")
    syms.update(xi=A, la=B)
    faces = {}
    for n in ROWS:
        g = E.groups(S[n])
        top = min(g)  # largest rho-order = smallest power of kap
        full = E.to_sympy(g[top], drop_corr=False, syms=syms)
        free = E.to_sympy(g[top], drop_corr=True, syms=syms)
        faces[n] = free
        print(f"{n}: top kap^{top[0]}; corrections in the group: {full != free}; face {sp.factor(free)}", flush=True)
    H = sp.expand((A ** 2 - 1) * ((B - A) ** 2 - 1))
    for n in ROWS:
        qq, rr = sp.div(sp.Poly(faces[n], A, B), sp.Poly(H, A, B))
        print(f"   {n} divisible by H: {rr.is_zero}", flush=True)
    # quadrupoles / rho at the limits
    jets = E.base
    for nm in ("Q0", "Qb0"):
        gq = E.groups(jets[nm])
        top = min(gq)
        print(f"{nm}: rho-order {-F(top[0], 2)}, limit {sp.factor(E.to_sympy(gq[top], drop_corr=True, syms=syms))}")
    for sub in (["C3", "L4_W11", "L4_H03"], ROWS):
        GB = sp.groebner([faces[n] for n in sub] + [inv * H - 1], inv, *sorted(
            set().union(*[faces[n].free_symbols for n in sub]) - {A, B}, key=str), B, A, order="lex")
        print(f"faces {sub} with H != 0: Groebner basis {list(GB.exprs)[:3]}", flush=True)
    sub = ["C3", "L4_W11", "L4_H03"]
    Hf = [sp.factor(sp.cancel(faces[n] / H)) for n in sub if sp.div(sp.Poly(faces[n], A, B), sp.Poly(H, A, B))[1].is_zero]
    if len(Hf) == 3:
        GB = sp.groebner(Hf, *sorted(set().union(*[f.free_symbols for f in Hf]) - {A, B}, key=str), B, A, order="lex")
        print("faces / H, lex basis (B, A last):", [sp.factor(gg) for gg in GB.exprs], flush=True)
    print(f"total {time.time() - t0:.1f}s")
    sys.exit(0)

if fam == "CU":
    E = Eng([("mu", "-m"), ("Lam", "-d")], [("xi", NC), ("la", NC)], ["m", "d"], build_CU)
    e1, e2 = m, d
    tris = [[(1, 0, 1), (1, 0, 0), (0, 1, 0)], [(1, 0, 1), (1, 0, 0), (0, -1, 0)]]

    def domain(a, b, kind):
        return a > 1

    def branches(info):
        out = [("XL", {}, [X, L])]
        if info["rep"][0] == info["rep"][1]:
            out.append(("X-mL!=0", {}, [X, L, X - m * L]))
        return out
elif fam in ("CU1", "CU10"):
    zero = fam == "CU10"
    E = Eng([("mu", "-m"), ("Ze", "-q")], [("xi", 0), ("la", NC)] + ([] if zero else [("ze", NC)]),
               ["m", "q"], lambda G, e: build_CU1(G, e, zero))
    e1, e2 = m, q
    tris = [[(1, 1, 1), (1, 2, 0), (0, -1, 0)]]

    def domain(a, b, kind):
        return a > 1 and b < 2 * a - 1

    def branches(info):
        return [("L=X/m", {L: X / m}, [X] + ([] if zero else [Z]))]
elif fam in ("CU2b", "CU2u", "CU2b0", "CU2u0"):
    barred, zero = fam.startswith("CU2b"), fam.endswith("0")
    E = Eng([("mu", "-m"), ("Th", "-t")], [("xi", 0), ("la", NC)] + ([] if zero else [("nu", NC)]),
               ["m", "t"], lambda G, e: build_CU1(G, e, small=(barred, zero)))
    e1, e2 = m, t
    tris = [[(1, 1, 1), (1, 1, 0), (0, -1, 0)]]

    def domain(a, b, kind):
        return a > 1 and b < a

    def branches(info):
        return [("L=X/m", {L: X / m}, [X] + ([] if zero else [V]))]
elif fam in ("CB", "CB0"):
    zero = fam == "CB0"
    E = Eng([("Lam", "-d"), ("Ze", "-q")], [("xi", 0), ("la", NC)] + ([] if zero else [("ze", NC)]),
               ["d", "q"], lambda G, e: build_CB(G, e, zero))
    e1, e2 = d, q
    tris = [[(1, 1, 1), (1, 1, 0), (0, -1, 0)]]

    def domain(a, b, kind):
        return a > 1 and b <= a

    def branches(info):
        dv, qv = info["rep"]
        if not zero and qv == dv:
            return [("Z=-LA", {Z: -L * X}, [L, X])]
        return [("A=0", {X: 0}, [L] + ([] if zero else [Z]))]
elif fam in ("CB2b", "CB2u", "CB2b0", "CB2u0"):
    barred, zero = fam.startswith("CB2b"), fam.endswith("0")
    E = Eng([("Lam", "-d"), ("Th", "-t")], [("xi", 0), ("la", NC)] + ([] if zero else [("nu", NC)]),
               ["d", "t"], lambda G, e: build_CB(G, e, small=(barred, zero)))
    e1, e2 = d, t
    tris = [[(1, 1, 1), (1, 1, 0), (0, -1, 0)]]

    def domain(a, b, kind):
        return a > 1 and b < a

    def branches(info):
        return [("A=" + ("1" if barred else "-1"), {X: 1 if barred else -1}, [L] + ([] if zero else [V]))]
elif fam in ("CB3b", "CB3u"):
    barred = fam == "CB3b"
    E = Eng([("Lam", "-d"), ("Be", "-n")], [("be", NC), ("la", NC)], ["d", "n"],
               lambda G, e: build_CB3(G, e, barred))
    e1, e2 = d, sp.Symbol("n")
    tris = [[(1, 0, 1), (1, 1, 1), (1, 0, 0)]]

    def domain(a, b, kind):
        return a > 1 and 0 < b < 1

    def branches(info):
        n_ = sp.Symbol("n")  # open domain: n, 1 - n, d - 1 are nonzero there
        return [("b0", {}, [L, sp.Symbol("Bz"), n_, 1 - n_, d - 1])]
elif fam in ("CB4b", "CB4u", "CB4b0", "CB4u0"):
    barred, zero = fam.startswith("CB4b"), fam.endswith("0")
    E = Eng([("Lam", "-d"), ("Th", "-t")], [("be", 0), ("la", NC)] + ([] if zero else [("nu", NC)]),
            ["d", "t"], lambda G, e: build_CB4(G, e, barred, zero))
    e1, e2 = d, t
    tris = [[(1, 1, 1), (1, 1, 0), (0, -1, 0)]]

    def domain(a, b, kind):
        return a > 1 and b < a

    def branches(info):
        return [("b bdd", {}, [L] + ([] if zero else [V]))]
else:
    raise SystemExit("family?")


S = E.all_rows(want=WANT, contractions=False)
print(f"[{fam}] rows {time.time() - t0:.1f}s", {n: len(S[n]) for n in ROWS}, flush=True)
syms = {n: sp.Symbol(n) for n in E.names}
syms.update(xi=X, la=L, ze=Z, nu=V, be=sp.Symbol("Bz"))
Fm = Family(fam, E, ROWS, S, e1, e2, syms, tris, branches, SUBSETS, domain)
Fm.sign_a = -1
Fm.run(log=lambda s: print(s, flush=True))
print(f"total {time.time() - t0:.1f}s")
