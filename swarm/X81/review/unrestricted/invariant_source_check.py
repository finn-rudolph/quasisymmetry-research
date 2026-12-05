"""Referee check (X81 invariant_scalar.md, eq. (1) second line) with both Jordan sources alpha d_phi + beta d_z,
independent of invariant_check.py: GS reduction of all psi derivatives, divergence built into the displacement."""
import sympy as sp
R, z, al, be = sp.symbols('R z alpha beta')
psi = sp.Function('psi')(R, z)
K = sp.Function('K'); P = sp.Function('P'); Iw = sp.Function('I')
chi = sp.Function('chi')(R, z)
A = -sp.diff(chi, z)/R
Zf = sp.diff(chi, R)/R - al*z            # A_R + A/R + Z_z = -alpha identically
assert sp.simplify(sp.diff(A, R) + A/R + sp.diff(Zf, z) + al) == 0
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
I = Iw(psi)
T = q*(sp.diff(A, z)+sp.diff(Zf, R)) - 2*r*sp.diff(A, R)
U = -r*(sp.diff(A, z)+sp.diff(Zf, R)) + 2*q*sp.diff(Zf, z)
Nt = r**2*sp.diff(A, R) - q*r*(sp.diff(A, z)+sp.diff(Zf, R)) + q**2*sp.diff(Zf, z)
# twist derivatives eta_R = T/(IR), eta_z = U/(IR) - beta/R^2. Closure times I R, with the I' term
# -(I'/I)(rT - qU) = 2(I I'/I^2) Nt and the toroidal contraction Nt = I^2 (A/R + alpha):
assert sp.expand(r*T - q*U + 2*Nt) == 0
lhs = sp.diff(T, z) - sp.diff(U, R) + U/R + 2*K(psi)*(A/R + al) - 2*be*I/R**2
u = A*q + Zf*r
Du = sp.diff(u, R, 2) - sp.diff(u, R)/R + sp.diff(u, z, 2)
Kp = sp.simplify(sp.diff(K(psi), R)/q); Pp = sp.simplify(sp.diff(P(psi), R)/q)
rhs = Du + (Kp + R**2*Pp)*u - 2*al*R**2*P(psi) - 2*be*I/R**2
d = sp.expand(gs_reduce(sp.expand(lhs - rhs)))
print('closure - [Delta_* u + ((II\')\' + R^2 P\'\') u - 2 alpha R^2 P\' - 2 beta I/R^2] =', d)
assert d == 0
# first equation: D u = A (Dq - R F) + Z Dr - alpha R^2 F  modulo the toroidal contraction
F = (I**2 + q**2 + r**2)/R**2
Dop = lambda f: q*sp.diff(f, R) + r*sp.diff(f, z)
e1 = Dop(u) - (A*(Dop(q) - R*F) + Zf*Dop(r) - al*R**2*F) + (Nt - I**2*(A/R + al))
print('Du identity residual (mod toroidal):', sp.simplify(sp.expand(e1)))
assert sp.simplify(sp.expand(e1)) == 0
print('PASS')
