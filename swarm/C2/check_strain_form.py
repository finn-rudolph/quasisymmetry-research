"""Exact check of Step 4 of proof_axis_rigidity.md.

(a) All linear maps y -> S1[y] (y in the normal plane, values symmetric traceless 3x3) with
    S1[y] (M y, 0) = 0 for all y, where M is 2x2, tr M = 0, det M > 0:
    claim S1[y] = q * ( g (x) t + t (x) g ),  g = Rot M y   (one-dimensional space, Rot M symmetric).
(b) The normal part of t^i t^j d_i d_j u on a curve, for u = U0 t on the curve with antisymmetric
    gradient Omega = U0 t x t' + w t, equals U0 kappa' N + kappa (U0 tau - w) b  (Frenet).
"""
import sympy as sp

# ---------- (a)
a, b, c = sp.symbols('a b c')            # M = [[a, b],[c, -a]], tr M = 0
M = sp.Matrix([[a, b], [c, -a]])
y1, y2 = sp.symbols('y1 y2')
names = ['11', '12', '13', '22', '23']   # independent entries of a symmetric traceless 3x3 (33 = -11-22)


def symtl(pref):
    s = {n: sp.Symbol(pref + n) for n in names}
    return sp.Matrix([[s['11'], s['12'], s['13']],
                      [s['12'], s['22'], s['23']],
                      [s['13'], s['23'], -s['11'] - s['22']]]), list(s.values())


Sa, ua = symtl('A')
Sb, ub = symtl('B')
S1 = y1 * Sa + y2 * Sb
Bv = sp.Matrix([*(M * sp.Matrix([y1, y2])), 0])
eqs = []
for e in S1 * Bv:
    eqs += sp.Poly(sp.expand(e), y1, y2).coeffs()
sol = sp.solve(eqs, ua + ub, dict=True)[0]
S1s = S1.subs(sol)
free = sorted(S1s.free_symbols - {a, b, c, y1, y2}, key=str)
print('(a) free parameters of S1:', free)
Rot = sp.Matrix([[0, -1], [1, 0]])
g = Rot * M * sp.Matrix([y1, y2])
G = sp.Matrix([[0, 0, g[0]], [0, 0, g[1]], [g[0], g[1], 0]])
q = sp.simplify(S1s[0, 2] / g[0])
print('    S1 - q*(g(x)t + t(x)g) =', sp.simplify(S1s - q * G).T.tolist(), '  q =', q)
print('    Rot M symmetric:', (Rot * M - (Rot * M).T) == sp.zeros(2, 2))
assert len(free) == 1 and sp.simplify(S1s - q * G) == sp.zeros(3, 3)

# ---------- (b)  Frenet computation
U0, w, kap, tau, kp = sp.symbols('U0 w kappa tau kappa_prime')
t = sp.Matrix([1, 0, 0]); N = sp.Matrix([0, 1, 0]); bn = sp.Matrix([0, 0, 1])   # frame at the point
tp = kap * N
tpp = kp * N + kap * (-kap * t + tau * bn)
Om = U0 * t.cross(tp) + w * t
lhs = U0 * tpp - Om.cross(tp)            # (U0 t)'' - (t'.grad)u
print('(b) t^i t^j d_i d_j u =', lhs.T.tolist(), ' -> normal part  U0 kappa\' N + kappa(U0 tau - w) b')
assert sp.simplify(lhs - (U0 * kp * N + kap * (U0 * tau - w) * bn)) == sp.zeros(3, 1)
print('all checks passed')
