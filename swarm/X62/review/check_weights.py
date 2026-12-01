"""Referee check (X62, ellipse theorem): the speed equation on a fixed hyperbolic shape, straight from Phat.

1. Jet weights in Phat (weight j+1 for p_j, q_j): at most 6 in the constant-free terms, at most 3 in every term with a
   constant.
2. On a shape with hyperbolic arclength l, unit tangent angle theta (Euclidean), geodesic curvature k(l):
       m_l = u cos(theta), u_l = u sin(theta), theta_l = k - cos(theta),
   a motion with signed speed v obeys l' = v and, by E' = V w (the first equation), v' = -w_l/2 + 2 V w / v,
   V = I + aF m + aG (m^2 + u^2)/2. Then p = i v e^{i theta}/2. Computing the jets p_j by this derivation and
   substituting them into Phat gives w Im Phat as a Laurent polynomial in v over the shape functions. X62 claims:
   its top coefficient is 2 (u k_ll)_l at degree 6 (= 8 times (u k_ll)_l / 4), and for constant k it is
   -2 k (u w_ll)_l at degree 4, for ALL seven constants.
"""
import sympy as sp

from phat import CONSTS, P, Q, load_phat, m, u

aF, aG, dFG, dGG, eta, aFF, aFFF = CONSTS
phat = load_phat()
poly = sp.Poly(phat, *P, *Q)
worst = {True: 0, False: 0}
for mon, coeff in poly.terms():
    weight = sum((j % 5 + 1) * e for j, e in enumerate(mon))
    has_const = any(coeff.has(cn) for cn in CONSTS)
    if has_const:
        # split the coefficient: a constant-free part may coexist with constant parts
        cf = sp.expand(coeff)
        free = cf.subs({cn: 0 for cn in CONSTS})
        if free != 0:
            worst[False] = max(worst[False], weight)
        worst[True] = max(worst[True], weight)
    else:
        worst[False] = max(worst[False], weight)
print("max jet weight: constant-free terms", worst[False], "; terms with constants", worst[True])
assert worst[False] == 6 and worst[True] == 3

v, s, co, uu, mm, I0 = sp.symbols("v s co uu mm I0", real=True)
K = sp.symbols("K0:6", real=True)     # k and its l-derivatives
w = 1 / uu
V = I0 + aF * mm + aG * (mm**2 + uu**2) / 2
w_l = -s / uu                        # d(1/u)/dl = -u_l/u^2 = -sin/u
dtheta = K[0] - co
field = {mm: v * uu * co, uu: v * uu * s, s: v * co * dtheta, co: -v * s * dtheta,
         v: -w_l / 2 + 2 * V * w / v}
field.update({K[i]: v * K[i + 1] for i in range(5)})


def D(f):
    return sp.expand(sum(sp.diff(f, var) * rhs for var, rhs in field.items()))


def reduce_trig(f):
    return sp.expand(sp.expand(f).subs(co**2, 1 - s**2).subs(co**3, co * (1 - s**2)))


def reduce_all(f):
    f = sp.expand(f)
    for _ in range(4):
        f = sp.expand(f.replace(lambda e: e.is_Pow and e.base == co and e.exp >= 2,
                                lambda e: co**(e.exp - 2) * (1 - s**2)))
    return f


pj = [sp.I * v * (co + sp.I * s) / 2]
for _ in range(4):
    pj.append(reduce_all(D(pj[-1])))
qj = [sp.expand(sp.conjugate(e)) for e in pj]
sub = {P[i]: pj[i] for i in range(5)}
sub.update({Q[i]: qj[i] for i in range(5)})
sub.update({u: uu, m: mm})
val = reduce_all(sp.expand(phat.xreplace(sub)))
im = reduce_all(sp.expand((val - sp.conjugate(val)) / (2 * sp.I)))
wim = sp.expand(im / uu)
lp = sp.Poly(sp.expand(wim * v**8), v)  # clear negative powers
deg = lp.degree() - 8
top = reduce_all(lp.coeff_monomial(v**(deg + 8)))
print("v-degree of w Im Phat on a shape:", deg)
u_l = uu * s
target6 = 2 * (u_l * K[2] + uu * K[3])
print("degree-6 coefficient minus 2 (u k_ll)_l:", sp.simplify(reduce_all(top - target6)))
assert deg == 6 and sp.simplify(reduce_all(top - target6)) == 0
# constant k: K1 = K2 = ... = 0
wim_c = reduce_all(wim.subs({K[i]: 0 for i in range(1, 6)}))
lp_c = sp.Poly(sp.expand(wim_c * v**8), v)
deg_c = lp_c.degree() - 8
top_c = reduce_all(lp_c.coeff_monomial(v**(deg_c + 8)))
# (u w_ll)_l along the shape, with D_l = d/dl on shape functions (theta_l = k - cos)
fl = {mm: uu * co, uu: uu * s, s: co * (K[0] - co), co: -s * (K[0] - co)}


def Dl(f):
    return sp.expand(sum(sp.diff(f, var) * rhs for var, rhs in fl.items()))


w_ll = Dl(Dl(w))
target4 = reduce_all(-2 * K[0] * Dl(uu * w_ll))
print("constant k: v-degree", deg_c, "; degree-4 coefficient minus -2k(u w_ll)_l:",
      sp.simplify(reduce_all(top_c - target4)))
assert deg_c == 4 and sp.simplify(reduce_all(top_c - target4)) == 0
# the constants enter only below degree 4
for cn in CONSTS + (I0,):
    dc = sp.Poly(sp.expand(sp.diff(wim, cn) * v**8), v)
    assert dc.is_zero or dc.degree() - 8 <= 3, cn
print("every constant (and I) enters w Im Phat on a shape only in v-degrees <= 3")
