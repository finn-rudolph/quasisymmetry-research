# Last updated 2026-11-27 18:28 by X58
"""Factor model J's rational row 7 on Q=0. Input from M107/prior/coreq107.py."""
import hashlib
import pickle
import sys
from pathlib import Path

from flint import fmpq, fmpq_mpoly_ctx

data = Path(sys.argv[1]).read_bytes()
digest = hashlib.sha256(data).hexdigest()
assert digest == "a8059a6b1d83d555eacfe6dc128e232d4e9ae52a12696d9dbbd06b6cdd8a411e"
rows = pickle.loads(data)
order = tuple(rows["names"])
ctx = fmpq_mpoly_ctx.get(order, ordering="degrevlex")
x, z, w, h, s, g = ctx.gens()
assert order == ("k3v1", "k3v3", "k4v4", "h", "s", "g1")
print("Exact core", digest, flush=True)
polys = [ctx.from_dict({m: fmpq(*c) for m, c in row.items()}) for row in rows["polys"]]
pivot = polys[7]
coef = pivot.derivative(0)
assert coef.derivative(0) == 0
Q = coef / (h**3 * g)
a = Q.derivative(5)
q0 = Q - g * a
assert a and (a / s).is_constant() and q0.derivative(5) == 0

def substitute_g(f):
    degree = f.degrees()[5]
    terms = [{} for _ in range(degree + 1)]
    for m, c in f.terms():
        terms[m[5]][m[:5] + (0,)] = c
    return sum((ctx.from_dict(t) * (-q0)**i * a**(degree-i) for i, t in enumerate(terms)), ctx.constant(0))

def describe(label, f):
    constant, factors = f.factor()
    product = ctx.constant(constant)
    for fac, power in factors:
        product *= fac**power
    assert product == f
    print(label, [(str(fac) if len(fac) <= 10 else f"{len(fac)} terms", tuple(fac.degrees()), power) for fac, power in factors], flush=True)
    return factors

b = substitute_g(pivot)
assert b.derivative(0) == 0 and b.derivative(5) == 0
factors = describe("row 7 on B", b)
for fac, _ in factors:
    if fac.degrees()[2] == 2:
        lead = fac.derivative(2).derivative(2) / 2
        linear = fac.derivative(2) - 2 * lead * w
        trailing = fac - lead * w**2 - linear * w
        describe("leading coefficient in w", lead)
        describe("discriminant in w", linear**2 - 4 * lead * trailing)
print("degrees in (x,w) in the original core", [(f.degrees()[0], f.degrees()[2]) for f in polys])
def leading_in(f, index):
    degree = f.degrees()[index]
    return ctx.from_dict({m[:index] + (0,) + m[index+1:]: c for m, c in f.terms() if m[index] == degree})

describe("original row 7 leading in w", leading_in(pivot, 2))
for j in (0, 5, 6, 15, 16):
    describe(f"original row {j} leading in x", leading_in(polys[j], 0))
for j in (0, 5, 6, 7):
    print(f"bidegrees (x,w) in row {j}", sorted({(m[0], m[2]) for m in polys[j].monoms()}))
