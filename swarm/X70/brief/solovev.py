"""Solov'ev control (guide Example ex:solovev): psi = (R^2-1)^2 + c R^2 Z^2, B = (2cRZ, 1/R, -4(R^2-1) - 2cZ^2),
p = -(8+2c) psi. Label t = psi, identify the tori by the flow of N = grad t / |grad t|^2.

Checks, exactly (sympy):
 1. force balance J x B = grad p;
 2. the transport identity behind astra's normal equation: (L_N B^flat)(B) = -p'(t), i.e. with beta = a beta_0
    and j = (d_t beta_0)(beta_0^sharp): j = -p'/a^2 - (a'/a) F_0;
 3. on this branch (toroidal period of beta fixed at 2 pi, a = 1): j = 8 + 2c on the torus.
"""
import sympy as sp

x, y, z, c = sp.symbols("x y z c", real=True)
R2 = x**2 + y**2
R = sp.sqrt(R2)
psi = (R2 - 1) ** 2 + c * R2 * z**2
# B in Cartesian components: B_R e_R + B_phi e_phi + B_Z e_Z, e_R = (x,y,0)/R, e_phi = (-y,x,0)/R
BR, Bphi, BZ = 2 * c * R * z, 1 / R, -4 * (R2 - 1) - 2 * c * z**2
B = sp.Matrix([BR * x / R - Bphi * y / R, BR * y / R + Bphi * x / R, BZ])
X = sp.Matrix([x, y, z])
grad = lambda f: sp.Matrix([sp.diff(f, v) for v in X])
curl = lambda V: sp.Matrix([sp.diff(V[2], y) - sp.diff(V[1], z), sp.diff(V[0], z) - sp.diff(V[2], x),
                            sp.diff(V[1], x) - sp.diff(V[0], y)])
p = -(8 + 2 * c) * psi
J = curl(B)
fb = sp.simplify(J.cross(B) - grad(p))
print("1. J x B - grad p =", list(fb))
print("   div B =", sp.simplify(sum(sp.diff(B[i], X[i]) for i in range(3))), "; B.grad psi =", sp.simplify(B.dot(grad(psi))))
gp = grad(psi)
Nv = gp / gp.dot(gp)
# (L_N beta)_i = N^j d_j beta_i + beta_j d_i N^j, beta = B (flat metric)
LNb = sp.Matrix([sum(Nv[j] * sp.diff(B[i], X[j]) + B[j] * sp.diff(Nv[j], X[i]) for j in range(3)) for i in range(3)])
val = sp.simplify(LNb.dot(B))
print("2. (L_N B^flat)(B) =", val, "  (expected -p'(t) =", 8 + 2 * c, ")")
# 3. On a torus: the toroidal period of beta is oint B_phi R dphi = 2 pi * 1, independent of t, so a(t) = 1 on the
#    branch normalised by it, beta_0 = beta, and j = (L_N beta)(B) = -p'. F_0 = |B|^2 varies on the torus:
F0 = sp.simplify(B.dot(B))
print("3. F_0 = |B|^2 =", sp.factor(F0), "(nonconstant on each torus, so the coefficients (-p'/a^2, -a'/a) are unique)")
