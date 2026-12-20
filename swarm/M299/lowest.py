"""M299. The obstruction at a pole of w as an exact identity (sympy over Q(i)).

With the Laurent series of pole.py (w = i/l + a0 + a1 l + a2 l^2 + ..., xi = 8 e^2 l^-2 exp(2i int(n + a0 + ...))):
    [l^-5] C32 = ((A^2-1)/n) [l^-1] Q2 + mu1 [l^-2] Q2 + 12 i A (A^2-1)
    [l^-6] Q3  = (6 i (1-A^2)/n) [l^-1] Q2 + mu2 [l^-2] Q2 + 72 A (A^2-1)
with polynomial multipliers mu1, mu2 (printed), identically in a0, a1, a2, A, n, I2 and all constants.
Also: [l^-4] Q2 = [l^-3] Q2 = 0, [l^-8..-6] C32 and [l^-9..-7] Q3 are multiples of [l^-2] Q2 (or zero).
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
a0, a1, a2 = (syms[f"a{j}"] for j in range(3))
ok = True
R2 = E[("Q2", -2)]
print("[l^-4] Q2 =", E[("Q2", -4)], "  [l^-3] Q2 =", E[("Q2", -3)])
ok &= E[("Q2", -4)] == 0 and E[("Q2", -3)] == 0
print("[l^-2] Q2 =", sp.factor(R2))
print("[l^-1] Q2 =", sp.collect(sp.expand(E[("Q2", -1)]), a2, evaluate=False)[a2], "* a2 + (terms without a2)")
for key in (("C32", -8), ("C32", -7), ("Q3", -9), ("Q3", -8)):
    print(f"[l^{key[1]}] {key[0]} =", E[key])
    ok &= E[key] == 0
for key in (("C32", -6), ("Q3", -7)):
    ratio = sp.simplify(E[key] / R2)
    print(f"[l^{key[1]}] {key[0]} = ({ratio}) * [l^-2] Q2")
    ok &= sp.expand(E[key] - ratio * R2) == 0
for key, lam, const in ((("C32", -5), (A**2 - 1) / n, 12 * sp.I * A * (A**2 - 1)),
                        (("Q3", -6), 6 * sp.I * (1 - A**2) / n, 72 * A * (A**2 - 1))):
    rest = sp.expand(E[key] - lam * E[("Q2", -1)] - const)
    mu = sp.cancel(rest / R2)
    num, den = sp.fraction(sp.together(mu))
    poly_ok = den.free_symbols <= {n}
    exact = sp.expand(E[key] - lam * E[("Q2", -1)] - mu * R2 - const) == 0
    print(f"\n[l^{key[1]}] {key[0]} = ({lam}) [l^-1] Q2 + mu [l^-2] Q2 + {const}")
    print("   mu =", sp.factor(mu))
    print("   identity holds exactly:", exact, "| mu is a polynomial up to powers of n:", poly_ok)
    ok &= exact and poly_ok
print("\nT2:", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
