"""Degree-4 elimination, symbolic m = i n and alpha..delta; arbitrary terms of f of degree 5 (generic quintic, no
Laplace condition imposed) and 6 included to show that they do not enter.  Compares with the lane's L1, X_n, Y_n."""
import sys
import time
import sympy as sp
from fps import x, z, m, al, be, ga, de, harmonic_f, generic_poly, equations, schedule, eliminate

t0 = time.time()
f34, _ = harmonic_f(4)
g5, g5c = generic_poly(5, 'g5')
g6, g6c = generic_poly(6, 'g6')
f = f34 + g5 + g6
n = sp.Symbol('n')
c0, c1 = sp.symbols('c0 c1')

results = {}
for d1 in (4, 3):
    U, E = equations(4, f, d1=d1)
    sol, cons = eliminate(U, E, schedule(4, d1=d1))
    w00, p00, p01 = U[('w', 0, 0)], U[('p', 0, 0)], U[('p', 0, 1)]
    assert sp.expand(sol[p01] + m * w00) == 0, sol[p01]          # c1 = -m w00
    free_left = set().union(*[e.free_symbols for _, e in cons]) - {m, al, be, ga, de}
    print(f'd1={d1}: {len(sol)} pivots, {len(cons)} constraints; unknowns left in constraints: {free_left}; '
          f'f-terms of degree >= 5 in constraints: {free_left & set(g5c + g6c)}')
    rows = []
    for lab, e in cons:
        e = sp.expand(e.subs(w00, -c1 / m).subs(p00, c0))
        rows.append((lab, sp.factor(e.coeff(c0)), sp.factor(e.coeff(c1))))
        assert sp.expand(e - e.coeff(c0) * c0 - e.coeff(c1) * c1) == 0
    results[d1] = rows
    # which unknowns stay free in the truncation
    allU = set(U.values())
    print('   free unknowns of T_4:', sorted(str(u) for u in allU - set(sol)))

assert all(sp.expand(r1[1] - r2[1]) == 0 and sp.expand(r1[2] - r2[2]) == 0
           for r1, r2 in zip(results[4], results[3])), 'd1 = 3 and d1 = 4 give different constraints'
print('constraints identical for d1 = 3 (lane) and d1 = 4')
rows = results[4]
for lab, a, b in rows:
    print('constraint', lab, ':  c0 *', a, '  + c1 *', b)

M = sp.Matrix([[a, b] for _, a, b in rows])
# lane's formulas, n = -i m
nn = -sp.I * m
rho = al**2 + be**2
L1 = ((n**2 - 1) * (24 * sp.I * al * n - 2 * n**2), (n**2 - 1) * (-24 * sp.I * be / n))
Xn = (2 * n**4 - 1152 * (al * ga + be * de) - 432 * al**2 * (2 * n**2 + 1) - 288 * be**2 * (3 * n**2 + 1)
      - sp.I * (1728 * al * rho / n + 48 * al * n * (2 * n**2 + 1) + 96 * ga * n))
Yn = (-144 * al * be + 1152 * (al * de - be * ga)
      + sp.I * (5184 * be * rho / n + 24 * be * n * (2 * n**2 + 5) + 96 * de * n))
L1m = [sp.expand(t.subs(n, nn)) for t in L1]
Xm, Ym = sp.expand(Xn.subs(n, nn)), sp.expand(Yn.subs(n, nn))
print('lane X in m:', sp.collect(Xm, m))
print('lane Y in m:', sp.collect(Ym, m))

# first equation: proportional to L1 with a unit factor?
r = [sp.factor(sp.cancel(M[0, j] / L1m[j])) for j in range(2)]
print('my row1 / lane L1 (c0 and c1 coefficients):', r)
# minors
m12 = sp.factor(M[0, 0] * M[1, 1] - M[0, 1] * M[1, 0])
m13 = sp.factor(M[0, 0] * M[2, 1] - M[0, 1] * M[2, 0])
m23 = sp.factor(M[1, 0] * M[2, 1] - M[1, 1] * M[2, 0])
print('minor12 =', m12)
print('minor13 =', m13)
print('minor23 =', m23)
# express my minors as combinations u*X + v*Y with u, v functions of m only
u, v = sp.symbols('u v')
pref = (nn**2 - 1)**2
for name, mi in (('minor12', m12), ('minor13', m13), ('minor23', m23)):
    expr = sp.expand(sp.numer(sp.together(mi - pref * (u * Xm + v * Ym))))
    eqs = sp.Poly(expr, al, be, ga, de).coeffs()
    s = sp.solve(eqs, [u, v], dict=True)
    print(f'{name} = (n^2-1)^2 (u X + v Y) with', [{k: sp.factor(val) for k, val in si.items()} for si in s])
# n = +-1: all constraints vanish
for mv in (sp.I, -sp.I):
    print('m =', mv, ': constraints at n = +-1:', [sp.simplify(e.subs(m, mv)) for e in M])
print(f'time {time.time() - t0:.1f}s')
