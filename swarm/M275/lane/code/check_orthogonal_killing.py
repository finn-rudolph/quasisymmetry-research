"""Checks for O1.12 of result.md: fields orthogonal to a Killing field are flexible.

 (1) General identity (symbolic f, B; K Killing):  h_{fK} B = (B.grad f) K + (K.B) grad f,  div(fK) = K.grad f.
 (2) Example P (vacuum, axisymmetric, purely poloidal):  B = grad(z^2 - R^2/2) = (-x, -y, 2z),  K = (-y, x, 0),
     u = f(R^2 z) K  with symbolic f.  Then div B = 0, curl B = 0, K preserves B, K.B = 0, and
        div u = 0, [u,B] = 0, (grad u + grad u^T) B = 0, u.grad|B|^2 = 0, B x u = grad psi (psi' = f... checked as curl-free),
     u is NOT Killing, and  d|B|^2 ^ d(B.grad|B|^2) != 0.
     (So the remark in item 8 of the brief needs the additional hypothesis u.B != 0.)
 (3) Example PL (planar):  B = (A_y, -A_x, 0) with A = A(x,y) symbolic,  u = f(A) e_z:
        div B = 0, div u = 0, [u,B] = 0, (grad u + grad u^T) B = 0, u.grad|B|^2 = 0, B x u = -f(A) grad A;
        J x B = -Lap(A) grad(A)  (force balance iff Lap A is a function of A).
 (4) Example S0 (Solov'ev with F = 0, pressure p = -10 s):  B = grad(s) x grad(phi), s = (q-1)^2 + q z^2;
     u = f(s) K: same list, plus force balance J x B = grad p.
 (5) Screw pinch B = r e_phi + (1 + r^2) e_z:  u = f1(r) d/dphi + f2(r) d/dz with r^2 f1' + (1 + r^2) f2' = 0,
     f1 = r^2: a non-Killing quasisymmetry field with u.B != 0 (O1.12(ii)).
Run:  ../pyenv/bin/python -u -W ignore check_orthogonal_killing.py      (every line must end in True)
"""
import sympy as sp
from vc import *

ok = True
def rep(name, val):
    global ok
    ok &= bool(val)
    print(f"{name:86s} {bool(val)}")
def is_zero(M):
    M = sp.Matrix([M]) if not isinstance(M, sp.MatrixBase) else M
    return all(sp.simplify(e) == 0 for e in M)

X = sp.Matrix([x, y, z])
# (1) general identity
fs = sp.Function('f')(x, y, z)
Bs = sp.Matrix([sp.Function(f'B{i}')(x, y, z) for i in (1, 2, 3)])
a = sp.Matrix(sp.symbols('a1:4')); om = sp.Matrix(sp.symbols('w1:4'))
K = a + om.cross(X)
rep("(1) K = a + w x X is Killing", is_zero(deform(K)))
rep("(1) h_{fK} B = (B.grad f) K + (K.B) grad f", is_zero(deform(fs*K)*Bs - (Bs.T*grad(fs))[0]*K - (K.T*Bs)[0]*grad(fs)))
rep("(1) div(fK) = K.grad f", is_zero(div(fs*K) - (K.T*grad(fs))[0]))

def qs_list(tag, B, u, extra_psi_grad=None):
    rep(f"{tag} div B = 0", is_zero(div(B)))
    rep(f"{tag} div u = 0", is_zero(div(u)))
    rep(f"{tag} [u,B] = 0", is_zero(bracket(u, B)))
    rep(f"{tag} (grad u + grad u^T) B = 0", is_zero(deform(u)*B))
    rep(f"{tag} u.grad|B|^2 = 0", is_zero((u.T*grad((B.T*B)[0]))[0]))
    rep(f"{tag} curl(B x u) = 0  (B x u is locally a gradient)", is_zero(curl(B.cross(u))))
    rep(f"{tag} u.B = 0", is_zero((u.T*B)[0]))
    rep(f"{tag} u is not Killing (h_u != 0)", not is_zero(deform(u)))

# (2) Example P
f1 = sp.Function('f')
Kz = sp.Matrix([-y, x, 0])
B = sp.Matrix([-x, -y, 2*z])
psi = (x**2 + y**2)*z
u = f1(psi)*Kz
rep("(2) curl B = 0", is_zero(curl(B)))
rep("(2) K preserves B: [K,B] = 0", is_zero(bracket(Kz, B)))
qs_list("(2)", B, u)
F = (B.T*B)[0]; G = (B.T*grad(F))[0]
rep("(2) d|B|^2 ^ d(B.grad|B|^2) != 0", not is_zero(grad(F).cross(grad(G))))
# a concrete f, to exclude any doubt about symbolic simplification
u2 = (psi**2 + 3*psi)*Kz
qs_list("(2, f = t^2 + 3t)", B, u2)

# (3) Example PL
A = sp.Function('A')(x, y)
B = sp.Matrix([sp.diff(A, y), -sp.diff(A, x), 0]); ez = sp.Matrix([0, 0, 1])
u = f1(A)*ez
qs_list("(3)", B, u)
rep("(3) B x u = -f(A) grad A", is_zero(B.cross(u) + f1(A)*grad(A)))
rep("(3) J x B = -Lap(A) grad A", is_zero(curl(B).cross(B) + lap(A)*grad(A)))

# (4) Example S0
q = x**2 + y**2
s = (q - 1)**2 + q*z**2
gphi = sp.Matrix([-y/q, x/q, 0])
B = grad(s).cross(gphi)
u = f1(s)*Kz
qs_list("(4)", B, u)
rep("(4) force balance J x B = grad(-10 s)", is_zero(curl(B).cross(B) - grad(-10*s)))
# (5) screw pinch: two commuting Killing symmetries, u = f1(r) d/dphi + f2(r) d/dz with C1 f1' + C2 f2' = 0
r = sp.sqrt(x**2 + y**2)
ephi = sp.Matrix([-y/r, x/r, 0]); ez = sp.Matrix([0, 0, 1])
Bphi, Bz = r, 1 + r**2                       # B = r e_phi + (1 + r^2) e_z
B = Bphi*ephi + Bz*ez
f1 = r**2                                    # C1 = r Bphi = r^2, C2 = Bz;  r^2 f1' + (1+r^2) f2' = 0
rr = sp.Symbol('rr', positive=True)
f2 = sp.integrate(-(rr**2*2*rr)/(1 + rr**2), rr).subs(rr, r)
u = f1*Kz + f2*ez
rep("(5) div B = 0", is_zero(div(B)))
rep("(5) curl(J x B) = 0 (force balance with p = p(r))", is_zero(curl(curl(B).cross(B))))
rep("(5) div u = 0", is_zero(div(u)))
rep("(5) [u,B] = 0", is_zero(bracket(u, B)))
rep("(5) (grad u + grad u^T) B = 0", is_zero(deform(u)*B))
rep("(5) u.grad|B|^2 = 0", is_zero((u.T*grad((B.T*B)[0]))[0]))
rep("(5) u.B != 0", not is_zero((u.T*B)[0]))
rep("(5) u is not Killing (h_u != 0)", not is_zero(deform(u)))
rep("(5) B.grad|B|^2 = 0  (so d|B|^2 ^ d(B.grad|B|^2) = 0)", is_zero((B.T*grad((B.T*B)[0]))[0]))
print("\nALL CHECKS PASSED:", ok)
