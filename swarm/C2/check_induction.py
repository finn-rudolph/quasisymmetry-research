"""Exact check of the induction step of the axis-rigidity proof (swarm/C2/proof_axis_rigidity.md).

Setting: cylindrical coordinates (R, phi, Z) about the axis of the circle Gamma = {R=R0, Z=0};
x = R-R0, y = Z.  delta = u~ - xi (xi = d/dphi) is assumed O(r^n).  Its strain S (full cylindrical
formula) must satisfy S B = 0 and tr S = 0, where B = B1 + B2 + ..., B1 = (M x_perp, 0),
M = Rot90 * A (A symmetric positive definite), B2 an arbitrary quadratic field.
We solve the conditions of order n (in S B) and n-1 (in tr S) for delta_n, then find the solvability
conditions of the next order for delta_{n+1}.  Claim: delta_n = c(phi) P^{n/2} e_phi, and the next
order forces  c * L1(B2) = 0  and  c' = kappa * c  (kappa linear in B2), for a non-circular ellipse.
Everything is exact rational/symbolic arithmetic (sympy).
"""
import sys
import sympy as sp

x, y = sp.symbols('x y')
R0 = sp.Rational(3)            # major radius (any nonzero number)


def homog(n, name):
    cs = sp.symbols(f'{name}0:{n+1}')
    return sum(cs[k] * x**(n - k) * y**k for k in range(n + 1)), list(cs)


def strain(dR, dZ, dP, dR_p, dZ_p, dP_p):
    """Cylindrical strain; *_p are phi-derivatives.  Returns dict of components (exact in x,y)."""
    R = R0 + x
    S = {}
    S['RR'] = sp.diff(dR, x)
    S['ZZ'] = sp.diff(dZ, y)
    S['RZ'] = (sp.diff(dZ, x) + sp.diff(dR, y)) / 2
    S['PP'] = (dP_p + dR) / R
    S['RP'] = (sp.diff(dP, x) - dP / R + dR_p / R) / 2
    S['ZP'] = (sp.diff(dP, y) + dZ_p / R) / 2
    return S


def order_part(expr, n):
    """homogeneous part of degree n in (x,y) of a rational expression regular at 0."""
    t = sp.symbols('t')
    e = sp.series(expr.subs({x: t * x, y: t * y}), t, 0, n + 1).removeO()
    return sp.expand(e.coeff(t, n))


def run(n, A11, A12, A22, sigma=1, j0sign=1):
    assert n % 2 == 0
    m = n // 2
    A = sp.Matrix([[A11, A12], [A12, A22]])
    Rot = sp.Matrix([[0, -1], [1, 0]])
    M = sigma * Rot * A                      # B1_perp = M x_perp, tangent to the ellipses x^T A x = const
    xv = sp.Matrix([x, y])
    B1 = M * xv
    P = (xv.T * A * xv)[0] / 2               # p^(2) up to a constant factor
    # general quadratic B2 (R, Z, phi components)
    b2R, cR = homog(2, 'bR')
    b2Z, cZ = homog(2, 'bZ')
    b2P, cP = homog(2, 'bP')
    # unknown delta_n, its phi-derivative, and delta_{n+1}
    dR, uR = homog(n, 'dR'); dZ, uZ = homog(n, 'dZ'); dP, uP = homog(n, 'dP')
    dRp, vR = homog(n, 'eR'); dZp, vZ = homog(n, 'eZ'); dPp, vP = homog(n, 'eP')
    fR, wR = homog(n + 1, 'fR'); fZ, wZ = homog(n + 1, 'fZ'); fP, wP = homog(n + 1, 'fP')

    # ---- leading order: S^{(n-1)} B1 = 0, tr S^{(n-1)} = 0
    S = strain(dR, dZ, dP, dRp, dZp, dPp)
    Sl = {k: order_part(v, n - 1) for k, v in S.items()}
    eqs = []
    SB_R = Sl['RR'] * B1[0] + Sl['RZ'] * B1[1]
    SB_Z = Sl['RZ'] * B1[0] + Sl['ZZ'] * B1[1]
    SB_P = Sl['RP'] * B1[0] + Sl['ZP'] * B1[1]
    tr = Sl['RR'] + Sl['ZZ'] + Sl['PP']
    for e in (SB_R, SB_Z, SB_P, tr):
        eqs += sp.Poly(sp.expand(e), x, y).coeffs()
    unk = uR + uZ + uP
    sol = sp.solve(eqs, unk, dict=True)[0]
    dR0, dZ0, dP0 = [sp.expand(e.subs(sol)) for e in (dR, dZ, dP)]
    free = sorted(set().union(*[e.free_symbols for e in (dR0, dZ0, dP0)]) - {x, y}, key=str)
    print(f'n={n}: delta_n perp = ({dR0}, {dZ0});  free parameters: {free}')
    assert dR0 == 0 and dZ0 == 0 and len(free) == 1
    c = free[0]
    ratio = sp.simplify(dP0 / (c * P**m))
    print(f'      delta_n,phi / (c P^{m}) = {ratio}   (constant => delta_n = c P^m e_phi)')
    assert ratio.free_symbols == set()
    cp = sp.symbols('cprime')
    dP_n = c * P**m * ratio
    dPp_n = cp * P**m * ratio

    # ---- next order: (S B)^{(n+1)} = 0, tr S^{(n)} = 0 with delta = delta_n + delta_{n+1}
    S = strain(fR, fZ, dP_n + fP, 0, 0, dPp_n)        # phi-derivs of delta_{n+1} enter one order later
    S0 = {k: order_part(v, n - 1) for k, v in S.items()}
    S1 = {k: order_part(v, n) for k, v in S.items()}
    eqs = []
    SB_R = S1['RR'] * B1[0] + S1['RZ'] * B1[1] + S0['RR'] * b2R + S0['RZ'] * b2Z + S0['RP'] * b2P
    SB_Z = S1['RZ'] * B1[0] + S1['ZZ'] * B1[1] + S0['RZ'] * b2R + S0['ZZ'] * b2Z + S0['ZP'] * b2P
    SB_P = S1['RP'] * B1[0] + S1['ZP'] * B1[1] + S0['RP'] * b2R + S0['ZP'] * b2Z + S0['PP'] * b2P
    tr = S1['RR'] + S1['ZZ'] + S1['PP']
    for e in (SB_R, SB_Z, SB_P, tr):
        eqs += sp.Poly(sp.expand(e), x, y).coeffs()
    unk = wR + wZ + wP
    Amat, rhs = sp.linear_eq_to_matrix(eqs, unk)
    # solvability: left null space of Amat applied to rhs
    N = Amat.T.nullspace()
    conds = [sp.factor(sp.expand((v.T * rhs)[0])) for v in N]
    conds = [cnd for cnd in conds if cnd != 0]
    print(f'      rank {Amat.rank()} of {Amat.shape}, {len(N)} left null vectors, '
          f'{len(conds)} nontrivial solvability conditions:')
    for cnd in conds:
        print('        0 =', cnd)
    # reduce: conditions are linear in (c, cprime)
    G = sp.Matrix([[sp.expand(cnd).coeff(cp), sp.expand(sp.expand(cnd).coeff(cp, 0)).coeff(c)] for cnd in conds])
    print('      coefficient matrix [coef of c\', coef of c] rows:')
    for i in range(G.rows):
        print('        ', sp.factor(G[i, 0]), '|', sp.factor(G[i, 1]))
    return conds


if __name__ == '__main__':
    print('--- non-circular ellipse, axes aligned (alpha=2, gamma=1) ---')
    run(2, 2, 0, 1)
    run(4, 2, 0, 1)
    print('--- non-circular ellipse, tilted (A = [[2,1/3],[1/3,1]]) ---')
    run(2, 2, sp.Rational(1, 3), 1)
    run(4, 2, sp.Rational(1, 3), 1)
    print('--- circular cross-section (alpha=gamma=1) ---')
    run(2, 1, 0, 1)
    run(4, 1, 0, 1)
