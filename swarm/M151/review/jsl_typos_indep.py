"""Referee check of the two JSL20b (arXiv:2003.06388v1) typos claimed in M151 Result D, written from JSL's own
setting (eq. laplacephi, eq. eqpsi0phi1, the m = 0 part of psi_2) and not from the lane's jsl_derive.py.
eta-bar = B0 = 1, nu = 2 pi B0 F0; psi in units with pi taken out (F0 psi -> (nu/2) psi).
(a) Laplace at order rho: the m = 1 part of phi_3 forced by the printed phi_2 of eq. (30).
(b) grad phi . grad psi at order rho^3, sin(3 theta) part: the coefficient of psi_33^c, using eq. (33)'s
    phi_33^s = F0 psi_33^c + (terms without psi_33^c) (re-derived by hand in REVIEW.md from (31) at m = 2).
Orthonormal metric d rho^2 + rho^2 d omega^2 + h^2 ds^2, h = 1 - kappa rho cos(theta), theta = omega - gamma(s),
d/ds at fixed omega = d_s - tau d_theta.
"""
import sympy as sp
s, rho, th = sp.symbols('s rho theta')
nu = sp.Symbol('nu')
k, tau, sig = [sp.Function(n)(s) for n in ('kappa', 'tau', 'sigma')]
a31c, a31s, p33c, p33s, q33c, q33s = [sp.Function(n)(s) for n in ('A31c', 'A31s', 'p33c', 'p33s', 'q33c', 'q33s')]
ricc = {sig.diff(s): -nu * (1 + sig**2 + 1 / k**4) - 2 * tau / k**2}
Dth = lambda e: sp.diff(e, th)
Ds = lambda e: sp.diff(e, s) - tau * sp.diff(e, th)
h = 1 - k * rho * sp.cos(th)
phi2 = sp.Rational(1, 2) * ((nu * sig - k.diff(s) / k) * sp.cos(2 * th) - (nu / k**2 + tau) * sp.sin(2 * th))   # eq. (30), rho^2
phi3 = a31c * sp.cos(th) + a31s * sp.sin(th) + p33c * sp.cos(3 * th) + p33s * sp.sin(3 * th)
phi = s + rho**2 * phi2 + rho**3 * phi3
lap = (sp.diff(h * rho * sp.diff(phi, rho), rho) / rho + Dth(h * Dth(phi)) / rho**2 + Ds(Ds(phi) / h))
lap1 = sp.expand(sp.series(lap, rho, 0, 2).removeO().coeff(rho, 1))
four = lambda e, f: sp.simplify(sp.integrate(sp.expand(e * f), (th, 0, 2 * sp.pi)) / sp.pi)
sol = sp.solve([four(lap1, sp.cos(th)), four(lap1, sp.sin(th))], [a31c, a31s])
print('(a) Laplace at rho^1 gives phi31^c =', sp.factor(sol[a31c]), ';  phi31^s =', sp.factor(sol[a31s]))
printed_c = k / 4 * (nu / 2 - k.diff(s) / k); corrected_c = k / 4 * (nu * sig / 2 - k.diff(s) / k)
printed_s = -k / 4 * (nu / (2 * k**2) + tau)
print('    = corrected (pi B0 F0 sigma - kappa\'/kappa) form:', sp.simplify(sol[a31c] - corrected_c) == 0,
      '; = printed (pi B0 F0 - kappa\'/kappa) form:', sp.simplify(sol[a31c] - printed_c) == 0,
      '; sin part as printed:', sp.simplify(sol[a31s] - printed_s) == 0)
# (b) psi through rho^3: psi2 = r^2/rho^2 of the first-order surfaces (m = 0 part CC), psi3 with psi33 only
CC = k**2 * (1 + sig**2 + 1 / k**4) / 2
psi2 = CC + (CC - 1 / k**2) * sp.cos(2 * th) - sig * sp.sin(2 * th)
psi3 = q33c * sp.cos(3 * th) + q33s * sp.sin(3 * th)
F0 = nu / 2
phi3b = (sol[a31c] * sp.cos(th) + sol[a31s] * sp.sin(th) + (-F0 * q33s) * sp.cos(3 * th) + (F0 * q33c) * sp.sin(3 * th))
phib = s + rho**2 * phi2 + rho**3 * phi3b
psi = rho**2 * psi2 + rho**3 * psi3
bgp = sp.diff(phib, rho) * sp.diff(psi, rho) + Dth(phib) * Dth(psi) / rho**2 + Ds(phib) * Ds(psi) / h**2
b3 = sp.expand(sp.series(bgp, rho, 0, 4).removeO().coeff(rho, 3))
e_sin3 = four(b3, sp.sin(3 * th))
cq = sp.simplify(sp.expand(e_sin3).coeff(q33c))
cd = sp.simplify(sp.expand(e_sin3).coeff(q33s.diff(s)))
m43 = sp.simplify((-cq / cd))
print('(b) sin(3 theta) part at rho^3: coefficient of psi33s\' =', cd, '; psi33s\' = (', sp.factor(m43), ') psi33c + ...')
print('    equals (3/2) kappa^2 sigma\' (Riccati):', sp.simplify(m43 - (sp.Rational(3, 2) * k**2 * sig.diff(s)).subs(ricc)) == 0,
      '; equals printed (3/2) kappa^2 sigma:', sp.simplify(m43 - sp.Rational(3, 2) * k**2 * sig) == 0)
print('    coefficient of psi33s in the same equation (printed M3[4,4] = 0):', sp.simplify(sp.expand(e_sin3).coeff(q33s)))
