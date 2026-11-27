# Last updated 2026-11-27 12:13 by X49
"""Exact residue ideal and corner Jacobian at every point of the sheet."""
import argparse
from flint import fmpq_mat, fmpq_poly
from qslib import singular

from raw49 import load_raw, specialize, P
from tri49 import NORMAL


def bareiss(rows):
    a = [r[:] for r in rows]
    last = 1
    sign = 1
    for k in range(len(a) - 1):
        i = next(i for i in range(k, len(a)) if a[i][k])
        if i != k:
            a[k], a[i] = a[i], a[k]
            sign *= -1
        for i in range(k+1, len(a)):
            for j in range(k+1, len(a)):
                a[i][j] = (a[k][k]*a[i][j]-a[i][k]*a[k][j])/last
        last = a[k][k]
    return sign * a[-1][-1]


def full_rank_rows(matrix):
    """Indices spanning the input rows, using exact rational row elimination."""
    pivots = {}
    selected = []
    for i, row in enumerate(matrix):
        v = list(row)
        for j, basis in pivots.items():
            if v[j]:
                v = [a-v[j]*b for a, b in zip(v, basis)]
        pivot = next((j for j, a in enumerate(v) if a), None)
        if pivot is not None:
            pivots[pivot] = [a/v[pivot] for a in v]
            selected.append(i)
    return selected


def face_check(g, rows):
    variables = [n for n in g if n not in {"h", "s", "k8v0", "k8v1"}] + ["ig"]
    F = [r.subs({"h": 0, "s": 0}) for r in rows]
    L = ["12*k3v0+g1"] + [n for n in NORMAL if n != "k3v0"]
    for prime in (P, 0):
        sc = [singular.ring(prime, variables), singular.ideal([r for r in F if r], char=prime),
              "ideal J=I,ig*g1-1;", f"ideal L=ig*g1-1,{','.join(L)};",
              "option(redSB); ideal G=std(J); ideal H=std(L);",
              singular.emit("len", "size(G)"),
              singular.emit("faceEqualsL", "size(reduce(L,G))+size(reduce(J,H))")]
        ans = singular.run("\n".join(sc), timeout=45, cores="4-7", max_rss_gb=2.6)
        print("face", prime, ans.summary(), ans.values, flush=True)
        if not ans.ok:
            raise SystemExit(3)
        assert ans.values["faceEqualsL"] == "0"


def jac_check(ctx, g, rows):
    zero = ctx.constant(0)
    graph0 = {n: zero for n in ["h", "s"]+NORMAL} | {"k3v0": -g["g1"]/12}
    assert all(not specialize(g, r, **graph0) for r in rows)
    J = [[specialize(g, r.derivative(n), **graph0) for n in ["s"]+NORMAL] for r in rows]
    H = [specialize(g, r.derivative("h"), **graph0) for r in rows]
    point = [int(n == "g1") for n in g]
    pivot = full_rank_rows([[d(*point) for d in row] for row in J])
    assert len(pivot) == 17
    d = bareiss([J[i] for i in pivot])
    print("Sample-selected normal determinant factorization", d.factor(), flush=True)
    v = [zero]*16+[g["k8v1"]*28]
    for i in range(len(rows)):
        assert not H[i] + sum((a*b for a,b in zip(J[i], v)), zero)
    return J, pivot


def graph_sample(g, rows, J, pivot, coords, order):
    # A one-parameter exact finite-order graph through a test point of L.
    vals = dict(zip(("g1", "k4v0", "k5v0", "k6v0", "k7v0", "k8v0", "k8v1"), coords))
    point = [vals.get(n, int(n == "k3v0")*(-coords[0]/12)) for n in g]
    # Use a square normal minor on s=0 instead of assuming which augmented row to drop.
    active = full_rank_rows([[d(*point) for d in row[1:]] for row in J])
    M = fmpq_mat([[d(*point) for d in J[i][1:]] for i in active])
    assert len(active) == 16
    Q = {n: fmpq_poly([u]) for n, u in zip(g, point)}
    Q["h"] = fmpq_poly([0, 1])
    def coeff(row, k):
        acc = 0
        for exps, c in row.terms():
            val = fmpq_poly([c])
            for n, e in zip(g, exps):
                if e:
                    val = (val * Q[n]**e).truncate(k+1)
                    if not val:
                        break
            acc += val[k]
        return acc
    for k in range(1, order+1):
        R = M.solve(fmpq_mat([[-coeff(rows[i], k)] for i in active]))
        for i, n in enumerate(NORMAL):
            Q[n][k] = R[i,0]
        err = [(i, res) for i, row in enumerate(rows) if (res := coeff(row, k))]
        nonzero = [(n, Q[n][k]) for n in NORMAL if Q[n][k]]
        print("graph order", k, "updates", nonzero, "bad", err[:4], flush=True)
        if err:
            break


def main():
    from flint import fmpq
    p = argparse.ArgumentParser()
    p.add_argument("mode", choices=("face", "jac", "graph"))
    p.add_argument("--order", default=4, type=int)
    a = p.parse_args()
    ctx, g, rows = load_raw()
    if a.mode == "face":
        face_check(g, rows)
    else:
        J, pivot = jac_check(ctx, g, rows)
        if a.mode == "graph":
            graph_sample(g, rows, J, pivot, list(map(fmpq, [1,2,3,5,7,11,13])), a.order)

if __name__ == "__main__":
    main()
