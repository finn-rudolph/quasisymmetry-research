"""Direct Bézout certificates for the affine pole tests of companion 21.

Run from the root using swarm/sw run X228 lean-pressure/gen/place_affine.py.
The X151 jet exporter supplies the small polynomials for finding multipliers.
Lean checks those polynomials against the actual unrestricted germ rows,
including every guard, before using the multipliers.
"""

from hashlib import sha256
from itertools import product
from math import lcm
from pathlib import Path
import sys

import sympy as sp
from flint import fmpz_mat, nmod_mat

sys.path.insert(0, "swarm/X151")
import double
import tilt_pure
from reduced import reduce, step
from speed import raw
from zero_norm import coeff

i, t, n, U = sp.symbols("i t n U")
S = 5 - 2*t - 4*U


def eliminate(rows, order):
    """Solve only at pivots which are units on the branch."""
    for tag, var in order:
        pivot = sp.factor(rows[tag].diff(var))
        assert pivot != 0 and not pivot.has(var)
        assert all(g in (n, U, S, -S) for f in pivot.as_numer_denom() for g, _ in sp.factor_list(f)[1]), pivot
        rhs = sp.cancel(var - rows.pop(tag) / pivot)
        assert not rhs.has(var)
        rows = {k: sp.cancel(p.subs(var, rhs)) for k, p in rows.items()}
    return rows


def double_polys(src, y):
    """X151 I, powers of k. Q at −2 eliminates n²."""
    rg, F = src
    w = double.oncurve(rg, F, y)
    env = dict(nu=n, ni=1/n, I2=n*i, T10=n*t)
    b02, b20, c30, c12, I4, j2 = sp.symbols("b02 b20 c30 c12 I4 j2")
    order = [(("Q", 2), b02), (("Q", 0), b20), (("M", 4), c30),
             (("C", 4), c12), (("C", 0), I4), (("M", 2), j2)]
    keys = [("C", 2), ("M", -2), ("M", 0)]
    rows = {k: coeff(rg, w[k[0], 0, k[1]], env)
            for k in keys + [("Q", -2)] + [k for k, _ in order]}
    rows = eliminate(rows, order)

    def even(p):
        q = sp.Poly(p.as_numer_denom()[0], n)
        lo = min(k for k, in q.monoms())
        assert all((k - lo) % 2 == 0 for k, in q.monoms())
        return sum(c*N**((k-lo)//2) for (k,), c in q.terms())

    N = sp.Symbol("N")
    pivot = even(rows["Q", -2])
    assert pivot.subs(N, 0).is_number and pivot.subs(N, 0) != 0
    assert sp.degree(pivot, N) == 1
    N0 = sp.cancel(N - pivot / pivot.diff(N))
    return [sp.factor(even(rows[k]).subs(N, N0)).as_numer_denom()[0] for k in keys]


def linear_polys(src):
    """X151 L2, powers of h. Keep M₁ as well as M₀, dispensing with N₂."""
    w = tilt_pure.rows(src)
    E, B, C, F = sp.symbols("E B C F4")
    order = [(("C", -2), C), (("C", 0), F), (("Q", 0), B), (("Q", -1), E)]
    keys = [("Q", 1), ("C", -1), ("M", 0), ("M", 1)]
    rows = {k: sp.cancel(w[k].subs(tilt_pure.a, (4 - 2*t)/U))
            for k in keys + [k for k, _ in order]}
    # Remove the factor accounted for by the separate C₁ proof at t = 2.
    rows["Q", 1] = sp.cancel(rows["Q", 1] / (t - 2))
    rows = eliminate(rows, order)
    out = []
    for k in keys:
        _, factors = sp.factor_list(sp.factor(rows[k]).as_numer_denom()[0])
        out.append(sp.prod(f**a for f, a in factors if f not in (U, S, -S)))
    return out


def primitive(p, variables):
    """Use the same sign as Poly.primitive, ordered by base-256 code."""
    q = sp.Poly(p, *variables, domain=sp.ZZ).primitive()[1]
    d = {sum(a*256**j for j, a in enumerate(e)): int(c) for e, c in q.terms()}
    sign = 1 if d[min(d)] > 0 else -1
    return {m: sign*c for m, c in d.items()}


def codes(nvars, degree):
    for e in product(range(degree+1), repeat=nvars):
        if sum(e) <= degree:
            yield sum(a*256**j for j, a in enumerate(e))


def pivots(matrix):
    R, rank = matrix.rref()
    j = 0
    for r in range(rank):
        while R[r, j] == 0:
            j += 1
        yield j
        j += 1


def bezout(polys, nvars, degrees, degree):
    # A prime is used only to select an independent square subsystem.
    # Solve over Q and verify the integer identity on *all* monomials.
    shifts = [(j, m) for j, d in enumerate(degrees) for m in codes(nvars, degree-d)]
    mons = sorted({m+k for j, m in shifts for k in polys[j]})
    cols = [{m+k: c for k, c in polys[j].items()} for j, m in shifts] + [{0: 1}]
    mat = [[col.get(m, 0) for col in cols] for m in mons]
    mod = nmod_mat(mat, 1000000007)
    pc = list(pivots(mod))
    if len(cols)-1 in pc:
        return None
    pr = list(pivots(mod.transpose()))
    assert len(pc) == len(pr)
    print("Macaulay degree", degree, "rank", len(pc), flush=True)
    A = fmpz_mat([[mat[r][j] for j in pc] for r in pr])
    x = A.solve(fmpz_mat([[mat[r][-1]] for r in pr]))
    den = lcm(*(int(y.q) for y in x.entries()))
    mults = [{} for _ in polys]
    for j, y in zip(pc, x.entries()):
        k, m = shifts[j]
        if y != 0:
            mults[k][m] = int(y.p)*(den // int(y.q))
    check = {0: -den}
    for p, q in zip(polys, mults):
        for m, a in p.items():
            for k, b in q.items():
                check[m+k] = check.get(m+k, 0) + a*b
    assert not any(check.values())
    print("cofactors", list(map(len, mults)), "constant digits", len(str(den)), flush=True)
    return mults, den


def table(name, p):
    def item(m, c):
        return f"(Int.ofNat (nat_lit {c}), nat_lit {m})" if c >= 0 else (
            f"(Int.negSucc (nat_lit {-1-c}), nat_lit {m})")
    return f"def {name} : CPoly :=\n  [" + ",\n   ".join(item(m, p[m]) for m in sorted(p)) + "]\n"


def group(label, polynomials, variables):
    degrees = [int(sp.total_degree(p)) for p in polynomials]
    ps = [primitive(p, variables) for p in polynomials]
    print(label, "degrees", degrees, "terms", list(map(len, ps)), flush=True)
    for degree in range(max(degrees), 19):
        cert = bezout(ps, len(variables), degrees, degree)
        if cert:
            break
    assert cert
    mults, den = cert
    out = [f"namespace {label}\n"]
    for j, p in enumerate(ps):
        out.append(table(f"p{j}", p))
    for j, p in enumerate(mults):
        out.append(table(f"a{j}", p))
    out.append(f"def constant : ℕ := nat_lit {den}\n")
    for sym, name in (("p", "rows"), ("a", "multipliers")):
        out.append(f"def {name} := [" + ", ".join(f"{sym}{j}" for j in range(len(ps))) + "]\n")
    out.append(f"end {label}\n")
    return "\n".join(out)


def main():
    rg, raw_rows = raw(3)
    F = reduce(rg, raw_rows)
    F["M"] = step(rg, F)
    del F["H"]
    src = rg, F
    text = """module

public import QS.Lib.CertPoly

/-! Generated by `swarm/sw run X228 lean-pressure/gen/place_affine.py`.
For X151 I and L2, the rows and integer Bézout multipliers appear in
matching order. Variables are i, t, U (only i and t in the double cases).
See QS.Proofs.PlaceAffineBezout for the checks. -/

@[expose] public section

namespace QS.PressurePlace.Affine.Data

open Cert

"""
    for j, name in enumerate(("Negative", "Positive")):
        text += group(name, double_polys(src, double.YS[j]), (i, t)) + "\n"
    text += group("Single", linear_polys(src), (i, t, U))
    text += "\nend QS.PressurePlace.Affine.Data\n"
    assert len(text.encode()) < 2_000_000
    file = Path("lean-pressure/QS/Data/PlaceAffine.lean")
    file.write_text(text)
    print(sha256(text.encode()).hexdigest(), file)


if __name__ == "__main__":
    main()
