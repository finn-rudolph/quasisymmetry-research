"""X175 statement referee. A rank-two angular filling candidate at constant pressure.

SW_CORES=0-3 SW_MEM_GB=4 swarm/sw run X175 -u swarm/X175/review/forcefree_check.py

psi = z^2 + kappa (R^2 log R - (R^2 - 1)/2), F^2 = F0^2 - 4 (1 + kappa) psi, B = F grad(phi) + grad(phi) x grad(psi).
Checked: div B = 0, curl B x B = 0, grad(psi) = B x K for K = e_z x x, B.K = F, and the Hessian of psi on the
unit circle. Not checked: the filling clauses (nested tori, charts). No statement of X175 uses this field.
"""
import sympy as sp

x0, x1, x2 = sp.symbols("x0 x1 x2", real=True)
kappa, F0 = sp.symbols("kappa F0", positive=True)
X = sp.Matrix([x0, x1, x2])
q = x0**2 + x1**2
psi = x2**2 + kappa*(q*sp.log(q)/2 - (q - 1)/2)
grad = lambda f: sp.Matrix([sp.diff(f, w) for w in X])
gphi = sp.Matrix([-x1/q, x0/q, 0])
F = sp.sqrt(F0**2 - 4*(1 + kappa)*psi)
B = F*gphi + gphi.cross(grad(psi))
K = sp.Matrix([-x1, x0, 0])
curl = sp.Matrix([sp.diff(B[2], x1) - sp.diff(B[1], x2), sp.diff(B[0], x2) - sp.diff(B[2], x0),
                  sp.diff(B[1], x0) - sp.diff(B[0], x1)])
zero = [sum(sp.diff(B[i], X[i]) for i in range(3)), B.dot(K) - F]
zero += list(curl.cross(B)) + list(B.cross(K) - grad(psi))
assert all(sp.simplify(w) == 0 for w in zero)
core = {x0: 1, x1: 0, x2: 0}
H = sp.hessian(psi, (x0, x1, x2)).subs(core)
assert H == sp.diag(2*kappa, 0, 2) and list(grad(psi).subs(core)) == [0, 0, 0]
strength = sp.simplify((B.dot(B)).subs({x1: 0, x2: 0}))
assert sp.simplify(sp.diff(strength, x0).subs({x0: 1})) != 0
print("PASS. Force-free with Psi = psi, core Hessian diag(2 kappa, 0, 2), strength gradient nonzero on the core.")
