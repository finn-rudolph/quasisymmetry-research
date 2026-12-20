"""M277. Print the row Q2 of X162 (particular branch) in full, and its value in polar form.
Run: swarm/sw run M277 swarm/M277/q2_print.py > swarm/M277/q2_print.txt
"""
import sys
import sympy as sp
sys.path.insert(0, "swarm/X162")
import cartesian as C

raw = C.raw(top=4, plateau=False)
names = C.names
q2 = raw["Q2"]
syms = {s: sp.Symbol(s) for s in names}
expr = 0
for mon, c in q2.to_dict().items():
    term = sp.Rational(int(c.p), int(c.q))
    for nm, ex in zip(names, mon):
        if int(ex):
            term *= syms[nm] ** int(ex)
    expr += term
k, ki, nu, x = (syms[s] for s in ("k", "ki", "nu", "x"))
expr = sp.expand(expr.subs(ki, 1 / k))
print("Q2 =", expr)
# collect by jets
P0, P1, P2, T0, T1, T2 = (syms[s] for s in ("P0", "P1", "P2", "T0", "T1", "T2"))
print()
for mono in (P0 * P2, T0 * T2, P1**2, T1**2, P1, T1, P0 * P1, T0 * T1, P0 * T1, T0 * P1):
    print("coefficient of", mono, ":", sp.factor(sp.Poly(expr, P1, P2, T1, T2).coeff_monomial(mono)) if mono.free_symbols <= {P1, P2, T1, T2} else "")
pol = sp.Poly(expr, P1, P2, T1, T2)
for mon, c in pol.terms():
    print("  [P1^%d P2^%d T1^%d T2^%d]" % mon, sp.factor(c))
