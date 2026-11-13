"""Branch B general C: symbolic R1 = (b*gauss - e_tt)/Delta^k, coefficients by (U_s,U_t) monomial."""
import sympy as sp, pickle
d = pickle.load(open('swarm/C6/branchB_rel.pkl', 'rb'))
U, Us, Ut, Ust, Utt = sp.symbols('U_00 U_10 U_01 U_11 U_02')
b0, C = sp.symbols('b_0 C'); Dl = U * b0 - C**2
R1 = sp.expand(b0 * d['gauss'] - d['e_tt']); assert not R1.has(Utt)
q, r = sp.div(sp.Poly(R1, U), sp.Poly(Dl**2, U)); 
k = 0
while True:
    q, r = sp.div(sp.Poly(R1, U), sp.Poly(Dl, U))
    if r.as_expr() != 0: break
    R1 = sp.expand(q.as_expr()); k += 1
print('R1 = Delta^%d * [%d terms]' % (k, len(R1.args)))
p = sp.Poly(R1, Us, Ut)
for mon, co in p.terms():
    pc = sp.Poly(co, U)
    print(' Us^%d Ut^%d:' % mon)
    for (e,), cc in pc.terms():
        print('      U^%d :' % e, sp.factor(cc))
pickle.dump(R1, open('swarm/C6/branchB_R1.pkl', 'wb'))
