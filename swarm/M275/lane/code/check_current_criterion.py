"""Checks for O9 of result.md (the Arnold algebra a = {aB + cJ}; parallel-current criterion for the
symmetry-field form of quasisymmetry).

 (1) For an arbitrary smooth B (symbolic), J = curl B:   (grad J + grad J^T) B + [J,B] = grad(J.B)   (L_J B^flat = d(J.B)),
     and  (grad B + grad B^T) B = (B.grad)B + grad|B|^2/2.
 (2) On equilibria with a known symmetry field u of the data, with B x u = grad psi, p = p(psi), C = u.B:
        J.B = -C'(psi)|B|^2 - p'(psi) C,      u = -(J + C' B)/p'.
     T8  : field of test 8 (C constant, p' = 1):  J.B = -C,  u = -J.
     TS0 : Solov'ev, F = 3, p = -10 s, psi = -s (C = 3, C' = 0, p' = 10).
     TSn : Solov'ev with F = sqrt(9 - 2s), s = (q-1)^2 + q z^2 + z^2/2, p = -10 s, psi = -s
           (C = F, C' = 1/F, p' = 10; Delta* s = 10 R^2 + 1, F F' = -1); checked at three rational points to 40 digits.
 (3) Converse direction on examples without parallel current (C = 0): u := -J/p' is a symmetry of the data.
 (4) O9.7 on TS0 and TSn (label s, p = -10 s, class of the rotation orbits): D = gamma(K) = -1, the Boozer-form
     field (C B + D grad s x B)/|B|^2 is the rotation field, kappa = -C'(s).
     S0  : Solov'ev with F = 0;   UD : B = mu(x,y) e_z, p = -mu^2/2 (psi = p), mu symbolic: u = -J is not Killing.
Run:  ../pyenv/bin/python -u -W ignore check_current_criterion.py      (every line must end in True)
"""
import sympy as sp
from vc import *

ok = True
def rep(name, val):
    global ok
    ok &= bool(val)
    print(f"{name:88s} {bool(val)}")
def is_zero(M):
    M = sp.Matrix([M]) if not isinstance(M, sp.MatrixBase) else M
    return all(sp.simplify(e) == 0 for e in M)
def num_zero(M, pts, tol=1e-30):
    M = sp.Matrix([M]) if not isinstance(M, sp.MatrixBase) else M
    return all(abs(sp.N(e.subs(pt), 40)) < tol for e in M for pt in pts)
dot = lambda a, b: (a.T*b)[0]

# (1)
Bs = sp.Matrix([sp.Function(f'B{i}')(x, y, z) for i in (1, 2, 3)])
Js = curl(Bs)
rep("(1) h_J B + [J,B] = grad(J.B) for arbitrary B", is_zero(deform(Js)*Bs + bracket(Js, Bs) - grad(dot(Js, Bs))))
rep("(1) h_B B = (B.grad)B + grad|B|^2/2 for arbitrary B", is_zero(deform(Bs)*Bs - adv(Bs, Bs) - grad(dot(Bs, Bs))/2))

lam = sp.Function('lam')(x, y, z); ff = sp.Function('f')(x, y, z)
Ys = sp.Matrix([sp.Function(f'Y{i}')(x, y, z) for i in (1, 2, 3)])
Lie_beta = lambda Y, B: deform(Y)*B + bracket(Y, B)          # vector form of L_Y B^flat
rep("(1) L_{lam B} beta = lam (J x B + grad|B|^2) + |B|^2 grad lam for arbitrary B, lam",
    is_zero(Lie_beta(lam*Bs, Bs) - lam*(Js.cross(Bs) + grad(dot(Bs, Bs))) - dot(Bs, Bs)*grad(lam)))
rep("(1) L_{f Y} beta = f L_Y beta + (Y.B) grad f for arbitrary B, Y, f",
    is_zero(Lie_beta(ff*Ys, Bs) - ff*Lie_beta(Ys, Bs) - dot(Ys, Bs)*grad(ff)))
rep("(1) curl(J x B) = [B,J] + (div B) J for arbitrary B (not assumed solenoidal)",
    is_zero(curl(Js.cross(Bs)) - bracket(Bs, Js) - div(Bs)*Js))

aa = sp.Function('a')(x, y, z); cc = sp.Function('c')(x, y, z)
rep("(1) L_{aB+cJ} beta = grad(a|B|^2 + c J.B) + a J x B for arbitrary B, a, c  (O9.1)",
    is_zero(Lie_beta(aa*Bs + cc*Js, Bs) - grad(aa*dot(Bs, Bs) + cc*dot(Js, Bs)) - aa*Js.cross(Bs)))
rep("(1) J.grad|B|^2 - B.grad(J.B) = B.[J,B] for arbitrary B",
    is_zero(dot(Js, grad(dot(Bs, Bs))) - dot(Bs, grad(dot(Js, Bs))) - dot(Bs, bracket(Js, Bs))))

def symmetry_of_data(tag, B, u, test=is_zero):
    rep(f"{tag} div u = 0", test(div(u)))
    rep(f"{tag} [u,B] = 0", test(bracket(u, B)))
    rep(f"{tag} (grad u + grad u^T) B = 0", test(deform(u)*B))

# (2) T8
A_, al, k, ell = sp.symbols('A alpha k ell', real=True, nonzero=True)
r = sp.sqrt(x**2 + y**2); phi = sp.atan2(y, x); L = phi + k*sp.log(r) + ell
ephi = sp.Matrix([-y/r, x/r, 0]); ez = sp.Matrix([0, 0, 1])
B = A_*ephi + A_*al*r*L*ez; J = curl(B)
p = A_**2*(al*z - sp.log(r) - sp.Rational(1, 2)*al**2*r**2*L**2)
rep("T8  force balance", is_zero(J.cross(B) - grad(p)))
rep("T8  [J,B] = 0", is_zero(bracket(J, B)))
rep("T8  J.B = -A^2 alpha k (constant)", is_zero(dot(J, B) + A_**2*al*k))
symmetry_of_data("T8  u = -J:", B, -J)
symmetry_of_data("T8  K = e_z:", B, ez)
rep("T8  e_z.grad p = A^2 alpha != 0  (a symmetry of the data that is not tangent to the pressure surfaces)",
    is_zero(dot(ez, grad(p)) - A_**2*al))
gp2 = dot(grad(p), grad(p))
rep("T8  J.grad|grad p|^2 != 0  (|grad p| is not symmetric: u = -J is not Killing)", not is_zero(dot(J, grad(gp2))))
rep("T8  J.grad|B|^2 = 0", is_zero(dot(J, grad(dot(B, B)))))

# (2) TS0
q = x**2 + y**2; gphi = sp.Matrix([-y/q, x/q, 0]); Kz = sp.Matrix([-y, x, 0])
s0 = (q - 1)**2 + q*z**2
B = grad(s0).cross(gphi) + 3*gphi; J = curl(B)
rep("TS0 force balance J x B = grad(-10 s)", is_zero(J.cross(B) + 10*grad(s0)))
rep("TS0 J.B = -p' C = -30", is_zero(dot(J, B) + 30))
rep("TS0 -(J + C'B)/p' = rotation field", is_zero(-J/10 - Kz))
rep("TS0 J.grad|grad p|^2 = 0", is_zero(dot(J, grad(dot(grad(s0), grad(s0))))))
# O9.7: Boozer form u = (C B + D grad s x B)/|B|^2 with C = beta(K) = 3, D = gamma(K); kappa = (D J.B + p~' C)/|B|^2 = -C'(s) = 0
gs = grad(s0); Tv = gs.cross(B); B2 = dot(B, B)
Dg = sp.simplify(dot(Tv, Kz)/dot(gs, gs))
rep("TS0 (O9.7) D = gamma(K) = -1", is_zero(Dg + 1))
rep("TS0 (O9.7) (C B + D grad s x B)/|B|^2 = rotation field", is_zero((3*B - Tv)/B2 - Kz))
rep("TS0 (O9.7) kappa = (D J.B + p~'(s) C)/|B|^2 = 0 = -C'(s)", is_zero((-dot(J, B) + (-10)*3)/B2))

# (2) TSn (numeric at rational points)
s1 = (q - 1)**2 + q*z**2 + z**2/2
Fs = sp.sqrt(9 - 2*s1)                                  # F F' = -1
B = grad(s1).cross(gphi) + Fs*gphi; J = curl(B)
pts = [{x: sp.Rational(6, 5), y: sp.Rational(1, 4), z: sp.Rational(1, 7)},
       {x: sp.Rational(-3, 4), y: sp.Rational(2, 3), z: sp.Rational(-1, 5)},
       {x: sp.Rational(1, 2), y: sp.Rational(-4, 5), z: sp.Rational(1, 3)}]
dC = 1/Fs                                               # dC/dpsi = -dF/ds = 1/F
rep("TSn force balance J x B = grad(-10 s)  [3 points, 40 digits]", num_zero(J.cross(B) + 10*grad(s1), pts))
rep("TSn J.B + C'|B|^2 + p'C = 0            [3 points, 40 digits]", num_zero(dot(J, B) + dC*dot(B, B) + 10*Fs, pts))
rep("TSn -(J + C'B)/p' = rotation field     [3 points, 40 digits]", num_zero(-(J + dC*B)/10 - Kz, pts))
gs = grad(s1); Tv = gs.cross(B); B2 = dot(B, B)
rep("TSn (O9.7) D = gamma(K) = -1               [3 points, 40 digits]", num_zero(dot(Tv, Kz)/dot(gs, gs) + 1, pts))
rep("TSn (O9.7) (C B + D grad s x B)/|B|^2 = K  [3 points, 40 digits]", num_zero((Fs*B - Tv)/B2 - Kz, pts))
rep("TSn (O9.7) kappa = (D J.B + p~' C)/|B|^2 = -dF/ds = 1/F  [3 points, 40 digits]",
    num_zero((-dot(J, B) + (-10)*Fs)/B2 - 1/Fs, pts))

# (3) S0
B = grad(s0).cross(gphi); J = curl(B)
rep("S0  J.B = 0", is_zero(dot(J, B)))
rep("S0  -J/p' = rotation field (p' = 10)", is_zero(-J/10 - Kz))

# (3) UD: unidirectional field
mu = sp.Function('mu')(x, y)
B = mu*ez; J = curl(B)
rep("UD  div B = 0", is_zero(div(B)))
rep("UD  force balance J x B = grad(-mu^2/2)", is_zero(J.cross(B) + grad(mu**2/2)))
rep("UD  J.B = 0", is_zero(dot(J, B)))
symmetry_of_data("UD  u = -J:", B, -J)
rep("UD  B x u = grad p", is_zero(B.cross(-J) - grad(-mu**2/2)))
rep("UD  u = -J is not Killing for generic mu", not is_zero(deform(-J)))
print("\nALL CHECKS PASSED:", ok)
