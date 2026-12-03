"""Referee's independent check of M137's (C) (zeros of k) at sample points: own faces in the section K = 1
(indep_faces.Point), dominant = smallest k-order (rho = 1/k -> oo), compared with M137's faces (its engine and
c_fam.py builders, imported only to read its faces) and decided by Singular.

    swarm/sw run M137 swarm/M137/review/indep_C.py > swarm/M137/review/indep_C.txt
"""
import sys
import time
from fractions import Fraction as F
from pathlib import Path

import sympy as sp

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import indep_faces as IF  # noqa: E402

LANE = HERE.parent
sys.path.insert(0, str(LANE))
import engine as M_engine  # noqa: E402

t0 = time.time()
X, L, Z, V, A, B, Bz = sp.symbols("X L Z V A B Bz")
NC = 8


# ------------------------------------------------------------------ own families (rho = 1/k, exponents in rho)
def own_point(kind, e1=None, e2=None, barred=None, zero=False, omG0=False):
    """returns (Point, limits).  rho^e = k^(-e)."""
    def kp(P, e):
        return P.kp(-F(e))
    if kind == "CU":
        m, d = F(e1), F(e2)

        def build(P):
            G = P.G
            x = kp(P, m) * G["xi"]
            l = kp(P, d) * G["la"]
            Ex = kp(P, m) * (-P.c(m) * G["xi"] + G["xi1"])
            z = P.kp(1) * (x * x + l * Ex - P.const("hF"))
            return {"x": P.red(x), "l": P.red(l), "z": P.red(z), "D": {}}
        funcs, exps = [("xi", NC), ("la", NC)], [m, d]
    elif kind in ("CU1", "CU2"):
        m = F(e1)

        def build(P):
            G = P.G
            x = kp(P, m) * G["xi"]
            l = kp(P, m) * G["la"]
            if kind == "CU2":
                z = IF.zsmall(P, x, l, None if zero else -F(e2), barred)
            elif zero:
                z = P.R.constant(0)
            else:
                z = kp(P, e2) * G["ze"]
            Dxi = P.red(P.kp(m) * (P.const("hF") - x * x + z * P.kp(-1)) + P.c(m) * l * G["xi"])
            return {"x": P.red(x), "l": P.red(l), "z": P.red(z), "D": {"xi": Dxi}}
        funcs, exps = [("xi", 0), ("la", NC)], [m]
        if not zero:
            funcs.append(("nu" if kind == "CU2" else "ze", NC))
            exps.append(F(e2))
    elif kind in ("CB", "CB2"):
        d = F(e1)

        def build(P):
            G = P.G
            x = P.kp(-1) * G["xi"]
            l = kp(P, d) * G["la"]
            if kind == "CB2":
                z = IF.zsmall(P, x, l, None if zero else -F(e2), barred)
            elif zero:
                z = P.R.constant(0)
            else:
                z = kp(P, e2) * G["ze"]
            Dxi = P.red(P.kp(1) * P.const("hF") - P.kp(-1) * G["xi"] ** 2 + z + l * G["xi"])
            return {"x": P.red(x), "l": P.red(l), "z": P.red(z), "D": {"xi": Dxi}}
        funcs, exps = [("xi", 0), ("la", NC)], [d]
        if not zero:
            funcs.append(("nu" if kind == "CB2" else "ze", NC))
            exps.append(F(e2))
    elif kind == "CB3":
        d, n = F(e1), F(e2)

        def build(P):   # b = x - rho (barred) or a = x + rho (unbarred) = rho^n beta; small quadrupole from Riccati
            G = P.G
            l = kp(P, d) * G["la"]
            c = kp(P, n) * G["be"]
            Dc = l * kp(P, n) * (-P.c(n) * G["be"] + G["be1"])
            rho = P.kp(-1)
            q4 = P.c(F(1, 4))
            if barred:   # D b = hF - b^2 - 4 rho Qb
                x = rho + c
                small = P.kp(1) * (P.const("hF") - c * c - Dc) * q4
            else:        # D a = hF - a^2 + 4 rho Q
                x = -rho + c
                small = P.kp(1) * (Dc - P.const("hF") + c * c) * q4
            ik = P.kp(-1)
            z = (2 * x - l - ik - 4 * small) if barred else (4 * small - 2 * x + l - ik)
            return {"x": P.red(x), "l": P.red(l), "z": P.red(z), "D": {}}
        funcs, exps = [("be", NC), ("la", NC)], [d, n]
    elif kind == "CB4":
        d = F(e1)

        def build(P):
            G = P.G
            l = kp(P, d) * G["la"]
            rho = P.kp(-1)
            small = P.R.constant(0) if zero else kp(P, e2) * G["nu"]
            if barred:
                x = rho + G["be"]
                z = 2 * x - l - rho - 4 * small
                Dbe = P.const("hF") - G["be"] ** 2 - 4 * rho * small
            else:
                x = -rho + G["be"]
                z = 4 * small - 2 * x + l - rho
                Dbe = P.const("hF") - G["be"] ** 2 + 4 * rho * small
            return {"x": P.red(x), "l": P.red(l), "z": P.red(z), "D": {"be": P.red(Dbe)}}
        funcs, exps = [("be", 0), ("la", NC)], [d]
        if not zero:
            funcs.append(("nu", NC))
            exps.append(F(e2))
    elif kind == "C1":
        def build(P):
            G = P.G
            x = P.kp(-1) * G["xi"]
            l = P.kp(-1) * G["la"]
            Ex = P.kp(-1) * (-G["xi"] + G["xi1"])
            z = P.kp(1) * (x * x + l * Ex - P.const("hF"))
            return {"x": P.red(x), "l": P.red(l), "z": P.red(z), "D": {}}
        funcs, exps = [("xi", NC), ("la", NC)], []
    fix = None
    P0 = IF.Point(exps, funcs, build)
    if omG0:
        fix = {"omG": P0.R.constant(0)}
    P = IF.Point(exps, funcs, build, fix=fix)
    lim = {"xi": X, "la": L, "ze": Z, "nu": V, "be": Bz}
    if kind == "C1":
        lim = {"xi": A, "la": B}
    return P, lim


def own_faces(P, lim):
    R = P.rows()
    out = {}
    for n in IF.ROWS:
        f = R[n]
        # bottom face: negate the s-exponents by swapping s and si is not available; read the minimum directly
        i_s, i_si = P.idx["s"], P.idx["si"]
        terms = {}
        for e, c in zip(f.monoms(), f.coeffs()):
            terms.setdefault(int(e[i_s]) - int(e[i_si]), []).append((e, c))
        lo = min(terms)
        ci = {P.idx[c_] for c_ in P.corr}
        face = sp.Integer(0)
        for e, c in terms[lo]:
            if any(e[i] for i in ci):
                continue
            t = sp.Rational(int(c.p), int(c.q))
            for i, nm in enumerate(P.names):
                if e[i] and i not in (i_s, i_si):
                    t *= lim.get(nm, sp.Symbol(nm)) ** int(e[i])
            face += t
        out[n] = (F(lo, P.N), sp.expand(face))
    return out


# ------------------------------------------------------------------ M137 side
_src = (LANE / "c_fam.py").read_text()
_defs = _src[_src.index("def small_z(G, eng"):_src.index('if fam == "C1":')]


def m137_faces(kind, e1, e2, barred=None, zero=False, omG0=False):
    ns = {"sp": sp, "F": F}

    class Eng(M_engine.Engine):
        def __init__(self, monos, funcs, params, build, NJ=7):
            if omG0:
                b0 = build

                def build(G, e):
                    spec = b0(G, e)
                    spec.setdefault("fix", {})["omG"] = e.R.constant(0)
                    return spec
            super().__init__(monos, funcs, params, build, NJ)
    ns["Eng"] = Eng
    exec(_defs, ns)
    if kind == "CU":
        E = Eng([("mu", "-m"), ("Lam", "-d")], [("xi", NC), ("la", NC)], ["m", "d"], ns["build_CU"])
    elif kind == "CU1":
        E = Eng([("mu", "-m"), ("Ze", "-q")], [("xi", 0), ("la", NC)] + ([] if zero else [("ze", NC)]), ["m", "q"],
                lambda G, e: ns["build_CU1"](G, e, zero))
    elif kind == "CU2":
        E = Eng([("mu", "-m"), ("Th", "-t")], [("xi", 0), ("la", NC)] + ([] if zero else [("nu", NC)]), ["m", "t"],
                lambda G, e: ns["build_CU1"](G, e, small=(barred, zero)))
    elif kind == "CB":
        E = Eng([("Lam", "-d"), ("Ze", "-q")], [("xi", 0), ("la", NC)] + ([] if zero else [("ze", NC)]), ["d", "q"],
                lambda G, e: ns["build_CB"](G, e, zero))
    elif kind == "CB2":
        E = Eng([("Lam", "-d"), ("Th", "-t")], [("xi", 0), ("la", NC)] + ([] if zero else [("nu", NC)]), ["d", "t"],
                lambda G, e: ns["build_CB"](G, e, small=(barred, zero)))
    elif kind == "CB3":
        E = Eng([("Lam", "-d"), ("Be", "-n")], [("be", NC), ("la", NC)], ["d", "n"],
                lambda G, e: ns["build_CB3"](G, e, barred))
    elif kind == "CB4":
        E = Eng([("Lam", "-d"), ("Th", "-t")], [("be", 0), ("la", NC)] + ([] if zero else [("nu", NC)]), ["d", "t"],
                lambda G, e: ns["build_CB4"](G, e, barred, zero))
    elif kind == "C1":
        E = Eng([], [("xi", NC), ("la", NC)], [], ns["build_C1"])
    S = E.all_rows(want=IF.WANT, contractions=False)
    syms = {n: sp.Symbol(n) for n in E.names}
    syms.update(xi=X, la=L, ze=Z, nu=V, be=Bz)
    if kind == "C1":
        syms.update(xi=A, la=B)
    ev = [] if kind == "C1" else [-F(e1), -F(e2 if e2 is not None else 0)]
    pnames = {"CU": ("m", "d"), "CU1": ("m", "q"), "CU2": ("m", "t"), "CB": ("d", "q"), "CB2": ("d", "t"),
              "CB3": ("d", "n"), "CB4": ("d", "t"), "C1": ()}[kind]
    sub = {sp.Symbol(pn): sp.Rational(F(v).numerator, F(v).denominator)
           for pn, v in zip(pnames, [e1, e2 if e2 is not None else 0])}
    out = {}
    for n in IF.ROWS:
        g = E.groups(S[n])
        orders = {k: M_engine.order(k, ev) for k in g}
        lo = min(orders.values())
        tops = [k for k, v in orders.items() if v == lo]
        f = sum((E.to_sympy(g[k], drop_corr=True, syms=syms) for k in tops), sp.Integer(0))
        out[n] = (lo, sp.expand(f.subs(sub)))
    return out


def run_point(label, kind, e1=None, e2=None, barred=None, zero=False, omG0=False, branches=(), keep=None):
    P, lim = own_point(kind, e1, e2, barred, zero, omG0)
    mine = own_faces(P, lim)
    theirs = m137_faces(kind, e1, e2, barred, zero, omG0)
    agree = all(sp.expand(mine[n][1] - theirs[n][1]) == 0 and mine[n][0] == theirs[n][0] for n in IF.ROWS)
    print(f"== (C) {label}: faces {'AGREE' if agree else 'DIFFER'} with M137")
    for n in IF.ROWS:
        print(f"   {n}: k-order {mine[n][0]}: {sp.factor(mine[n][1])}"
              + ("" if sp.expand(mine[n][1] - theirs[n][1]) == 0 and mine[n][0] == theirs[n][0]
                 else f"   <-- M137: {theirs[n][0]} {sp.factor(theirs[n][1])}"))
    for bname, bsub, guards in branches:
        eqs = [sp.expand(mine[n][1].subs(bsub)) for n in IF.ROWS]
        unit, info = IF.unit_ideal(eqs, list(guards), label)
        line = f"   own verdict {bname}: {'EXCLUDED' if unit else 'survives'} ({info})"
        if not unit and keep:
            allowed = set(sp.symbols(keep)) | {X, L, Z, V, A, B}
            sel = [e for e in eqs if e != 0 and e.free_symbols <= allowed]
            line += f" elim{tuple(keep)}: {IF.basis(sel, list(guards), keep, label)}"
        print(line)
    print(f"   [{time.time() - t0:.0f}s]", flush=True)
    return agree


if __name__ == "__main__":
    ok = True
    Q_ = lambda v: sp.Rational(F(v).numerator, F(v).denominator)  # noqa: E731
    for m, d in [("2", "1"), ("2", "3"), ("3/2", "3/2"), ("2", "-1")]:
        br = [("XL", {}, (X, L))]
        if F(m) == F(d):
            br.append(("X-mL!=0", {}, (X, L, X - Q_(m) * L)))
        ok &= run_point(f"CU m={m}, d={d}", "CU", m, d, branches=br)
    for m, q in [("2", "2"), ("2", "1"), ("2", "5/2"), ("3/2", "3/2"), ("3/2", "0")]:
        ok &= run_point(f"CU1 m={m}, q={q}", "CU1", m, q, branches=[("L=X/m", {L: X / Q_(m)}, (X, Z))],
                        keep=["X", "Z"] if m == q else None)
    ok &= run_point("CU10 m=2", "CU1", "2", None, zero=True, branches=[("L=X/m", {L: X / 2}, (X,))])
    for barred in (True, False):
        for m, t, g0 in [("2", "1", False), ("2", "-2", False), ("2", "-5", False), ("2", "-3", True),
                         ("2", "-5", True), ("2", "0", False), ("3/2", "-5/2", True)]:
            ok &= run_point(f"CU2{'b' if barred else 'u'} m={m}, t={t}{' omG=0' if g0 else ''}", "CU2", m, t,
                            barred=barred, omG0=g0, branches=[("L=X/m", {L: X / Q_(m)}, (X, V))])
        ok &= run_point(f"CU2{'b' if barred else 'u'}0 m=2 omG=0", "CU2", "2", None, barred=barred, zero=True,
                        omG0=True, branches=[("L=X/m", {L: X / 2}, (X,))])
    for d, q in [("2", "2"), ("2", "1"), ("3/2", "0"), ("3", "3")]:
        if F(d) == F(q):
            br = [("Z=-LA", {Z: -L * X}, (L, X))]
        else:
            br = [("A=0", {X: 0}, (L, Z))]
        ok &= run_point(f"CB d={d}, q={q}", "CB", d, q, branches=br, keep=["X"] if F(d) == F(q) else None)
    ok &= run_point("CB0 d=2", "CB", "2", None, zero=True, branches=[("A=0", {X: 0}, (L,))])
    for barred in (True, False):
        for d, n in [("2", "1/2"), ("3/2", "1/3")]:
            ok &= run_point(f"CB3{'b' if barred else 'u'} d={d}, n={n}", "CB3", d, n, barred=barred,
                            branches=[("b0", {}, (L, Bz))])
        for d, t in [("2", "0"), ("2", "-2"), ("2", "-3"), ("2", "-5")]:
            ok &= run_point(f"CB4{'b' if barred else 'u'} d={d}, t={t}", "CB4", d, t, barred=barred,
                            branches=[("b bdd", {}, (L, V))])
        ok &= run_point(f"CB4{'b' if barred else 'u'}0 d=2", "CB4", "2", None, barred=barred, zero=True,
                        branches=[("b bdd", {}, (L,))])
    # C1: faces divisible by H; with H != 0 inconsistent
    P, lim = own_point("C1")
    mine = own_faces(P, lim)
    theirs = m137_faces("C1", None, None)
    agree = all(sp.expand(mine[n][1] - theirs[n][1]) == 0 for n in IF.ROWS)
    ok &= agree
    H = sp.expand((A ** 2 - 1) * ((B - A) ** 2 - 1))
    print(f"== (C) C1: faces {'AGREE' if agree else 'DIFFER'} with M137")
    for n in IF.ROWS:
        r_ = sp.div(sp.Poly(mine[n][1], A, B), sp.Poly(H, A, B))[1]
        print(f"   {n}: k-order {mine[n][0]}, divisible by H: {r_.is_zero}")
    unit, info = IF.unit_ideal([mine[n][1] for n in IF.ROWS], [H], "C1")
    print(f"   own verdict H != 0: {'EXCLUDED' if unit else 'survives'} ({info})")
    quo = [sp.cancel(mine[n][1] / H) for n in ("C3", "L4_W11", "L4_H03")]
    print(f"   (faces / H) of C3, W11, H03, eliminated onto A, B: {IF.basis(quo, [], ['A', 'B'], 'C1q')}")
    print(f"\nALL FACES AGREE: {ok}   total {time.time() - t0:.0f}s")
