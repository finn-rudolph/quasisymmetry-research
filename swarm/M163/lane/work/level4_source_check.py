"""Independent check, with the raw level-4 source rows (Bishop variables, source_rows/), of the structure theorem
at n = 4:   if C3 = 0, w11 = 0 and (w11)' = 0 at a point, then the coefficients e03 (of zb^3) and e12 (of z zb^2)
of (H - h)_3 are proportional to those of F_1^3 = (K zb + Kb z)^3, i.e.   K * e12 - 3 * Kb * e03 = 0.
Random rational values (bars independent); Q2, Q3, Q4 are solved from C3 = 0, w11 = 0, dd(w11) = 0 (each affine).
Usage: pyenv/bin/python work/level4_source_check.py [seed]"""
import sys, os, random
import sympy as sp
src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "source_rows")
names = "K0 Kb0 g0 gb0 u0 ub0 Q0 Q1 Q2 Q3 Q4 Q5 Q6 Q7 Qb0 Qb1 Qb2 Qb3 Qb4 Qb5 Qb6 Qb7 hF hFF hFFF omF omG lFF lFG lGG".split()
sym = {n: sp.Symbol(n) for n in names}
loc = dict(sym); loc["I"] = sp.I
def load(f):
    return sp.sympify(open(os.path.join(src, f)).read().replace("^", "**"), locals=loc)
C3, w11, e03, e12 = load("C3.txt"), load("w11.txt"), load("e03.txt"), load("e12.txt")
s = sym
def dd(f):
    dK = s["g0"] - 2 * s["Kb0"] * s["Q0"]; dKb = s["gb0"] - 2 * s["K0"] * s["Qb0"]
    r = sp.diff(f, s["K0"]) * dK + sp.diff(f, s["Kb0"]) * dKb
    r += sp.diff(f, s["g0"]) * (s["hF"] * s["K0"] - 2 * s["gb0"] * s["Q0"]) + sp.diff(f, s["gb0"]) * (s["hF"] * s["Kb0"] - 2 * s["g0"] * s["Qb0"])
    r += sp.diff(f, s["u0"]) * (-s["u0"] ** 2 * dK) + sp.diff(f, s["ub0"]) * (-s["ub0"] ** 2 * dKb)
    for j in range(7):
        r += sp.diff(f, s["Q%d" % j]) * s["Q%d" % (j + 1)] + sp.diff(f, s["Qb%d" % j]) * s["Qb%d" % (j + 1)]
    return r
dw11 = dd(w11)
rnd = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
for trial in range(3):
    val = {}
    for n in names:
        if n in ("u0", "ub0", "Q2", "Q3", "Q4"): continue
        val[s[n]] = sp.Rational(rnd.randint(-9, 9) or 1, rnd.randint(1, 5))
    val[s["u0"]] = 1 / val[s["K0"]]; val[s["ub0"]] = 1 / val[s["Kb0"]]
    for eq, var in ((C3, "Q2"), (w11, "Q3"), (dw11, "Q4")):
        e = eq.subs(val)
        e = sp.expand(e)
        sol = sp.solve(e, s[var])
        assert len(sol) == 1
        val[s[var]] = sp.nsimplify(sol[0])
    chk = [sp.simplify(sp.expand(x.subs(val))) for x in (C3, w11, dw11)]
    lam = sp.simplify(sp.expand((s["K0"] * e12 - 3 * s["Kb0"] * e03).subs(val)))
    print("trial %d: C3, w11, (w11)' = %s ;  e03 = %s ;  K*e12 - 3*Kb*e03 = %s" % (trial, chk, sp.N(sp.expand(e03.subs(val)), 6), lam))
