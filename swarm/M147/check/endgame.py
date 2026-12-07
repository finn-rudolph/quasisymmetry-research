"""M147: exact check of the two level-2 identities the composition uses (Lemma 2.2 of composition.tex).

From X88's field (1) for real data (b = conj(a), d = conj(c), t real, delta = w0/(2i), w0 = 4 omega):
  (i)  Im a = omega t is preserved by the field (consistency);
  (ii) h_F = (Re a)' + |a|^2 - 2 omega tau t, with tau = Im(a - 2c)  (the Riccati identity);
and the closed-curve step: V = tau T + kappa m is constant under the Frenet equations.
Run: SW_MEM_GB=1 swarm/sw run M147 swarm/M147/check/endgame.py
"""
import sys
import sympy as sp

x, t, om, p, q, hF = sp.symbols('x t omega p q h_F', real=True)
I = sp.I
a = x + I*om*t
c = p + I*q
d = p - I*q
w0 = 4*om
delta = w0/(2*I)
b = a + delta*t
ok = True
# b is the conjugate of a
ok &= sp.simplify(b - sp.conjugate(a)) == 0
# X88 (1): Dt/t and Da
Dt = t*(2*(c + d - a) - delta*t)
Da = hF - a**2 - 2*delta*t*c
ok &= sp.simplify(sp.im(sp.expand(Dt))) == 0          # t stays real
ok &= sp.simplify(sp.im(sp.expand(Da)) - om*sp.expand(Dt)) == 0   # Im a = omega t preserved
tau = sp.im(sp.expand(a - 2*c))
riccati = sp.re(sp.expand(Da)) + (x**2 + om**2*t**2) - 2*om*tau*t - hF
ok &= sp.simplify(riccati) == 0
# Frenet: T' = k n, n' = -k T + tau m, m' = -tau n ; V = tau T + k m with k, tau constant
k, ta = sp.symbols('kappa tau', real=True)
T, n, m = sp.symbols('T n m', commutative=True)
dT, dn, dm = k*n, -k*T + ta*m, -ta*n
dV = ta*dT + k*dm
ok &= sp.expand(dV) == 0
print("b = conj(a); Im a = omega t preserved; h_F = (Re a)' + |a|^2 - 2 omega tau t; (tau T + kappa m)' = 0:", ok)
if not ok:
    sys.exit(1)
print("ENDGAME CHECK PASSED")
