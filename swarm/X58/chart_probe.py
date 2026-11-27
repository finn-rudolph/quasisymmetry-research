# Last updated 2026-11-27 18:36 by X58
"""Price model J's four-dimensional algebra. Input from M107/prior/coreq107.py."""
import hashlib
import pickle
import sys
from pathlib import Path

from flint import fmpq, fmpq_mat, fmpq_mpoly_ctx, nmod_mpoly_ctx

data = Path(sys.argv[1]).read_bytes()
digest = hashlib.sha256(data).hexdigest()
assert digest == "a8059a6b1d83d555eacfe6dc128e232d4e9ae52a12696d9dbbd06b6cdd8a411e"
core = pickle.loads(data)
names = tuple(core["names"])
assert names == ("k3v1", "k3v3", "k4v4", "h", "s", "g1")
ring = fmpq_mpoly_ctx.get(names, ordering="degrevlex")
x, z, w, h, s, g = ring.gens()
rows = [ring.from_dict({m: fmpq(*c) for m, c in row.items()}) for row in core["polys"]]
print("Exact core SHA256", digest, flush=True)


def leading(f, index):
    degree = f.degrees()[index]
    return ring.from_dict({
        m[:index] + (0,) + m[index + 1:]: c for m, c in f.terms() if m[index] == degree
    })


# Normalize with the signs of this exact export. Graded lex order is x > w.
wrow = rows[7]
assert leading(wrow, 2) == 3*h**4*s
assert leading(rows[0], 0) == -g*h**6 * (h*(3*s**2-z) + 12*s**3) / 160
assert leading(rows[5], 0) == 3*g*h**5 * (3*s**2-z) / 832
xrow = -160*rows[0] - fmpq(832, 3)*h**2*rows[5]
assert leading(xrow, 0) == 12*s**3*h**6*g
for polynomial, expected in ((xrow, (2, 0)), (wrow, (0, 2))):
    bidegrees = {(m[0], m[2]) for m in polynomial.monoms()}
    assert max(bidegrees, key=lambda ij: (sum(ij), ij[0])) == expected
    print("Fibre monomials", expected, sorted(bidegrees))

# The six degree-two rows have no determinant as a simple base equation.
quad_indices = (0, 5, 6, 7, 15, 16)
bidegrees = ((0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2))
quad = []
for j in quad_indices:
    coeff = {ij: {} for ij in bidegrees}
    for (i, k, l, a, b, c), q in rows[j].terms():
        coeff[i, l][0, k, 0, a, b, c] = q
    quad.append([ring.from_dict(coeff[ij]) for ij in bidegrees])
sample = fmpq_mat([[f(0, 1, 0, 3, 2, 5) for f in row] for row in quad])
print("Coefficient matrix of six quadrics at z=1,h=3,s=2,g1=5: rank", sample.rank())


def determinant(matrix):
    work = [list(row) for row in matrix]
    previous = ring.constant(1)
    sign = 1
    for i in range(len(work)-1):
        pivot = next((j for j in range(i, len(work)) if work[j][i]), None)
        if pivot is None:
            return ring.constant(0)
        if i != pivot:
            work[pivot], work[i] = work[i], work[pivot]
            sign = -sign
        for k in range(i+1, len(work)):
            for l in range(i+1, len(work)):
                work[k][l] = (work[i][i]*work[k][l] - work[k][i]*work[i][l]) / previous
        previous = work[i][i]
    return sign * work[-1][-1]


assert determinant(quad) == 0
print("Full symbolic determinant of six quadrics is zero", flush=True)
Q = wrow.derivative(0) / (h**3*g)
slope = Q.derivative(5)
q0 = Q - slope*g
assert slope and (slope/s).is_constant() and q0.derivative(5) == 0


def on_b(f):
    """Homogenized evaluation at g = -q0/slope, followed by h,s unit removal."""
    degree = f.degrees()[5]
    coeff = [{} for _ in range(degree+1)]
    for m, c in f.terms():
        coeff[m[5]][m[:5] + (0,)] = c
    value = sum((ring.from_dict(c) * (-q0)**i * slope**(degree-i)
                 for i, c in enumerate(coeff)), ring.constant(0))
    return strip_hs(value)


def strip_hs(f):
    if not f:
        return f
    m = f.term_content().monoms()[0]
    return f / (h**m[3] * s**m[4])


def strip_guard(f, guard):
    assert f and guard
    while True:
        divisor = f.gcd(guard)
        if divisor.is_constant():
            return f
        f = f / divisor


def slope_modp(f, t, p, ctx):
    """h=t*s and z=Z*s^2; remove the lowest s power and set v=s^2."""
    minimum = min(2*m[1]+m[3]+m[4] for m in f.monoms())
    out = {}
    for m, c in f.terms():
        weight = 2*m[1]+m[3]+m[4]-minimum
        assert weight % 2 == 0
        key = (m[1], weight//2)
        coeff = int(c.p) * pow(int(c.q), -1, p) * pow(t, m[3], p)
        out[key] = (out.get(key, 0) + coeff) % p
    return ctx.from_dict(out)


bx, bw, bg = on_b(xrow), on_b(wrow), on_b(g)
assert bw.degrees()[0] == 0
norms = {}
for j in (5, 6, 15):
    res = on_b(rows[j]).resultant(bx, 0).resultant(bw, 2)
    norms[j] = res = strip_guard(strip_hs(res), bg)
    degrees = res.degrees()
    powers = {2*m[1]+m[3]+m[4] for m in res.monoms()}
    assert all((d-min(powers)) % 2 == 0 for d in powers)
    print("B norm", j, "terms", len(res), "degrees (z,h,s)", degrees[1], degrees[3], degrees[4],
          "degrees (Z,v,t)", degrees[1], (max(powers)-min(powers))//2, degrees[3], flush=True)
assert (norms[5] / norms[6]).is_constant()
assert norms[5].gcd(norms[15]).is_constant()
print("B: norms 5 and 6 proportional; norms 5 and 15 coprime in Q[z,h,s].")
lc = leading(norms[5], 1).gcd(leading(norms[15], 1))
assert (lc / (h**4*(h**2-4*s**2))).is_constant()
print("B gcd of leading z coefficients, up to a constant: h^4 (h-2s)(h+2s)")
for t in (-2, 2):
    directions = [f.compose(x, z, w, t*s, s, g) for f in (norms[5], norms[15])]
    leads = [leading(f, 1) for f in directions if f]
    assert leads
    common = leads[0]
    for f in leads[1:]:
        common = common.gcd(f)
    print("B h/s", t, "z degrees", [f.degrees()[1] if f else None for f in directions],
          "exceptional leading coefficient beyond guard s:", strip_hs(common).factor(), flush=True)
fibre = [f.subs({"h": 3, "s": 2}) for f in (norms[5], norms[15])]
print("B h=3,s=2: z degrees", [f.degrees()[1] for f in fibre], "gcd degree", fibre[0].gcd(fibre[1]).degrees()[1])

# One modular slope to estimate the size of the next projection.
p = 65521
small = nmod_mpoly_ctx.get(("Z", "v"), p, ordering="degrevlex")
slope_norms = [slope_modp(f, 3, p, small) for f in (norms[5], norms[15])]
elim = slope_norms[0].resultant(slope_norms[1], 0)
assert elim
fact = elim.factor()
print("B h/s=3, p=65521: v-resultant degree", elim.degrees()[1],
      "factor (degree,multiplicity)", sorted((f.degrees()[1], e) for f, e in fact[1]), flush=True)

# On AN, row 7 solves x and turns xrow into a quartic in w.
point = {"h": 3, "s": 2, "k3v3": 1}
an7 = wrow.subs(point)
an4 = xrow.subs(point).resultant(an7, 0)
assert an4.degrees()[2] == 4
guard = (g*Q).subs(point)
norms = []
for j in (5, 6, 15):
    quad = rows[j].subs(point).resultant(an7, 0)
    norms.append(strip_guard(an4.resultant(quad, 2), guard))
print("AN h=3,s=2,z=1: g1 degrees", [f.degrees()[5] for f in norms],
      "joint gcd degree", norms[0].gcd(norms[1]).gcd(norms[2]).degrees()[5])

# The same slope, now specializing the sources before taking common-root tests.
# x=s*X makes the signed involution trivial after the s unit is removed.
four = nmod_mpoly_ctx.get(("X", "Z", "w", "v"), p, ordering="degrevlex")
def slope_row(f):
    powers = [m[0]+2*m[1]+m[3]+m[4] for m in f.monoms()]
    low = min(powers)
    out = {}
    for m, c in f.terms():
        exponent = m[0]+2*m[1]+m[3]+m[4]-low
        assert exponent % 2 == 0
        key = (m[0], m[1], m[2], exponent//2)
        val = int(c.p) * pow(int(c.q), -1, p) * pow(3, m[3], p)
        out[key] = (out.get(key, 0)+val) % p
    return four.from_dict(out)

px, pw = slope_row(bx), slope_row(bw)
unit_guard = four.gens()[3] * slope_row(bg)
f5, f15 = (slope_row(on_b(rows[j])) for j in (5,15))

def slope_norm(f):
    n = f.resultant(px, 0).resultant(pw, 2)
    n = strip_guard(n, unit_guard)
    return small.from_dict({(m[1], m[3]): int(c) for m, c in n.terms()})

n5, n15 = slope_norm(f5), slope_norm(f15)
for old, new in zip(slope_norms, (n5,n15)):
    old = strip_guard(old, small.gens()[1])
    assert (old/new).is_constant() and (new/old).is_constant()
z_rows = [n5,n15]
bound = strip_guard(elim, small.gens()[1])
print("B modular slope: pairwise projection after stripping v degree", bound.degrees()[1], flush=True)
for name, test in [("pencil 1", f5 + f15), ("pencil 2", f5 + 2*f15),
                   ("pencil 3", f5 + 3*f15), ("cubic 4", slope_row(on_b(rows[4])))]:
    if bound.is_constant():
        break
    n = slope_norm(test)
    for old in z_rows:
        bound = bound.gcd(old.resultant(n,0))
        if bound.is_constant():
            break
    z_rows.append(n)
    print("B modular slope:", name, "projection gcd degree", bound.degrees()[1], flush=True)
