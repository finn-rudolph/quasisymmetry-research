"""Referee: (C) families at the zeros of k -- partition check and Singular re-decision of every stratum, from M137's
parametric faces (validated pointwise by indep_C.py) and M137's strata geometry (slice2d with sign_a = -1).

    swarm/sw run M137 swarm/M137/review/redecide_C.py > swarm/M137/review/redecide_C.txt
"""
import sys
import time
from fractions import Fraction as F
from pathlib import Path

import sympy as sp

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))
import redecide_B as RB  # noqa: E402
import indep_C as IC  # noqa: E402
import partition_check as PC  # noqa: E402
import slice2d  # noqa: E402
import engine as M_engine  # noqa: E402
from cells import Row, refine, strata  # noqa: E402

t0 = time.time()
X, L, Z, V, Bz = sp.symbols("X L Z V Bz")
m, d, q, t, n_ = sp.symbols("m d q t n")
NC = 8
ROWS = IC.IF.ROWS


def groups(kind, barred=None, zero=False, omG0=False):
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
    exec(IC._defs, ns)
    sm = (barred, zero)
    if kind == "CU":
        E = Eng([("mu", "-m"), ("Lam", "-d")], [("xi", NC), ("la", NC)], ["m", "d"], ns["build_CU"])
    elif kind == "CU1":
        E = Eng([("mu", "-m"), ("Ze", "-q")], [("xi", 0), ("la", NC)] + ([] if zero else [("ze", NC)]), ["m", "q"],
                lambda G, e: ns["build_CU1"](G, e, zero))
    elif kind == "CU2":
        E = Eng([("mu", "-m"), ("Th", "-t")], [("xi", 0), ("la", NC)] + ([] if zero else [("nu", NC)]), ["m", "t"],
                lambda G, e: ns["build_CU1"](G, e, small=sm))
    elif kind == "CB":
        E = Eng([("Lam", "-d"), ("Ze", "-q")], [("xi", 0), ("la", NC)] + ([] if zero else [("ze", NC)]), ["d", "q"],
                lambda G, e: ns["build_CB"](G, e, zero))
    elif kind == "CB3":
        E = Eng([("Lam", "-d"), ("Be", "-n")], [("be", NC), ("la", NC)], ["d", "n"],
                lambda G, e: ns["build_CB3"](G, e, barred))
    elif kind == "CB4":
        E = Eng([("Lam", "-d"), ("Th", "-t")], [("be", 0), ("la", NC)] + ([] if zero else [("nu", NC)]), ["d", "t"],
                lambda G, e: ns["build_CB4"](G, e, barred, zero))
    S = E.all_rows(want=IC.IF.WANT, contractions=False)
    return E, {nm: E.groups(S[nm]) for nm in ROWS}


def run(name, kind, tris, e1, e2, branches, domain, **kw):
    eng, G = groups(kind, **kw)
    syms = {nm: sp.Symbol(nm) for nm in eng.names}
    syms.update(xi=X, la=L, ze=Z, nu=V, be=Bz)
    Fm = slice2d.Family.__new__(slice2d.Family)
    Fm.e1, Fm.e2 = e1, e2
    surv = []
    for ti, T in enumerate(tris):
        Gs = [tuple(F(c) for c in g) for g in T]

        def hom(key, Gs=Gs):
            a, b1, b2 = key
            lin = [-F(a, 2) * g[2] + b1 * g[0] + b2 * g[1] for g in Gs]
            return (lin[1], lin[2], lin[0])

        def to_exp(p, Gs=Gs):
            u, v = p
            w = 1 - u - v
            h = [w * Gs[0][i] + u * Gs[1][i] + v * Gs[2][i] for i in range(3)]
            return None if h[2] == 0 else (h[0] / h[2], h[1] / h[2])

        def to_uv(e1v, e2v, Gs=Gs):
            lam = slice2d.solve3(Gs, (e1v, e2v, 1))
            s = sum(lam)
            if s <= 0:
                return None
            lam = [x / s for x in lam]
            return None if min(lam) < 0 else (lam[1], lam[2])
        rows = [Row(nm, G[nm].keys(), hom) for nm in ROWS]
        part_ok = PC.check(f"{name} T{ti} partition", rows)
        cells = refine(rows, [(F(0), F(0)), (F(1), F(0)), (F(0), F(1))])
        edges, verts = strata(cells)
        st = [("cell", Q, (sum(p[0] for p in Q) / len(Q), sum(p[1] for p in Q) / len(Q))) for Q, _ in cells]
        st += [("edge", (a, b), ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)) for a, b in edges]
        st += [("vertex", p, p) for p in verts]
        nex = 0
        for kd, geom, c in st:
            ec = to_exp(c)
            if ec is None or not domain(*ec, kind=kd):
                continue
            params, psub, member, desc = Fm.param(kd, geom, to_exp, to_uv, Gs)
            tops = {R.name: tuple(sorted(R.tops(c))) for R in rows}
            faces = {nm: sp.expand(sum((eng.to_sympy(G[nm][k], drop_corr=True, syms=syms) for k in tops[nm]),
                                       sp.Integer(0))) for nm in ROWS}
            for bname, bsub, guards in branches({"kind": kd, "rep": ec}):
                gs = [sp.expand(sp.sympify(g).subs(psub)) for g in guards]
                eqs = [sp.expand(sp.numer(sp.together(faces[nm].subs(bsub).subs(psub)))) for nm in ROWS]
                res = RB.decide(eqs, gs, params, member)
                if res:
                    surv.append(desc)
                    print(f"[{name} T{ti}] {desc} {bname}: SURVIVES {res}", flush=True)
                else:
                    nex += 1
        print(f"[{name} T{ti}] {len(st)} strata; {nex} branch-strata excluded; partition ok {part_ok}", flush=True)
    return surv


if __name__ == "__main__":
    run("CU", "CU", [[(1, 0, 1), (1, 0, 0), (0, 1, 0)], [(1, 0, 1), (1, 0, 0), (0, -1, 0)]], m, d,
        lambda info: [("XL", {}, [X, L])] + ([("X-mL!=0", {}, [X, L, X - m * L])]
                                             if info["rep"][0] == info["rep"][1] else []),
        lambda a, b, kind: a > 1)
    run("CU1", "CU1", [[(1, 1, 1), (1, 2, 0), (0, -1, 0)]], m, q,
        lambda info: [("L=X/m", {L: X / m}, [X, Z])], lambda a, b, kind: a > 1 and b < 2 * a - 1)
    for barred in (True, False):
        for g0 in (False, True):
            run(f"CU2{'b' if barred else 'u'}{' omG=0' if g0 else ''}", "CU2", [[(1, 1, 1), (1, 1, 0), (0, -1, 0)]],
                m, t, lambda info: [("L=X/m", {L: X / m}, [X, V])], lambda a, b, kind: a > 1 and b < a,
                barred=barred, omG0=g0)
    run("CB", "CB", [[(1, 1, 1), (1, 1, 0), (0, -1, 0)]], d, q,
        lambda info: [("Z=-LA", {Z: -L * X}, [L, X])] if info["rep"][0] == info["rep"][1]
        else [("A=0", {X: 0}, [L, Z])], lambda a, b, kind: a > 1 and b <= a)
    for barred in (True, False):
        run(f"CB3{'b' if barred else 'u'}", "CB3", [[(1, 0, 1), (1, 1, 1), (1, 0, 0)]], d, n_,
            lambda info: [("b0", {}, [L, Bz, n_, 1 - n_, d - 1])], lambda a, b, kind: a > 1 and 0 < b < 1,
            barred=barred)
        run(f"CB4{'b' if barred else 'u'}", "CB4", [[(1, 1, 1), (1, 1, 0), (0, -1, 0)]], d, t,
            lambda info: [("b bdd", {}, [L, V])], lambda a, b, kind: a > 1 and b < a, barred=barred)
    print(f"total {time.time() - t0:.0f}s")
