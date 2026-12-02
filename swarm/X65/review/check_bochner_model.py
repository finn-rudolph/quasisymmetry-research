"""Check of X65's positive-definite 'scalar Bochner' model (result.md, Section 'What a scalar Bochner or quotient
argument can prove'), by the referee of X65.  Exact (sympy over Q); no code of the lane.

Coordinates (s, x, y); F = 1 + x; X = y d_x + b x d_y; B = F d_s + X; u = d_s;
g = F^-1 ds^2 + K_ij (dq^i - X^i ds/F)(dq^j - X^j ds/F), with the transverse INVERSE metric
K^-1 = [[A, C], [C, (C^2 + w0^2/F)/A]].

Part 1 (A, C arbitrary functions of (s, x, y)): det g = 1/w0^2; g(B, .) = ds; div B = 0; div u = 0; [u, B] = 0;
F = g(B, B); G = B(F) = y; H = B(G) = b x; W = vol(grad F, grad G, B) = w0 (vol = ds dx dy / w0);
Delta F = A_x + C_y + b x/F - y^2/F^2 (the lane's formula).
Part 2: in 2|Hess s|^2 the first derivatives of A enter only through B(A) = F A_s + y A_x + b x A_y.
Part 3: the Bochner identity Delta F = 2|Hess s|^2 + 2 Ric(B, B) at rational points for explicit polynomial A, C
(control on the metric and the Christoffel code).
Part 4: on the core x = y = 0, for A = A0(s) + x a1(s) + y a2(s) + ... with arbitrary a1, a2 (explicit polynomials):
the core is a unit-speed geodesic-curvature curve with curvature vector grad F / 2, and its curvature and Frenet torsion
in g equal the Euclidean values of the level-2 datum with |k|^2 = A0/4, <k, Dk> = C0/4, omega_0 = w0/4, h_F = b:
kappa^2 = A0/4, p = C0/A0, q = w0/A0, tau = (p' - b + p^2 + q^2)/(2q) (Riccati of the lane's (4)); and the symmetric
trace-free normal Hessian M_g of s equals the Euclidean M = [[p - kappa'/kappa, q - tau], [q - tau, -(p - kappa'/kappa)]]
in the frame (n, J n).  Checked exactly at rational points of the core for several choices of a1, a2.
"""
import sympy as sp

s, x, y = sp.symbols("s x y", real=True)
b, w0 = sp.symbols("b w0", real=True, nonzero=True)
Q = [s, x, y]


def metric(A, C, bval=b, w0val=w0):
    F = 1 + x
    Xv = sp.Matrix([y, bval * x])
    Kinv = sp.Matrix([[A, C], [C, (C**2 + w0val**2 / F) / A]])
    K = Kinv.inv()
    g = sp.zeros(3, 3)
    g[0, 0] = 1 / F + (Xv.T * K * Xv)[0, 0] / F**2
    for i in range(2):
        g[0, i + 1] = g[i + 1, 0] = -(K * Xv)[i, 0] / F
        for j in range(2):
            g[i + 1, j + 1] = K[i, j]
    return g, F, Xv


def christoffel(g, ginv):
    G = [[[0] * 3 for _ in range(3)] for _ in range(3)]
    dg = [[[sp.diff(g[i, j], Q[k]) for k in range(3)] for j in range(3)] for i in range(3)]
    for a in range(3):
        for bb in range(3):
            for c in range(3):
                G[a][bb][c] = sum(ginv[a, d] * (dg[d][c][bb] + dg[d][bb][c] - dg[bb][c][d]) for d in range(3)) / 2
    return G


def part1():
    A = sp.Function("A")(s, x, y)
    C = sp.Function("C")(s, x, y)
    g, F, Xv = metric(A, C)
    ginv = sp.simplify(g.inv())
    detg = sp.simplify(g.det())
    assert sp.simplify(detg - 1 / w0**2) == 0, detg
    Bv = sp.Matrix([F, Xv[0], Xv[1]])
    flat = sp.simplify(g * Bv)
    assert list(flat) == [1, 0, 0], flat
    # inverse metric as the lane states: g^{ss} = F, g^{si} = X^i, g^{ij} = K^{ij} + X^i X^j / F
    Kinv = sp.Matrix([[A, C], [C, (C**2 + w0**2 / F) / A]])
    assert sp.simplify(ginv[0, 0] - F) == 0
    for i in range(2):
        assert sp.simplify(ginv[0, i + 1] - Xv[i]) == 0
        for j in range(2):
            assert sp.simplify(ginv[i + 1, j + 1] - Kinv[i, j] - Xv[i] * Xv[j] / F) == 0
    sq = 1 / w0  # sqrt det g up to sign, constant
    divB = sum(sp.diff(sq * Bv[i], Q[i]) for i in range(3)) / sq
    assert sp.simplify(divB) == 0
    Bop = lambda f: sum(Bv[i] * sp.diff(f, Q[i]) for i in range(3))
    assert all(sp.diff(Bv[i], s) == 0 for i in range(3))  # [u, B] = 0, u = d_s
    assert sp.simplify(Bop(F) - y) == 0 and sp.simplify(Bop(y) - b * x) == 0
    grad = lambda f: ginv * sp.Matrix([sp.diff(f, q) for q in Q])
    W = sp.Matrix.hstack(grad(F), grad(y), Bv).det() / w0  # vol = ds dx dy / w0
    assert sp.simplify(W - w0) == 0, sp.simplify(W)
    lapF = sum(sp.diff(sq * grad(F)[i], Q[i]) for i in range(3)) / sq
    lane = sp.diff(A, x) + sp.diff(C, y) + b * x / F - y**2 / F**2
    assert sp.simplify(lapF - lane) == 0
    print("part 1 PASS: det g, g(B,.) = ds, div B = 0, [u,B] = 0, G = y, H = b x, W = w0, Delta F formula")
    return g, ginv, A, C


def hess_norm(g, ginv):
    Gm = christoffel(g, ginv)
    Hs = sp.Matrix(3, 3, lambda i, j: -Gm[0][i][j])   # Hess s = d d s - Gamma^c d_c s
    return sum(ginv[a, c] * ginv[bb, d] * Hs[a, bb] * Hs[c, d]
               for a in range(3) for bb in range(3) for c in range(3) for d in range(3)), Gm


def part2(g, ginv, A, C):
    # Replace first derivatives of A by symbols, check the dependence through B(A) only.
    As, Ax, Ay = sp.symbols("A_s A_x A_y")
    H2, _ = hess_norm(g, ginv)
    rep = {sp.Derivative(A, s): As, sp.Derivative(A, x): Ax, sp.Derivative(A, y): Ay}
    H2 = H2.subs(rep)
    F = 1 + x
    BA = F * As + y * Ax + b * x * Ay
    d_s, d_x, d_y = (sp.diff(H2, v) for v in (As, Ax, Ay))
    assert sp.simplify(F * d_x - y * d_s) == 0 and sp.simplify(F * d_y - b * x * d_s) == 0
    assert d_s != 0
    # at the core the equation Delta F - 2|Hess s|^2 = 0 has A_x-coefficient 1
    eq = Ax + sp.diff(C, y) + b * x / F - y**2 / F**2 - 2 * H2
    coef = sp.simplify(sp.diff(eq, Ax).subs({x: 0, y: 0}))
    assert coef == 1, coef
    print("part 2 PASS: first derivatives of A enter 2|Hess s|^2 only via B(A); d(eq)/dA_x = 1 on the core")


def ricci(g, ginv, Gm, pt):
    R = sp.zeros(3, 3)
    for bb in range(3):
        for d in range(3):
            R[bb, d] = sum(sp.diff(Gm[a][bb][d], Q[a]) - sp.diff(Gm[a][bb][a], Q[d]) for a in range(3)) \
                + sum(Gm[a][a][e] * Gm[e][bb][d] - Gm[a][d][e] * Gm[e][bb][a] for a in range(3) for e in range(3))
    return R.subs(pt)


def part3():
    bv, wv = sp.Rational(-3, 2), sp.Rational(2, 3)
    A = 3 + s / 5 + x / 3 - y / 7 + x * y / 5 + s * x / 11 + y**2 / 13
    C = sp.Rational(1, 2) + s / 3 + s**2 / 7 + x * s / 5
    g, F, Xv = metric(A, C, bv, wv)
    ginv = g.inv()
    H2, Gm = hess_norm(g, ginv)
    sq = 1 / wv
    gradF = ginv * sp.Matrix([0, 1, 0])
    lapF = sum(sp.diff(sq * gradF[i], Q[i]) for i in range(3)) / sq
    Bv = sp.Matrix([F, Xv[0], Xv[1]])
    for pt in ({s: 0, x: 0, y: 0}, {s: sp.Rational(1, 3), x: sp.Rational(1, 7), y: sp.Rational(-1, 5)},
               {s: 1, x: sp.Rational(-1, 9), y: sp.Rational(1, 4)}):
        Ric = ricci(g, ginv, Gm, pt)
        RBB = (Bv.subs(pt).T * Ric * Bv.subs(pt))[0, 0]
        lhs = sp.nsimplify(lapF.subs(pt))
        rhs = sp.nsimplify(2 * H2.subs(pt) + 2 * RBB)
        assert sp.simplify(lhs - rhs) == 0, (pt, lhs, rhs)
    print("part 3 PASS: Delta F = 2|Hess s|^2 + 2 Ric(B,B) at three rational points (exact)")


def part4():
    bv, wv = sp.Rational(-3, 2), sp.Rational(2, 3)
    A0 = 3 + s / 5 + s**2 / 9          # positive near s = 0
    C0 = sp.Rational(1, 2) + s / 3 - s**3 / 7
    kap2 = A0 / 4
    p = C0 / A0
    q = wv / A0
    tau = (sp.diff(p, s) - bv + p**2 + q**2) / (2 * q)
    kap = sp.sqrt(kap2)
    m1 = p - sp.diff(kap, s) / kap
    m2 = q - tau
    for a1, a2, a3 in ((0, 0, 0), (1 + s, -s / 2, 0), (sp.Rational(-2, 3) + s**2, 3 * s, s / 4)):
        A = A0 + x * a1 + y * a2 + x * y * a3 + x**2 / 5
        g, F, Xv = metric(A, C0, bv, wv)
        ginv = g.inv()
        Gm = christoffel(g, ginv)
        core = {x: 0, y: 0}
        # covariant derivative along the core (coordinate curve s, velocity d_s; |d_s| = 1 there)
        T = sp.Matrix([1, 0, 0])

        def nabla_T(V):  # V: vector field along the core, given as functions of s
            return sp.Matrix([sp.diff(V[a], s) + sum(Gm[a][0][c].subs(core) * V[c] for c in range(3))
                              for a in range(3)])
        gc = g.subs(core)
        ip = lambda U, V: (U.T * gc * V)[0, 0]
        assert sp.simplify(ip(T, T) - 1) == 0
        kvec = nabla_T(T)
        p1 = (ginv * sp.Matrix([0, 1, 0])).subs(core) / 2
        p2 = (ginv * sp.Matrix([0, 0, 1])).subs(core) / 2
        assert sp.simplify(kvec - p1) == sp.zeros(3, 1)
        # Frenet frame in g
        k2 = sp.simplify(ip(kvec, kvec))
        assert sp.simplify(k2 - kap2) == 0
        nvec = kvec / sp.sqrt(k2)
        dn = nabla_T(nvec)
        # binormal direction: the unit normal orthogonal to n (orientation by vol = ds dx dy / w0)
        perp = sp.Matrix([0, 0, 1]) - ip(sp.Matrix([0, 0, 1]), nvec) * nvec - ip(sp.Matrix([0, 0, 1]), T) * T
        mvec = perp / sp.sqrt(ip(perp, perp))
        sgn = sp.sign(sp.Matrix.hstack(nvec, mvec, T).det().subs(s, 0) / wv)  # det(n, m, T) = +1
        mvec = sgn * mvec
        tau_g = ip(dn, mvec)
        # normal Hessian of s on the core, in the frame (n, m)
        Hs = sp.Matrix(3, 3, lambda i, j: -Gm[0][i][j]).subs(core)
        hnn, hnm = (nvec.T * Hs * nvec)[0, 0], (nvec.T * Hs * mvec)[0, 0]
        for sv in (0, sp.Rational(1, 3), sp.Rational(-1, 2)):
            vals = [sp.nsimplify(sp.simplify(e.subs(s, sv))) for e in (tau_g - tau, hnn - m1, hnm - m2)]
            assert all(sp.simplify(v) == 0 for v in vals), (a1, a2, sv, vals)
    print("part 4 PASS: core curvature, Frenet torsion and normal Hessian of s in g equal the Euclidean level-2 "
          "values, independently of the normal derivatives of A")


if __name__ == "__main__":
    g, ginv, A, C = part1()
    part2(g, ginv, A, C)
    part3()
    part4()
    print("ALL PASS")
