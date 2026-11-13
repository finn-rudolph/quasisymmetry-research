"""Branch A elimination on a single surface. Jet symbols for the t-dependent profile functions.
beta_s = G(beta, beta_t; t) [Gauss], beta_tt = H [Codazzi 2], beta_st = K [Codazzi 1]."""
import sympy as sp, pickle
s, t = sp.symbols('s t')
C, D, P = sp.symbols('C D P')
eqs = pickle.load(open('swarm/C6/branchA_eqs.pkl', 'rb'))
U = sp.Function('U')(t); b = sp.Function('b')(t); U1 = sp.Function('U1')(t); b1 = sp.Function('b1')(t)
beta = sp.Function('beta')(s, t)
NJ = 7
Uj = sp.symbols('U0:%d' % NJ); bj = sp.symbols('b0:%d' % NJ); aj = sp.symbols('a0:%d' % NJ); cj = sp.symbols('c0:%d' % NJ)
B0, bs, bt, bst, btt = sp.symbols('beta beta_s beta_t beta_st beta_tt')
def jet(e):
    e = e.subs({sp.Derivative(beta, s, t): bst, sp.Derivative(beta, t, t): btt})
    e = e.subs({sp.Derivative(beta, s): bs, sp.Derivative(beta, t): bt}).subs(beta, B0)
    for f, js in ((U, Uj), (b, bj), (U1, aj), (b1, cj)):
        for k in range(4, 0, -1):
            e = e.subs(sp.Derivative(f, (t, k)), js[k])
        e = e.subs(f, js[0])
    return e
ga, c1, c2 = [sp.numer(sp.together(jet(eqs[k]))) for k in ('gauss', 'cod1', 'cod2')]
assert not any(e.has(sp.Derivative) or e.has(sp.Function) for e in (ga, c1, c2))
G = sp.factor(sp.solve(ga, bs)[0])
H = sp.factor(sp.solve(c2, btt)[0])
Kraw = sp.solve(c1, bst)[0]
print('G = beta_s =', G)
print('H = beta_tt =', H)
def Dt(e):   # total t-derivative on the jet space (beta_tt -> H)
    r = sp.diff(e, B0) * bt + sp.diff(e, bt) * H
    for js in (Uj, bj, aj, cj):
        for k in range(NJ - 1):
            r += sp.diff(e, js[k]) * js[k + 1]
    return r
DtG = Dt(G)
K = Kraw.subs(bs, G)
R1 = sp.factor(sp.together(DtG - K))
print('R1 = D_t G - K  -> numerator factors:')
num, den = sp.fraction(R1)
print('  ', sp.factor(num) if num != 0 else 0)
print('   den:', sp.factor(den))
pickle.dump({'G': G, 'H': H, 'DtG': DtG, 'R1': R1}, open('swarm/C6/branchA_elim.pkl', 'wb'))
