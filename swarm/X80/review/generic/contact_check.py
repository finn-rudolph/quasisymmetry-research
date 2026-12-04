"""Referee check (sympy, second engine) of the computational inputs of X80's single-point test
(result.md, 'A finite test at one point of the axis'), on X80's E and J exported by export_EJK.sing
(E, J independently confirmed by generic_test.py):
 (a) coefficients of l'', T'' in E: 16 C nu l and -16 C nu (nu - T);
 (b) det of the (l''', T''') coefficients of (E', J) = 128 C^3 nu^2 (l^2 + (nu - T)^2);
 (c) at the degenerate point nu = 1, sigma = 0, l = 0, T = 1 (all jets 0): with l = -nu'/(2nu) - sigma,
     T = (sigma' + sigma^2 + 1 + nu^2)/(2 nu), the linear symbols: E_lin = -2 D^2 v + (order <= 1),
     J_lin = C D^3 sigma + (order <= 2), v = nu - 1.
Run: python3 contact_check.py
"""
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import sympy as sp
syms = sp.symbols('C A B H a b d0 h0 h1 h2 h3 X Y v w S l l1 l2 l3 l4 l5 l6 T T1 T2 T3 T4 T5 T6 g t n nt')
loc = {str(z): z for z in syms}
E = sp.sympify(open('E.txt').read().replace('^', '**'), locals=loc)
J = sp.sympify(open('J.txt').read().replace('^', '**'), locals=loc)
C, v, w, S, T = (loc[k] for k in ('C', 'v', 'w', 'S', 'T'))
Ls = [loc[k] for k in ('l', 'l1', 'l2', 'l3', 'l4', 'l5', 'l6')]
Ts = [loc[k] for k in ('T', 'T1', 'T2', 'T3', 'T4', 'T5', 'T6')]
l = Ls[0]
def ds(z):   # arclength derivative with X80's (8): nu' = -2(l+S) nu, w = 1/nu, S' = -S^2 - 1 - nu(beta - tau)
    beta = v - T
    out = sum(Ls[i+1]*sp.diff(z, Ls[i]) + Ts[i+1]*sp.diff(z, Ts[i]) for i in range(6))
    out += -2*(l + S)*v*sp.diff(z, v) + 2*(l + S)*w*sp.diff(z, w) + (-S**2 - 1 - v*(beta - T))*sp.diff(z, S)
    return sp.expand(out)
E = sp.expand(E.subs(w, 1/v)); J = sp.expand(J.subs(w, 1/v))
print('(a)', sp.simplify(sp.diff(E, Ls[2]) - 16*C*v*l) == 0, sp.simplify(sp.diff(E, Ts[2]) + 16*C*v*(v - T)) == 0)
E1 = ds(E).subs(w, 1/v)
M = sp.Matrix([[sp.diff(E1, Ls[3]), sp.diff(E1, Ts[3])], [sp.diff(J, Ls[3]), sp.diff(J, Ts[3])]])
print('(b)', sp.simplify(M.det() - 128*C**3*v**2*(l**2 + (v - T)**2)) == 0)
# (c) linearisation in (vv, sg) = (nu - 1, sigma) along a formal curve: jets of vv, sg as symbols
eps = sp.Symbol('eps')
V = sp.symbols('V0:8'); G = sp.symbols('G0:8')    # D^k v, D^k sigma
def Dj(expr):   # total derivative on expressions in V, G
    return sum(V[i+1]*sp.diff(expr, V[i]) + G[i+1]*sp.diff(expr, G[i]) for i in range(7))
nu = 1 + eps*V[0]; sig = eps*G[0]
lexpr = -(eps*V[1])/(2*nu) - sig
Texpr = (eps*G[1] + sig**2 + 1 + nu**2)/(2*nu)
lj = [lexpr]; Tj = [Texpr]
for i in range(4):
    lj.append(Dj(lj[-1])); Tj.append(Dj(Tj[-1]))
sub = {v: nu, S: sig}
sub.update({Ls[i]: lj[i] for i in range(5)}); sub.update({Ts[i]: Tj[i] for i in range(5)})
for nm, P in (('E', E), ('J', J)):
    ser = sp.series(P.subs(sub), eps, 0, 2).removeO()
    c0, c1 = sp.simplify(ser.coeff(eps, 0)), sp.expand(ser.coeff(eps, 1))
    print(f'(c) {nm}: constant term at the zero jet = {c0}; linear part = {sp.collect(c1, list(V) + list(G))}')
