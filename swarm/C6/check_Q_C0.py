"""C = D = 0 (J.B = 0): the tt-component of the II-evolution equation is a constraint Q on each flux surface
(no psi-derivative of the unknowns survives). Symbolic check that the raw equation equals the simplified form
  n_psi - beta n_t - 2 beta_t n + n(n-P)/b + n alpha_s - n l/(2U) = (3/2) U alpha_t^2 + (2/sqrt(Ub)) D_tD_t N0 ,
with U(s,t), alpha(s,t), l(s,t) unknown and b, beta, n, n_psi profile functions of t; b_psi = n - 2P + beta b_t."""
import sympy as sp
s, t, P = sp.symbols('s t P')
U = sp.Function('U')(s, t); al = sp.Function('alpha')(s, t); l = sp.Function('l')(s, t)
b = sp.Function('b')(t); be = sp.Function('beta')(t); n = sp.Function('n')(t); npsi = sp.Function('npsi')(t)
bpsi = n - 2 * P + be * sp.diff(b, t)
Upsi = 2 * U * sp.diff(al, s) + al * sp.diff(U, s) + be * sp.diff(U, t) - l      # from the definition of l (C = 0)
sq = sp.sqrt(U * b); N0 = 1 / sq
M = sq / 2 * U * sp.diff(al, t); N = sq / 2 * n
lhs = (Upsi * b + U * bpsi) / (4 * sq) * n + sq / 2 * npsi
Y = [s, t]; h = sp.diag(U, b); hi = h.inv()
Gam = lambda k, i, j: sum(hi[k, a] * (sp.diff(h[a, i], Y[j]) + sp.diff(h[a, j], Y[i]) - sp.diff(h[i, j], Y[a])) for a in range(2)) / 2
DDN0 = sp.diff(N0, t, 2) - Gam(0, 1, 1) * sp.diff(N0, s) - Gam(1, 1, 1) * sp.diff(N0, t)
rhs = al * sp.diff(N, s) + be * sp.diff(N, t) + 2 * (sp.diff(al, t) * M + sp.diff(be, t) * N) + DDN0 - N0 * (M**2 / U + N**2 / b)
simple = (npsi - be * sp.diff(n, t) - 2 * sp.diff(be, t) * n + n * (n - P) / b + n * sp.diff(al, s) - n * l / (2 * U)
          - sp.Rational(3, 2) * U * sp.diff(al, t)**2 - 2 / sq * DDN0)
print('raw - (sqrt(Ub)/2)*simplified =', sp.simplify((lhs - rhs) - sq / 2 * simple))
