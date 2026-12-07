"""M151 check (group 4): the four homogeneous level-3 modes found by boozer_level3.py are the change of the
local flux label psi -> psi + a r^3 cos(chi - beta) or a r^3 cos(3 chi - 3 beta)  (beta = (iota0-N) phi + const),
i.e. homogeneous solutions of the leading-order magnetic differential equation (d_phi + iota0 d_theta) dpsi = 0,
with the induced change of the Boozer poloidal angle (area preservation at fixed phi; the Boozer toroidal angle is
the scalar potential / G0 and does not change).  Computes the induced change of |B| at order r^2 to first order in a.
"""
import sympy as sp

r, chi, beta, a, eb, eps = sp.symbols("r chi beta a etabar eps")
B20, B2c, B2s = sp.symbols("B20 B2c B2s")


def modB(r_, chi_):
    return 1 + eb * r_ * sp.cos(chi_) + r_**2 * (B20 + B2c * sp.cos(2 * chi_) + B2s * sp.sin(2 * chi_))


for m in (1, 3):
    # new flux psi' = psi + a r^3 cos(m chi - m beta); psi = r^2/2.
    # old (r, chi) in terms of new (r', chi'), first order in a:
    #   r = r' - a r'^2 cos(m chi' - m beta)
    #   area preservation d(psi',theta')/d(psi,theta) = 1:  d_theta dtheta = -d_psi dpsi = -3 a r cos(m chi - m beta)
    #   => dtheta = -(3/m) a r sin(m chi - m beta);  old chi = chi' + (3/m) a r' sin(m chi' - m beta)
    rp, chip = sp.symbols("rp chip")
    r_old = rp - a * rp**2 * sp.cos(m * chip - m * beta)
    chi_old = chip + sp.Rational(3, m) * a * rp * sp.sin(m * chip - m * beta)
    # check the old flux r^2/2 = new flux - delta psi to the needed order
    flux_err = sp.expand(sp.series((r_old**2 / 2 - (rp**2 / 2 - a * rp**3 * sp.cos(m * chip - m * beta))), a, 0, 2).removeO())
    flux_err = sp.simplify(sp.series(flux_err.subs(rp, eps * rp), eps, 0, 4).removeO())
    B_new = modB(r_old, chi_old)
    d = sp.diff(B_new, a).subs(a, 0)  # first-order change
    d2 = sp.expand(sp.series(d.subs(rp, eps * rp), eps, 0, 3).removeO().coeff(eps, 2))
    print("m =", m, " flux check (should be 0 through r^3):", flux_err)
    print("   d|B| at order r^2 =", sp.simplify(sp.expand_trig(d2) - 0))
    target = {1: -eb * rp**2 * (2 * sp.cos(beta) - sp.cos(2 * chip - beta)), 3: -eb * rp**2 * sp.cos(2 * chip - 3 * beta)}[m]
    print("   equals the level-3 mode", target, ":", sp.simplify(sp.expand_trig(d2 - target)) == 0)

# Order r^2 (added 00:16): psi' = psi + a r^2 cos(2 chi - 2 beta).  Then r = r'(1 - a cos(2chi' - 2beta)) and
# d_theta(dtheta) = -d_psi(dpsi) = -2a cos(...)  =>  old chi = chi' + a sin(2chi' - 2beta).  Change of |B| at order r:
rp, chip = sp.symbols("rp chip")
r_old = rp * (1 - a * sp.cos(2 * chip - 2 * beta))
chi_old = chip + a * sp.sin(2 * chip - 2 * beta)
flux_err = sp.expand(sp.series(r_old**2 / 2 - (rp**2 / 2 - a * rp**2 * sp.cos(2 * chip - 2 * beta)), a, 0, 2).removeO())
d1 = sp.expand(sp.series(sp.diff(modB(r_old, chi_old), a).subs(a, 0).subs(rp, eps * rp), eps, 0, 2).removeO().coeff(eps, 1))
print("quadratic relabeling: flux check (0 to first order in a):", sp.simplify(flux_err))
print("   d|B| at order r =", sp.simplify(d1), "; equals -a-free mode -etabar r cos(chi - 2 beta):",
      sp.simplify(sp.expand_trig(d1 + eb * rp * sp.cos(chip - 2 * beta))) == 0)
# This mode (B1c, B1s) = (cos 2beta, sin 2beta), beta' = G0 lam, solves the level-2 equations of boozer_level3.txt
# with hF = -lam^2:  2 B1c'' + 4 G0 lam B1s' = 0,  2 B1s'' - 4 G0 lam B1c' = 0.
G0, lam, ph = sp.symbols("G0 lam phi")
bt = G0 * lam * ph
c1, s1 = sp.cos(2 * bt), sp.sin(2 * bt)
print("   solves level 2 with hF = -lam^2:",
      sp.simplify(2 * sp.diff(c1, ph, 2) + 4 * G0 * lam * sp.diff(s1, ph)) == 0,
      sp.simplify(2 * sp.diff(s1, ph, 2) - 4 * G0 * lam * sp.diff(c1, ph)) == 0)
