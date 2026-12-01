"""Degree-5 elimination, symbolic m = i n, alpha..delta, harmonic quintic part (eps5, epsp5 free), generic sextic
(no Laplace condition) to show that it does not enter.  Saves the six constraint rows (c0, c1 coefficients)."""
import pickle
import time
import sympy as sp
from fps import x, z, m, al, be, ga, de, harmonic_f, generic_poly, equations, schedule, eliminate

t0 = time.time()
f35, free5 = harmonic_f(5)
g6, g6c = generic_poly(6, 'g6')
f = f35 + g6
print('f5 =', sp.collect(sp.expand(f35 - harmonic_f(4)[0]), free5))
c0, c1 = sp.symbols('c0 c1')
out = {}
for d1 in (5, 4):
    U, E = equations(5, f, d1=d1)
    sol, cons = eliminate(U, E, schedule(5, d1=d1))
    w00, p00, p01 = U[('w', 0, 0)], U[('p', 0, 0)], U[('p', 0, 1)]
    assert sp.expand(sol[p01] + m * w00) == 0
    left = set().union(*[e.free_symbols for _, e in cons]) - {m, al, be, ga, de} - set(free5)
    print(f'd1={d1}: {len(sol)} pivots, {len(cons)} constraints, other symbols in constraints: {left}')
    rows = []
    for lab, e in cons:
        e = sp.expand(e.subs(w00, -c1 / m).subs(p00, c0))
        a, b = e.coeff(c0), e.coeff(c1)
        assert sp.expand(e - a * c0 - b * c1) == 0
        rows.append((lab, sp.expand(a), sp.expand(b)))
    out[d1] = rows
    print(f'  time {time.time() - t0:.1f}s')
assert all(sp.expand(r1[1] - r2[1]) == 0 and sp.expand(r1[2] - r2[2]) == 0 for r1, r2 in zip(out[5], out[4]))
print('constraints identical for d1 = 4 (lane) and d1 = 5')
rows = out[5]
for lab, a, b in rows:
    print(lab, 'eps-dependence:', [s for s in free5 if a.has(s) or b.has(s)],
          ' #terms', len(sp.Add.make_args(a)), len(sp.Add.make_args(b)))
import os
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'deg5_rows.pkl'), 'wb') as fh:
    pickle.dump({'rows': [(lab, sp.srepr(a), sp.srepr(b)) for lab, a, b in rows], 'free5': [str(s) for s in free5]}, fh)
# compare the first three with deg4 (recomputed quickly here, f up to degree 5 does not matter there)
f4, _ = harmonic_f(4)
U4, E4 = equations(4, f4)
_, cons4 = eliminate(U4, E4, schedule(4))
for (lab, e), (lab5, a5, b5) in zip(cons4, rows[:3]):
    e = sp.expand(e.subs(U4[('w', 0, 0)], -c1 / m).subs(U4[('p', 0, 0)], c0))
    assert lab == lab5 and sp.expand(e.coeff(c0) - a5) == 0 and sp.expand(e.coeff(c1) - b5) == 0
print('first three degree-5 constraints = the degree-4 constraints')
print(f'time {time.time() - t0:.1f}s')
