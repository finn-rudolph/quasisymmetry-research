"""Fork V5, item (a) exact in s = L: (i) the axial and affine pure-speed models solve every row for indeterminate L, F
(order 0); (ii) the linear (A, T) coefficients on the W30/W31 graph (P, z eliminated by Cramer), exact in L at F = 0;
with A = T c V x each row's T coefficient should carry x - x0(L), x0 = 32 - (10 c + 4 d) L/(c V). Plain derivatives.
All profiles and o symbolic. No lane code."""
import time
import sympy as sp
from free import Frozen
T0 = time.time()
ch = Frozen("axial1", 1)
r = ch.r
print("axial1: C3, W11 pivots", ch.pivC3, ch.pivW11, flush=True)
keys = ("W30", "W31", "H30", "H41", "H42", "DW30", "DW31", "DH41", "DH42", "DH30")
rows = {k: ch.row(k) for k in keys}
rows["DDW30"] = ch.E(rows["DW30"])
origin = {k: r.zero for k in r.small}
print("(i) axial model P = z = A = T = 0, every row zero for all L, F:",
      all(r.subs(v, origin) == 0 for v in rows.values()), "| E z there:", r.subs(ch.Ez, origin), flush=True)
syms = {n: sp.Symbol(n) for n in r.names}
for u in r.units:
    syms["i" + u] = 1 / syms[u]


def S(p):
    return sum(sp.Rational(int(c.p), int(c.q)) * sp.prod([syms[n] ** e for n, e in zip(r.names, ex) if e])
               for ex, c in p.terms())


M = {k: [S(r.subs(v.derivative(u), origin)) for u in ("P", "z", "A", "T")] for k, v in rows.items()}
u, v = M["W30"], M["W31"]
det = sp.factor(u[0] * v[1] - u[1] * v[0])
print("det (P, z) of W30, W31:", det, flush=True)
L, F, c, d, V, x = sp.symbols("L F c d V x")
x0 = 32 - (10 * c + 4 * d) * L / (c * V)
for k, h in M.items():
    def act(i):
        return sp.cancel(h[i] - (h[0] * v[1] - h[1] * v[0]) / det * u[i] - (h[1] * u[0] - h[0] * u[1]) / det * v[i])
    za, zt = act(2).subs(F, 0), act(3).subs(F, 0)
    comb = sp.factor(za * c * V * x + zt)
    ok = sp.cancel(comb.subs(x, x0)) == 0
    print(k, "T coefficient (A = T c V x, F = 0) vanishes at x0(L):", ok, "| factored:",
          str(comb)[:160], flush=True)
# affine model: P exact, F = L V + L P - 16 P V, A = T = z = 0
ch2 = Frozen("exactL", 1)
r2 = ch2.r
g2 = r2.g
sub = {"F": r2.red(g2["L"] * g2["V"] + g2["L"] * g2["P"] - 16 * g2["P"] * g2["V"])}
o2 = {k: r2.zero for k in r2.small}
vals = {k: r2.subs(r2.subs(ch2.row(k), o2), sub) for k in ("W30", "W31", "H30", "H41", "H42", "H43", "H44")}
print("(i) affine model P(16V - L) = LV - F, z = A = T = 0: every row zero for all L, P:",
      all(v_ == 0 for v_ in vals.values()), "| E V, E z there:", r2.subs(r2.subs(ch2.EV, o2), sub),
      r2.subs(r2.subs(ch2.Ez, o2), sub), flush=True)
print("time", round(time.time() - T0, 1), flush=True)
