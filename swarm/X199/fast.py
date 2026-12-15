"""Quadratic parts in Lemma F from three layers of the lower rows.

Run at the repository root with swarm/sw run X199 swarm/X199/fast.py.
Uses X162's unrestricted Cartesian rows with the particular choice.
Internal algebraic check only. See fast.md for the truncation argument.
"""

from collections import defaultdict
from functools import lru_cache
import sys

from flint import fmpq, fmpq_mpoly_ctx

sys.path.insert(0, "swarm/X162")
import cartesian as disk  # noqa: E402


names = "R H W A t Z nu ni".split() + disk.profiles + "c03 j2 j4".split()
ctx = fmpq_mpoly_ctx.get(names)
var = dict(zip(names, ctx.gens()))
R, H, W, A, t, Z, n, ni = ctx.gens()[:8]
zero, one = ctx.constant(0), ctx.constant(1)
weights = dict(Q=4, C=5, M=5, N=7)
jets = ["x"] + [f"{s}{i}" for s in "PT" for i in range(9)]
degrees = [1] + list(range(1, 10))*2
power = {j: names.index(s) for j, s in enumerate(disk.names) if s in names}


def red(f):
    return (f % (A**2 + n**2/2)) % (n*ni-1)


def clip(r, f):
    """Retain 0 <= z-degree - 3*(R,H)-degree <= 2."""
    a = f.to_dict()
    assert all(3*(e[0]+e[1]) <= r for e in a)
    return red(ctx.from_dict({e: c for e, c in a.items() if e[0]+e[1] == r//3}))


def blocks(row, f):
    """Collect z-degree and normalized jet factors of the row."""
    groups = defaultdict(lambda: defaultdict(int))
    for mon, c in f.to_dict().items():
        kw = int(mon[disk.names.index("k")] - mon[disk.names.index("ki")])
        assert kw % 2 == 0
        exp = [0]*len(names)
        factors = []
        for j, a in enumerate(mon):
            if not a or disk.names[j] in ("k", "ki"):
                continue
            if disk.names[j] in jets:
                factors.extend([jets.index(disk.names[j])]*int(a))
            else:
                exp[power[j]] = int(a)
        r = weights[row] - kw - sum(degrees[i] for i in factors)
        groups[(r, tuple(factors))][tuple(exp)] += c * fmpq(-4)**(kw//2)
    out = {}
    for key, coeffs in groups.items():
        f = red(ctx.from_dict(dict(coeffs)))
        if f and key[0] <= 2:
            assert key[0] >= 0, (row, key, f)
            out[key] = f
    return out


def dw(f):
    return f.derivative("W")


def solve(a, r, f):
    """Solve (r-a + d/dW) u = f on polynomials."""
    assert a != r
    ans = zero
    while f:
        f = f/(r-a)
        ans += f
        f = -dw(f)
    return red(ans)


def check():
    raw = disk.reduced(disk.raw(top=4, plateau=False), width=4)
    rows = {j: blocks(j, p) for j, p in raw.items()}
    print("jet blocks", {j: len(f) for j, f in rows.items()})
    X = [zero, A, red(-n**2-A**2), zero]
    V = [one, zero, Z, zero]
    U = [zero, t, zero, R]

    def evaluate(r, keys):
        def total(j, seq):
            return clip(j, sum(seq, zero))

        env = [X]
        for f in ([p+x for p, x in zip(V, X)], U):
            for i in range(9):
                env.append(f)
                f = [total(j, (V[j-l]*((i+1-l)*f[l]-dw(f[l])) for l in range(j+1)))
                     for j in range(r+1)]

        @lru_cache(None)
        def product(factors, j):
            if not factors:
                return one if j == 0 else zero
            g = env[factors[-1]]
            return total(j, (g[l]*product(factors[:-1], j-l) for l in range(j+1) if g[l]))

        result = {}
        for key in keys:
            if key == "X":
                # Terms n² z² (1-z⁴/16) and -nz³ U/2 have no retained part at r>=4.
                result[key] = total(r, (V[r-i]*((1-i)*X[i]-dw(X[i]))-X[i]*X[r-i]
                                        for i in range(r+1)))
            else:
                result[key] = total(r, (a*product(m, r-d) for (d, m), a in rows[key].items()))
        return result

    for r in range(4, 9):
        X.append(zero)
        V.append(zero)
        U.append(zero)
        f = evaluate(r, "XQC")
        X[r] = solve(1, r, f["X"])
        # (r-1+L) X_r = Riccati forcing.
        rhs = -3*f["Q"]/8 - ((r-1)*f["X"]+dw(f["X"]))
        V[r] = solve(2, r, solve(1, r, rhs))
        if r == 4:
            assert not dw(f["C"])
            U[r] = H - W*f["C"]/3
        else:
            U[r] = solve(4, r, solve(3, r, solve(1, r, -f["C"])))
        print(f"order {r}", X[r], V[r], U[r])
        vals = evaluate(r, "XQC" + {7: "N", 8: "M"}.get(r, ""))
        assert not any(vals[j] for j in "XQC"), vals
        if r == 7:
            v = vals["N"].subs({"W": 0})
            print("N7", v)
            assert not red(5*v - 544*A*R**2 + 192*R*H)
        if r == 8:
            v = vals["M"].subs({"W": 0})
            print("M8", v)
            assert not red(v - 36*A*R**2 + 12*R*H)


if __name__ == "__main__":
    check()
