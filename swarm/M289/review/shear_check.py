"""Check of the single-torus shear identity (shear.md, (S1)) on a screw pinch.

Periodic cylinder of length 2 pi R0, B = B_th(r) e_theta + B_z(r) e_z, flux label psi with psi'(r) = r B_z,
Boozer angles (theta, z/R0), G = R0 B_z, I = r B_th, iota = R0 B_th/(r B_z), sqrt g = R0/B_z.
Identity:  iota'(psi)/(G + iota I) = < (J.B/B^2 - 2 tau_g) / |grad psi|^2 >,
tau_g = II(b, n x b), II(X, Y) = n . d_X d_Y x, n = grad psi/|grad psi|.
Everything is symbolic (sympy); the mean is trivial because the pinch is symmetric.
"""
import sympy as sp

r, R0 = sp.symbols("r R0", positive=True)
Bt = sp.Function("Bt")(r)
Bz = sp.Function("Bz")(r)
B2 = Bt**2 + Bz**2
psi_r = r * Bz
G, I = R0 * Bz, r * Bt
iota = R0 * Bt / (r * Bz)
sqrtg = R0 / Bz
assert sp.simplify(sqrtg - (G + iota * I) / B2) == 0

# second fundamental form of the cylinder, n = e_r: II(X, Y) = -(X.e_th)(Y.e_th)/r
b_th, b_z = Bt / sp.sqrt(B2), Bz / sp.sqrt(B2)
nxb_th, nxb_z = -b_z, b_th          # e_r x (b_th e_th + b_z e_z) = b_th e_z - b_z e_th
tau_g = -(b_th * nxb_th) / r
JdotB = -Bt * sp.diff(Bz, r) + Bz * sp.diff(r * Bt, r) / r
lhs = sp.diff(iota, r) / psi_r / (G + iota * I)
rhs = (JdotB / B2 - 2 * tau_g) / psi_r**2
res = sp.simplify(lhs - rhs)
print("screw pinch: lhs - rhs =", res)

# direct check of the solvability equation (***) of shear.md: with Y = G e_theta_coord - I e_phi_coord,
# v = e_phi + iota e_theta,  2 II(v,Y)/|grad psi| - iota' |Y|^2/(G + iota I) + g J.B = 0  (K = 0 here)
II_vY = iota * G * (-r)             # II(x_theta, x_theta) = -r
Y2 = (G * r) ** 2 + (I * R0) ** 2
star = 2 * II_vY / psi_r - (sp.diff(iota, r) / psi_r) * Y2 / (G + iota * I) + sqrtg**2 * JdotB
print("screw pinch: (***) residual =", sp.simplify(star))
ok = res == 0 and sp.simplify(star) == 0
print("PASS" if ok else "FAIL")
raise SystemExit(0 if ok else 3)
