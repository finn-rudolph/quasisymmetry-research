"""Fork E: the static moment identities from the referee rows, own static extraction (no lane table code).
Static part of a row: raw terms t^i x^a (jet order j) with a = 0 and i - a - j minimal among a = 0 terms;
E-jets C_k = t^k D^k c become free symbols c_k, the static derivation is the shift c_k -> c_{k+1}."""
import sys
from pathlib import Path
from flint import fmpq_mpoly_ctx
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3] / "swarm/X84/review/c2"))
from own_lib import raw_table, PROFILES  # noqa: E402

JN = [f"{x}{k}" for x in "cd" for k in range(10)]
ctx = fmpq_mpoly_ctx.get(tuple(JN + PROFILES))
G = dict(zip(JN + PROFILES, ctx.gens()))


def static(name):
    tab = raw_table(name)
    p0 = min(i - a - j for i, a, j, jm, pm, co in tab if a == 0)
    out = ctx.constant(0)
    for i, a, j, jm, pm, co in tab:
        if a == 0 and i - a - j == p0:
            m = ctx.constant(co)
            for v, e in list(jm) + list(pm):
                m *= G[v] ** e
            out += m
    return out


def D(f):
    return sum((f.derivative(f"{x}{k}") * G[f"{x}{k+1}"] for x in "cd" for k in range(9)), ctx.constant(0))


C3, H30, W31 = static("C3"), static("H30"), static("W31")
for k, v in (("C3", C3), ("H30", H30), ("W31", W31)):
    print(k, "static terms", len(v), "profiles present:", [p for p in PROFILES if v.derivative(p) != 0])
M = G["c1"] * G["d1"]
e1 = 3 * H30 + 2 * D(D(C3)) - 32 * D(D(M))
e2 = W31 - D(D(D(C3))) + 32 * D(D(D(M)))
e3 = 3 * D(H30) + W31 + D(D(D(C3)))
print("3 H30 + 2 C3'' - 32 (c1 d1)'' =", e1)
print("W31 - C3''' + 32 (c1 d1)''' =", e2)
print("3 H30' + W31 + C3''' =", e3)
assert e1 == 0 and e2 == 0 and e3 == 0
print("complete")
