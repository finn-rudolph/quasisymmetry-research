# Last updated 2026-11-27 12:11 by X49
"""Inspect exact affine pivots for the (h,s) corner."""
from raw49 import load_raw, specialize, P
import sys

NORMAL = ("k3v0 k3v1 k3v3 k4v1 k4v2 k4v4 k5v1 k5v2 k5v4 "
          "k6v1 k6v2 k6v5 k7v1 k7v2 k7v5 k8v6").split()


def unit_pivot(coeff, ix, h_ok):
    """Test for a constant times an invertible monomial at the corner."""
    return len(coeff) == 1 and all(
        not e or j in ix for j, e in enumerate(coeff.monoms()[0])
    ) and int(coeff.coeffs()[0].p) % P and int(coeff.coeffs()[0].q) % P


def triangular(ctx, g, polys, variables, units):
    rows = list(polys)
    live = list(variables)
    unit_idx = [list(g).index(n) for n in units]
    while live:
        found = []
        for i, row in enumerate(rows):
            if not row:
                continue
            for n in live:
                j = list(g).index(n)
                if row.degrees()[j] != 1:
                    continue
                c = row.derivative(n)
                if not unit_pivot(c, unit_idx, False):
                    continue
                remainder = c*g[n] - row
                try:
                    ans = remainder/c
                except Exception:
                    continue
                found.append((len(ans), i, n, c, ans))
        if not found:
            break
        _, i, n, c, ans = min(found, key=lambda x: x[:3])
        print("pivot", i, n, c, "terms", len(ans), "rhs", str(ans)[:360], flush=True)
        rows = [specialize(g, row, **{n: ans}) if row and row.derivative(n) else row
                for row in rows]
        live.remove(n)
    print("uneliminated", live, "remaining rows", sum(bool(r) for r in rows), flush=True)
    for i, r in sorted(enumerate(rows), key=lambda t:len(t[1])):
        if r and len(r) < 10:
            print("rem", i, r, flush=True)
    return rows, live


def main():
    ctx, g, rows = load_raw()
    zero = ctx.constant(0)
    sheet = {"h": zero, "s": zero, **dict.fromkeys(NORMAL, zero), "k3v0": -g["g1"]/12}
    mode = sys.argv[1]
    if mode == "face":
        for value in (0, 1/8):
            print("face z =", value, flush=True)
            rr = [specialize(g, r, h=zero, s=zero, k3v3=ctx.constant(0) if not value else ctx.constant(1)/8) for r in rows]
            triangular(ctx, g, rr, [n for n in NORMAL if n != "k3v3"], ["g1"])
    if mode == "s0":
        rr = [specialize(g, r, s=zero) for r in rows]
        triangular(ctx, g, rr, NORMAL, ["g1"])
    if mode == "jac":
        names = ["h", "s"] + NORMAL
        J = [[specialize(g, f.derivative(n), **sheet) for n in names] for f in rows]
        rr = [sum((g[n]*a for n, a in zip(names, row)), zero) for row in J]
        triangular(ctx, g, rr, ["s"]+NORMAL, ["g1"])


if __name__ == "__main__":
    main()
