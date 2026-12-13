"""X168 brief, first test part D: strain system with a vertical poloidal field.

Model: B0 = (1/rho) e_phi + eps*gamma e_z (curl- and divergence-free, helical lines
on cylinders), W = exp(i(n phi + k z)) (a, b, c)(rho) in orthonormal cylindrical
components.  The linearized vacuum departure system is S_W(B0,.) = 0, div W = 0.
Here E_phi and E_z are algebraic, so (a, b) are fixed by c; E_rho and div W are then
two first-order equations for c, and their difference is an algebraic relation
q(rho) c = 0.  Print q.  This is the local geometry at X154's selected points (no
radial poloidal component, g = 0).

Run: PYTHONPATH=.venv/lib/python3.12/site-packages swarm/sw run X168 swarm/X168/brief/vertical_test.py
"""
import sys

import sympy as sp

rho = sp.symbols("rho", positive=True)
eps, gam, k, n = sp.symbols("epsilon gamma k n")
I = sp.I
c = sp.Function("c")(rho)
cv, cp = sp.symbols("c cp")
Br, Bp, Bz = 0, 1 / rho, eps * gam


def comps(a, b, cc):
    ap, bp, ccp = (sp.diff(f, rho) for f in (a, b, cc))
    Srr = 2 * ap
    Spp = 2 * (I * n * b + a) / rho
    Szz = 2 * I * k * cc
    Srp = I * n * a / rho + bp - b / rho
    Srz = I * k * a + ccp
    Spz = I * k * b + I * n * cc / rho
    E_r = Br * Srr + Bp * Srp + Bz * Srz
    E_p = Br * Srp + Bp * Spp + Bz * Spz
    E_z = Br * Srz + Bp * Spz + Bz * Szz
    Div = ap + a / rho + I * n * b / rho + I * k * cc
    return E_r, E_p, E_z, Div


a_s, b_s = sp.symbols("a_s b_s")
# algebraic equations E_p, E_z for (a, b) in terms of c
E_r, E_p, E_z, Div = comps(a_s + 0 * rho, b_s + 0 * rho, c)
sol = sp.solve([E_p, E_z], [a_s, b_s], dict=True)
assert len(sol) == 1, sol
a_c = sp.cancel(sol[0][a_s])
b_c = sp.cancel(sol[0][b_s])
print("D: a =", sp.factor(a_c), flush=True)
print("D: b =", sp.factor(b_c), flush=True)
E_r, E_p, E_z, Div = comps(a_c, b_c, c)
assert sp.simplify(E_p) == 0 and sp.simplify(E_z) == 0
dc = sp.diff(c, rho)
r1 = sp.solve(sp.Eq(sp.expand(E_r), 0), dc)
r2 = sp.solve(sp.Eq(sp.expand(Div), 0), dc)
assert len(r1) == 1 and len(r2) == 1, (r1, r2)
q = sp.factor(sp.cancel((r1[0] - r2[0]) / c))
print("D: c' from E_rho minus c' from div, divided by c:  q =", q, flush=True)
num, den = sp.fraction(q)
print("D: numerator of q =", sp.factor(num), flush=True)
print("D: numerator at eps = 0 =", sp.factor(num.subs(eps, 0)), flush=True)
Pn = sp.Poly(sp.expand(num), rho)
print("D: numerator as polynomial in rho:", flush=True)
for mono, cf in zip(Pn.monoms(), Pn.coeffs()):
    print(f"      rho^{mono[0]}:", sp.factor(cf), flush=True)
ok = True
m = n + eps * gam * k * rho**2
form = sp.expand(-(k**2 * rho**2 + (2 * m - n)**2 - m**4))
good = sp.expand(num - (-form)) == 0 or sp.expand(num + form) == 0
print(f"[{'PASS' if good else 'FAIL'}] D: numerator = k^2 rho^2 + (2m-n)^2 - m^4 up to sign, m = n + eps gamma k rho^2", flush=True)
ok &= good
# imaginary wavenumber k = i kappa (exponential z-dependence, harmonic type in the meridian plane)
kap, tau, nr = sp.symbols("kappa tau n_r", real=True)
qk = sp.expand((k**2 * rho**2 + (2 * m - n)**2 - m**4).subs({k: I * kap, n: nr}))
qt = qk.subs(kap, tau / (eps * gam * rho**2))            # tau = eps gamma kappa rho^2 (real)
im_t = sp.simplify(sp.im(sp.expand(qt.subs({eps: sp.Symbol("e_r", positive=True), gam: 1}))))
good = sp.simplify(im_t - 4 * nr * tau * (1 - nr**2 + tau**2)) == 0
print(f"[{'PASS' if good else 'FAIL'}] D: at k = i kappa, Im q = 4 n tau (1 - n^2 + tau^2), tau = eps gamma kappa rho^2", flush=True)
ok &= good
re_at_tau0 = sp.expand(sp.re(qk.subs({eps: 0})))
good = sp.simplify(re_at_tau0 - (-kap**2 * rho**2 + nr**2 - nr**4)) == 0
print(f"[{'PASS' if good else 'FAIL'}] D: at eps = 0, q(k = i kappa) = -kappa^2 rho^2 - n^2(n^2-1) < 0 for |n| >= 2", flush=True)
ok &= good
# the first complex root: tau^2 = n^2 - 1 and eps^2 gamma^2 rho^2 = 1/(4 n^2 - 3)
root_sub = {eps: 1 / (rho * sp.sqrt(4 * nr**2 - 3)), gam: 1, kap: sp.sqrt(nr**2 - 1) * sp.sqrt(4 * nr**2 - 3) / rho}
val = sp.simplify(sp.expand(qk.subs(root_sub)))
good = val == 0
print(f"[{'PASS' if good else 'FAIL'}] D: q(k = i kappa) = 0 at eps gamma rho = (4n^2-3)^(-1/2), kappa rho = sqrt((n^2-1)(4n^2-3))", flush=True)
ok &= good
print("ALL PASS" if ok else "SOME CHECK FAILED", flush=True)
sys.exit(0 if ok else 1)
