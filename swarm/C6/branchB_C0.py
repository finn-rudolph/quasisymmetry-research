"""Branch B with C = 0 (J.B = 0 and shift s-independent).  One surface, unknown U(s,t), profiles a,b,c,a1,c1 (t), P, P1.
(i)  Cod_a:  n U_s = 2 (a U^2)_t ;  l from Gauss ;  (ii) E_tt -> U_tt = F2(U,U_t) ;
E_st -> first-order relation R(U,U_t)=0 ; Cod_b -> R'(U,U_t)=0."""
import sympy as sp, pickle, time
from jets2 import Dt, Ds
from branchB_rel import jet, S, Uf, lf
from branchB_surface import C, C1, C2, P, P1
t0 = time.time()
z = {C: 0, C1: 0, C2: 0}
U, Us, Ut, Uss, Ust, Utt, Uttt = sp.symbols('U_00 U_10 U_01 U_20 U_11 U_02 U_03')
l0, lt, ls = sp.symbols('l_00 l_01 l_10')
E = {k: sp.numer(sp.together(jet(S[k].subs(z).doit()))) for k in ['gauss', 'cod_a', 'cod_b', 'e_tt', 'e_st']}
F1 = sp.factor(sp.solve(E['cod_a'], Us)[0]); print('U_s =', F1)
lsol = sp.together(sp.solve(E['gauss'], l0)[0])
ett = sp.numer(sp.together(E['e_tt'].subs(l0, lsol)))
F2 = sp.together(sp.solve(ett, Utt)[0]); F2 = F2.subs(Us, F1); F2 = sp.together(F2)
print('U_tt: has U_s?', F2.has(Us), ' terms', len(sp.expand(sp.numer(F2)).args), 'denom', sp.factor(sp.denom(F2)))
red = lambda e: sp.together(e.subs(Ust, Dt(F1)).subs(Us, F1).subs(Uttt, Dt(F2)).subs(Utt, F2))
lred = red(lsol)
R = sp.factor(sp.numer(red(E['e_st'].subs(l0, lsol))))
print('R: ', 'deg U_t', sp.degree(R, Ut), 'deg U', sp.degree(R, U), 'terms', len(sp.expand(R).args), round(time.time() - t0, 1))
lt_e = red(Dt(lsol)); ls_e = red(Ds(lsol).subs(sp.Symbol('U_12'), Dt(Dt(F1))))
Rp = sp.factor(sp.numer(red(E['cod_b'].subs({lt: lt_e, ls: ls_e}).subs(l0, lsol))))
print("R': ", 'deg U_t', sp.degree(Rp, Ut), 'deg U', sp.degree(Rp, U), 'terms', len(sp.expand(Rp).args), round(time.time() - t0, 1))
pickle.dump({'F1': F1, 'F2': F2, 'R': R, 'Rp': Rp}, open('swarm/C6/branchB_C0.pkl', 'wb'))
for nm, e in (('R', R), ("R'", Rp)):
    fl = sp.factor_list(e)
    print(nm, 'factors:', [(len(sp.expand(f).args), sp.degree(f, Ut), sp.degree(f, U), k) for f, k in fl[1]])
