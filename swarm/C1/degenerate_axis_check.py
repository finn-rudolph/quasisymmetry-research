"""Degenerate zero-field axis, circular leading order, first order in the curvature kappa (NOTES item 7b).
Local axisymmetric model: R = 1/kappa + x, chi = c r^(m+1) (1 + s x)/(m+1), Grad-Shafranov
chi_xx + chi_zz - chi_x/R = -R^2 Omega(chi), Omega(chi) = Omega0 chi^gamma, gamma = (m-1)/(m+1), B = grad chi x grad phi.
Checks symbolically, to first order in kappa, for m = 1,3,5,7:  s = (2m+3) kappa/4, and on a flux surface
B^2/B0^2 = 1 + kappa r0 cos(theta)/(m+1).   Run: swarm/sw run C1 swarm/C1/degenerate_axis_check.py"""
import sympy as sp
x, z, c, kap, eps, s1 = sp.symbols("x z c kappa epsilon s1", real=True)   # eps tags first order in kappa
for m in (1, 3, 5, 7):
    r2 = x**2 + z**2
    s = eps * s1
    chi0 = c * r2**sp.Rational(m + 1, 2) / (m + 1)
    chi = chi0 * (1 + s * x)
    gam = sp.Rational(m - 1, m + 1)
    # leading order fixes Omega0: Laplace chi0 = -R0^2 Omega0 chi0^gam; write R^2 Omega(chi) to first order
    lap0 = sp.simplify(sp.diff(chi0, x, 2) + sp.diff(chi0, z, 2))            # = c (m+1) r^(m-1)
    # R^2 Omega(chi) = -(1 + 2 kappa x) lap0 (1 + s x)^gam  to first order
    rhs = -(1 + 2 * eps * kap * x) * lap0 * (1 + gam * s * x)
    lhs = sp.diff(chi, x, 2) + sp.diff(chi, z, 2) - eps * kap * sp.diff(chi, x)
    res = sp.expand(sp.simplify((lhs + rhs) / r2**sp.Rational(m - 1, 2)))
    res1 = sp.simplify(res.coeff(eps, 1))
    sol = sp.solve(sp.simplify(res1 / x), s1)[0]
    # B^2 = |grad chi|^2 / R^2 on the surface chi = const: parametrise r = r0 (1 + eps d cos th)
    r0, th, d = sp.symbols("r0 theta d", positive=True)
    B2 = (sp.diff(chi, x)**2 + sp.diff(chi, z)**2) * (1 - 2 * eps * kap * x)
    rr = r0 * (1 + eps * d * sp.cos(th))
    sub = {x: rr * sp.cos(th), z: rr * sp.sin(th), s1: sol}
    chis = sp.series(sp.simplify(chi.subs(sub)), eps, 0, 2).removeO()
    dsol = sp.solve(sp.simplify(chis.coeff(eps, 1)), d)[0]
    B2s = sp.series(sp.simplify(B2.subs(sub).subs(d, dsol)), eps, 0, 2).removeO()
    mod = sp.simplify(B2s.coeff(eps, 1) / B2s.coeff(eps, 0))
    print(f"m={m}: s = {sol}  (claim {(2*m+3)}/4 kappa) | B^2 modulation = {mod}  (claim kappa r0 cos/{m+1})")
