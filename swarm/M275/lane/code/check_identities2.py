"""Further identities for the deformation tensor h = grad u + grad u^T of a field u with div u = 0, h B = 0
(no commutation with B and no force balance needed), used in result.md (object O2):

  (a) (B.grad) u = (1/2) (curl u) x B
  (b) B_i B_j d_i (Lap u)_j = h_ij d_k B_i d_k B_j          ['BB component of linearised flatness']
  (c) |grad h|^2 - 2 |div h|^2 = div( grad|h|^2 / 2 - 2 h div h )   [pairing of h with linearised Ricci]
  (d) L_B L_B g = 2 Hess P + 2 (grad B)^T (grad B)   for an equilibrium, P = p + |B|^2/2

Test fields: T8 (item 8 of the brief, u = -curl B), T4 (B = e_phi/R, u = (R^3+2R) e_z).
Run:  ../pyenv/bin/python check_identities2.py      (every line must end in True)
"""
import sympy as sp
from vc import *

def run(tag, B, u, p):
    ok = True
    def R(name, e):
        nonlocal ok
        r = zero(e); ok &= r
        print(f"[{tag}] {name}".ljust(78), r)
    h = deform(u); w = curl(u); JB = jac(B)
    R("div u = 0 and h B = 0", sp.Matrix([div(u)] + list(h*B)))
    R("(a) (B.grad)u = (curl u x B)/2", adv(B, u) - w.cross(B)/2)
    lhs = sum(B[i]*B[j]*sp.diff(veclap(u)[j], XYZ[i]) for i in range(3) for j in range(3))
    rhs = sum(h[i, j]*sp.diff(B[i], XYZ[k])*sp.diff(B[j], XYZ[k]) for i in range(3) for j in range(3) for k in range(3))
    R("(b) B.(B.grad)Lap u = h_ij d_k B_i d_k B_j", lhs - rhs)
    gh2 = sum(sp.diff(h[i, j], XYZ[k])**2 for i in range(3) for j in range(3) for k in range(3))
    dh = sp.Matrix([sum(sp.diff(h[i, j], XYZ[i]) for i in range(3)) for j in range(3)])
    hh = sum(h[i, j]**2 for i in range(3) for j in range(3))
    R("(c) |grad h|^2 - 2|div h|^2 = div(grad|h|^2/2 - 2 h div h)", gh2 - 2*(dh.T*dh)[0] - div(grad(hh)/2 - 2*h*dh))
    # (d): (L_B L_B g)_ij, with (L_B T)_ij = B.grad T_ij + T_kj d_i B_k + T_ik d_j B_k
    S = deform(B)
    LS = sp.Matrix(3, 3, lambda i, j: (B.T*grad(S[i, j]))[0] + sum(S[k, j]*JB[k, i] + S[i, k]*JB[k, j] for k in range(3)))
    P = p + (B.T*B)[0]/2
    R("(d) L_B L_B g = 2 Hess P + 2 grad B^T grad B", LS - 2*hess(P) - 2*JB.T*JB)
    return ok

r = sp.sqrt(x**2 + y**2); phi = sp.atan2(y, x)
ephi = sp.Matrix([-y/r, x/r, 0]); ez = sp.Matrix([0, 0, 1])
A_, al, k, ell = sp.symbols('A alpha k ell', real=True, nonzero=True)
L = phi + k*sp.log(r) + ell
B8 = A_*ephi + A_*al*r*L*ez
p8 = A_**2*(al*z - sp.log(r) - sp.Rational(1, 2)*al**2*r**2*L**2)
ok = run("T8", B8, -curl(B8), p8)
ok &= run("T4", ephi/r, (r**3 + 2*r)*ez, sp.Integer(0))
print("\nALL CHECKS PASSED:", ok)
