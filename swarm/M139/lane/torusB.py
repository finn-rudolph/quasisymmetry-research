"""Question B, one torus z = const.  Variables (all at a point):
  m = e^{2r} = F*lam - 1,  v = D r  (D = d_y + f d_x, the derivative along B scaled),  w = r_y,  k = r_z,
  q = f^2/F,  jets of p = log(F)/2 and s = log f.
First check that the hand forms of the five torus equations agree with the frame Ricci components of frameB.py,
then solve E11,E23 for (w,k) and form the two algebraic relations Z_a (from E13) and Z_b (from E12).
"""
from lp import *
import pickle, sys

def V(n): return LP.var((n, ()))
names = "m v w k q py pz pyy pyz pzz pyyy pyyz pyzz sy sz syy syz szz syyz syzz".split()
m, v, w, k, q, py, pz, pyy, pyz, pzz, pyyy, pyyz, pyzz, sy, sz, syy, syz, szz, syyz, syzz = [V(n) for n in names]
half = Fraction(1, 2)
a = pyy - py * sy
# the five torus equations (hand forms), each "= 0"
E11 = m**-1 * (a - 2 * py * w) + 2 * py * v - 2 * v * v + a + m * q * (2 * pz * k + pz * sz - 2 * pz * pz + pzz) - half * m * m * q * sz * sz
E23 = m * ((py - 2 * v) * sz - half * syz) + py * k - pz * w + py * sz - pyz
# E13: -(Dr)_z + (p_z - 2 r_z - s_z) Dr + p_y r_z + p_yz - s_yz/2,   (Dr)_z = D k + s_z (v - w)
def E13(Dk): return -(Dk + sz * (v - w)) + (pz - 2 * k - sz) * v + py * k + pyz - half * syz
# E12: -(Dr)_y + (2 r_y + s_y - p_y) Dr - p_y r_y + m^2 q (-p_z s_z + 2 r_z s_z + s_z^2 + s_zz/2)
def E12(vy): return -vy + (2 * w + sy - py) * v - py * w + m * m * q * (-pz * sz + 2 * k * sz + sz * sz + half * szz)
# E33 - E22: 2 D v - 2 s_y v - (1 + 1/m) a + m q (p_zz - p_z s_z) - m^2 q s_z^2
Psi = sy * v + half * (1 + m**-1) * a - half * m * q * (pzz - pz * sz) + half * m * m * q * sz * sz   # = D v

if __name__ == "__main__":
    # ---- check against frameB.pkl by substituting jets: r_x = (v - w)/f etc.
    RicF, dep, expo = pickle.load(open("frameB.pkl", "rb"))
    DEPENDS.update(dep); EXPOF.update(expo)
    # express frame Ricci in terms of first/second x,y,z jets of r; compare with hand forms written in the same jets
    def Jv(n, i): return LP.var((n, i))
    P, S, R = Jv("P", (0,0,0)), Jv("S", (0,0,0)), Jv("R", (0,0,0))
    rx, ry, rz = Jv("r", (1,0,0)), Jv("r", (0,1,0)), Jv("r", (0,0,1))
    rxx, rxy, rxz, ryy, ryz, rzz = [Jv("r", t) for t in [(2,0,0),(1,1,0),(1,0,1),(0,2,0),(0,1,1),(0,0,2)]]
    sub = {("m", ()): R * R, ("q", ()): S * S * P**-2, ("v", ()): ry + S * rx, ("w", ()): ry, ("k", ()): rz}
    for n, idx in [("py",(0,1,0)),("pz",(0,0,1)),("pyy",(0,2,0)),("pyz",(0,1,1)),("pzz",(0,0,2)),
                   ("sy",(0,1,0)),("sz",(0,0,1)),("syy",(0,2,0)),("syz",(0,1,1)),("szz",(0,0,2))]:
        sub[(n, ())] = Jv(n[0], idx)
    sy_, sz_ = Jv("s",(0,1,0)), Jv("s",(0,0,1))
    Dk_ = ryz + S * rxz                       # D(r_z)
    vy_ = ryy + S * sy_ * rx + S * rxy        # d_y (r_y + S r_x)
    Dv_ = ryy + 2 * S * rxy + S * S * rxx + S * sy_ * rx   # D(r_y + S r_x)
    ok = True
    ok &= (E11.subs(sub) == RicF[0][0] * S * S * P**-2)
    ok &= (E23.subs(sub) == RicF[1][2] * S * P**-1)
    e13 = (-(Dk_ + sz_ * S * rx) + ((pz - 2 * k - sz) * v + py * k + pyz - half * syz).subs(sub))
    ok &= (e13 == RicF[0][2] * S * P**-1 * R**-1)
    e12 = -vy_ + ((2 * w + sy - py) * v - py * w + m * m * q * (-pz * sz + 2 * k * sz + sz * sz + half * szz)).subs(sub)
    ok &= (e12 == RicF[0][1] * R * S * S * P**-2)
    e3322 = 2 * Dv_ - 2 * (Psi.subs(sub))
    ok &= (e3322 == (RicF[2][2] - RicF[1][1]) * S * S * P**-2)
    print("hand forms of E11,E23,E13,E12,E33-E22 agree with the frame Ricci tensor:", ok)
    assert ok
    # ---- the case sigma = 0 with a Killing u (Proposition 6 of result.md): s = 0, r = r(z), so v = w = 0, D k = 0
    Z0 = LP()
    z0 = {("v", ()): Z0, ("w", ()): Z0, ("sy", ()): Z0, ("sz", ()): Z0, ("syy", ()): Z0, ("syz", ()): Z0, ("szz", ()): Z0}
    ok6 = (E23.subs(z0) == py * k - pyz) and (E13(Z0).subs(z0) == py * k + pyz)
    z1 = dict(z0); z1[("k", ())] = Z0; z1[("pyz", ())] = Z0
    ok6 &= (E11.subs(z1) == (1 + m**-1) * pyy + m * q * (pzz - 2 * pz * pz))
    ok6 &= ((2 * Psi).subs(z1) == (1 + m**-1) * pyy - m * q * pzz)
    print("Proposition 6 (sigma = 0, Killing): reduced forms of E23, E13, E11, E32:", ok6)
    assert ok6
