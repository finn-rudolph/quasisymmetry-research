"""Branch B, C b_t a n != 0: branches at U = infinity of a hypothetical solution curve Gamma (fixed psi,t).
Ansatz U_t = c U^p, U_s = c' U^(p+1) (leading terms), contact conditions U_st = p c c' U^(2p),
U_tt = p c^2 U^(2p-1) (leading).  Leading coefficient in U of R1, e_st, e_tt (l eliminated by Cod_a)."""
import sympy as sp, pickle
d = pickle.load(open('swarm/C6/branchB_rel.pkl', 'rb')); R1 = pickle.load(open('swarm/C6/branchB_R1.pkl', 'rb'))
U, Us, Ut, Ust, Utt = sp.symbols('U_00 U_10 U_01 U_11 U_02')
c, cp, n = sp.symbols('c cp n'); a0, b0, b1, c0, C, P = sp.symbols('a_0 b_0 b_1 c_0 C P')
def lead(e, p):
    e = sp.expand(e.subs({Ut: c * U**p, Us: cp * U**(p + 1), Ust: p * c * cp * U**(2 * p), Utt: p * c**2 * U**(2 * p - 1)}))
    pl = sp.Poly(e, U); return pl.degree(), sp.factor(pl.LC().subs(P, n - C * a0 - b0 * c0))
for p, cval in ((2, None), (3, -a0 * b0**2 * n / (C * b1))):
    print('--- branch p =', p)
    dg, L1 = lead(R1, p); print(' R1  : U^%d *' % dg, L1)
    cpv = sp.solve(L1, cp)[0]; print('   => cp =', sp.factor(cpv))
    for nm in ('e_st', 'e_tt', 'gauss', 'cod_b'):
        dg, L = lead(d[nm], p)
        L = sp.factor(L.subs(cp, cpv))
        msg = ''
        if cval is not None: msg = '   at c = c*: ' + str(sp.factor(L.subs(c, cval)))
        else: msg = '   at c^2 = -3 a^2 b: ' + str(sp.factor(sp.rem(sp.Poly(sp.numer(sp.together(L)), c), sp.Poly(c**2 + 3 * a0**2 * b0, c)).as_expr()))
        print(' %s: U^%d *' % (nm, dg), L, msg)
