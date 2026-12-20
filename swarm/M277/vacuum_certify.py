"""M277. Interval certificate: the vacuum conic exists as a real point, is the only one, and its axis does not close.

Run: swarm/sw run M277 swarm/M277/vacuum_certify.py > swarm/M277/vacuum_certify.txt
All inequalities below are decided in Arb ball arithmetic (python-flint) or by exact rational root isolation
(sympy); nothing is decided in floating point.

1. Existence and local uniqueness of the real zero (A, s) of h = g = 0 near (3.748, 1.085): Krawczyk test on a box.
2. Global uniqueness with A > 1: the real roots of q(A) = Res_s(h, g)/(A^2 (A^2-1)^2 (A^2+1)) are isolated exactly;
   one lies in A > 1.  For that A, every real s with h(A, s) = 0 is isolated (h has degree 5 in s); at all of them
   except the Krawczyk box g != 0.
3. n^2 = A (4s - 5)/(2 (A^4 - 1)(s - 1)^2 (2s - 3)) > 0.
4. Non-closure: with a = alpha/om, b = 1/(alpha om), alpha^2 = A + sqrt(A^2 - 1), rho = J/om, X31's validated
   integrator (swarm/X31/closure_arb.py, closure_proof.md) encloses the coplanarity triple product f1 of the two
   normal lines; f1 != 0 means the lines are skew, the cell motion rho_1 rho_0 is a screw with nonzero translation,
   and the axis is not closed after any number of cells.
"""
import sys
import sympy as sp
from flint import arb, ctx

sys.path.insert(0, "swarm/X31")
import closure_arb as CA   # sets ctx.dps = 100

A, s = sp.symbols("A s")
h = sp.sympify("44*A**4*s**5 - 304*A**4*s**4 + 812*A**4*s**3 - 1056*A**4*s**2 + 672*A**4*s - 168*A**4 - 64*A**2*s**5 + 388*A**2*s**4 - 897*A**2*s**3 + 980*A**2*s**2 - 497*A**2*s + 90*A**2 + 84*s**5 - 564*s**4 + 1513*s**3 - 2032*s**2 + 1370*s - 372")
g = sp.sympify("4*A**4*s**5 + 40*A**4*s**4 - 236*A**4*s**3 + 432*A**4*s**2 - 336*A**4*s + 96*A**4 + 96*A**2*s**5 - 548*A**2*s**4 + 1203*A**2*s**3 - 1255*A**2*s**2 + 609*A**2*s - 105*A**2 + 28*s**5 - 68*s**4 - 103*s**3 + 477*s**2 - 522*s + 189")
q = sp.sympify("124416*A**20 - 1373760*A**18 - 4114584*A**16 - 14081643*A**14 - 24281895*A**12 - 39837619*A**10 - 37821415*A**8 - 32466505*A**6 - 8025677*A**4 - 321881*A**2 + 5436403")


def ev(expr, vals):
    """Evaluate an integer polynomial expression in Arb (Horner is not needed at this size)."""
    p = sp.Poly(expr, A, s)
    out = arb(0)
    for (i, j), c in zip(p.monoms(), p.coeffs()):
        out += arb(int(c)) * vals[A] ** i * vals[s] ** j
    return out


ok = True
# ---------- 0. the resultant identity (exact)
res = sp.factor(sp.resultant(h, g, s))
ident = sp.expand(res - sp.LC(sp.Poly(res, A)) / sp.LC(sp.Poly(q, A)) * A**2 * (A - 1)**2 * (A + 1)**2 * (A**2 + 1) * q) == 0
print("0. Res_s(h, g) = c A^2 (A^2 - 1)^2 (A^2 + 1) q(A):", ident)
ok &= ident
lead_h, lead_g = sp.Poly(h, s).LC(), sp.Poly(g, s).LC()
print("   leading coefficients in s:", lead_h, "|", lead_g, "(no common real zero: gcd =", sp.gcd(lead_h, lead_g), ")")

# ---------- 2a. real roots of q, exactly
iso = sp.Poly(q, A).intervals(eps=sp.Rational(1, 10**30))
print("2. real roots of q (isolating intervals, exact):", [(sp.N(lo, 12), m) for (lo, hi), m in iso])
big = [(lo, hi) for (lo, hi), m in iso if lo > 1]
ok &= len(big) == 1 and all(hi < 1 for (lo, hi), m in iso if lo <= 1)
print("   exactly one real root with A > 1:", len(big) == 1)

# ---------- 1. Krawczyk box
A0 = arb("3.7481243052488845431594708108093524855216698768213")
s0 = arb("1.0850227682025682316313461367627901927099744213521")
rad = arb("1e-40")
box = {A: A0 + arb(0, rad), s: s0 + arb(0, rad)}
cen = {A: A0, s: s0}
F = [ev(h, cen), ev(g, cen)]
Jb = [[ev(sp.diff(f_, v), box) for v in (A, s)] for f_ in (h, g)]
Jc = [[ev(sp.diff(f_, v), cen).mid() for v in (A, s)] for f_ in (h, g)]
det = Jc[0][0] * Jc[1][1] - Jc[0][1] * Jc[1][0]
Y = [[(Jc[1][1] / det).mid(), (-Jc[0][1] / det).mid()], [(-Jc[1][0] / det).mid(), (Jc[0][0] / det).mid()]]
img = []
for i in range(2):
    move = abs(Y[i][0] * F[0] + Y[i][1] * F[1])
    err = sum((abs(arb(int(i == j)) - (Y[i][0] * Jb[0][j] + Y[i][1] * Jb[1][j])) for j in range(2)), arb(0))
    img.append(move + rad * err)
kr = all(z < rad for z in img)
print("1. Krawczyk: |K(box) - center| <=", [z.str(5) for z in img], "< radius 1e-40:", kr)
print("   => exactly one real zero of (h, g) in the box; the root of q with A > 1 lies in the A-interval:",
      bool(arb(str(sp.N(big[0][0], 60))) - arb("1e-25") < A0 and A0 < arb(str(sp.N(big[0][1], 60))) + arb("1e-25")))
ok &= kr
Ab, sb = box[A], box[s]

# ---------- 2b. the other real roots s of h(A*, .) have g != 0
hs = sp.Poly(h, s)
coef = [ev(c, {A: Ab, s: arb(0)}) for c in hs.all_coeffs()]            # ball coefficients of h(A*, s), degree 5
gs = sp.Poly(g, s)
gco = [ev(c, {A: Ab, s: arb(0)}) for c in gs.all_coeffs()]


def horner(cs, t):
    out = arb(0)
    for c in cs:
        out = out * t + c
    return out


# rigorous sign scan of h(A*, s) on a grid over [-B, B]; outside, the leading term dominates
B = 1 + max(abs(c) for c in coef[1:]) / abs(coef[0])
Bf = float(B.mid()) + 1
import numpy as np
approx = np.roots([float(c.mid()) for c in coef])
real_approx = sorted(z.real for z in approx if abs(z.imag) < 1e-9)
print("   approximate real roots s of h(A*, s):", [round(z, 9) for z in real_approx], "(all roots:", np.round(approx, 6), ")")
# certify each approximate real root by a sign change, and that there are no others by counting sign changes of a
# Sturm-free argument: degree 5, so at most 5 real roots; complex pairs are certified by |h| > 0 on the real line
# away from the certified intervals (interval subdivision).
cert = []
for z in real_approx:
    lo, hi = arb(str(z - 1e-7)), arb(str(z + 1e-7))
    cert.append((lo, hi, bool(horner(coef, lo) * horner(coef, hi) < 0)))
print("   sign changes at the approximate real roots:", [c[2] for c in cert])
ok &= all(c[2] for c in cert)


def nonzero_on(lo, hi, depth=0):
    """h(A*, s) != 0 on [lo, hi] by subdivision (Arb interval evaluation)."""
    mid = (lo + hi) / 2
    ball = arb(mid, (hi - lo) / 2)
    v = horner(coef, ball)
    if v > 0 or v < 0:
        return True
    if depth > 40:
        return False
    return nonzero_on(lo, mid, depth + 1) and nonzero_on(mid, hi, depth + 1)


pts = [-Bf] + [x for z in real_approx for x in (z - 1e-7, z + 1e-7)] + [Bf]
gaps = all(nonzero_on(pts[i], pts[i + 1]) for i in range(0, len(pts), 2))
print("   h(A*, s) != 0 on the real line outside the certified intervals (|s| <=", round(Bf, 2), "):", gaps,
      "; outside that range the leading term dominates (Cauchy bound)")
ok &= gaps
others = []
for (lo, hi, _), z in zip(cert, real_approx):
    ball = arb(str(z), "1e-7")
    if abs(z - float(s0.mid())) < 1e-6:
        continue
    gv = horner(gco, ball)
    others.append(bool(gv > 0 or gv < 0))
print("   g(A*, s) != 0 at every other real root of h(A*, .):", others)
ok &= all(others)

# ---------- 3. n^2 > 0 and the geometry
N = Ab * (4 * sb - 5) / (2 * (Ab**4 - 1) * (sb - 1)**2 * (2 * sb - 3))
print("3. n^2 =", N.str(40), "> 0:", bool(N > 0))
ok &= bool(N > 0)
n = N.sqrt()
om = sb * n
J = (om - n) * Ab
e = (Ab * Ab - 1).sqrt()
alpha = (Ab + e).sqrt()
a, b, rho = alpha / om, 1 / (alpha * om), J / om
print("   n =", n.str(40)); print("   om =", om.str(40)); print("   J =", J.str(40))
print("   Bishop parameters of X31's closing map: a =", a.str(30), " b =", b.str(30), " rho =", rho.str(30))
ok &= bool(abs(a) < 3 and abs(b) < 1 and abs(rho) < arb("1/2"))

# ---------- 4. non-closure
f, Jm, tail = CA.closure(a, b, rho)
print("4. X31's validated closing map at the vacuum conic:")
print("   f1 (coplanarity triple product of the two normal lines) =", f[0].str(30))
print("   f2 = cos(angle) - 1/2 =", f[1].str(30), "  tail bound", tail.str(5))
skew = bool(f[0] > 0 or f[0] < 0)
print("   f1 != 0 (the normal lines are skew: the cell motion is a screw with nonzero translation):", skew)
ok &= skew
print("CERTIFIED: one real vacuum conic with A > 1; its axis does not close" if ok else "NOT CERTIFIED")
sys.exit(0 if ok else 3)
