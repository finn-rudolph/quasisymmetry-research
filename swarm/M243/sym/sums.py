"""Generic frame sums for dPhi(v), dPhi3(v) (lane M243): M = DB on the core, D = D2B(v, .)."""
import sympy as sp
k, x, tau, c = sp.symbols('k x tau c')
a1, a2, a3, b1, b2, b3, d1, d2, d3 = sp.symbols('a1 a2 a3 b1 b2 b3 d1 d2 d3')
Mm = sp.Matrix([[0, k, 0], [k, -x, -tau], [0, c, x]])          # columns M t, M n, M l
Dm = sp.Matrix([[a1, b1, d1], [a2, b2, d2], [a3, b3, d3]])
e = [sp.Matrix([1, 0, 0]), sp.Matrix([0, 1, 0]), sp.Matrix([0, 0, 1])]
ip = lambda u, v: (u.T * v)[0]
P1 = sum(ip(Dm * Mm * u, u) + ip(Mm * Dm * u, u) + 2 * ip(Dm * u, Mm * u) for u in e)
P2 = sum(ip(Dm * Mm * u, Mm * u) + ip(Mm * Dm * u, Mm * u) + ip(Mm * Mm * u, Dm * u) for u in e)
print('P1 =', sp.expand(P1))
print('P2 =', sp.expand(P2))
