import sympy as sp, pickle
r = pickle.load(open('swarm/C6/branchB_Tsym.pkl', 'rb'))
a0, b0, b1, c0, C, P = sp.symbols('a_0 b_0 b_1 c_0 C P'); n = sp.Symbol('n')
f = lambda e: sp.factor(e)
E = {}
for nm in ('T', 'T4'):
    for k in (3, 2, 0):
        E[nm, k] = f(r[nm][k][1]); print(nm, 'U_t^%d U^%d :' % (k, r[nm][k][0]), E[nm, k])
for nm in ('T', 'T4'):
    print(nm, ' pair branch  U_t^2/U^4 = -c0/c2 =', f(-E[nm, 0] / E[nm, 2]), '   large branch U_t/U^3 = -c2/c3 =', f(-E[nm, 2] / E[nm, 3]))
print('difference of pair-branch gamma (T - T4):', f(-E['T', 0] / E['T', 2] + E['T4', 0] / E['T4', 2]))
print('difference of large-branch c   (T - T4):', f(-E['T', 2] / E['T', 3] + E['T4', 2] / E['T4', 3]))
