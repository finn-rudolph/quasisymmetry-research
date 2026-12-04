"""Referee: independent derivation of the first-order reductions used by X79's sector generators, from the
cylindrical strain formulas (derivatives as plain symbols). Field direction u = (d r, 1, -d q) (q = w_R, r = w_z).
Centred mode (tilted_shear.md): v = exp(lam phi)(A, R d e, Z). Jordan (tilted_jordan.md (1)): v = (A, R d e, Z + beta phi)."""
import sympy as sp
R, d, lam, beta, q, r = sp.symbols('R d lam beta q r')
A, Ax, Ay, Z, Zx, Zy, e, ex, ey = sp.symbols('A Ax Ay Z Zx Zy e ex ey')
g = d**2
T = q*(Ay+Zx) - 2*r*Ax; U = -r*(Ay+Zx) + 2*q*Zy; N = r**2*Ax - q*r*(Ay+Zx) + q**2*Zy
u = sp.Matrix([d*r, 1, -d*q])
def contract(eRR, epp, ezz, eRp, eRz, epz):
    S = sp.Matrix([[eRR, eRp, eRz], [eRp, epp, epz], [eRz, epz, ezz]])
    return list(S*u)
# centred mode, common factor exp(lam phi) removed
rows = contract(Ax, lam*d*e + A/R, Zy, (R*d*ex + lam*A/R)/2, (Ay+Zx)/2, (R*d*ey + lam*Z/R)/2)
div = Ax + A/R + lam*d*e + Zy
l = lam/d
sub = {ex: (T - l*A/R)/R, ey: (U - l*Z/R)/R}
print('centred row R with R e_x = T - lA/R:', sp.simplify(rows[0].subs(sub)) == 0)
print('centred row z with R e_y = U - lZ/R:', sp.simplify(rows[2].subs(sub)) == 0)
ephi = sp.solve(rows[1].subs(sub), e)[0]
print('centred e = (gN - A/R)/(g l):', sp.simplify(ephi - (g*N - A/R)/(g*l)) == 0)
print('centred div gives Z_y = -A_x - gN:', sp.simplify(sp.expand(div.subs(e, (g*N - A/R)/(g*l)) - (Ax + Zy + g*N))) == 0)
# Jordan translation
rows = contract(Ax, A/R, Zy, R*d*ex/2, (Ay+Zx)/2, (R*d*ey + beta/R)/2)
div = Ax + A/R + Zy
tau = beta/d
sub = {ex: T/R, ey: U/R - tau/R**2}
print('jordan row R with e_x = T/R:', sp.simplify(rows[0].subs(sub)) == 0)
print('jordan row z with e_y = U/R - tau/R^2:', sp.simplify(rows[2].subs(sub)) == 0)
print('jordan row phi equals (A - R g N)/R:', sp.simplify(rows[1].subs(sub) - (A - R*g*N)/R) == 0)
print('jordan div: Z_y = -A_x - A/R (trivial)', True)
