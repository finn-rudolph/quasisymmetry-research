"""Referee: re-decide every stratum of M137's (A) families U, U1, U2b, U2u, B, B2b, B2u (and (C)'s CU, CU1, CB) with
Singular, from M137's parametric faces (validated pointwise by the referee's own engine) and M137's strata
geometry (slice2d.Family.param).  All six rows at once; the decision procedure is redecide_B.decide (own).

    swarm/sw run M137 swarm/M137/review/redecide_A.py > swarm/M137/review/redecide_A.txt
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
import indep_run as IR  # noqa: E402
import slice2d  # noqa: E402
from cells import Row, refine, strata  # noqa: E402

t0 = time.time()
X, L, Z, V, hF = sp.symbols("X L Z V hF")
m, d, q, t = sp.symbols("m d q t")


def run_family(name, fam, tris, e1, e2, branches, domain, **kw):
    eng, G = IR.m137_groups(fam, **kw)
    syms = {n: sp.Symbol(n) for n in eng.names}
    syms.update(xi=X, la=L, ze=Z, nu=V)
    Fm = slice2d.Family.__new__(slice2d.Family)   # only its param() (strata geometry) is used
    Fm.e1, Fm.e2 = e1, e2
    survivors = []
    for ti, T in enumerate(tris):
        Gs = [tuple(F(c) for c in g) for g in T]

        def hom(key, Gs=Gs):
            a, b1, b2 = key
            lin = [F(a, 2) * g[2] + b1 * g[0] + b2 * g[1] for g in Gs]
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
        rows = [Row(n, G[n].keys(), hom) for n in IR.IF.ROWS]
        cells = refine(rows, [(F(0), F(0)), (F(1), F(0)), (F(0), F(1))])
        edges, verts = strata(cells)
        st = [("cell", Q, (sum(p[0] for p in Q) / len(Q), sum(p[1] for p in Q) / len(Q))) for Q, _ in cells]
        st += [("edge", (a, b), ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)) for a, b in edges]
        st += [("vertex", p, p) for p in verts]
        n_ex = 0
        for kind, geom, c in st:
            ec = to_exp(c)
            if ec is None or not domain(*ec, kind=kind):
                continue
            params, psub, member, desc = Fm.param(kind, geom, to_exp, to_uv, Gs)
            tops = {R.name: tuple(sorted(R.tops(c))) for R in rows}
            faces = {n: sp.expand(sum((eng.to_sympy(G[n][k], drop_corr=True, syms=syms) for k in tops[n]),
                                      sp.Integer(0))) for n in IR.IF.ROWS}
            info = {"kind": kind, "rep": ec, "psub": psub, "params": params}
            for bname, bsub, guards in branches(info):
                gs = [sp.expand(sp.sympify(g).subs(psub)) for g in guards]
                eqs = [sp.expand(sp.numer(sp.together(faces[n].subs(bsub).subs(psub)))) for n in IR.IF.ROWS]
                res = RB.decide(eqs, gs, params, member)
                if res:
                    survivors.append(f"{desc} {bname}: {res}")
                    print(f"[{name} T{ti}] {desc} {bname}: SURVIVES {res}", flush=True)
                else:
                    n_ex += 1
        print(f"[{name} T{ti}] {len(st)} strata examined in the triangle; {n_ex} branch-strata excluded", flush=True)
    return survivors


def br_U(info):
    out = [("XL", {}, [X, L])]
    if info["rep"][0] == info["rep"][1]:
        out.append(("X+mL!=0", {}, [X, L, X + m * L]))
    return out


def br_B(info):
    dv, qv = info["rep"]
    if dv <= 0 and qv < 1:
        return [("hF=X^2", {hF: X ** 2}, [L, Z])]
    if dv <= 0:
        return [("hF=X^2-Z", {hF: X ** 2 - Z}, [L, Z])]
    return [("free", {}, [L, Z])]


if __name__ == "__main__":
    U2tri = [[(F(1, 2), F(1, 2), 1), (1, 1, 0), (0, -1, 0)]]
    run_family("U", "U", [[(0, 0, 1), (1, 0, 0), (0, 1, 0)], [(0, 0, 1), (1, 0, 0), (0, -1, 0)]], m, d, br_U,
               lambda a, b, kind: a > 0)
    run_family("U1", "U1", [[(0, 1, 1), (1, 2, 0), (0, -1, 0)]], m, q,
               lambda info: [("L=-X/m", {L: -X / m}, [X, Z])], lambda a, b, kind: a > 0 and b < 1 + 2 * a)
    for barred in (True, False):
        run_family("U2" + ("b" if barred else "u"), "U2", U2tri, m, t,
                   lambda info: [("L=-X/m", {L: -X / m}, [X, V])], lambda a, b, kind: a > F(1, 2) and b < a,
                   barred=barred)
    run_family("B", "B", [[(0, 1, 1), (-1, 0, 0), (0, -1, 0)], [(0, 1, 1), (0, -1, 0), (1, 1, 0)]], d, q, br_B,
               lambda a, b, kind: b <= 1 if a <= 0 else b < 1 + a)
    for barred in (True, False):
        run_family("B2" + ("b" if barred else "u"), "B2", U2tri, d, t,
                   lambda info: [("x bdd", {}, [L, V])], lambda a, b, kind: a > F(1, 2) and b < a, barred=barred)
    print(f"total {time.time() - t0:.0f}s")
