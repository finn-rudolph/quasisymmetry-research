"""M277. Vacuum and force-free slices of X31's component (and of M23's class), exact over Q.

Run: swarm/sw run M277 swarm/M277/slices_x31.py > swarm/M277/slices_x31.txt
X31: conic (A, om, J), n, with H = 0; I2 = J + (n - om) A; pp, I4 rational (pressure_frequency_solutions.json).
  force-free: pp = 0.   vacuum: pp = 0, I2 = 0, I4 = 0.
"""
import json
import sympy as sp

A, J, nu, om = sp.symbols("A J nu om")
data = json.load(open("swarm/X31/runs/pressure_frequency_solutions.json"))
f = {k: sp.sympify(v) for blk in ("Q2", "Q3") for k, v in data[blk].items()}
H = sp.fraction(sp.together(sp.sympify(data["residuals"][0])))[0]
H = sp.factor(H)
print("H numerator factors:", [(str(a)[:60], b) for a, b in sp.factor_list(H)[1]])
Hc = [a for a, b in sp.factor_list(H)[1] if a.has(A)][0]
pp = sp.fraction(sp.together(f["pp"]))[0]
I4 = sp.fraction(sp.together(f["I4"]))[0]
I2 = J + (nu - om) * A
print("pp numerator:", sp.factor(pp))
print("degrees: H", sp.Poly(Hc, A, J, nu, om).total_degree(), "pp", sp.Poly(pp, A, J, nu, om).total_degree(),
      "I4", sp.Poly(I4, A, J, nu, om).total_degree())

# ---- vacuum: J = (om - nu) A
sub = {J: (om - nu) * A}
Hv, ppv, I4v = [sp.factor(sp.expand(e.subs(sub))) for e in (Hc, pp, I4)]
print("\nVACUUM SLICE of X31 (I2 = 0, i.e. J = (om - nu) A):")
for name, e in (("H", Hv), ("pp", ppv), ("I4", I4v)):
    print(" ", name, "=", e)
# homogeneity check: weights
# eliminate: resultants in A
def core(e):
    """drop factors nu, om, (nu - om), A (excluded) and constants"""
    out = 1
    for a, b in sp.factor_list(e)[1]:
        if a in (nu, om, A) or sp.expand(a - (nu - om)) == 0 or sp.expand(a + (nu - om)) == 0:
            continue
        out *= a
    return out
Hv, ppv, I4v = core(Hv), core(ppv), core(I4v)
print("  cores:", [sp.Poly(e, A, nu, om).total_degree() for e in (Hv, ppv, I4v)])
r1 = sp.factor(sp.resultant(Hv, ppv, A))
r2 = sp.factor(sp.resultant(I4v, ppv, A))
print("  Res_A(H, pp) =", r1)
print("  Res_A(I4, pp) =", r2)
# both resultants are homogeneous-ish in (nu, om)?  set om = 1 is NOT allowed unless there is a scaling; test:
t = sp.Symbol("t")
c1, c2 = core(r1), core(r2)
print("  cores of the resultants: degrees", sp.Poly(c1, nu, om).total_degree(), sp.Poly(c2, nu, om).total_degree())
r3 = sp.factor(sp.resultant(c1, c2, nu))
print("  Res_nu =", r3)
