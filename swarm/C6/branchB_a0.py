"""Branch B, C b_t n != 0, sub-case a == 0 on an open set (alpha_t = 0, so N(a) = 0 too): T(U,U_t) from R1, R2
with a_j = a1_j = 0; Newton polygon at U = infinity and vertex coefficients; then weighted top forms on each branch."""
import sympy as sp, pickle
d = pickle.load(open('swarm/C6/branchB_rel.pkl', 'rb')); R1 = pickle.load(open('swarm/C6/branchB_R1.pkl', 'rb'))
U, Us, Ut, Ust, Utt = V = sp.symbols('U_00 U_10 U_01 U_11 U_02')
z = {sp.Symbol('a_%d' % j): 0 for j in range(6)}; z.update({sp.Symbol('a1_%d' % j): 0 for j in range(6)})
E = {k: sp.expand(d[k].subs(z)) for k in ('e_tt', 'e_st', 'cod_b')}; r1 = sp.expand(R1.subs(z))
lin = lambda e, v: sp.Poly(e, v).all_coeffs()
a1, a0 = lin(E['e_tt'], Utt); s1, s0 = lin(E['e_st'], Ust)
cb = sp.Poly(E['cod_b'], Ust, Utt)
R2 = sp.expand(cb.coeff_monomial((1, 0)) * (-s0) + cb.coeff_monomial((0, 1)) * (-a0) + cb.coeff_monomial((0, 0)) * a1)
A1, A0 = lin(r1, Us); B1, B0 = lin(R2, Us)
T = sp.Poly(sp.expand(B0 * A1 - B1 * A0), Ut)
print('T (a=0): terms', len(T.as_expr().args))
n, c, cp = sp.symbols('n c cp'); b0, c0, C, P = sp.symbols('b_0 c_0 C P')
for (k,), co in T.terms():
    pc = sp.Poly(co, U); print('  U_t^%d: top U-degree %d, coefficient' % (k, pc.degree()), sp.factor(pc.LC().subs(P, n - b0 * c0)))
def topform(e, wts):
    p = sp.Poly(e, *V); best = max(sum(w * m for w, m in zip(wts, mon)) for mon in p.monoms())
    return best, sum(co * sp.prod([v**m for v, m in zip(V, mon)]) for mon, co in p.terms() if sum(w * m for w, m in zip(wts, mon)) == best)
import sys
for arg in sys.argv[1:]:
    p, q = [sp.Rational(x) for x in arg.split(',')]          # U_t ~ c U^p, U_s ~ cp U^q
    wts = (2, 2 * q, 2 * p, 2 * (p + q - 1), 2 * (2 * p - 1)); sub = {U: 1, Ut: c, Us: cp, Ust: p * c * cp, Utt: p * c**2}
    w1, f1 = topform(r1, wts); f1 = sp.factor(f1.subs(sub).subs(P, n - b0 * c0)); print('p,q =', p, q, ' R1 top form:', f1)
    cpv = sp.solve(f1, cp)
    for nm in ('e_st', 'e_tt', 'cod_b'):
        wt, f = topform(E[nm], wts); f = f.subs(sub).subs(P, n - b0 * c0)
        print('   %s top form:' % nm, [sp.factor(f.subs(cp, v)) for v in cpv] if cpv else sp.factor(f))
