"""Referee check (sympy) of X80's 'Algebraic axis geometry' input: in E, with l = e0 - sigma (e0 = kappa'/kappa,
nu' = -2 e0 nu) and sigma' from (8), E is a polynomial in sigma of degree <= 3 over the field of the geometry
(kappa via nu, e0 and derivatives; tau and derivatives), with sigma^3 coefficient 64 C nu e0.
Run: python3 geometry_cubic_check.py
"""
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import sympy as sp
syms = sp.symbols('C A B H a b d0 h0 h1 h2 h3 X Y v w S l l1 l2 l3 l4 l5 l6 T T1 T2 T3 T4 T5 T6 g t n nt')
loc = {str(z): z for z in syms}
E = sp.sympify(open('E.txt').read().replace('^', '**'), locals=loc)
C, v, w, S = (loc[k] for k in ('C', 'v', 'w', 'S'))
Ls = [loc[k] for k in ('l', 'l1', 'l2')]; Ts = [loc[k] for k in ('T', 'T1', 'T2', 'T3')]
e = sp.symbols('e0:4'); sig = S
# total derivative on expressions in (nu, sigma, e_k, T_k): nu' = -2 e0 nu, sigma' = -sigma^2 - 1 - nu^2 + 2 nu T
def D(z):
    out = -2*e[0]*v*sp.diff(z, v) + (-sig**2 - 1 - v**2 + 2*v*Ts[0])*sp.diff(z, sig)
    out += sum(e[i+1]*sp.diff(z, e[i]) for i in range(3)) + sum(Ts[i+1]*sp.diff(z, Ts[i]) for i in range(3))
    return sp.expand(out)
lx = [e[0] - sig]; lx.append(D(lx[0])); lx.append(D(lx[1]))
Eg = sp.expand(E.subs(w, 1/v).subs({Ls[0]: lx[0], Ls[1]: lx[1], Ls[2]: lx[2]}))
p = sp.Poly(Eg, sig)
print('degree in sigma:', p.degree())
print('sigma^3 coefficient:', sp.factor(p.coeff_monomial(sig**3)))
