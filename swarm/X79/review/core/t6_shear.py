"""T6: round/shear_free.md, independent check. For W(R,z) with a critical point at (1,0) (scale R0 = 1), the field
u = W_z e_R + e_phi - W_R e_z (= R B / I) has transverse trace-free strain T. Claim: T cannot vanish through degree 4
if W_zz(1,0) != 0. Own derivation: cylindrical strain of u, perpendicular frame f1 = e_R - s e_phi, f2 = e_z - t e_phi,
conditions S proportional to g via minors m1 = S11 g12 - S12 g11, m2 = S11 g22 - S22 g11 (g11 = 1 + s^2 is a unit).
Solve degree by degree for the Taylor coefficients of W; report the consistency conditions."""
import sympy as sp
import itertools, sys
x, y = sp.symbols('x y')
DEG = int(sys.argv[1]) if len(sys.argv) > 1 else 4
w = {}
for d in range(2, DEG + 3):
    for i in range(d + 1):
        w[(i, d - i)] = sp.Symbol(f'w{i}_{d - i}')
W = sum(c * x**i * y**j for (i, j), c in w.items())
N = DEG + 1  # truncation degree for series (keep through DEG)


def trunc(e, n=DEG):
    e = sp.expand(e)
    P = sp.Poly(e, x, y)
    return sum(c * x**i * y**j for (i, j), c in P.terms() if i + j <= n)


Rinv = sum((-x)**k for k in range(DEG + 2))
s = sp.diff(W, y)          # W_z
t = -sp.diff(W, x)         # -W_R
s, t = trunc(s, DEG + 1), trunc(t, DEG + 1)
S11 = trunc(sp.diff(s, x) + trunc(s * (1 + trunc(s * s)) * Rinv))
S12 = trunc((sp.diff(s, y) + sp.diff(t, x) + trunc(t * Rinv)) / 2 + trunc(s * s * t * Rinv))
S22 = trunc(sp.diff(t, y) + trunc(s * t * t * Rinv))
g11 = 1 + trunc(s * s); g12 = trunc(s * t); g22 = 1 + trunc(t * t)
m1 = trunc(S11 * g12 - S12 * g11)
m2 = trunc(S11 * g22 - S22 * g11)
P1 = sp.Poly(m1, x, y); P2 = sp.Poly(m2, x, y)
h = sp.Symbol('h')
subs = {}
conds = []
for d in range(0, DEG + 1):
    eqs = []
    for P in (P1, P2):
        for i in range(d + 1):
            eqs.append(sp.expand(P.coeff_monomial(x**i * y**(d - i)).subs(subs)))
    new = [w[(i, d + 2 - i)] for i in range(d + 3)]
    # degree-d equations are linear in the degree-(d+2) unknowns
    A, b = sp.linear_eq_to_matrix(eqs, new)
    # compatibility conditions: left null vectors of A applied to b
    for nv in A.T.nullspace():
        c = sp.factor(sp.simplify((nv.T * b)[0]))
        if c != 0:
            conds.append(c)
    # solve the full-rank part (pivot rows), then substitute
    piv = A.T.rref()[1]
    sub_eqs = [eqs[r] for r in piv]
    sol = sp.solve(sub_eqs, new, dict=True)
    if d == 0:
        print('degree 0 solution', sol)
    if sol:
        sol = sol[0]
        subs.update({k: sp.simplify(v) for k, v in sol.items()})
        subs = {k: sp.simplify(sp.expand(v.subs(subs))) for k, v in subs.items()}
    print(f'degree {d}: rank {A.rank()} of {len(eqs)} eqs in {len(new)} new unknowns; free:',
          [str(u) for u in new if u not in subs], flush=True)
print('conditions:', conds)
# express in h = W_zz = 2 w0_2
cs = [sp.factor(c.subs(w[(0, 2)], h / 2)) for c in conds]
print('conditions in h:', cs)
if cs:
    free = sorted(set().union(*[c.free_symbols for c in cs]) - {h}, key=str)
    u = sp.Symbol('u')
    G = sp.groebner(cs + [h * u - 1], *free, u, h, order='lex')
    print('Groebner basis with h != 0:', list(G.exprs)[:5], '... len', len(G.exprs))
