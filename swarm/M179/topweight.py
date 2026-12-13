"""Top Euler-weight component of the signed rows (needed for the Puiseux step of the arclength lemma).

In normalized form every signed coordinate has a top-level value (t -> 0 in explicit t factors) that is a polynomial in
independent Euler symbols l_i = E^i l (i >= 0) and x0: R -> l0, R_{j+1} -> l0((j+1) R_j + E R_j), F0 -> l0^2,
F1 -> l0(2 F0 + E F0), s -> x0, with E l_i = l_{i+1} and E x0 -> 0 (Riccati: l E x = t(...)).  z enters R and F only
with a factor t.  The component of t^W(R^3 C32red) at gap 0 is the weight-W Euler component.  If it vanishes
identically in the symbols, the Euler weight is < W and t^{W-1} R^3 C32red is regular for ANY Puiseux data (X87's
weight argument).  Here W = 8 (formal, signed jets); X87: C32r 7, C32i 8.
Run: swarm/M179/run.sh swarm/M179/topweight.py
"""
import sys

sys.path.insert(0, "swarm/M23")
from flint import fmpq_mpoly_ctx, Ordering  # noqa: E402
from m23rows import build  # noqa: E402
import signed  # noqa: E402

E, rows = build((2, 3))
S, num, Q2s, info = signed.build(E, rows["Q2"], rows["C32"])
NL = 10
names = ["Js", "nu", "ni", "x0"] + [f"l{i}" for i in range(NL)] + list(E.cnames)
T = fmpq_mpoly_ctx.get(names, Ordering.lex)
h = dict(zip(names, T.gens()))
rels = [h["Js"] ** 2 + 1, h["nu"] * h["ni"] - 1]


def red(p):
    for r in rels:
        p = divmod(p, r)[1]
    return p


def Eop(p):
    out = T.constant(0)
    for i in range(NL - 1):
        if p.degrees()[names.index(f"l{i}")] > 0:
            out = out + p.derivative(names.index(f"l{i}")) * h[f"l{i + 1}"]
    assert p.degrees()[names.index(f"l{NL - 1}")] <= 0
    return red(out)


top = {"k": T.constant(1), "ki": T.constant(1), "s": h["x0"], "Js": h["Js"], "nu": h["nu"], "ni": h["ni"]}
r = h["l0"]
for j in range(7):
    top[f"R{j}"] = r
    r = red(h["l0"] * ((j + 1) * r + Eop(r)))
F0 = h["l0"] ** 2
top["F0"], top["F1"] = F0, red(h["l0"] * (2 * F0 + Eop(F0)))
for c in E.cnames:
    top[c] = h[c]
wt = {"k": 1, "ki": -1, "s": 0, "Js": 0, "nu": 0, "ni": 0}
for j in range(7):
    wt[f"R{j}"] = j + 1
for j in range(6):
    wt[f"F{j}"] = j + 2
sh = S.shift
Wmax = max(sum(((k >> sh[i]) & 0xFFFF) * wt.get(n, 0) for i, n in enumerate(S.names)) for k in num.d)
print("formal weight of R^3 C32red in signed jets:", Wmax)
G = T.constant(0)
for k, c in num.d.items():
    exps = S.unpack(k)
    if sum(e * wt.get(n, 0) for n, e in zip(S.names, exps)) != Wmax:
        continue
    term = T.constant(c)
    for n, e in zip(S.names, exps):
        if e:
            assert n in top, n
            term = term * top[n] ** e
    G = G + term
G = red(G)
iJ = names.index("Js")
re = G.coefficient_of(iJ, 0)
im = G.coefficient_of(iJ, 1)
print("top Euler component (weight %d): Js-even part" % Wmax, "VANISHES IDENTICALLY" if not re else str(re))
print("top Euler component (weight %d): Js-odd part " % Wmax, "vanishes" if not im else "nonzero: " + str(im)[:400])
print("=> Euler weight of C32r <= %d, of C32i = %d" % (Wmax - 1 if not re else Wmax, Wmax if im else Wmax - 1))
