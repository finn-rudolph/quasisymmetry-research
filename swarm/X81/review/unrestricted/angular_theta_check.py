"""Referee check (X81 angular_scalar.md): Jacobi identity with variable angular twist theta, independent of
angular_scalar_check.py. Divergence A_R + A/R + theta + Z_z = 0 is built in via A = -chi_z/R, Z = chi_R/R - Theta,
theta = Theta_z; GS reduces psi_zz; the toroidal contraction I^2 (A/R + theta) = Nt is used once."""
import sympy as sp
R, z = sp.symbols('R z')
psi = sp.Function('psi')(R, z); chi = sp.Function('chi')(R, z); Th = sp.Function('Theta')(R, z)
K = sp.Function('K'); P = sp.Function('P')
theta = sp.diff(Th, z)
A = -sp.diff(chi, z)/R; Zf = sp.diff(chi, R)/R - Th
assert sp.simplify(sp.diff(A, R) + A/R + theta + sp.diff(Zf, z)) == 0
def gs_reduce(e):
    for _ in range(10):
        reps = {}
        for dv in e.atoms(sp.Derivative):
            if dv.expr != psi: continue
            vs = dict(dv.variable_count); nz = vs.get(z, 0); nR = vs.get(R, 0)
            if nz >= 2:
                base = -sp.diff(psi, R, 2) + sp.diff(psi, R)/R - K(psi) - R**2*P(psi)
                rest = ([(R, nR)] if nR else []) + ([(z, nz-2)] if nz-2 else [])
                reps[dv] = sp.diff(base, *rest) if rest else base
        if not reps: return e
        e = e.xreplace(reps)
    raise RuntimeError
q, r = sp.diff(psi, R), sp.diff(psi, z)
T = q*(sp.diff(A, z)+sp.diff(Zf, R)) - 2*r*sp.diff(A, R)
U = -r*(sp.diff(A, z)+sp.diff(Zf, R)) + 2*q*sp.diff(Zf, z)
Nt = r**2*sp.diff(A, R) - q*r*(sp.diff(A, z)+sp.diff(Zf, R)) + q**2*sp.diff(Zf, z)
assert sp.expand(r*T - q*U + 2*Nt) == 0
lhs = sp.diff(T, z) - sp.diff(U, R) + U/R + 2*K(psi)*(A/R + theta)     # I R curl(T/(IR), U/(IR)), toroidal used
u = A*q + Zf*r
Kp = sp.simplify(sp.diff(K(psi), R)/q); Pp = sp.simplify(sp.diff(P(psi), R)/q)
Lu = sp.diff(u, R, 2) - sp.diff(u, R)/R + sp.diff(u, z, 2) + (Kp + R**2*Pp)*u
rhs = Lu - 2*theta*R**2*P(psi) + q*sp.diff(theta, R) + r*sp.diff(theta, z)
d = sp.expand(gs_reduce(sp.expand(lhs - rhs)))
print('I R curl(T/(IR),U/(IR)) - [L_psi u - 2 theta R^2 P\' + n.grad theta] =', d)
assert d == 0
print('PASS')
