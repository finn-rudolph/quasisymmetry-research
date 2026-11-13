"""Branch B, C*b_t != 0, one surface.  From branchB_rel.pkl: e_tt, gauss -> R1 (first order), U_tt = F2;
e_st -> U_st = F3; cod_b -> R2.  Structure at random rational profile jets (exploration)."""
import sympy as sp, pickle, time, random
t0 = time.time(); random.seed(11)
d = pickle.load(open('swarm/C6/branchB_rel.pkl', 'rb'))
U, Us, Ut, Ust, Utt = sp.symbols('U_00 U_10 U_01 U_11 U_02')
def lin(e, v):
    p = sp.Poly(e, v); assert p.degree() == 1
    return p.all_coeffs()
a1, a0 = lin(d['e_tt'], Utt); g1, g0 = lin(d['gauss'], Utt)
print('coef of U_tt in e_tt:', sp.factor(a1)); print('coef of U_tt in gauss:', sp.factor(g1))
s1, s0 = lin(d['e_st'], Ust)
print('coef of U_st in e_st:', sp.factor(s1))
cb = sp.Poly(d['cod_b'], Ust, Utt)
print('cod_b coef U_st:', sp.factor(cb.coeff_monomial((1, 0))), '| coef U_tt:', sp.factor(cb.coeff_monomial((0, 1))))
allsyms = set().union(*[d[k].free_symbols for k in d]) - {U, Us, Ut, Ust, Utt}
val = {x: sp.Rational(random.randint(1, 9), random.randint(1, 5)) * random.choice([1, -1]) for x in allsyms}
val[sp.Symbol('b_0')] = sp.Rational(7, 2)
N = lambda e: sp.expand(e.subs(val))
R1 = sp.factor(N(a1) * N(g0) - N(g1) * N(a0))
print('R1 (numeric profile) factors:', [(sp.Poly(f, U, Us, Ut).degree_list() if f.free_symbols else f, k) for f, k in sp.factor_list(R1)[1]])
R2 = sp.factor(N(cb.coeff_monomial((1, 0))) * (-N(s0)) * N(a1) + N(cb.coeff_monomial((0, 1))) * (-N(a0)) * N(s1) + N(cb.coeff_monomial((0, 0))) * N(s1) * N(a1))
print('R2 (numeric profile) factors:', [(sp.Poly(f, U, Us, Ut).degree_list() if f.free_symbols else f, k) for f, k in sp.factor_list(R2)[1]])
big = lambda e: max(sp.factor_list(e)[1], key=lambda fk: len(sp.expand(fk[0]).args))[0]
r1, r2 = big(R1), big(R2)
for nm, r in (('R1', r1), ('R2', r2)):
    p = sp.Poly(r, Us, Ut)
    print(nm, 'monomials (Us^i Ut^j : degree in U):', {m: sp.degree(c, U) for m, c in p.terms()})
