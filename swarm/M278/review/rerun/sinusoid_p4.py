"""M278. Third-order (P4) constraints on the sinusoid: common zeros of the six remaining polynomials in (c, M, n, I2).

Input: sinusoid_solved_*.json written by sinusoid_solve.py with maxlevel 3 (cubic pairs do not enter levels 2, 3).
The two level-2 constraints are G1 = N q1(rho) + k1, G2 = N q2(rho) + k2 with N = n^2, rho = I2/n and q_i quadratic
in rho.  So N = -k2/q2 and E0 = q1 k2 - q2 k1 = 0.  The level-3 constraints are polynomials in N and rho; after the
substitution they are r_i(rho, c, M).  Eliminate rho by resultants with E0 and take gcds in Q[c, M].
"""
import sys
import json
import time
import sympy as s

c, M, n, I2, rho, N = s.symbols('c M n I2 rho N')
t0 = time.time()


def log(msg):
    print(f'[{time.time() - t0:7.1f}s] {msg}', flush=True)


def strip(e, units=(c, M)):
    cont, fac = s.factor_list(e)
    out, dropped = s.Integer(1), []
    for f, mult in fac:
        if f in units:
            dropped.append(str(f))
        else:
            out *= f
    return out, fac


d = json.load(open(sys.argv[1]))
rem = {k: s.sympify(v) for k, v in d['rem'].items()}
G2 = rem['Q2 0 0 1 0']
G2 = [f for f, _ in s.factor_list(G2)[1] if f != n][0]
G1 = rem['Q2 0 0 0 1']
others = {k: v for k, v in rem.items() if s.rem(v, G2, I2) != 0 and k != 'Q2 0 0 0 1'}
log(f'level-3 constraints not divisible by G2: {sorted(others)}')


def weighted(e):
    """Write e(I2, n) as a polynomial in N = n^2 and rho = I2/n, removing a power of n."""
    p = s.Poly(s.expand(e.subs(I2, rho*n)), n)
    degs = [m[0] for m in p.monoms()]
    low = min(degs)
    assert all((dg - low) % 2 == 0 for dg in degs), degs
    return s.expand(sum(co*N**((m[0] - low)//2) for m, co in zip(p.monoms(), p.coeffs())))


W1, W2 = weighted(G1), weighted(G2)
p1, p2 = s.Poly(W1, N), s.Poly(W2, N)
assert p1.degree() == p2.degree() == 1
q1, k1 = p1.all_coeffs()
q2, k2 = p2.all_coeffs()
E0 = s.factor(s.expand(q1*k2 - q2*k1))
log(f'E0 = {E0}')
log(f'q2 = {s.factor(q2)}')
log(f'k2 = {s.factor(k2)}')
E0core = [f for f, _ in s.factor_list(E0)[1] if f.has(rho)]
assert len(E0core) == 1
E0core = E0core[0]
log(f'E0 core degree in rho: {s.degree(E0core, rho)}')

res = {}
for key, e in others.items():
    w = weighted(e)
    r = s.numer(s.cancel(w.subs(N, -k2/q2)))
    r, _ = strip(r)
    R = s.resultant(E0core, r, rho)
    cont, fac = s.factor_list(R)
    res[key] = fac
    log(f'{key}: degree in rho {s.degree(r, rho)}; resultant factors: '
        + '; '.join(f'[{str(f)[:120]}{"..." if len(str(f)) > 120 else ""}]^{mult} deg(c,M)=({s.degree(f, c)},{s.degree(f, M)})'
                    for f, mult in fac))

common = None
for key, fac in res.items():
    fs = {f for f, _ in fac}
    common = fs if common is None else common & fs
log(f'common irreducible factors of all resultants: {[str(f)[:300] for f in common]}')
json.dump({k: [(str(f), int(mult)) for f, mult in fac] for k, fac in res.items()},
          open('swarm/M278/review/rerun/sinusoid_p4.json', 'w'))
