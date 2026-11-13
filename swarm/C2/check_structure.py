"""Mechanical re-derivation of the frame structure equations of a J.B = 0 equilibrium, and of the
single-flux-surface system (NOTES.md, round 3).

Frame e1 = B/|B|, e2 = J/|J|, e3 = e1 x e2.  Connection: nabla_{e_i} e_1 = a_i e_2 + b_i e_3,
nabla_{e_i} e_2 = -a_i e_1 + c_i e_3, nabla_{e_i} e_3 = -b_i e_1 - c_i e_2, with
a_1 = 0 (B-lines geodesic in flux surfaces), a_3 = b_2 = c_1 = w (two integrable distributions).
Part 1: the nine curvature equations R(e_i,e_j)e_k = 0, compared with the hand-derived R1..R10.
Part 2: the flux-surface ODE (ODE-1) in terms of U = |u~| and M = beta U^4 xi_l.
"""
import sympy as sp

w, a2, b1, b3, c2, c3 = sp.symbols('w a2 b1 b3 c2 c3')
base = [w, a2, b1, b3, c2, c3]
Dsym = {(i, f): sp.Symbol(f'D{i}{f}') for i in (1, 2, 3) for f in base}


def D(i, expr):
    return sum(sp.diff(expr, f) * Dsym[(i, f)] for f in base)


a = {1: 0, 2: a2, 3: w}
b = {1: b1, 2: w, 3: b3}
c = {1: w, 2: c2, 3: c3}
# nabla_{e_i} e_j as coefficient vectors on (e1,e2,e3)
G = {i: {1: sp.Matrix([0, a[i], b[i]]), 2: sp.Matrix([-a[i], 0, c[i]]), 3: sp.Matrix([-b[i], -c[i], 0])}
     for i in (1, 2, 3)}


def nabla(i, v):
    """covariant derivative along e_i of v = sum v_k e_k (v: Matrix of 3 scalar expressions)."""
    out = sp.Matrix([D(i, v[k]) for k in range(3)])
    for k in range(3):
        out += v[k] * G[i][k + 1]
    return out


def unit(k):
    return sp.Matrix([1 if j == k - 1 else 0 for j in range(3)])


def comm(i, j):
    return G[i][j] - G[j][i]          # [e_i, e_j] = nabla_i e_j - nabla_j e_i


eqs = {}
for (i, j) in ((1, 2), (1, 3), (2, 3)):
    cij = comm(i, j)
    for k in (1, 2, 3):
        Rk = nabla(i, G[j][k]) - nabla(j, G[i][k])
        for m in range(3):
            Rk -= cij[m] * G[m + 1][k]
        for l in range(3):
            e = sp.expand(Rk[l])
            if e != 0:
                eqs[(i, j, k, l + 1)] = e

d = lambda i, f: Dsym[(i, f)]
hand = {
    'R1': d(1, a2) + a2**2 + b1 * c2 - w**2,
    'R2': d(2, b1) - d(1, w) - 2 * a2 * w,
    'R3': d(2, w) - d(1, c2) - a2 * (c2 - b1),
    'R4': d(1, w) + 2 * a2 * w + b1 * c3,
    'R5': d(3, b1) - d(1, b3) - b1**2 - b3**2 - 3 * w**2,
    'R6': d(3, w) - d(1, c3) - b3 * c3 - 2 * w * c2,
    'R7': d(3, a2) - d(2, w) - 2 * w * c3 - c2 * (a2 - b3),
    'R8': d(3, w) - d(2, b3) - 2 * w * c2 - c3 * (b3 - a2),
    'R9': d(3, c2) - d(2, c3) - c2**2 - c3**2 - a2 * b3 + w**2,
}
print('Part 1: independent curvature components:', len(eqs))
ok = True
for key, e in sorted(eqs.items()):
    match = [n for n, h in hand.items() if sp.expand(e - h) == 0 or sp.expand(e + h) == 0]
    print('  R', key, '->', match if match else sp.factor(e))
    ok &= bool(match)
print('  all components match hand-derived R1..R9:', ok)

# ---------------- Part 2: flux-surface system
l = sp.symbols('l')
eta = sp.symbols('eta')          # +-1
U = sp.Function('U')(l); M = sp.Function('M')(l)
be = sp.Function('beta')(l); La = sp.Function('Lambda')(l); Lt = sp.Function('Lt')(l)
lnU, lnb = sp.log(U), sp.log(be)
wv = eta * M / (2 * U**2)
c2v = (wv**2 - sp.diff(U, l, 2) / U) / (La * U)
Xi = (-2 * sp.diff(lnU, l, 2) + 2 * sp.diff(lnb, l) * sp.diff(lnU, l) + M**2 / U**4 + La**2 * U**2
      - eta * be * Lt * U**2 + sp.diff(lnb, l)**2 - sp.diff(lnb, l, 2)) / (eta * be * La * U**2)
ode1 = M * sp.diff(M, l) / (2 * La * U**5) + eta * be * U / 2 * sp.diff(Xi, l) - sp.diff(c2v, l) \
    - sp.diff(U, l) / U * (c2v - La * U)
ode1 = sp.simplify(sp.expand(ode1.subs(eta**2, 1)))
ode1 = sp.simplify(ode1.subs(eta**2, 1))
print('\nPart 2: ODE-1 contains U_lll:', ode1.has(sp.Derivative(U, (l, 3))))
Ml = sp.Derivative(M, l)
coef = sp.simplify(sp.diff(ode1, Ml))
rest = sp.simplify((ode1 - coef * Ml).subs(eta**2, 1))
print('  coefficient of M_l:', coef)
print('  remainder T1 =', rest)
# is T1 proportional to something recognisable?  compare with Xi and with d/dl of simple quantities
print('  T1 * (Lambda U^2):', sp.simplify(rest * La * U**2))
