"""M181: independent check of Lemma 1 of proof.md on an explicit axisymmetric equilibrium.

Run from the repository root:  swarm/sw run M181 swarm/M181/slope.py

Solov'ev-type solution of Grad-Shafranov, psi = al rho^4/8 + ga Z^2/2 + de rho^2 Z^2/2 (general A, p):
    Delta* psi = (al + de) rho^2 + ga  =>  p'(psi) = -(al + de),  A A'(psi) = -ga,  A^2 = A0^2 - 2 ga psi.
Frame of X155: E = e_phi, T = E x grad psi / |grad psi|, N = T x E = grad psi/|grad psi|, b = |grad psi|/rho,
nabla_T T = k N, t = T log rho, z = N log rho, g = T log b, eta = A^2/(b^2 rho^2).
Checked exactly (rational functions of rho, Z and the parameters):
    b^2 (k - eta z) = N(calH),   rho (g - eta t) = rho T(calH)/b^2,   calH = p + |B|^2/2,
    force balance (B.grad)B = grad calH in the meridional plane (so the example is an equilibrium),
    N log b = k - Pi, Pi = (p' + A A'/rho^2) rho / b.
Exit 3 if a check fails.
"""
import sys
import sympy as sp

r = sp.Symbol('rho', positive=True)
Z, al, ga, de, A0 = sp.symbols('Z alpha gamma delta A0', real=True)
psi = al * r**4 / 8 + ga * Z**2 / 2 + de * r**2 * Z**2 / 2
pr, pz = sp.diff(psi, r), sp.diff(psi, Z)
gs = sp.simplify(sp.diff(psi, r, 2) - pr / r + sp.diff(psi, Z, 2) - ((al + de) * r**2 + ga))
pp = -(al + de)                 # p'(psi)
AAp = -ga                       # A A'(psi)
A2 = A0**2 - 2 * ga * psi
G2 = pr**2 + pz**2              # |grad psi|^2
b2 = G2 / r**2
# plane vectors in (rho, Z): N = grad psi/|grad psi|; T = e_phi x N = (N_Z, -N_rho)
#   (e_phi x e_rho = -e_Z, e_phi x e_Z = e_rho)
sq = sp.sqrt(G2)
Nv = (pr / sq, pz / sq)
Tv = (pz / sq, -pr / sq)
dT = lambda f: Tv[0] * sp.diff(f, r) + Tv[1] * sp.diff(f, Z)
dN = lambda f: Nv[0] * sp.diff(f, r) + Nv[1] * sp.diff(f, Z)
# signed curvature: nabla_T T = k N (plane curve, Cartesian components in the (rho, Z) plane)
k = sp.simplify(dT(Tv[0]) * Nv[0] + dT(Tv[1]) * Nv[1])
t, z = dT(sp.log(r)), dN(sp.log(r))
g = dT(sp.log(b2)) / 2
eta = A2 / (b2 * r**2)
Lam = b2 + A2 / r**2            # |B|^2
# p as a function: p' = pp constant, so p = pp*psi
calH = pp * psi + Lam / 2
ok = True
def check(val, name):
    global ok
    good = sp.simplify(val) == 0
    print(("OK   " if good else "FAIL ") + name)
    ok &= good

check(gs, "Grad-Shafranov")
check(b2 * (k - eta * z) - dN(calH), "b^2 (k - eta z) = N(calH)")
check(r * (g - eta * t) - r * dT(calH) / b2, "rho (g - eta t) = rho T(calH)/b^2")
Pi = (pp + AAp / r**2) * r / (sq / r)
check(dN(sp.log(b2)) / 2 - (k - Pi), "N log b = k - Pi")
# force balance, meridional components: B = b T + (A/rho) e_phi.
# (B.grad)B_pol components: b T(b T) - (A^2/rho^3) e_rho  (centrifugal term from the toroidal part)
bb = sq / r
acc = [bb * dT(bb * Tv[0]) - A2 / r**3, bb * dT(bb * Tv[1])]
check(acc[0] - sp.diff(calH, r), "force balance, rho component")
check(acc[1] - sp.diff(calH, Z), "force balance, Z component")
if not ok:
    print("a check failed"); sys.exit(3)
print("all checks passed")
