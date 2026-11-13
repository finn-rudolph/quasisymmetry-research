"""Branch B, C*b_t != 0, one surface.  From branchB_rel.pkl: e_tt, gauss -> R1 (first order), U_tt = F2;
e_st -> U_st = F3; cod_b -> R2.  Print structure."""
import sympy as sp, pickle, time
t0 = time.time()
d = pickle.load(open('swarm/C6/branchB_rel.pkl', 'rb'))
U, Us, Ut, Ust, Utt = sp.symbols('U_00 U_10 U_01 U_11 U_02')
def lin(e, v):
    p = sp.Poly(e, v); assert p.degree() == 1
    return p.all_coeffs()
a1, a0 = lin(d['e_tt'], Utt); g1, g0 = lin(d['gauss'], Utt)
print('coef of U_tt in e_tt:', sp.factor(a1)); print('coef of U_tt in gauss:', sp.factor(g1))
R1 = sp.factor(sp.expand(a1 * g0 - g1 * a0))
fl = sp.factor_list(R1)
print('R1 factors (terms, degUs, degUt, degU, mult):', [(len(sp.expand(f).args), sp.degree(f, Us), sp.degree(f, Ut), sp.degree(f, U), k) for f, k in fl[1]], round(time.time() - t0, 1), flush=True)
s1, s0 = lin(d['e_st'], Ust)
print('coef of U_st in e_st:', sp.factor(s1))
cb = sp.Poly(d['cod_b'], Ust, Utt)
R2 = sp.expand(cb.coeff_monomial((1, 0)) * (-s0) * a1 + cb.coeff_monomial((0, 1)) * (-a0) * s1 + cb.coeff_monomial((0, 0)) * s1 * a1)
R2 = sp.factor(R2); fl2 = sp.factor_list(R2)
print('R2 factors:', [(len(sp.expand(f).args), sp.degree(f, Us), sp.degree(f, Ut), sp.degree(f, U), k) for f, k in fl2[1]], round(time.time() - t0, 1), flush=True)
big = lambda fl: max(fl[1], key=lambda fk: len(sp.expand(fk[0]).args))[0]
pickle.dump({'R1': big(fl), 'R2': big(fl2), 'Utt': sp.together(-a0 / a1), 'Ust': sp.together(-s0 / s1)}, open('swarm/C6/branchB_gen.pkl', 'wb'))
