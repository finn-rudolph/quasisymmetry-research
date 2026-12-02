"""Check the kappa-free form of astra's condition: P = A T + alpha N + beta b, alpha = A'/kappa,
beta = (A kappa + alpha')/tau, P' = (alpha tau + beta') b, and tau^2 t^(1/2) (alpha tau + beta') = Rstar with
t = 1/kappa^2, Nh = A + t A'' + t' A'/2, Rstar = t tau^3 A' + tau Nh' - tau' Nh - tau Nh t'/(2t)."""
import sympy as sp
s = sp.symbols('s')
A, k, tau = [sp.Function(n)(s) for n in ('A', 'k', 'tau')]
alpha = A.diff(s) / k
beta = (A * k + alpha.diff(s)) / tau
# Frenet: T' = k N, N' = -k T + tau b, b' = -tau N. Components of P' in (T, N, b):
PT = A.diff(s) - alpha * k
PN = A * k + alpha.diff(s) - beta * tau
Pb = alpha * tau + beta.diff(s)
t = 1 / k**2
Nh = A + t * A.diff(s, 2) + t.diff(s) * A.diff(s) / 2
Rstar = t * tau**3 * A.diff(s) + tau * Nh.diff(s) - tau.diff(s) * Nh - tau * Nh * t.diff(s) / (2 * t)
print('P.T component of P\':', sp.simplify(PT), ' P.N component:', sp.simplify(PN))
print('tau^2 t^(1/2) Pb - Rstar =', sp.simplify(tau**2 * sp.sqrt(t) * Pb - Rstar).subs(sp.sqrt(k**-2), 1/k))
print('check with k>0:', sp.simplify((tau**2 * Pb / k - Rstar)))
