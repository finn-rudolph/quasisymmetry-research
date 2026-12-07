"""M154: the first coefficients of the type-(ii) chart, read from M152's cached series (scratch/M152/curve_ii_eqs_7.pkl,
written by swarm/M152/gen/curve_ii.py: canonical chart p, t = -p^2/4, D = V(p) d/dp, V = 1 + v1 p + ...,
x = x0 + x1 p + ..., w = c - d = w0 + w1 p + ..., all constants symbolic, rows of the statement).
Purpose: result.md 2.4.  At a transversal surface divisor over the generic point of t = 0 of the (t, x) projection the
leaf is of type (ii) and x0 = X(p) is not constant along the divisor; the first coefficients force a relation between
x0 and h_F, which closes the entry without the rest of alt2.md.  (If the cache is absent: run M152's generator.)
"""
import pickle
import sys
from pathlib import Path
import sympy as sp

f = Path("scratch/M152/curve_ii_eqs_7.pkl")
if not f.exists():
    print("cache missing:", f, "- run swarm/M152/gen/curve_ii.py 7 first"); sys.exit(3)
raw = pickle.loads(f.read_bytes())
N = 7
CONST = ["dl", "hF", "hFF", "hFFF", "hFFFF", "omF", "omG", "lFF", "lFG", "lGG", "mFFF", "mFFG", "mFGG", "mGGG"]
names = [f"v{i}" for i in range(1, N + 1)] + [f"w{i}" for i in range(N + 1)] + [f"x{i}" for i in range(N + 1)] + CONST
S = {n: sp.Symbol(n) for n in names}
def poly(key):
    out = 0
    for ex, (p, q) in raw[key].items():
        t = sp.Rational(p, q)
        for n, e in zip(names, ex):
            if e:
                t *= S[n]**e
        out += t
    return sp.expand(out)
keys = sorted(raw, key=lambda k: (k.split('[')[0], int(k.split('[')[1][:-1])))
low = {}
for k in keys:
    nm, e = k.split('['); e = int(e[:-1])
    low.setdefault(nm, []).append(e)
print("lowest orders present:", {nm: min(es) for nm, es in low.items()})
sub = {}
def show(key, note=""):
    g = sp.factor(poly(key).subs(sub))
    print(f"{key} = {g}   {note}")
    return g
show("R1_W12[-4]")
sub[S["v1"]] = 0
print("-> v1 = 0")
show("Da[0]")
sub[S["x1"]] = S["hF"] - S["x0"]**2
for key in ("Dv[-2]", "Dv[-1]", "De[-3]", "De[-2]", "R0_Xi[-2]", "R1_W12[-3]", "R2_W21[-7]", "R2_W21[-6]"):
    if key in raw:
        show(key)
print("== the relation between x0 and h_F")
x0, hF = S["x0"], S["hF"]
only_v1 = {S["v1"]: 0}
dv0 = sp.expand(poly("Dv[0]").subs(only_v1))
r1 = sp.expand(poly("R1_W12[-3]").subs(only_v1))
print("Dv[0] at v1 = 0       =", sp.factor(dv0))
print("R1_W12[-3] at v1 = 0  =", sp.factor(r1))
print("symbols:", sorted(str(z) for z in (dv0.free_symbols | r1.free_symbols)))
comb = sp.expand(2*dv0 - r1/12)
print("2 Dv[0] - R1_W12[-3]/12 =", sp.factor(comb), "  (x1 = dx/dp at the place)")
assert comb == sp.expand(x0**2 - S["x1"])
da0 = sp.expand(poly("Da[0]").subs(only_v1))
print("Da[0] at v1 = 0 =", da0)
fin = sp.expand(comb + da0)
print("2 Dv[0] - R1_W12[-3]/12 + Da[0] =", fin)
assert fin == sp.expand(2*x0**2 - hF)
print("so x0^2 = h_F/2 at every type-(ii) place: no delta, no profile constant, no case split.")
print("used: R1_W12[-4] (v1 = 0), Da[0], Dv[0], R1_W12[-3].")
