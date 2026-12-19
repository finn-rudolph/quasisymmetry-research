"""Check of the note in O2(c) of result.md, on the field of test 8 (symbolic A, alpha, k, ell):
   Lap B = -(C''C + C'^2 + p''|u|^2) B + (C''|B|^2 - C'p' + p''C) u + p' curl u     (here C' = C'' = 0, p' = 1, p'' = 0)
   [u, Lap B] = -p'' u(|u|^2) B + p' [u, curl u],   grad(psi) x E = -(E.u) B.
Run:  ../pyenv/bin/python -u -W ignore check_o2_note.py
"""
import sympy as sp
from vc import *
A_, al, k, ell = sp.symbols('A alpha k ell', real=True, nonzero=True)
r = sp.sqrt(x**2 + y**2); phi = sp.atan2(y, x); L = phi + k*sp.log(r) + ell
ephi = sp.Matrix([-y/r, x/r, 0]); ez = sp.Matrix([0, 0, 1])
B = A_*ephi + A_*al*r*L*ez
p = A_**2*(al*z - sp.log(r) - sp.Rational(1, 2)*al**2*r**2*L**2)
u = -curl(B); psi = p            # B x u = grad p, so psi = p, p' = 1, C = A^2 alpha k constant
w = curl(u); h = deform(u); E = h*u
def is_zero(M):
    M = sp.Matrix([M]) if not isinstance(M, sp.MatrixBase) else M
    return all(sp.simplify(e) == 0 for e in M)
ok = True
for name, val in [
    ("B x u = grad psi", is_zero(B.cross(u) - grad(psi))),
    ("grad(psi) x B = |B|^2 u - C B", is_zero(grad(psi).cross(B) - (B.T*B)[0]*u + (u.T*B)[0]*B)),
    ("grad(psi) x u = C u - |u|^2 B", is_zero(grad(psi).cross(u) - (u.T*B)[0]*u + (u.T*u)[0]*B)),
    ("Lap B = p' curl u  (C' = C'' = p'' = 0 here)", is_zero(veclap(B) - w)),
    ("[u, Lap B] = p' [u, curl u]", is_zero(bracket(u, veclap(B)) - bracket(u, w))),
    ("grad(psi) x E = -(E.u) B", is_zero(grad(psi).cross(E) + (E.T*u)[0]*B)),
]:
    ok &= val; print(f"{name:60s} {val}")
print("\nALL CHECKS PASSED:", ok)
