# Last updated 2026-11-27 12:15 by X49
"""Exact residue ideal and corner Jacobian at every point of the sheet."""
import argparse
from itertools import combinations
from qslib import singular

from raw49 import load_raw, specialize, P
from tri49 import NORMAL


def face_check(g, rows):
    variables = [n for n in g if n not in {"h", "s", "k8v0", "k8v1"}] + ["ig"]
    F = [r.subs({"h": 0, "s": 0}) for r in rows]
    L = ["12*k3v0+g1"] + [n for n in NORMAL if n != "k3v0"]
    for prime in (P,):
        sc = [singular.ring(prime, variables), singular.ideal([r for r in F if r], char=prime),
              "ideal J=I,ig*g1-1;", f"ideal L=ig*g1-1,{','.join(L)};",
              "option(redSB); ideal G=std(J); ideal H=std(L);",
              singular.emit("len", "size(G)"),
              singular.emit("faceEqualsL", "size(reduce(L,G))+size(reduce(J,H))")]
        ans = singular.run("\n".join(sc), timeout=45, cores="4-7", max_rss_gb=2.6)
        print("face", prime, ans.summary(), ans.values if ans.ok else ans.reason, flush=True)
        if not ans.ok:
            raise SystemExit(3)
        assert ans.values["faceEqualsL"] == "0"


def pure_unit(poly, g):
    if len(poly) != 1:
        return False
    mon, c = next(poly.terms())
    return sum(mon) == mon[list(g).index("g1")] and int(c.p)%P != 0 and int(c.q)%P != 0


def strip_row(row, g):
    nonzero = [f for f in row if f]
    if not nonzero:
        return row
    i = list(g).index("g1")
    e = min(int(f.term_content().monoms()[0][i]) for f in nonzero)
    scale = next((c for c in nonzero[0].coeffs() if int(c.p)%P), 1)
    return [f/(scale*g["g1"]**e) for f in row]


def pivot_block(matrix, names, g):
    rows = [row[:] for row in matrix]
    active = list(range(len(names)))
    selected = {}
    while active:
        pairs = [(i,j) for i,row in enumerate(rows) for j in active if pure_unit(row[j],g)]
        if not pairs:
            break
        i,j = min(pairs, key=lambda ij: (names[ij[1]] != "k3v3", sum(map(len, rows[ij[0]]))))
        pivot = rows.pop(i)
        a = pivot[j]
        rows = [strip_row([a*u-row[j]*v for u,v in zip(row,pivot)],g) if row[j] else row
                for row in rows]
        active.remove(j)
        selected[names[j]] = a
    return [names[j] for j in active], [[r[j] for j in active]+r[len(names):] for r in rows], selected


def jac_check(ctx, g, rows):
    zero = ctx.constant(0)
    graph0 = {n: zero for n in ["h", "s"]+NORMAL} | {"k3v0": -g["g1"]/12}
    assert all(not specialize(g, r, **graph0) for r in rows)
    names = ["s"]+NORMAL
    J = [[specialize(g, r.derivative(n), **graph0) for n in names] for r in rows]
    v8 = 28*g["k8v1"]
    assert all(not specialize(g, r.derivative("h"), **graph0) + jr[-1]*v8
               for r,jr in zip(rows, J))
    graph1 = graph0 | {"h": g["h"], "k8v6": g["h"]*v8}
    q = [specialize(g, r, **graph1).derivative("h").derivative("h").subs({"h":0})/2
         for r in rows]
    live, reduced, pivots = pivot_block([r+[b] for r,b in zip(J,q)], names, g)
    print("Unit normal pivots", pivots, "remaining", live, flush=True)
    if live:
        assert len(live) <= 2
        if len(live) == 1:
            coeffs = [r[0] for r in reduced if r[0]]
        else:
            coeffs = [a[0]*b[1]-a[1]*b[0] for a,b in combinations(reduced,2)]
            coeffs = list({str(c):c for c in coeffs if c}.values())
        print("Rank-drop minors", len(coeffs), "shortest", min(map(len,coeffs)),flush=True)
        names = ["g1","k4v0","k5v0","k6v0","k7v0","k8v0","k8v1","ig"]
        sc = [singular.ring(P,names), singular.ideal(coeffs,char=P),
              "ideal J=I,ig*g1-1; option(redSB); ideal B=std(J);",
              singular.emit("basis", "string(B)")]
        ans = singular.run("\n".join(sc), timeout=45, cores="4-7", max_rss_gb=2.5)
        print("Rank drop", ans.summary(), ans.values if ans.ok else ans.reason, flush=True)
        if not ans.ok:
            raise SystemExit(3)
    else:
        ob = sorted({str(r[-1].factor()) for r in reduced if r[-1]}, key=len)
        print("Full-family order-two obstructions", len(ob), "shortest:", ob[:10], flush=True)
    live, reduced, pivots = pivot_block([r[1:]+[b] for r,b in zip(J,q)], NORMAL, g)
    print("s=0 unit pivots", pivots, "remaining", live, flush=True)
    ob = sorted({str(r[-1].factor()) for r in reduced if r[-1]}, key=len)
    print("s=0 order-two remainders", len(ob), "shortest:", ob[:10], flush=True)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("mode", choices=("face", "jac"))
    a = p.parse_args()
    ctx, g, rows = load_raw()
    if a.mode == "face":
        face_check(g, rows)
    else:
        jac_check(ctx, g, rows)


if __name__ == "__main__":
    main()
