"""M299. The branch y = 0 of Proposition G: structure of the first equations (exploration; sympy, exact).

Pole data: x0, kap1, kap2, x3, kap3, x4 (K = l^-2 (-4 + kap1 l + ...), x = x0 + (x0^2+n^2) l + (x0^3+n^2 x0) l^2 + x3 l^3 + ...).
E2 = [l^-2]Q2; E3 = [l^-1]Q2; C4 = [l^-4]C32, M4 = [l^-5]Q3; C5 = [l^-3]C32, M5 = [l^-4]Q3.
The last five are linear in (kap3, x4).  Prints the coefficient matrix (factored) and what remains after eliminating
kap3, x4.
"""
import sys
sys.argv = [sys.argv[0], "7"]
sys.path.insert(0, "swarm/M299")
import genpole_y0 as G0
import sympy as sp

out = G0.main()
sy = {s: sp.Symbol(s) for s in G0.CN}
sy["ni"] = 1 / sy["n"]


def tosym(f):
    e = 0
    for mon, cf in f.to_dict().items():
        t = sp.Rational(int(cf.p), int(cf.q))
        for nm_, ex in zip(G0.CN, mon):
            if int(ex):
                t *= sy[nm_] ** int(ex)
        e += t
    return sp.together(e)


n, x0, k1, k2, k3, x3, x4 = (sy[s] for s in ("n", "x0", "kap1", "kap2", "kap3", "x3", "x4"))
E2 = tosym(out["Q2"].coeff(-2))
E2c = tosym(out["C32"].coeff(-6))
E2m = tosym(out["Q3"].coeff(-7))
print("E2 =", sp.factor(E2))
print("[l^-6]C32 / E2 =", sp.factor(sp.cancel(E2c / E2)), "  [l^-7]Q3 / E2 =", sp.factor(sp.cancel(E2m / E2)))
eqs = {"E3": tosym(out["Q2"].coeff(-1)), "C3": tosym(out["C32"].coeff(-5)), "M3": tosym(out["Q3"].coeff(-6)),
       "C4": tosym(out["C32"].coeff(-4)), "M4": tosym(out["Q3"].coeff(-5)),
       "C5": tosym(out["C32"].coeff(-3)), "M5": tosym(out["Q3"].coeff(-4))}
rows = {}
for nm, e in eqs.items():
    num = sp.expand(sp.numer(sp.together(e)))
    a, b = sp.factor(sp.diff(num, k3)), sp.factor(sp.diff(num, x4))
    lin = sp.expand(sp.diff(num, k3, 2)) == 0 and sp.expand(sp.diff(num, x4, 2)) == 0 and sp.expand(sp.diff(num, k3, x4)) == 0
    rest = sp.expand(num.subs({k3: 0, x4: 0}))
    rows[nm] = (a, b, rest)
    print(f"{nm}: linear in (kap3, x4): {lin}; coefficient of kap3: {a}; of x4: {b}; rest has {len(sp.Add.make_args(rest))} terms")
# C3, M3 are combinations of E3 and E2 (Proposition G with y = 0): check
for nm in ("C3", "M3"):
    a, b, rest = rows[nm]
    a0, b0, rest0 = rows["E3"]
    lam = sp.cancel(b / b0) if b0 != 0 else sp.cancel(a / a0)
    rem = sp.factor(sp.expand(rest - lam * rest0))
    print(f"{nm} - ({sp.factor(lam)}) E3 (numerators): remainder / numerator(E2) =",
          sp.factor(sp.cancel(rem / sp.numer(sp.together(E2)))))

# ---- relative order 4: C4 and M4 contain (kap3, x4) only through the combination of E3 ----
aE, bE, rE = rows["E3"]
E2n = sp.expand(sp.numer(sp.together(E2)))
pp, b20 = sy["pp"], sy["b20"]
for nm in ("C4", "M4"):
    a, b, rest = rows[nm]
    lam = sp.cancel(a / aE)
    print(f"\n{nm}: coefficient vector = ({sp.factor(lam)}) x that of E3: {sp.expand(b - lam * bE) == 0}")
    c4 = sp.expand(rest - lam * rE)
    print(f"   constraint {nm} - ({sp.factor(lam)}) E3: {len(sp.Add.make_args(c4))} terms; variables {sorted(map(str, c4.free_symbols))}")
    # eliminate pp with E2 (E2 is linear in pp) and factor
    sol_pp = sp.solve(E2n, pp)[0]
    c4r = sp.factor(sp.together(c4.subs(pp, sol_pp)))
    print("   after eliminating pp with E2, factored:\n     ", str(c4r)[:1800])
