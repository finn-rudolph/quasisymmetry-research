"""Referee check of X59's constant-speed case (own route: p = q e^{i theta}, T = tan(theta/2)).

Re Phat on the orbit is A(Y) + X B(Y) with X = q cos theta, Y = q sin theta. The lane uses A (the mean over the two
points with the same Y). Here A is obtained from the T-parametrisation: X -> -X is T -> 1/T, and the even part is
expanded in powers of Y by matching coefficients in T. Then the two coefficients quoted by the lane are compared,
and, separately, the full system A = B = 0 is examined.
"""
import sys
import time

import sympy as sp

sys.path.insert(0, str(__import__("pathlib").Path(__file__).parent))
from common import P, Q, aF, aFFF, aG, conj_pq, dFG, dGG, load_phat, m, u  # noqa: E402

t0 = time.time()
phat = load_phat()
re_phat = sp.expand((phat + conj_pq(phat)) / 2)

T = sp.symbols("T", real=True)
q, beta, cc, m0 = sp.symbols("q beta cc m0", real=True)
Xc = q * (1 - T**2) / (1 + T**2)
Yc = q * 2 * T / (1 + T**2)
uc = (cc - Yc) / beta
mc = m0 - Xc / beta


def Dc(f):
    return sp.together(f.diff(T) * (1 + T**2) * (cc - Yc))


pjc = [Xc + sp.I * Yc]
for _ in range(4):
    pjc.append(sp.together(Dc(pjc[-1])))
qjc = [sp.together(f.subs(sp.I, -sp.I)) for f in pjc]
subc = {**{P[j]: pjc[j] for j in range(5)}, **{Q[j]: qjc[j] for j in range(5)}, u: uc, m: mc}
dGGv = beta**2 * (2 * cc**2 + q**2 / 4) / cc
consts = {aG: 0, aF: -beta / 2, dGG: dGGv, dFG: -m0 * dGGv}
f = sp.together(re_phat.xreplace(consts).xreplace(subc))
fe = sp.together((f + f.subs(T, 1 / T)) / 2)
Kmax = 10
g = sp.cancel(fe * (1 + T**2) ** Kmax)
gn, gd = sp.fraction(g)
assert sp.Poly(gd, T).degree() == 0, gd
gpoly = sp.Poly(sp.expand(gn / gd), T)
print("even part times (1+T^2)^10 is a polynomial in T of degree", gpoly.degree())
a = sp.symbols(f"a0:{Kmax + 1}")
model = sum(a[k] * (2 * q * T) ** k * (1 + T**2) ** (Kmax - k) for k in range(Kmax + 1))
eqs = sp.Poly(sp.expand(model) - gpoly.as_expr(), T).coeffs()
sol = sp.solve(eqs, a, dict=True)
assert len(sol) == 1
A = [sp.factor(sol[0][a[k]]) for k in range(Kmax + 1)]
deg = max(k for k in range(Kmax + 1) if A[k] != 0)
print("A(Y) has degree", deg, "in Y (lane: <= 4)")
Qs = q**2
lane4 = -192 * (cc * beta - 2 * cc**2 * Qs + Qs**2) / beta**2
print("[Y^4] A =", A[4])
print("   equals the lane's -192 (c beta - 2 c^2 Q + Q^2)/beta^2:", sp.simplify(A[4] - lane4) == 0)
bstar = Qs * (2 * cc**2 - Qs) / cc
A2 = sp.factor(sp.simplify(A[2].subs(beta, bstar)))
lane2 = 2 * (32 * cc**4 - 38 * cc**2 * Qs + 7 * Qs**2) / (Qs * (2 * cc**2 - Qs))
print("[Y^2] A at beta = Q(2c^2-Q)/c =", A2)
print("   equals the lane's 2(32c^4 - 38c^2 Q + 7Q^2)/(Q(2c^2 - Q)):", sp.simplify(A2 - lane2) == 0)
dlt = sp.symbols("delta", positive=True)
print("   numerator at c^2 = Q + delta:", sp.expand((32 * cc**4 - 38 * cc**2 * Qs + 7 * Qs**2).subs(cc**2, Qs + dlt)
                                                    .subs(cc**4, (Qs + dlt) ** 2)))
for k in range(deg + 1):
    print(f"   [Y^{k}] A = {A[k]}")
print(f"done in {time.time() - t0:.1f} s")
