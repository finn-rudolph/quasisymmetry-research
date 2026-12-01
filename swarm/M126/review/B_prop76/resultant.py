"""The eps-free combination (row4 + row6, on the kernel vector, on the exceptional set) found by exc.py:
   S = -4 i beta (m^2+1) T / m^2,  T = 124416 b^4 + 576 b^2 m^4 - 1296 b^2 m^2 + 3 m^6 + 16 m^4,  m = i n.
Does T vanish at a root t = beta^2 of q_n for an integer n (|n| >= 2)?"""
import time
import sympy as sp
from flint import fmpz_poly

t0 = time.time()
n, t = sp.symbols('n t')
m2 = -n**2
T = sp.expand(124416 * t**2 + 576 * t * m2**2 - 1296 * t * m2 + 3 * m2**3 + 16 * m2**2)
qn = 62208 * t**2 / n**2 - 288 * (n**2 - 4) * t + 2 * n**4
Q = sp.expand(n**2 * qn)  # polynomial
print('T(t, n) =', T)
# 1. direct resultant of the two quadratics in t
Res = sp.factor(sp.resultant(Q, T, t))
print('Res_t(n^2 q_n, T) =', Res)
# 2. lane's route: T mod q_n = A + B t, resultant 62208 A^2/n^2 + 288 (n^2-4) A B + 2 n^4 B^2
r = sp.Poly(T, t).rem(sp.Poly(qn, t, domain=sp.QQ.frac_field(n)))
B = sp.factor(r.coeff_monomial(t))
A = sp.factor(r.coeff_monomial(1))
print('T mod q_n: A =', A, ', B =', B)
LR = sp.factor(sp.expand(62208 * A**2 / n**2 + 288 * (n**2 - 4) * A * B + 2 * n**4 * B**2))
print("lane's resultant form with my A, B:", LR)
num = sp.Poly(sp.numer(sp.together(LR)), n)
print('numerator degree in n:', num.degree())
# strip the factor n^k and take the core polynomial
core = sp.Poly(sp.factor_list(num.as_expr())[1][-1][0], n) if False else None
fl = sp.factor_list(num.as_expr())
print('factor list:', fl)
for fac, mult in fl[1]:
    p = sp.Poly(fac, n)
    rr = [r for r in sp.Poly(fac, n).real_roots()]
    print(f'  factor of degree {p.degree()}: real roots {[sp.N(x, 12) for x in rr]}; integer roots {[x for x in rr if x.is_integer]}')
    if p.degree() > 1:
        cs = p.all_coeffs()
        cb = 1 + max(abs(c) for c in cs[1:]) / abs(cs[0])
        print(f'    Cauchy bound 1 + max|a_i/a_lead| = {sp.N(cb, 8)}')
# exact evaluation at integers too (redundant with factorisation)
P12 = [fac for fac, _ in fl[1] if sp.Poly(fac, n).degree() >= 2]
zeros = [k for k in range(-1000, 1001) if k != 0 and any(sp.Poly(fac, n).eval(k) == 0 for fac in P12)]
print('integers |n| <= 1000 where a non-monomial factor vanishes:', zeros)
# numeric look at T on the roots of q_n
for nv in [2, 3, 4, 5, 6, 7, 8, 10, 20, 50, 100, 428, 1000]:
    rts = sp.Poly(Q.subs(n, nv), t).nroots(n=30)
    print(f'n={nv}: T at roots of q_n:', [sp.N(T.subs({n: nv, t: rt}), 8) for rt in rts])
print(f'time {time.time() - t0:.1f}s')
