"""Checks for Theorem C (constant-angle hypotheses), Section 3.5 of result.md.  Needs angleC_sym_2.pkl
(python3 angleC_sym.py 2), the relations Z_a, Z_b for  c = c0(y,z) + t(y,z) e^{-p}/m  with all planar jets symbolic.
 (1) the shell chart: the metric dx^2/F + (m/F)(dx - F dy + F c dz)^2 + dz^2/m has the inverse stated in the brief;
 (2) Delta, the degrees in m of the coefficients of v^i, and the coefficients on the upper edges of the Newton
     polygons in closed form (P = p_z + c0 p_y, S = c0_y + 2P, T = 1 + t^2, E = e^{-p});
 (3) the edge polynomials q_a, q_b in mu = E*lambda/S are coprime for t != 0:  t q_b - (2 T t mu + 5t^2+3) q_a = 12 T mu.
"""
import pickle
from fractions import Fraction as Fr
from lp import *
from angleC import p_, c_, t_, V

# (1) metric of the shell chart
Fv, mm, cc = V("F"), V("m"), V("c")
th = [LP.const(1), -Fv, Fv * cc]
e1 = [LP.const(1), LP(), LP()]; e3 = [LP(), LP(), LP.const(1)]
g = [[e1[i] * e1[j] * Fv**-1 + mm * Fv**-1 * th[i] * th[j] + e3[i] * e3[j] * mm**-1 for j in range(3)] for i in range(3)]
ginv = [[Fv, LP.const(1), LP()], [LP.const(1), (1 + mm) * Fv**-1 * mm**-1 + cc * cc * mm, cc * mm], [LP(), cc * mm, mm]]
ok1 = all(sum((g[i][l] * ginv[l][j] for l in range(3)), LP()) == LP.const(1 if i == j else 0) for i in range(3) for j in range(3))
print("(1) shell chart: g * g^{-1} = 1 with g^{-1} = [[F,1,0],[1,(1+m)/(F m)+c^2 m, c m],[0, c m, m]]:", ok1)
assert ok1

Za, ea, Zb, eb, Delta, Wn, Kn = pickle.load(open("angleC_sym_2.pkl", "rb"))
m, v, E = V("m"), V("v"), V("E")
t = t_(0, 0); T = 1 + t * t
py, pz = p_(1, 0), p_(0, 1)
P = pz + c_(0, 0) * py
S = c_(1, 0) + 2 * P
vv, mv = ("v", ()), ("m", ())
def split(pol):
    out = {}
    for mono, c in pol.d.items():
        d = dict(mono)
        key = (d.get(vv, 0), d.get(mv, 0))
        rest = tuple((x, e) for x, e in mono if x not in (vv, mv))
        out.setdefault(key, LP()); out[key] = out[key] + LP({rest: c})
    return out
# (2)
ok2 = (Delta == 2 * T * (E**-2 * m * m * P * P - T * py * py)) and ea == 2 and eb == 2
Zac = Za * E**5 * m; Zbc = Zb * E**6
ca, cb = split(Zac), split(Zbc)
assert all(j >= 0 for (i, j) in list(ca) + list(cb))
top = lambda cs: [max(j for (i, j) in cs if i == k) for k in (3, 2, 1, 0)]
ok2 &= (max(i for i, j in ca) == 3 and max(i for i, j in cb) == 3 and top(ca) == [3, 5, 6, 7] and top(cb) == [4, 5, 6, 7])
ok2 &= ca[(3, 3)] == -16 * py * t * P**2 * T**3 * E**4
ok2 &= ca[(2, 5)] == -16 * S * t * E**2 * T**2 * P**3
ok2 &= ca[(1, 6)] == 16 * E * S**2 * T**2 * P**3
ok2 &= ca[(0, 7)] == -4 * t * T * P**3 * S**3
ok2 &= cb[(3, 4)] == 16 * t * E**3 * P**3 * T**3
ok2 &= cb[(2, 5)] == 8 * S * (3 * t * t + 1) * E**2 * T**2 * P**3
ok2 &= cb[(1, 6)] == -36 * E * t * S**2 * T**2 * P**3
ok2 &= cb[(0, 7)] == 2 * T * (5 * t * t + 3) * P**3 * S**3
print("(2) Delta = 2T(F m^2 P^2 - T p_y^2); deg_m of the coefficients of v^3..v^0: E^5 m Z_a [3,5,6,7], E^6 Z_b [4,5,6,7];")
print("    upper-edge coefficients in closed form (Z_a: v^3m^3, v^2m^5, v m^6, m^7; Z_b: v^3m^4, v^2m^5, v m^6, m^7):", ok2)
assert ok2
# (3) edge polynomials in mu (lambda = mu S/E):  E^5 m Z_a ~ -4 T P^3 S^3 q_a m^7,  E^6 Z_b ~ 2 T P^3 S^3 q_b m^7
mu = V("mu")
qa = 4 * t * T * mu**2 - 4 * T * mu + t
qb = 8 * t * T**2 * mu**3 + 4 * (3 * t * t + 1) * T * mu**2 - 18 * t * T * mu + (5 * t * t + 3)
lam = mu * S * E**-1
ok3 = (ca[(2, 5)] * lam**2 + ca[(1, 6)] * lam + ca[(0, 7)] == -4 * T * P**3 * S**3 * qa)
ok3 &= (cb[(3, 4)] * lam**3 + cb[(2, 5)] * lam**2 + cb[(1, 6)] * lam + cb[(0, 7)] == 2 * T * P**3 * S**3 * qb)
ok3 &= (t * qb - (2 * T * t * mu + 5 * t * t + 3) * qa == 12 * T * mu)
print("(3) edge polynomials q_a = 4tT mu^2 - 4T mu + t, q_b = 8tT^2 mu^3 + 4(3t^2+1)T mu^2 - 18tT mu + 5t^2+3;")
print("    t q_b - (2Tt mu + 5t^2 + 3) q_a = 12 T mu :", ok3)
assert ok3
# (4) the branch P = 0 (N_t(F) = 0):  c0 = -p_z/p_y,  S = J/p_y^2 with J = p_z p_yy - p_y p_yz
from angleC import dpl
base = -pz * py**-1
def rule(i, j):
    r = base
    for _ in range(i): r = dpl(r, 0)
    for _ in range(j): r = dpl(r, 1)
    return r
def reduceP(pol):
    bad = [vr for vr in pol.vars() if vr[0] == "c0"]
    return pol.subs({vr: rule(*vr[1]) for vr in bad}) if bad else pol
Jq = pz * p_(2, 0) - py * p_(1, 1)
ok4 = (reduceP(P).iszero()) and (reduceP(S) == Jq * py**-2) and (reduceP(Delta) == -2 * T * T * py * py)
ra, rb = split(clear_neg(reduceP(Za))[0]), split(clear_neg(reduceP(Zb))[0])
ok4 &= (top(ra) == [1, 2, 3, 4] and top(rb) == [1, 2, 3, 4])
ok4 &= ra[(3, 1)] == -16 * t * E**3 * T**4 * py**6 and ra[(2, 2)] == 36 * Jq * E**2 * py**4 * T**4
ok4 &= ra[(1, 3)] == -24 * E * t * py**2 * Jq**2 * T**3 and ra[(0, 4)] == 5 * Jq**3 * T**3
ok4 &= rb[(3, 1)] == 16 * t * t * E**3 * T**4 * py**6 and rb[(2, 2)] == -60 * Jq * t * E**2 * py**4 * T**4
ok4 &= rb[(1, 3)] == 24 * E * (2 * t * t + 1) * py**2 * Jq**2 * T**3 and rb[(0, 4)] == -11 * t * Jq**3 * T**3
nu = V("nu")
qa1 = -16 * t * T * nu**3 + 36 * T * nu**2 - 24 * t * nu + 5
qb1 = 16 * t * t * T * nu**3 - 60 * t * T * nu**2 + 24 * (2 * t * t + 1) * nu - 11 * t
qa_nu = 4 * t * T * nu**2 - 4 * T * nu + t
lam1 = nu * Jq * E**-1 * py**-2
ok4 &= (ra[(3, 1)] * lam1**3 + ra[(2, 2)] * lam1**2 + ra[(1, 3)] * lam1 + ra[(0, 4)] == Jq**3 * T**3 * qa1)
ok4 &= (rb[(3, 1)] * lam1**3 + rb[(2, 2)] * lam1**2 + rb[(1, 3)] * lam1 + rb[(0, 4)] == Jq**3 * T**3 * qb1)
ok4 &= (t * qa1 + qb1 == -6 * qa_nu) and (t * qa1 + (4 * t * nu - 5) * qa_nu == 20 * nu)
print("(4) branch P = 0: S = J/p_y^2, Delta = -2 T^2 p_y^2; degrees [1,2,3,4] for both; edge polynomials")
print("    q_a' = -16tT nu^3 + 36T nu^2 - 24t nu + 5,  q_b' = 16t^2T nu^3 - 60tT nu^2 + 24(2t^2+1) nu - 11t;")
print("    t q_a' + q_b' = -6 q_a(nu),  t q_a' + (4t nu - 5) q_a(nu) = 20 nu :", ok4)
assert ok4
print("checks for Theorem C passed")
