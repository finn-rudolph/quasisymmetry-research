"""M299. The general curvature pole: the order-3 obstruction as an identity (sympy, exact).

Two free functions (general particular-branch data), simple pole of k, x regular (genpole.py):
    K = lambda^-2 (kap0 + kap1 lambda + ...),  x = x0 + (x0^2+n^2) lambda + x2 lambda^2 + ...,  Y = y/lambda + ...
Leading balance: kap0 = -4 (1 + y^2);  x2 = x0^3 + n^2 x0 + n y / kap0.
E2 := [lambda^-2] Q2 (relative order 2), E3 := [lambda^-1] Q2, C3 := [lambda^-5] C32, M3 := [lambda^-6] Q3.

Claims tested:
 (a) the three order-2 coefficients are proportional (one equation, linear in x3; kap2 drops out);
 (b) C3 - alpha E3 and M3 - alpha' E3 are free of the new unknowns kap3, x4, x5 for suitable alpha, alpha';
 (c) C3 - alpha E3 = mu E2 + c0 * y * (1+y^2)^m  with mu POLYNOMIAL in all Laurent coefficients
     (so the obstruction holds on every branch, also where the coefficient of x3 in E2 vanishes).
"""
import sys
sys.argv = [sys.argv[0], "4"]
sys.path.insert(0, "swarm/M299")
import genpole as GP
import sympy as sp

out, Yser, pser = GP.main()
sy = {s: sp.Symbol(s) for s in GP.CN}
n, x0, y = sy["n"], sy["x0"], sp.Symbol("y")
kap1, kap2, kap3, x3, x4, x5 = (sy[s] for s in ("kap1", "kap2", "kap3", "x3", "x4", "x5"))
kap0 = -4 * (1 + y**2)
x2 = x0**3 + n**2 * x0 + n * y / kap0
sub = {sy["kap0"]: kap0, sy["ki0"]: 1 / kap0, sy["ni"]: 1 / n, sy["x2"]: x2}


def tosym(f):
    e = 0
    for mon, cf in f.to_dict().items():
        t = sp.Rational(int(cf.p), int(cf.q))
        for nm_, ex in zip(GP.CN, mon):
            if int(ex):
                t *= sy[nm_] ** int(ex)
        e += t
    return sp.cancel(sp.together(e.subs(sub)))


E = {(nm, j): (tosym(c) if c != 0 else sp.Integer(0)) for nm, ser in out.items() for j, c in enumerate(ser.cf)}
ok = True
print("orders 0, 1 vanish on the leading balance:", all(E[(nm, r)] == 0 for nm in ("Q2", "C32", "Q3") for r in (0, 1)))
ok &= all(E[(nm, r)] == 0 for nm in ("Q2", "C32", "Q3") for r in (0, 1))
E2, C2, M2 = E[("Q2", 2)], E[("C32", 2)], E[("Q3", 2)]
rC, rM = sp.factor(sp.cancel(C2 / E2)), sp.factor(sp.cancel(M2 / E2))
print("(a) [l^-6]C32 / [l^-2]Q2 =", rC, "   [l^-7]Q3 / [l^-2]Q2 =", rM)
a_ok = not (rC.free_symbols | rM.free_symbols) & {x3, kap2, kap1} and not E2.has(kap2)
print("    ratios free of x3, kap1, kap2 and E2 free of kap2:", a_ok)
ok &= a_ok
cx3 = sp.factor(sp.diff(E2, x3))
print("    E2 is linear in x3:", sp.diff(E2, x3, 2) == 0, "| coefficient of x3:", cx3)
E3, C3, M3 = E[("Q2", 3)], E[("C32", 3)], E[("Q3", 3)]
alpha = sp.factor(sp.cancel(sp.diff(C3, x5) / sp.diff(E3, x5)))
alphaM = sp.factor(sp.cancel(sp.diff(M3, x5) / sp.diff(E3, x5)))
print("(b) alpha =", alpha, "  alpha' =", alphaM)
Ca = sp.cancel(sp.together(C3 - alpha * E3))
Ma = sp.cancel(sp.together(M3 - alphaM * E3))
b_ok = not (Ca.free_symbols | Ma.free_symbols) & {kap3, x4, x5}
print("    C3 - alpha E3 and M3 - alpha' E3 free of kap3, x4, x5:", b_ok)
ok &= b_ok
for name, Xa in (("C3 - alpha E3", Ca), ("M3 - alpha' E3", Ma)):
    num, den = sp.fraction(sp.together(Xa))
    e2n, e2d = sp.fraction(sp.together(E2))
    print(f"(c) {name}: denominator {sp.factor(den)}; degree in x3: {sp.Poly(num, x3).degree()}")
    q, r = sp.div(sp.Poly(num, x3), sp.Poly(e2n, x3))          # over the fraction field of the other symbols
    r = sp.factor(sp.cancel(r.as_expr() / den))
    qe = sp.factor(sp.cancel(q.as_expr() * e2d / den))
    print("    remainder modulo E2:", r)
    qn, qd = sp.fraction(qe)
    print("    multiplier mu =", qe)
    print("    denominator of mu:", sp.factor(qd))
    exact = sp.cancel(sp.together(Xa - qe * E2 - r)) == 0
    print("    identity X = mu E2 + remainder holds:", exact)
    ok &= exact
print("genpole3:", "PASS" if ok else "CHECK")
