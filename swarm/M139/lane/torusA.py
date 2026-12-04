"""General shell chart (Question A), gauge y = tau (f = F, s = 2p), shift c = b/m.
Checks hand forms of three frame components of Ricci against frameA.pkl:
  D = d_y + F d_x (= B),  N = d_z + c d_y (= grad psi/|grad psi|^2),  m = e^{2r},
  v = D r, w = r_y, k = N r,  P1 = N p = p_z + c p_y,  sigma1 = D c + 2 P1,  sigma2 = c_y + 2 P1,  a = p_yy - 2 p_y^2.
  (E11g)  (a - 2 p_y w)/m + a + 2 p_y v - 2 v^2 + F m [ N(P1) + (c_y + 2k) P1 ] - (1/2) F m^2 sigma1^2 = 0
  (E23g)  -(1/2) m D sigma1 + m (p_y - 2v) sigma1 + p_y (k + sigma1) - P1 w - D P1 = 0
  (E13g)  D k = (p_y - 2v) k + (P1 - 2 sigma2) v + sigma1 w - (1/2) D sigma2 + d_y P1
  (E12g)  d_y v = (2w + p_y) v - p_y w + m^2 F ( -P1 sigma1 + 2 k sigma1 + sigma1 sigma2 + (1/2) N(sigma1) )
  (E32g)  2 D v = 4 p_y v + (1 + 1/m) a - m F ( N(P1) - sigma2 P1 ) + m^2 F sigma1^2
  (G)     D v + v^2 - 3 p_y v - a (1 + 1/m) + p_y w / m = F [ m P1 (k - P1 + sigma2) + m^2 sigma1^2 / 4 ]   (= (E32g - E11g)/2,
          the Gauss equation K_h = det II of the flux torus, II(B,B) = -F sqrt(m) P1, II(B,X) = F m^(3/2) sigma1/2, II(X,X) = F m^(3/2) (k - P1 + sigma2), X = d_y)
"""
from lp import *
import pickle
RicF, dep, expo = pickle.load(open("frameA.pkl", "rb"))
DEPENDS.clear(); EXPOF.clear(); DEPENDS.update(dep); EXPOF.update(expo)
P, R = J("P"), J("R"); F = P * P; m = R * R
c, p, r = J("c"), J("p"), J("r")
def Dop(e): return D(e, 1) + F * D(e, 0)
def Nop(e): return D(e, 2) + c * D(e, 1)
py, pz, pyy = D(p, 1), D(p, 2), D(D(p, 1), 1)
v, w, k = Dop(r), D(r, 1), Nop(r)
P1 = Nop(p); s1 = Dop(c) + 2 * P1; s2 = D(c, 1) + 2 * P1
a = pyy - 2 * py * py
half = Fraction(1, 2)
E11g = (a - 2 * py * w) * m**-1 + a + 2 * py * v - 2 * v * v + F * m * (Nop(P1) + (D(c, 1) + 2 * k) * P1) - half * F * m * m * s1 * s1
E23g = -half * m * Dop(s1) + m * (py - 2 * v) * s1 + py * (k + s1) - P1 * w - Dop(P1)
E13g = Dop(k) - ((py - 2 * v) * k + (P1 - 2 * s2) * v + s1 * w - half * Dop(s2) + D(P1, 1))
ok11 = (E11g == RicF[0][0] * P * P)
ok23 = (E23g == RicF[1][2] * P)
ok13 = (E13g == RicF[0][2] * (-1) * P * R**-1)
print("general E11, E23, E13 hand forms agree with frame Ricci:", ok11, ok23, ok13)
assert ok11 and ok23 and ok13
E12g = -D(v, 1) + (2 * w + py) * v - py * w + m * m * F * (-P1 * s1 + 2 * k * s1 + s1 * s2 + half * Nop(s1))
E32g = 2 * Dop(v) - 4 * py * v - (1 + m**-1) * a + m * F * (Nop(P1) - s2 * P1) - m * m * F * s1 * s1
ok12 = (E12g == RicF[0][1] * R * P * P)
ok32 = (E32g == (RicF[2][2] - RicF[1][1]) * P * P)
Gauss = Dop(v) + v * v - 3 * py * v - a * (1 + m**-1) + py * w * m**-1 - F * (m * P1 * (k - P1 + s2) + Fraction(1, 4) * m * m * s1 * s1)
okG = (Gauss == (E32g - E11g) * half) and (Gauss == (RicF[2][2] - RicF[1][1] - RicF[0][0]) * P * P * half)
print("general E12, E32 hand forms and the Gauss combination agree with frame Ricci:", ok12, ok32, okG)
assert ok12 and ok32 and okG
# Section 4.3: Codazzi contracted with u and with B (divergence identities on a flux torus; D and d_y are
# divergence-free for dx dy and the area density is sqrt(m)).  Identically:
#   D[(m/F)(P1 - k - s2 - m s1/2)] + d_y[(m/F)(s1/2 - P1)] - (1/2) d_x(m) P1  =  -(m/F) (E13g - E23g)
#   D[m (P1 - k - s2)] + d_y[m s1/2] - m [P1 v - p_y (k + s2 - s1)]            =  -m E13g
mx = D(m, 0)
Tu = Dop(m * F**-1 * (P1 - k - s2 - half * m * s1)) + D(m * F**-1 * (half * s1 - P1), 1) - half * mx * P1
TB = Dop(m * (P1 - k - s2)) + D(half * m * s1, 1) - m * (P1 * v - py * (k + s2 - s1))
okC = (Tu == -(m * F**-1) * (E13g - E23g)) and (TB == -m * E13g)
print("Codazzi contracted with u and with B: divergence identities hold modulo E13g, E23g:", okC)
assert okC
# Section 4.2, last remark: the Codazzi pair in the inverse lapse-squared.  With {p,m} = p_y m_z - p_z m_y:
#   (E13m)  D(N m) = p_y N(m) + (P1 - 2 s2) D m + s1 m_y - m D s2 + 2 m d_y P1          (linear in m for given c)
#   (E23m)  D(m^2 s1) = {p,m} - 2 m D P1 + 2 p_y s1 m (m + 1)
#   and  p_y k - P1 w = p_y r_z - p_z r_y  (the shift drops out),   N(m) + m c_y = Laplacian(psi) = (m c)_y + m_z.
E13m = Dop(Nop(m)) - (py * Nop(m) + (P1 - 2 * s2) * Dop(m) + s1 * D(m, 1) - m * Dop(s2) + 2 * m * D(P1, 1))
E23m = Dop(m * m * s1) - ((py * D(m, 2) - pz * D(m, 1)) - 2 * m * Dop(P1) + 2 * py * s1 * m * (m + 1))
okm = (E13m == 2 * m * E13g) and (E23m == -2 * m * E23g)
okm = okm and (py * k - P1 * w == py * D(r, 2) - pz * D(r, 1)) and (Nop(m) + m * D(c, 1) == D(m * c, 1) + D(m, 2))
print("Codazzi pair in the forms (E13m), (E23m):", okm)
assert okm
