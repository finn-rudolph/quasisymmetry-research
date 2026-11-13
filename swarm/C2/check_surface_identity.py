"""Is the s-free surface ODE (3) of NOTES.md equivalent to a functional dependence of U*sqrt(beta) and xi?
Test: ODE-1 * Lambda U^5  ==  M M_l - c * U^4 * Y' * X  + (rest),  X = eta beta Lambda U^2 Xi, Y = ln(U sqrt(beta)).
Prints the rest for c = 1, 2 and tries a fit rest = (alpha(l) + a1 L') * X + r0."""
import sympy as sp
l, eta = sp.symbols('l eta')
U = sp.Function('U')(l); M = sp.Function('M')(l)
be = sp.Function('beta')(l); La = sp.Function('Lambda')(l); Lt = sp.Function('Lt')(l)
L, b = sp.log(U), sp.log(be)
wv = eta * M / (2 * U**2)
c2v = (wv**2 - sp.diff(U, l, 2) / U) / (La * U)
X = (-2 * sp.diff(L, l, 2) + 2 * sp.diff(b, l) * sp.diff(L, l) + M**2 / U**4 + La**2 * U**2
     - eta * be * Lt * U**2 + sp.diff(b, l)**2 - sp.diff(b, l, 2))
Xi = X / (eta * be * La * U**2)
ode1 = M * sp.diff(M, l) / (2 * La * U**5) + eta * be * U / 2 * sp.diff(Xi, l) - sp.diff(c2v, l) \
    - sp.diff(U, l) / U * (c2v - La * U)
E = sp.expand((ode1 * La * U**5).subs(eta**2, 1))
E = sp.expand(sp.simplify(E).subs(eta**2, 1))
Yp = sp.diff(L, l) + sp.diff(b, l) / 2
for c in (1, 2):
    r = sp.simplify(sp.expand(E - M * sp.diff(M, l) + c * U**4 * Yp * X).subs(eta**2, 1))
    print('c =', c, ' rest =', sp.factor(r))
# general fit: E - M M_l = -(p(l) + q L') U^4 X + r0 ?   eliminate U_ll using X as a new symbol
Xs, U1, U2 = sp.symbols('Xs U1 U2')
Eexp = sp.expand(E - M * sp.diff(M, l))
Eexp = Eexp.subs(sp.Derivative(U, (l, 2)), U2).subs(sp.Derivative(U, l), U1)
Xexp = sp.expand(X).subs(sp.Derivative(U, (l, 2)), U2).subs(sp.Derivative(U, l), U1)
U2sol = sp.solve(sp.Eq(Xexp, Xs), U2)[0]
R = sp.simplify(Eexp.subs(U2, U2sol))
print('E - M M_l with U_ll eliminated via X:')
print('   coefficient of X :', sp.factor(sp.diff(R, Xs)))
print('   X-free part      :', sp.factor(sp.simplify(R.subs(Xs, 0))))
