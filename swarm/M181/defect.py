"""M181: the isodynamic defect identity used in infinite.md, section 3, and the scaling symmetry of section 1.

Run from the repository root:  swarm/sw run M181 swarm/M181/defect.py

Part 1.  For ANY axisymmetric solution of Grad-Shafranov, Delta* psi = -rho^2 p'(psi) - a'(psi)/2, a = A^2, and ANY
function Phi(psi), put Theta = |grad psi|^2 + a(psi) - rho^2 Phi(psi) (so |B|^2 = Phi(psi) + Theta/rho^2) and
P = p' + Phi'/2.  Then, with N = grad psi/|grad psi|, k the signed curvature of the level curve, z = N log rho,
    N Theta = 2 (k + z) Theta + 2 Q,     Q = rho^2 Phi k - a (k + z) - rho^2 P |grad psi|.
Checked on the Solov'ev-type family psi = al rho^4/8 + ga Z^2/2 + de rho^2 Z^2/2 (p' = -(al+de), a = A0^2 - 2 ga psi)
with Phi an arbitrary quadratic in psi.  The profile derivative a' drops out of Q.
Part 2.  Leading response: on an isodynamic solution (Theta = 0, Q = 0, psi_rho = rho (K - rho^2 P/2),
|grad psi|^2 = rho^2 Phi - a) the coefficient -[(k+z) - rho^2 P/(2|grad psi|)] / (rho^2 |grad psi|) of delta in
(X Theta)/rho^2 equals  -(2 Phi K - a P) / (2 (rho^2 Phi - a)^2)  after Q = 0 is used; checked as an identity in
(x = rho^2, Phi, a, P, K).
Part 3.  Scaling: for the ODEs (E0)-(E2) of brief/isodynamic_jets.py the substitution Phi -> lam^2 Phi,
a -> lam^2 a, P -> lam P, K -> lam K, d/dpsi -> lam^-1 d/dpsi maps solutions to solutions for any lam(psi).
Exit 3 if a check fails.
"""
import sys
import sympy as sp

ok = True
def check(val, name):
    global ok
    good = sp.simplify(val) == 0
    print(("OK   " if good else "FAIL ") + name)
    ok &= good

# Part 1
r = sp.Symbol('rho', positive=True)
Z, al, ga, de, A0, f0, f1, f2 = sp.symbols('Z alpha gamma delta A0 f0 f1 f2', real=True)
psi = al * r**4 / 8 + ga * Z**2 / 2 + de * r**2 * Z**2 / 2
pr, pz = sp.diff(psi, r), sp.diff(psi, Z)
G2 = pr**2 + pz**2
sq = sp.sqrt(G2)
Nv = (pr / sq, pz / sq)
Tv = (pz / sq, -pr / sq)
dT = lambda f: Tv[0] * sp.diff(f, r) + Tv[1] * sp.diff(f, Z)
dN = lambda f: Nv[0] * sp.diff(f, r) + Nv[1] * sp.diff(f, Z)
k = dT(Tv[0]) * Nv[0] + dT(Tv[1]) * Nv[1]
z = dN(sp.log(r))
pp = -(al + de)
a = A0**2 - 2 * ga * psi
Phi = f0 + f1 * psi + f2 * psi**2
Phip = f1 + 2 * f2 * psi
P = pp + Phip / 2
Theta = G2 + a - r**2 * Phi
Q = r**2 * Phi * k - a * (k + z) - r**2 * P * sq
check(dN(Theta) - 2 * (k + z) * Theta - 2 * Q, "N Theta = 2 (k+z) Theta + 2 Q on a Grad-Shafranov solution, any Phi")

# Part 2
x, Ph, av, Pv, Kv = sp.symbols('x Phi a P K', positive=True)
grad2 = x * Ph - av                      # |grad psi|^2
gradn = sp.sqrt(grad2)
zz = (Kv - x * Pv / 2) / gradn           # z = psi_rho/(rho |grad psi|)
kk = sp.solve(sp.Eq(x * Ph * sp.Symbol('kk') - av * (sp.Symbol('kk') + zz) - x * Pv * gradn, 0), sp.Symbol('kk'))[0]
# X Theta = N Theta/|grad psi| ; (X Theta)/rho^2 coefficient of delta: 2*(-(k+z) + rho^2 P/(2|grad psi|))/(|grad psi| rho^2)
coef = 2 * (-(kk + zz) + x * Pv / (2 * gradn)) / (gradn * x)
check(coef + (2 * Ph * Kv - av * Pv) / grad2**2, "leading response coefficient = -(2 Phi K - a P)/(rho^2 Phi - a)^2")

# Part 3
s = sp.Symbol('psi')
Phf, af, Pf, Kf, lam = (sp.Function(n)(s) for n in ('Phi', 'a', 'P', 'K', 'lam'))
def E(Phi_, a_, P_, K_, d):
    E2 = Phi_ * d(P_) - P_ * d(Phi_) / 2 - sp.Rational(3, 2) * P_**2
    E1 = 2 * Phi_ * d(K_) - K_ * d(Phi_) + a_ * d(P_) - d(a_) * P_ / 2 - 4 * K_ * P_
    E0 = a_ * d(K_) - d(a_) * K_ / 2 + Phi_ - K_**2
    return E2, E1, E0
d0 = lambda f: sp.diff(f, s)
d1 = lambda f: sp.diff(f, s) / lam
old = E(Phf, af, Pf, Kf, d0)
new = E(lam**2 * Phf, lam**2 * af, lam * Pf, lam * Kf, d1)
for name, o, n_, w in (("E2", old[0], new[0], 2), ("E1", old[1], new[1], 2), ("E0", old[2], new[2], 2)):
    check(n_ - lam**w * o, f"scaling maps {name} to lam^{w} {name}")
if not ok:
    print("a check failed"); sys.exit(3)
print("all checks passed")
