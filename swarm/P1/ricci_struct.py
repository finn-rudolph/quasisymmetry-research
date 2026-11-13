"""Inspect the derivative content of the six Ricci components from ricci_kk.pkl."""
import pickle
import sympy as sp

psi, s, t = sp.symbols('psi s t')
with open('swarm/P1/ricci_kk.pkl', 'rb') as fh:
    dat = pickle.load(fh)
Ric = dat['Ric']
E = sp.Function('E')(psi, s, t)
F = sp.Function('F')(psi, s, t)
b = sp.Function('b')(psi, t)
w = sp.Function('w')(psi, t)
pp = sp.Function('pp')(psi)

names = {0: 'psi', 1: 's', 2: 't'}
for i in range(3):
    for j in range(i, 3):
        num, den = sp.fraction(Ric[i, j])
        num = sp.expand(num)
        ders = sorted({d for d in num.atoms(sp.Derivative)}, key=str)
        second = [d for d in ders if sum(c for _, c in d.variable_count) >= 2]
        print(f'R_{names[i]}{names[j]}: second-order derivs:', [str(d).replace('(psi, s, t)', '').replace('(psi, t)', '').replace('(psi)', '') for d in second])
