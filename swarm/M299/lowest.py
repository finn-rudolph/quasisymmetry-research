"""M299. The lowest-order contradiction at a pole, in closed form (sympy, exact over Q(i)).

Reads the Laurent coefficients from pole.py (NA = 4) and eliminates a2 between Q2[l^-1] and the first
C32 / Q3 coefficients that contain it.
"""
import sys
sys.argv = [sys.argv[0], "4"]
sys.path.insert(0, "swarm/M299")
import pole as PL
import sympy as sp

out = PL.main()
syms = {s: sp.Symbol(s) for s in PL.CN}
syms["i"] = sp.I
A, n = syms["A"], syms["n"]
syms["Ei"] = 1 / (A**2 - 1)
syms["ni"] = 1 / n


def tosym(f):
    e = 0
    for mon, cf in f.to_dict().items():
        t = sp.Rational(int(cf.p), int(cf.q))
        for nm, ex in zip(PL.CN, mon):
            if int(ex):
                t *= syms[nm] ** int(ex)
        e += t
    return sp.expand(e)


E = {}
for nm in ("Q2", "C32", "Q3"):
    ser = out[nm]
    for j, x in enumerate(ser.cf):
        E[(nm, ser.val + j)] = tosym(x)
a0, a1, a2, a3 = (syms[f"a{j}"] for j in range(4))
e2 = A**2 - 1
R2 = sp.factor(E[("Q2", -2)])
print("Q2[l^-2]  =", R2)
print("C32[l^-6] / Q2[l^-2] =", sp.simplify(E[("C32", -6)] / E[("Q2", -2)]))
print("Q3[l^-7]  / Q2[l^-2] =", sp.simplify(E[("Q3", -7)] / E[("Q2", -2)]))
q = E[("Q2", -1)]
print("coefficient of a2 in Q2[l^-1]:", sp.factor(q.coeff(a2, 1)))
for key in (("C32", -5), ("Q3", -6)):
    f = E[key]
    lam = sp.simplify(f.coeff(a2, 1) / q.coeff(a2, 1))
    rest = sp.expand(f - lam * q)
    print(f"\n{key}: coefficient of a2 = {sp.factor(f.coeff(a2,1))};  multiplier lambda = {lam}")
    print("   remainder after eliminating a2:", sp.factor(rest))
    # reduce the remainder modulo R2 (solve R2 for b20)
    b20 = syms["b20"]
    sol = sp.solve(E[("Q2", -2)], b20)
    if sol:
        print("   and modulo Q2[l^-2] (b20 eliminated):", sp.factor(sp.simplify(rest.subs(b20, sol[0]))))
