"""M164 Part 1, second engine (sympy) for G_cert.py: recompute from census8.txt, independently of python-flint.

- the conic substitution on the four rows used (H30, W30, W31, H41);
- pseudo-remainders of W30, W31, H41 by H30 in z (sympy prem), the factor (r v - u) of the W31 remainder;
- the plane polynomials N31, N30, M31_41 in (a, v), u = r v + a; compared exactly with cert/phi.txt (flint);
- branch u = r v: n30, n41 divisible by w; at r = 5 the quotients are coprime;
- at r = 5: Res_v(N31, N30) and Res_v(N31, M31_41) (sympy) equal flint's RA(5,a), RB(5,a) (scratch/M164/R?_r5.txt), and
  their gcd over Q is 1.
Usage: G_check_sympy.py"""
import os, sys, time
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
import sympy as sp

t0 = time.time()
u, v, z, r, a = sp.symbols("u v z r a")
rows = dict(l.split(" ", 1) for l in open(ROOT + "/swarm/M164/brief/census8.txt").read().splitlines())
P = {k: sp.expand(sp.sympify(rows[k].replace("^", "**"), locals={"u": u, "v": v, "z": z, "r": r}))
     for k in ("H30", "W30", "W31", "H41")}
fails = []
def check(name, ok):
    print(("PASS " if ok else "FAIL ") + name, flush=True)
    if not ok:
        fails.append(name)
w = v**2 - 4*r*v + 2*(r**2 + 1)
csub = {u: r*v, z: (4*r**2 + 2)*v - 2*r*(r**2 + 1)}
for k, p in P.items():
    check("conic on " + k, sp.rem(sp.expand(p.subs(csub, simultaneous=True)), w, v) == 0)
H = sp.Poly(P["H30"], z)
check("H30 z-degree 2, lc = -16/3 (r^2-1)^2", H.degree() == 2 and sp.expand(H.LC() + sp.Rational(16, 3) * (r**2 - 1)**2) == 0)
al, be, ga = [H.coeff_monomial(z**j) for j in (2, 1, 0)]
Q = {k: sp.Poly(sp.prem(P[k], P["H30"], z), z) for k in ("W30", "W31", "H41")}
AB = {k: (sp.expand(q.coeff_monomial(z)), sp.expand(q.coeff_monomial(1))) for k, q in Q.items()}
check("remainders have z-degree <= 1", all(q.degree() <= 1 for q in Q.values()))
fac = (r**2 - 1)**3 * (r*v - u)
qa, ra_ = sp.div(AB["W31"][0], sp.expand(fac), u, v, r)
qb, rb_ = sp.div(AB["W31"][1], sp.expand(fac), u, v, r)
check("W31 remainder = (r^2-1)^3 (rv-u) (A'z+B')", ra_ == 0 and rb_ == 0)
Ap, Bp = sp.expand(qa), sp.expand(qb)
print("A' =", Ap)
Nf = lambda A, B: sp.expand(al * B**2 - be * A * B + ga * A**2)
A30, B30 = AB["W30"]; A41, B41 = AB["H41"]
toa = lambda e: sp.expand(e.subs(u, r*v + a))
Phi = {"N31": toa(Nf(Ap, Bp)), "N30": toa(Nf(A30, B30)), "M31_41": toa(sp.expand(Ap * B41 - A41 * Bp))}
ref = {}
for l in open(ROOT + "/swarm/M164/cert/phi.txt").read().splitlines():
    if l.startswith("#"):
        continue
    k, s = l.split(" ", 1)
    ref[k] = sp.expand(sp.sympify(s.replace("^", "**"), locals={"a": a, "v": v, "r": r}))
for k in Phi:
    check("plane polynomial %s equals flint's (phi.txt)" % k, sp.expand(Phi[k] - ref[k]) == 0)
# branch u = r v
n30 = sp.expand(Nf(A30, B30).subs(u, r*v)); n41 = sp.expand(Nf(A41, B41).subs(u, r*v))
q30, s30 = sp.div(n30, w, v); q41, s41 = sp.div(n41, w, v)
check("w divides n30, n41", s30 == 0 and s41 == 0)
p30 = sp.Poly(q30, v); p41 = sp.Poly(q41, v)
lc5 = p30.LC().subs(r, 5)
g5 = sp.gcd(sp.Poly(q30.subs(r, 5), v), sp.Poly(q41.subs(r, 5), v))
check("r=5: lc_v(n30/w) != 0 and gcd(n30/w, n41/w) = 1", lc5 != 0 and g5.degree() == 0)
check("w does not divide A30(rv, v)", sp.rem(sp.expand(A30.subs(u, r*v)), w, v) != 0)
# branch L31 = 0 at r = 5
P5 = {k: sp.Poly(sp.expand(p.subs(r, 5)), v) for k, p in Phi.items()}
gen_vdeg = {k: sp.Poly(p, v).degree() for k, p in Phi.items()}
check("r=5 keeps the v-degrees %s" % gen_vdeg, all(P5[k].degree() == gen_vdeg[k] for k in P5))
RA5 = sp.expand(sp.resultant(P5["N31"], P5["N30"]).as_expr())
RB5 = sp.expand(sp.resultant(P5["N31"], P5["M31_41"]).as_expr())
for nm, R in (("RA", RA5), ("RB", RB5)):
    s = open(ROOT + "/scratch/M164/%s_r5.txt" % nm).read().strip()
    fl = sp.expand(sp.sympify(s.replace("^", "**"), locals={"a": a}))
    check("%s(5,a): sympy resultant equals flint's, a-degree %d" % (nm, sp.Poly(R, a).degree()), sp.expand(R - fl) == 0)
g = sp.gcd(sp.Poly(RA5, a), sp.Poly(RB5, a))
check("gcd over Q of RA(5,a), RB(5,a) is 1", g.degree() == 0)
print("seconds", round(time.time() - t0, 1))
if fails:
    print("FAILED:", fails); raise SystemExit(1)
print("ALL PASS (sympy)")
