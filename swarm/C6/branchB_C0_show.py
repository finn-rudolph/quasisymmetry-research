import sympy as sp, pickle
d = pickle.load(open('swarm/C6/branchB_C0.pkl', 'rb'))
U, Ut = sp.symbols('U_00 U_01')
print('F2 = U_tt =', sp.collect(sp.expand(d['F2']), [U, Ut]))
for nm in ('R', 'Rp'):
    e = [f for f, k in sp.factor_list(d[nm])[1] if f.has(Ut)][0]
    p = sp.Poly(e, Ut, U)
    print(nm, ':')
    for mon, co in p.terms():
        print('   Ut^%d U^%d :' % mon, sp.factor(co))
