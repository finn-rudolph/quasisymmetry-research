import sympy as sp, pickle
d = pickle.load(open('ord5.pkl', 'rb'))
Rn = sp.sympify(d['Rn'])
syms = {str(s): s for s in Rn.free_symbols}
A1, A2, C1, C2, P1, P2 = [syms[k] for k in ('A1', 'A2', 'C1', 'C2', 'P1', 'P2')]
f0, f1, f2, f3 = [syms[k] for k in ('f', 'f_1', 'f_2', 'f_3')]
Rn = sp.expand(Rn)
print('degree in A2, C2, P2:', sp.degree(Rn, A2), sp.degree(Rn, C2), sp.degree(Rn, P2))
for c in (A2, C2, P2):
    print(str(c), 'coefficient:', sp.factor(Rn.coeff(c, 1)))
R0 = sp.expand(Rn.subs({A2: 0, C2: 0, P2: 0}))
print('R0: terms', len(sp.Add.make_args(R0)), 'degrees in A1, C1, P1:', sp.degree(R0, A1), sp.degree(R0, C1), sp.degree(R0, P1))
print('R0 at A1=C1=P1=0:', sp.factor(R0.subs({A1: 0, C1: 0, P1: 0})))
