"""Referee check of X82's propagation step (proof.md, "Propagation of zero strain", (4)) with an
asymmetric transverse gradient of B (current on the axis).

Route (not the lane's Cartesian graph): coordinate Christoffel symbols of the Euclidean metric in Frenet tube
coordinates g = (1 - k x)^2 ds^2 + (dx - t y ds)^2 + (dy + t x ds)^2 (k, t functions of s); adapted from
swarm/X80/review/propagation/propagation_check.py (X80's referee), with the transverse linear part of B/B_3
B_1 = A11 x + A12 y, B_2 = A21 x + A22 y, all four coefficients independent functions of s (the lane's
A_ij = <nabla_{e_j} B, e_i>/b; in vacuum A12 = A21).
S: frame components (N, L, T); transverse block [[P, Q], [Q, -P]] homogeneous of degree m with s-dependent
coefficients; S_3i, S_33 from S(B, .) = 0. Saint-Venant tensor Inc_{ijkl} = D_kl S_ij + D_ij S_kl - D_ik S_jl - D_jl S_ik.
Degree m-1 part of (i,j,3,3) for ij = 11, 12, 22 and of (1,3,2,2) (= minus the lane's mixed equation).
Expected (lane): the first three give P = 0, Q = c x^m; then (1,3,2,2) = + m (tau + A12) c x^(m-1).
Run: SW_CORES=0-3 swarm/sw run X82 swarm/X82/review/propagation_p.py
"""
import sympy as sp
s, x, y, eps = sp.symbols('s x y epsilon')
k, t = [sp.Function(n)(s) for n in ('kappa', 'tau')]
A11, A12, A21, A22 = [sp.Function(n)(s) for n in ('A11', 'A12', 'A21', 'A22')]
q = (s, x, y)
th = sp.Matrix([[-t*y, 1, 0], [t*x, 0, 1], [1 - k*x, 0, 0]])
g = sp.simplify(th.T * th)
gi = sp.simplify(g.inv())
Gam = [[[sp.simplify(sum(gi[c, d]*(sp.diff(g[d, a], q[b]) + sp.diff(g[d, b], q[a]) - sp.diff(g[a, b], q[d]))
                         for d in range(3))/2) for b in range(3)] for a in range(3)] for c in range(3)]


def check(m):
    cP = [sp.Function(f'p{i}')(s) for i in range(m + 1)]
    cQ = [sp.Function(f'q{i}')(s) for i in range(m + 1)]
    P = sum(cP[i]*x**i*y**(m - i) for i in range(m + 1))
    Q = sum(cQ[i]*x**i*y**(m - i) for i in range(m + 1))
    B1, B2 = A11*x + A12*y, A21*x + A22*y
    Sf = sp.zeros(3, 3)
    Sf[0, 0], Sf[0, 1], Sf[1, 0], Sf[1, 1] = P, Q, Q, -P
    Sf[2, 0] = Sf[0, 2] = -(B1*Sf[0, 0] + B2*Sf[1, 0])
    Sf[2, 1] = Sf[1, 2] = -(B1*Sf[0, 1] + B2*Sf[1, 1])
    Sf[2, 2] = -(B1*Sf[0, 2] + B2*Sf[1, 2])
    Sc = (th.T * Sf * th).applyfunc(sp.expand)
    dS = [[[sp.expand(sp.diff(Sc[b, c], q[a]) - sum(Gam[d][a][b]*Sc[d, c] + Gam[d][a][c]*Sc[b, d] for d in range(3)))
            for c in range(3)] for b in range(3)] for a in range(3)]

    def DD(a, b, c, d):
        return (sp.diff(dS[b][c][d], q[a]) - sum(Gam[e][a][b]*dS[e][c][d] + Gam[e][a][c]*dS[b][e][d]
                                                   + Gam[e][a][d]*dS[b][c][e] for e in range(3)))

    def inc(i, j, kk, l):
        return DD(kk, l, i, j) + DD(i, j, kk, l) - DD(i, kk, j, l) - DD(j, l, i, kk)
    idx = {1: 1, 2: 2, 3: 0}
    eqs = {}
    for name, (i, j, kk, l) in {'5_11': (1, 1, 3, 3), '5_12': (1, 2, 3, 3), '5_22': (2, 2, 3, 3),
                                '6': (1, 3, 2, 2)}.items():
        e = inc(idx[i], idx[j], idx[kk], idx[l])
        e = sp.expand(sp.together(e.subs({x: eps*x, y: eps*y})))
        num, den = sp.fraction(sp.together(e))
        num = sp.expand(num)
        den = sp.expand(den)
        d0 = den.subs(eps, 0)
        lead = sp.expand(sp.series(num, eps, 0, m).removeO().coeff(eps, m - 1) / d0)
        low = [sp.expand(num.coeff(eps, r)) for r in range(m - 1)]
        assert all(z == 0 for z in low), (name, 'terms below degree m-1')
        eqs[name] = sp.simplify(lead)
    C11, C12, C22 = P, Q, -P
    pred = {'5_11': k*(-sp.diff(C11, x) + 2*sp.diff(C11, x)),
            '5_12': k*(-sp.diff(C12, x) + sp.diff(C12, x) + sp.diff(C11, y)),
            '5_22': k*(-sp.diff(C22, x) + 2*sp.diff(C12, y))}
    for nm in pred:
        ok = sp.simplify(eqs[nm] - pred[nm]) == 0
        assert ok, nm
        print(f'm={m} eq {nm}: lane form kappa*(-dx C_ij + d_i C_1j + d_j C_1i): {ok}', flush=True)
    sol = sp.solve([c for nm in ('5_11', '5_12', '5_22') for c in sp.Poly(eqs[nm], x, y).coeffs()],
                   cP + cQ, dict=True)
    print(f'm={m} (5) solutions:', sol, flush=True)
    e6 = sp.factor(sp.expand(eqs['6'].subs(sol[0]).doit()))
    print(f'm={m} (1,3,2,2) after (5):', e6, flush=True)
    c = cQ[m]
    target = m*(t + A12)*c*x**(m - 1)
    ok = sp.simplify(e6 - target) == 0
    assert ok
    print(f'm={m}: equals +m (tau + A12) c x^(m-1), independent of A21, A11, A22: {ok}', flush=True)


for m in (1, 2, 3):
    check(m)
print('done', flush=True)
