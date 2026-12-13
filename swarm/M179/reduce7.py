"""Order-by-order information content of the fast-pole table (exact over Q, on X87's table that M179 reproduced).

Coordinates: K = b02 - 2 b20 - pp/2 (replaces b02), w = c21 - c03 (replaces c21).  Steps:
  Q2_2   -> b20 (constant pivot -2 nu^2)
  realC_2 -> c30 (constant pivot -3J/(16 nu^2))
  C43[6] == (nu/2) L1 mod (Q2_2, realC_2)  -> L1 = 0
  realC_3 -> w (pivot (3/8) ni (X0^2+1); guard X0^2 != -1), checked to be linear in w after the substitutions
then reduce every entry through order 7.  Separately the guard locus X0 = +-J.
Run: swarm/M179/run.sh swarm/M179/reduce7.py [table.json]
"""
import json
import sys

from flint import fmpq_mpoly_ctx
from chart import Chart

path = sys.argv[1] if len(sys.argv) > 1 else "swarm/X87/scratch/fast_7_4.json"
if len(sys.argv) > 2:
    import flint
    flint.set_modulus(int(sys.argv[2]))
    print("working mod", sys.argv[2])
data = json.loads(open(path).read())
ch = Chart(9)
names, ctx, g = ch.names, ch.ctx, ch.g
src = fmpq_mpoly_ctx.get(data["names"])
absent = [i for i, n in enumerate(data["names"]) if n not in ch.g]
imgs0 = [ch.g.get(n, ch.zero) if n != "L0" else ch.red(g["J"] * g["ni"] / 2) for n in data["names"]]
W = g["dX"]   # spare chart variable standing for w = c21 - c03
WNAME = {"dX": "w"}


def P(s):
    p = src.from_str(s)
    assert all(p.degrees()[i] <= 0 for i in absent)
    p = ch.red(p.compose(*imgs0, ctx=ctx))
    # b02 = K + 2 b20 + pp/2, c21 = w + c03
    im = [ch.red(g["K"] + 2 * g["b20"] + g["pp"] / 2) if n == "b02" else (ch.red(W + g["c03"]) if n == "c21" else gen)
          for n, gen in zip(names, ctx.gens())]
    return ch.red(p.compose(*im))


def sub(p, var, val):
    if not p or p.degrees()[ch.idx[var]] <= 0:
        return p
    return ch.red(p.compose(*[val if n == var else gen for n, gen in zip(names, ctx.gens())]))


def vs(p):
    return [WNAME.get(n, n) for n, e in zip(names, p.degrees()) if e > 0]


def lin(p, var):
    i = ch.idx[var]
    assert p.degrees()[i] == 1, (var, p.degrees()[i])
    a = ch.red(p.coefficient_of(i, 1))
    return a, ch.red(p - a * g[var])


def unit_solve(p, var):
    a, b = lin(p, var)
    (key, c), = a.d.items()
    ex = dict(zip(names, ctx.unpack(key)))
    assert all(e == 0 for n, e in ex.items() if n not in ("J", "nu", "ni")), a
    inv = (-g["J"]) ** ex["J"] * g["nu"] ** ex["ni"] * g["ni"] ** ex["nu"] / c
    return ch.red(-b * inv), a


def pseudo(p, a, b, var):
    """a^m p(var = -b/a)."""
    i = ch.idx[var]
    m = max(p.degrees()[i], 0)
    tot = ch.zero
    for k in range(m + 1):
        ek = ch.red(p.coefficient_of(i, k))
        if ek:
            tot = tot + ch.red(ek * (-b) ** k * a ** (m - k))
    return ch.red(tot)


cons = {k: P(v) for k, v in data["constraints"].items()}
rows = {n: {int(j): P(v) for j, v in r.items()} for n, r in data["rows"].items()}
b20v, a1 = unit_solve(cons["Q2_2"], "b20")
r2 = sub(cons["realC_2"], "b20", b20v)
c30v, a2 = unit_solve(r2, "c30")
print("Q2_2 -> b20, pivot", a1, "| realC_2 -> c30, pivot", a2)


def red2(p):
    return sub(sub(p, "b20", b20v), "c30", c30v)


c43_6 = red2(rows["C43"][6])
print("C43[6] mod (Q2_2, realC_2) =", c43_6)
r3 = red2(cons["realC_3"])
print("realC_3 mod (Q2_2, realC_2): %d terms, variables %s" % (len(r3), vs(r3)))
r3L = sub(r3, "L1", ch.zero)
aw, bw = lin(r3L, "dX")
print("realC_3 at L1=0: linear in w with coefficient", aw, "; rest %d terms" % len(bw))
print("   rest:", bw)
aw_full, _ = lin(r3, "dX")
print("   (before L1=0 the w coefficient is", aw_full, ")")

print("\nEntries after b20, c30, L1 = 0 and realC_3 (pseudo-division in w, guard X0^2+1 != 0):")
resid = {}
for n in sorted(rows):
    for j in sorted(rows[n]):
        e = sub(red2(rows[n][j]), "L1", ch.zero)
        e3 = pseudo(e, aw, bw, "dX") if e else e
        tag = "" if e3 else "in the ideal"
        print("  %-5s [%d]: raw %4d | mod Q2_2,realC_2,L1: %4d | mod realC_3 too: %4d %s" % (
            n, j, len(rows[n][j]), len(e), len(e3), tag))
        if e3:
            resid[n, j] = e3
for k, p in resid.items():
    print("\nresidue", k, "%d terms, variables %s" % (len(p), vs(p)))
    print("  ", str(p)[:1500])
keys = list(resid)
print("\nPairwise proportionality of the order-7 residues (q p_i - p q_j with leading coefficients):")
for i in range(len(keys)):
    for j in range(i + 1, len(keys)):
        p, q = resid[keys[i]], resid[keys[j]]
        kp, kq = max(p.d), max(q.d)
        if kp != kq:
            print("  ", keys[i], keys[j], "different leading monomials")
            continue
        comb = ch.red(p * q.d[kq] - q * p.d[kp])
        print("  ", keys[i], keys[j], "proportional" if not comb else "independent (%d terms)" % len(comb))

J, nu, X0 = g["J"], g["nu"], g["X0"]
Om = resid[("C42", 7)]
factors = {("C43", 7): ch.red(J * nu * 8 / 9), ("Q3", 7): ch.red(-nu * 20 / 3), ("Q4", 7): ch.red(-4 * J * X0)}
print("\nOmega7 := residue of C42[7].  Exact proportionality of the other order-7 residues:")
for k, f in factors.items():
    print("  ", k, "== (%s) * Omega7 :" % f, ch.red(resid[k] - f * Om) == 0)
# the pseudo-division multiplier: entries have degree m in w; residue = aw^m * (entry on realC_3 = 0)
for n in ("C42", "C43", "Q3", "Q4"):
    e = sub(red2(rows[n][7]), "L1", ch.zero)
    print("   deg_w of", n, "[7] after b20, c30, L1:", max(e.degrees()[ch.idx["dX"]], 0))
print("Omega7 at X0 = 0:", sub(Om, "X0", ch.zero))
Delta = ch.red(resid[("C43", 7)] - factors[("C43", 7)] * Om)
print("Delta7 := C43[7] residue - (8/9) J nu Omega7 =", Delta)
aw0 = ch.red(g["ni"] * (X0 * X0 + 1) * 3 / 8)
target = ch.red(-J * nu * nu * (1 + 2 * X0 * X0) / 5 * aw0)
print("Delta7 == aw * (-(1/5) J nu^2 (1 + 2 X0^2)) with aw = (3/8) ni (X0^2+1):", Delta == target)

print("\nGuard locus X0 = s J (s = +-1): realC_3 mod (Q2_2, realC_2) and C43[6]")
for s in (1, -1):
    X = ch.red(s * g["J"])
    p = sub(r3, "X0", X)
    print("  s=%+d: realC_3 -> %d terms, variables %s" % (s, len(p), vs(p)))
    print("        ", str(p)[:800])
    print("        C43[6] ->", sub(c43_6, "X0", X))
    pL = sub(p, "L1", ch.zero)
    a, b = lin(pL, "Z0")
    print("        at L1 = 0: linear in Z0 with coefficient", a)
    ee = {}
    for n in ("C42", "C43"):
        e = sub(sub(red2(rows[n][7]), "X0", X), "L1", ch.zero)
        ee[n] = pseudo(e, a, b, "Z0")
    comb = ch.red(ee["C43"] + ee["C42"] * nu * nu * 2 * s / 9)
    print("        C43[7] + s (2/9) nu^2 C42[7] at X0=%+dJ, L1=0, mod realC_3 =" % s, comb,
          "(a unit: the guard locus is excluded at order 7)" if len(comb) == 1 else "")
    for n in sorted(rows):
        for j in sorted(rows[n]):
            e = sub(sub(sub(red2(rows[n][j]), "X0", X), "L1", ch.zero), "dX", g["dX"])
            if e:
                e = pseudo(e, a, b, "Z0")
            if e:
                print("        %s[%d] at X0=%+dJ, L1=0, mod realC_3 (Z0): %d terms, variables %s" % (n, j, s, len(e), vs(e)))
                print("            ", str(e)[:600])
print("REDUCE7_DONE")
