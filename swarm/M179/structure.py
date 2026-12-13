"""Structure of the fast-pole residual system (exact, from scratch/exact_low.json written by build.py).

Coordinates: K = b02 - 2 b20 - pp/2 replaces b02.  For each constraint, list the variables in which it is linear and
the coefficient.  Then reduce the table entries modulo the lower constraints by pivots with constant coefficients and
report which entries remain (add information) and which reduce to zero.

Run: swarm/M179/run.sh swarm/M179/structure.py [json]
"""
import json
import sys
from fractions import Fraction

from flint import fmpq_mpoly_ctx

path = sys.argv[1] if len(sys.argv) > 1 else "swarm/M179/scratch/exact_low.json"
data = json.loads(open(path).read())
from chart import Chart  # noqa: E402
ch = Chart(max(data["depth"] + 1, 9))
names = ch.names
ctx = ch.ctx
g = dict(zip(names, ctx.gens()))
src = fmpq_mpoly_ctx.get(data["names"])
absent = [i for i, n in enumerate(data["names"]) if n not in ch.g]
imgs0 = [ch.g.get(n, ch.zero) if n != "L0" else ch.red(ch.g["J"] * ch.g["ni"] / 2) for n in data["names"]]
print("source", path, "names absent here (must not occur):", [data["names"][i] for i in absent])


def P(s):
    p = src.from_str(s)
    assert all(p.degrees()[i] <= 0 for i in absent)
    return ch.red(p.compose(*imgs0, ctx=ctx))


# K coordinates: b02 = K + 2 b20 + pp/2
toK = [ch.red(g["K"] + 2 * g["b20"] + g["pp"] / 2) if n == "b02" else gen for n, gen in zip(names, ctx.gens())]


def K(p):
    return ch.red(p.compose(*toK))


cons = {k: K(P(v)) for k, v in data["constraints"].items()}
rows = {n: {int(j): K(P(v)) for j, v in r.items()} for n, r in data["rows"].items()}


def varsof(p):
    return [n for n, e in zip(names, p.degrees()) if e > 0]


def linear_in(p):
    out = {}
    for n, e in zip(names, p.degrees()):
        if e == 1:
            c = ch.red(p.coefficient_of(ch.idx[n], 1))
            out[n] = c
    return out


for k in ("Q2_2", "realC_2", "realC_3"):
    p = cons[k]
    print(k, len(p), "terms; variables", varsof(p))
    for n, c in linear_in(p).items():
        if n in ("J", "nu", "ni"):
            continue
        print("   linear in %-4s coefficient (%d terms): %s" % (n, len(c), str(c)[:300]))
print("Q2_2 in K coordinates:", cons["Q2_2"])


def solve(p, var):
    """var := value from p (coefficient must be a unit monomial in J, nu, ni)."""
    i = ch.idx[var]
    a = ch.red(p.coefficient_of(i, 1))
    assert p.degrees()[i] == 1 and len(a) == 1
    (key, c), = a.d.items()
    ex = dict(zip(names, ctx.unpack(key)))
    assert all(e == 0 for n, e in ex.items() if n not in ("J", "nu", "ni"))
    inv = (-g["J"]) ** ex["J"] * g["nu"] ** ex["ni"] * g["ni"] ** ex["nu"] / c
    return ch.red(-(p - a * g[var]) * inv)


def subst(p, var, val):
    imgs = [val if n == var else gen for n, gen in zip(names, ctx.gens())]
    return ch.red(p.compose(*imgs))


b20v = solve(cons["Q2_2"], "b20")
print("b20 from Q2_2 (constant pivot -2 nu^2):", b20v)
r2 = subst(cons["realC_2"], "b20", b20v)
c30v = solve(r2, "c30")
print("c30 from realC_2 (constant pivot -3J/(16 nu^2)), %d terms" % len(c30v))
r3 = subst(subst(cons["realC_3"], "b20", b20v), "c30", c30v)
print("realC_3 after b20, c30: %d terms, variables %s" % (len(r3), varsof(r3)))
for n, c in linear_in(r3).items():
    if n not in ("J", "nu", "ni"):
        print("   linear in %-4s coefficient (%d terms): %s" % (n, len(c), str(c)[:400]))
# the combination c21 - c03: put c21 = w + c03
w = ch.g["dX"]  # spare chart variable used as the name of c21 - c03
r3w = subst(r3, "c21", ch.red(w + g["c03"]))
print("realC_3 in w = c21 - c03: c03 eliminated:", ch.idx["c03"] not in [ch.idx[v] for v in varsof(r3w)],
      "| variables", [v if v != "dX" else "w" for v in varsof(r3w)])


def reduce_entry(p):
    p = subst(p, "b20", b20v)
    p = subst(p, "c30", c30v)
    return p


def pseudo_rem(p, q, var):
    """q = a var + b (linear in var): return a^m p(var = -b/a), m = deg_var p (zero iff p vanishes on q = 0, a != 0)."""
    i = ch.idx[var]
    a = ch.red(q.coefficient_of(i, 1))
    b = ch.red(q - a * g[var])
    m = max(p.degrees()[i], 0)
    tot = ch.zero
    for k in range(m + 1):
        ek = ch.red(p.coefficient_of(i, k))
        if ek:
            tot = tot + ch.red(ek * (-b) ** k * a ** (m - k))
    return ch.red(tot)


r3lin = "j2"
print("\nTable entries reduced modulo Q2_2 (b20), realC_2 (c30) and realC_3 (eliminating %s by pseudo-division):" % r3lin)
for n, r in rows.items():
    for j in sorted(r):
        e = reduce_entry(r[j])
        e3 = pseudo_rem(e, r3, r3lin) if e else e
        print("  %-5s [%d]: raw %4d terms | mod b20,c30: %4d | mod realC_3 too: %5d %s" % (
            n, j, len(r[j]), len(e), len(e3), "" if e3 else "(no new information)"))
        if e and len(e) < 40:
            print("        ", e)
