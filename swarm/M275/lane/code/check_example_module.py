"""Checks for O1.5 / O1.10 / O2.2(8) of result.md.

 (1) The fields listed in O1.5 solve (Q): div Y = 0, (grad Y + grad Y^T) B = 0 for B = grad(phi) = e_phi/R:
     f(R) e_z (symbolic f), the three local solutions (b0, a1, b1), and the six Killing fields.
 (2) The cone map (R, phi, z) -> (R/lam, lam phi, lam z) has Jacobian determinant 1 and pulls the flat metric
     back to a completion of the data of grad(phi):  (phi^* g)(B, .) = B^flat.
 (3) First identity of O2.2(8):  B . Lap(Y) = - h_ij d_i B_j  for these solutions and for u of test 8.
 (4) Symbol of (Q) (O1.10): for a covector xi and B0 = e3 the symbol kernel is {0} if xi_3 != 0 and
     one-dimensional if xi_3 = 0, xi != 0.
Run:  ../pyenv/bin/python -u -W ignore check_example_module.py     (every line must end in True)
"""
import sympy as sp
from vc import *

ok = True
def rep(name, val):
    global ok
    ok &= bool(val)
    print(f"{name:78s} {bool(val)}")

r = sp.sqrt(x**2 + y**2); ph = sp.atan2(y, x)
eR = sp.Matrix([x/r, y/r, 0]); eph = sp.Matrix([-y/r, x/r, 0]); ez = sp.Matrix([0, 0, 1])
B = eph/r
X = sp.Matrix([x, y, z])
f = sp.Function('f')
sols = {
  "f(R) e_z, f = R^3 + 2R":         (r**3 + 2*r)*ez,
  "f(R) e_z, f = exp(R)/R":         (sp.exp(r)/r)*ez,
  "b0: R phi e_phi - R e_R + z e_z": r*ph*eph - r*eR + z*ez,
  "a1: R z e_phi - R^2 phi e_z":     r*z*eph - r**2*ph*ez,
  "b1: R z phi e_phi - R z e_R + (z^2 - R^2 phi^2)/2 e_z": r*z*ph*eph - r*z*eR + (z**2 - r**2*ph**2)/2*ez,
}
for i, e in enumerate([sp.Matrix([1, 0, 0]), sp.Matrix([0, 1, 0]), ez]):
    sols[f"translation e{i+1}"] = e
    sols[f"rotation e{i+1} x X"] = e.cross(X)
def is_zero(M):
    M = sp.Matrix([M]) if not isinstance(M, sp.MatrixBase) else M
    return all(sp.simplify(e) == 0 for e in M)
for name, Y in sols.items():
    h = deform(Y)
    rep(f"(Q) holds for {name}", is_zero(div(Y)) and is_zero(h*B))
    lhs = (B.T*veclap(Y))[0]
    JB = jac(B)                    # JB[j, i] = d_i B_j
    rhs = -sum(h[i, j]*JB[j, i] for i in range(3) for j in range(3))
    rep(f"   B.Lap(Y) = -h_ij d_i B_j for {name}", is_zero(lhs - rhs))
    if name.startswith(("f(R)", "b0", "a1", "b1")):
        rep(f"   h != 0 for {name}", not is_zero(h))

# test 8 field
A_, al, k, ell = sp.symbols('A alpha k ell', real=True, nonzero=True)
L = ph + k*sp.log(r) + ell
B8 = A_*eph + A_*al*r*L*ez
u8 = -curl(B8); h8 = deform(u8); JB8 = jac(B8)
rep("test 8: B.Lap(u) = -h_ij d_i B_j", is_zero((B8.T*veclap(u8))[0] + sum(h8[i, j]*JB8[j, i] for i in range(3) for j in range(3))))

# cone map in cylindrical coordinates: metric dR^2 + R^2 dphi^2 + dz^2
R, p_, Z, lam = sp.symbols('R varphi Z lambda', positive=True)
img = (R/lam, lam*p_, lam*Z)
Jm = sp.Matrix(3, 3, lambda i, j: sp.diff(img[i], (R, p_, Z)[j]))
g_img = sp.diag(1, img[0]**2, 1)                      # flat metric at the image point
pull = sp.simplify(Jm.T*g_img*Jm)
vol_ratio = sp.simplify(sp.sqrt(pull.det())/R)        # volume density R dR dphi dz
Bcyl = sp.Matrix([0, 1/R**2, 0])                      # grad(phi) = R^-2 d/dphi
rep("cone map preserves the volume form", vol_ratio == 1)
rep("cone map: (phi^* g)(B, .) = dphi", sp.simplify(pull*Bcyl - sp.Matrix([0, 1, 0])) == sp.zeros(3, 1))
rep("cone map is not an isometry for lambda != 1", sp.simplify(pull - sp.diag(1, R**2, 1)) != sp.zeros(3, 3))

# symbol of (Q) with B0 = e3
xi = sp.symbols('xi1:4'); Yc = sp.symbols('Y1:4')
def symbol_matrix(xi):
    rows = [list(xi)]                                 # div
    for i in range(3):                                # xi_i Y_3 + xi_3 Y_i
        row = [0, 0, 0]; row[2] += xi[i]; row[i] += xi[2]; rows.append(row)
    return sp.Matrix(rows)
M = symbol_matrix(xi)
minors = [M.extract(rows, [0, 1, 2]).det() for rows in ([0, 1, 2], [0, 1, 3], [0, 2, 3], [1, 2, 3])]
rep("symbol of (Q): a 3x3 minor equals 2 xi_3^3 (injective when xi_3 != 0)", sp.expand(minors[3] - 2*xi[2]**3) == 0)
M0 = symbol_matrix((xi[0], xi[1], 0))
rep("symbol of (Q): rank 2 when xi_3 = 0, xi != 0", M0.subs({xi[0]: 1, xi[1]: 2}).rank() == 2 and all(sp.simplify(M0.extract(rows, [0, 1, 2]).det()) == 0 for rows in ([0, 1, 2], [0, 1, 3], [0, 2, 3], [1, 2, 3])))
print("\nALL CHECKS PASSED:", ok)
