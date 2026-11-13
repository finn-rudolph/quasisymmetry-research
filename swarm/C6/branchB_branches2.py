"""Check of the weighted leading forms used in Lemma 3b, and the sub-case a == 0.
Weights p=2: (U,U_t,U_s,U_st,U_tt) = (1,2,3,4,3); p=3: (1,3,4,6,5)."""
import sympy as sp, pickle
d = pickle.load(open('swarm/C6/branchB_rel.pkl', 'rb')); R1 = pickle.load(open('swarm/C6/branchB_R1.pkl', 'rb'))
U, Us, Ut, Ust, Utt = V = sp.symbols('U_00 U_10 U_01 U_11 U_02')
c, cp, n = sp.symbols('c cp n'); a0, b0, b1, c0, C, P = sp.symbols('a_0 b_0 b_1 c_0 C P')
def topform(e, wts):
    p = sp.Poly(e, *V); best = max(sum(w * m for w, m in zip(wts, mon)) for mon in p.monoms())
    return best, sum(co * sp.prod([v**m for v, m in zip(V, mon)]) for mon, co in p.terms() if sum(w * m for w, m in zip(wts, mon)) == best)
for p, wts in ((2, (1, 3, 2, 4, 3)), (3, (1, 4, 3, 6, 5))):      # order of V: U, U_s, U_t, U_st, U_tt
    sub = {U: 1, Ut: c, Us: cp, Ust: p * c * cp, Utt: p * c**2}
    w1, f1 = topform(R1, wts); cpv = sp.solve(sp.factor(f1.subs(sub)), cp)[0]
    print('p=%d: R1 top weight %d, cp =' % (p, w1), sp.factor(cpv.subs(P, n - C * a0 - b0 * c0)))
    for nm in ('e_st', 'cod_b', 'e_tt'):
        wt, f = topform(d[nm], wts)
        print('   %s: top weight %d, top form on the branch =' % (nm, wt), sp.factor(f.subs(sub).subs(cp, cpv).subs(P, n - C * a0 - b0 * c0)))
# sub-case a == 0 (alpha_t = 0 on an open set): a_j = 0, a1_j = 0
z = {sp.Symbol('a_%d' % j): 0 for j in range(6)}; z.update({sp.Symbol('a1_%d' % j): 0 for j in range(6)})
r1 = sp.expand(R1.subs(z))
print('a=0: R1 coefficients:', {m: sp.factor(co) if len(str(co)) < 300 else '(%d terms)' % len(sp.Add.make_args(co)) for m, co in sp.Poly(r1, Us, Ut).terms()})
