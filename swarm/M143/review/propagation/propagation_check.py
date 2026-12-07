"""Referee check of X80's propagation step ("Propagation from the axis", equations (5), (6)).

Independent route: coordinate Christoffel symbols of the Euclidean metric in Frenet tube coordinates
g = (1 - k x)^2 ds^2 + (dx - t y ds)^2 + (dy + t x ds)^2 (k, t functions of s), no moving-frame bookkeeping.
S: symmetric 2-tensor, frame components (N, L, T): transverse block [[P, Q], [Q, -P]] homogeneous of degree m in
(x, y) with s-dependent coefficients; S_3i fixed by S(B, .) = 0 with B = T + (al x + be y) N + (be x - al y) L
(+ higher orders, which do not reach degree m-1), S_33 likewise. Converted to coordinate components with the coframe.
Saint-Venant tensor Inc_{ijkl} = D_kl S_ij + D_ij S_kl - D_ik S_jl - D_jl S_ik (D = covariant Hessian, derivative
slots first). We take the degree m-1 part (lowest possible) of the components used by the lane:
(5): (i,j,k,l) = (i,j,3,3) for ij = 11, 12, 22; (6): (1,3,2,2) (= minus the lane's (6)).
Then check: these four equations force P = Q = 0 when k (t + be) != 0. Run: python3 propagation_check.py
"""
import sympy as sp
s, x, y, eps = sp.symbols('s x y epsilon')
k, t, al, be = [sp.Function(n)(s) for n in ('kappa', 'tau', 'alpha', 'beta')]
q = (s, x, y)
th = sp.Matrix([[-t*y, 1, 0], [t*x, 0, 1], [1 - k*x, 0, 0]])   # rows: coframe theta1 = dx - t y ds, theta2, theta3
g = sp.simplify(th.T * th)
gi = sp.simplify(g.inv())
Gam = [[[sp.simplify(sum(gi[c, d]*(sp.diff(g[d, a], q[b]) + sp.diff(g[d, b], q[a]) - sp.diff(g[a, b], q[d]))
                         for d in range(3))/2) for b in range(3)] for a in range(3)] for c in range(3)]

def check(m):
    cP = [sp.Function(f'p{i}')(s) for i in range(m + 1)]
    cQ = [sp.Function(f'q{i}')(s) for i in range(m + 1)]
    P = sum(cP[i]*x**i*y**(m - i) for i in range(m + 1))
    Q = sum(cQ[i]*x**i*y**(m - i) for i in range(m + 1))
    B1, B2 = al*x + be*y, be*x - al*y
    Sf = sp.zeros(3, 3)
    Sf[0, 0], Sf[0, 1], Sf[1, 0], Sf[1, 1] = P, Q, Q, -P
    Sf[2, 0] = Sf[0, 2] = -(B1*Sf[0, 0] + B2*Sf[1, 0])
    Sf[2, 1] = Sf[1, 2] = -(B1*Sf[0, 1] + B2*Sf[1, 1])
    Sf[2, 2] = -(B1*Sf[0, 2] + B2*Sf[1, 2])
    Sc = (th.T * Sf * th).applyfunc(sp.expand)          # coordinate components
    # covariant derivative and Hessian
    dS = [[[sp.expand(sp.diff(Sc[b, c], q[a]) - sum(Gam[d][a][b]*Sc[d, c] + Gam[d][a][c]*Sc[b, d] for d in range(3)))
            for c in range(3)] for b in range(3)] for a in range(3)]
    def DD(a, b, c, d):
        return (sp.diff(dS[b][c][d], q[a]) - sum(Gam[e][a][b]*dS[e][c][d] + Gam[e][a][c]*dS[b][e][d]
                                                   + Gam[e][a][d]*dS[b][c][e] for e in range(3)))
    def inc(i, j, kk, l):
        return DD(kk, l, i, j) + DD(i, j, kk, l) - DD(i, kk, j, l) - DD(j, l, i, kk)
    # indices: coordinates (s, x, y) = (0, 1, 2); frame (N, L, T) <-> (x, y, s) at leading order
    idx = {1: 1, 2: 2, 3: 0}
    eqs = {}
    for name, (i, j, kk, l) in {'5_11': (1, 1, 3, 3), '5_12': (1, 2, 3, 3), '5_22': (2, 2, 3, 3),
                                '6': (1, 3, 2, 2)}.items():
        e = inc(idx[i], idx[j], idx[kk], idx[l])
        e = sp.expand(sp.together(e.subs({x: eps*x, y: eps*y})))
        num, den = sp.fraction(sp.together(e))
        num = sp.expand(num); den = sp.expand(den)
        # lowest order in eps of num/den
        d0 = den.subs(eps, 0)
        lead = sp.expand(sp.series(num, eps, 0, m).removeO().coeff(eps, m - 1) / d0) if m >= 1 else None
        low = [sp.expand(num.coeff(eps, r)) for r in range(m - 1)]
        assert all(z == 0 for z in low), (name, 'terms below degree m-1')
        eqs[name] = sp.simplify(lead)
    # lane's predictions: (5) -> -dx C_ij + d_i C_1j + d_j C_1i (times kappa), (6) -> +k (beta + tau) c x^(k-1)
    C11, C12, C22 = P, Q, -P
    pred = {'5_11': k*(-sp.diff(C11, x) + 2*sp.diff(C11, x)),
            '5_12': k*(-sp.diff(C12, x) + sp.diff(C12, x) + sp.diff(C11, y)),
            '5_22': k*(-sp.diff(C22, x) + 2*sp.diff(C12, y))}
    for nm in pred:
        print(f'm={m} eq {nm}: lane form matches:', sp.simplify(eqs[nm] - pred[nm]) == 0)
    # rank: unknowns are the coefficient functions; solve (5) first, then (6)
    sol = sp.solve([c for nm in ('5_11', '5_12', '5_22') for c in sp.Poly(eqs[nm], x, y).coeffs()],
                   cP + cQ, dict=True)
    print(f'm={m} (5) solutions:', sol)
    e6 = sp.expand(eqs['6'].subs(sol[0]).doit()) if sol else sp.expand(eqs['6'])
    print(f'm={m} (6) after (5):', sp.factor(e6))

for m in (1, 2, 3):
    check(m)
