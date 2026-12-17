"""Weighted polynomial consequences for the X153 H series, indices ≤ 22.

Run from the root with swarm/sw run X305 lean-pressure/gen/large_tilt_series.py.
The finite matrix projects away W², and B² too in the isotropic case.
The final witnesses refer to the unmodified pressure coefficients,
including C and h. Lean checks the coefficients from the flow, then
the pulled-back identities. No matrix rank or specialization is trusted.
"""
import hashlib
import math
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "swarm" / "X153"))
from noniso import Noniso
from P_matrix import pivots, primitive, monoms, report
from flint import nmod_mat, fmpz_mat, fmpq_mpoly_ctx, fmpq

Q = Noniso(22)
A, B, W, J, Y, C, d, h = Q.ctx.gens()
g = A**2 + B**2


def solve(columns, target, n, prime):
    """Select a square subsystem modulo a prime. Solve it over Q.

    The caller checks the resulting rational identity on the original rows.
    """
    count = len(columns)
    mat = nmod_mat(n, count+1, prime)
    for j, column in enumerate(columns + [target]):
        for i, v in column.items():
            mat[i, j] = v % prime
    piv = pivots(mat)
    assert count not in piv
    mat = nmod_mat(len(piv), n, prime)
    for j, s in enumerate(piv):
        for i, v in columns[s].items():
            mat[j, i] = v % prime
    rows = pivots(mat)
    r = len(rows)
    assert r == len(piv)
    mat, b = fmpz_mat(r, r), fmpz_mat(r, 1)
    idx = {i: t for t, i in enumerate(rows)}
    for j, s in enumerate(piv):
        for i, v in columns[s].items():
            if i in idx:
                mat[idx[i], j] = v
    for i, v in target.items():
        if i in idx:
            b[idx[i], 0] = v
    sol = mat.solve(b)
    return {s: sol[j, 0] for j, s in enumerate(piv)}


def compute(name, k, tar, zero, iso=False, prime=65521):
    """Use half-unit weights and reflection in (B,W,J)."""
    # Use D = dY instead of d. Every d is accompanied by a Y.
    weights = dict(W=4, B=2, A=2, Y=4, d=4, J=7)
    if 'Y' in zero:
        zero += 'd'
    names = [s for s in weights if s not in zero]
    wt = tuple(weights[w] for w in names)
    ctx = fmpq_mpoly_ctx.get(names)
    mp = dict(zip(names, ctx.gens()))
    args = [mp.get(s, ctx.constant(0)) for s in Q.s.names]

    def convert(f):
        out = {}
        for m, c in f.to_dict().items():
            w = list(m)
            w[4] -= w[6]
            assert w[4] >= 0 or any(w[Q.s.idx[s]] for s in zero)
            if w[4] >= 0:
                out[tuple(w)] = c
        return Q.ctx.from_dict(out).compose(*args)

    def back(f):
        return f.compose(*[d*Y if i == 'd' else Q.g[i] for i in names])

    gg = convert(g)

    def isot(f):
        return divmod(f, gg)[1] if iso else f

    # Q.Rs eliminates C by r10. Q.S also removes h via r12.
    pole = 'C' in zero
    pol = list(Q.S if pole else Q.Rs)
    if pole:
        pol[10] = Q.C0 * fmpq(3, 4)
    pol = [isot(convert(f)) for f in pol]
    pivot = pol[8] if "W" in names else None

    def normal(f):
        f = isot(f)
        return isot(divmod(f, pivot)[1]) if pivot else f

    def parity(vs, m):
        return sum(e for v, e in zip(vs, m) if v in "BWJ") % 2

    parity0 = parity(Q.s.names, next(iter(tar.to_dict())))

    def allowed(m):
        reduced = all(e <= 1 for v, e in zip(names, m) if v == "W" or iso and v == "B")
        return reduced and parity(names, m) == parity0

    mons = [m for m in monoms(k, wt) if allowed(m)]
    idx = {m: i for i, m in enumerate(mons)}
    columns, slots = [], []
    for i, p in enumerate(pol):
        if not p or i % 2:
            continue
        p = normal(p)
        if not p:
            continue
        for m in monoms(k-i, wt):
            if not allowed(m):
                continue
            f = normal(p * ctx.from_dict({m: 1}))
            if not f:
                continue
            data, scale = primitive(f)
            columns.append({idx[t]: v for t, v in data.items()})
            slots.append((i, m, scale))
    data, den = primitive(normal(convert(tar)))
    target = {idx[m]: v for m, v in data.items()}
    sol = solve(columns, target, len(mons), prime)
    report(name, k, len(mons), len(columns), "pivots", len(sol))
    mult = [{} for p in pol]
    for t, c in sol.items():
        i, m, scale = slots[t]
        mult[i][m] = c * scale / den
    mult = [ctx.from_dict(a) for a in mult]
    rem = isot(convert(tar) - sum(v*p for v, p in zip(mult, pol)))
    if pivot:
        mult[8], rem = divmod(rem, pivot)
        rem = isot(rem)
    assert not rem

    # Restore dY, the h coefficient in row 12, and the C coefficient in row 10.
    mult = [back(f) for f in mult]
    if pole:
        for i, p in enumerate(Q.Rs):
            if i != 12:
                mult[12] -= mult[i] * (p.derivative(7) // (Y**2*g))
        mult[10] += fmpq(4,3) * sum(m*row.derivative(5)
                                    for i, (m, row) in enumerate(zip(mult, Q.L)) if i != 10)
    else:
        mult[10] = -sum(m*row.derivative(5) for m, row in zip(mult, Q.L)) / Q.L[10].derivative(5)
    rem = tar - sum(v*p for v, p in zip(mult, Q.L))
    env = {i: 0 for i in zero if i != 'd'}
    rem = rem.subs(env)
    if iso:
        m, rem = divmod(rem, g)
        mult.append(m)
    assert not rem, rem
    # Lean restricts the rows alone. Drop vanishing multiplier terms here.
    mult = [m.subs(env) for m in mult]
    report(name, "terms", sum(map(len, mult)), "products",
           sum(len(p.subs(env))*len(v) for v, p in zip(mult, Q.L)))
    return mult


def encode(p):
    def coeff(v):
        assert v.q == 1
        v = int(v)
        c, n = ("ofNat", v) if v >= 0 else ("negSucc", -v-1)
        return f"Int.{c} (nat_lit {n})"

    def code(m):
        assert len(m) == 8 and all(0 <= j < 256 for j in m)
        return sum(int(j)*256**i for i,j in enumerate(m))

    terms = sorted((code(m), coeff(v)) for m,v in p.to_dict().items())
    return "[" + ",\n   ".join(f"({v}, nat_lit {m})" for m,v in terms) + "]"


def line(terms):
    return [terms.get(i, A*0) for i in range(23)]


def generate():
    yield """module

public import QS.Lib.LargeTiltSeriesElim

/-!
Generated by gen/large_tilt_series.py. The inputs are the coefficients
of 16R, in the slot order A, B, W, J, Y, C, d, h. Entry 23 in an isotropic
certificate refers to A²+B². Every other index refers to a raw row.
-/

@[expose] public section

namespace QS.LargeTilt.Series.Data

open Cert Elim

noncomputable section
"""
    scales = [math.lcm(*(int(v.q) for v in (16*p).to_dict().values())) for p in Q.L]
    assert all(9699690**i % int(c.q) == 0 for v in Q.s.xs.values()
               for i,f in enumerate(v) for c in f.to_dict().values())
    for i, p in enumerate(Q.L):
        if p:
            yield f"def r{i} : CPoly :=\n  {encode(16*scales[i]*p)}\n"
    yield ("def rows : Table\n" + "".join(f"  | {i} => ({scales[i]}, r{i})\n"
           for i, p in enumerate(Q.L) if p) + "  | _ => (1, [])\n")

    # The two odd equations, three branches of g = 0, the isotropic
    # reduction, and the final two families.
    specs = [
        ("oddB", B*J, "", line({9: A*0+fmpq(8,123)})),
        ("oddW", W*J, "", line({9: -A*fmpq(5973,40)*fmpq(8,123)/20, 11: A*0+fmpq(1,20)})),
        ("face", g**6, "Y", compute("face",24,g**6,"Y")),
        ("odd", A**10, "BWC", compute("odd",20,A**10,"BWC")),
        ("mixed", g**8, "JC", compute("mixed",32,g**8,"JC")),
        ("iso", A**7*Y**2, "J", compute("iso",22,A**7*Y**2,"J",True)),
        ("horiz", A**5*(W+6*A*B), "Y", compute("horiz",14,A**5*(W+6*A*B),"Y",True)),
        ("vert", 144*W**2+(d*Y)**2, "AB", line({8: A*0+144})),
        ("vertJ", J**2, "AB", line({10: -d*Y/336, 14: A*0+fmpq(1,28)})),
    ]
    for name, target, zero, mult in specs:
        vals = [m/(16*k) for m,k in zip(mult,scales)] + mult[23:]
        den = math.lcm(*(int(v.q) for m in vals for v in m.to_dict().values()))
        terms = [v*den for v in vals]
        env = {i: 0 for i in zero}
        lhs = sum(t*16*k*(p.subs(env) if env else p) for t,k,p in zip(terms,scales,Q.L))
        if len(terms) == 24:
            lhs += terms[23]*g
        assert lhs == den*target
        links = []
        for i,m in enumerate(terms):
            if m:
                yield f"def {name}{i} : CPoly :=\n  {encode(m)}\n"
                links.append(f"({i}, {name}{i})")
        yield f"def {name} : Witness :=\n  (nat_lit {den}, [{', '.join(links)}])\n"

    yield """-- Check all weighted multiplier identities against the original rows.
set_option maxHeartbeats 100000000 in
set_option maxRecDepth 100000 in
theorem tests : Tests rows := by
  constructor"""
    for name, *_ in specs:
        yield f"  · exact ⟨{name}, by decide +kernel⟩"
    yield """
-- Verify all seven components and the two constants through index 22.
set_option maxHeartbeats 400000000 in
set_option maxRecDepth 100000 in
theorem flow : testThrough (trial 22) 22 = true := by decide +kernel

-- Verify the coefficients of the complete pressure residual at the same trial.
set_option maxHeartbeats 400000000 in
set_option maxRecDepth 100000 in
theorem pressure : checkRows rows (trial 22) = true := by decide +kernel

theorem verified : Verified rows := ⟨flow, pressure⟩

end
end QS.LargeTilt.Series.Data
"""


if __name__ == "__main__":
    path = ROOT / "lean-pressure/QS/Data/LargeTiltSeries.lean"
    out = "\n".join(generate()).encode()
    path.write_bytes(out)
    print(path.name, len(out), hashlib.sha256(out).hexdigest())
