"""Exact local identities used in closed.md, rates.md, filling.md and winding.md.

Use jets at an arbitrary point.  This checks algebraic reductions, not the
analytic estimates, the smoothing of the polygon, or existence of a solution.
"""

from fractions import Fraction

from sympy import Function, Matrix, diff, factor, symbols


def check(label, *expressions):
    for expr in expressions:
        error = factor(expr)
        if error != 0:
            print(label, "FAILED", error)
            raise SystemExit(3)
    print(label, "= 0")


def surface():
    # Orient an orthonormal frame by X_t and X_t cross X_alpha.
    x, y, z, b, db, P, H, C, gt, ga = symbols("x y z b db P H C gt ga")
    T = Matrix([x, 0, 0])
    A = Matrix([y, z, 0])
    normal = Matrix([0, 0, 1])
    Tt = Matrix(symbols("Tt1:4"))
    Ta = Matrix(symbols("Ta1:4"))
    tangents = Matrix.hstack(T, A)
    metric = tangents.T * tangents
    area = x*z
    w = H/area
    Xs = w*normal + gt*T + ga*A
    check("determinant minus H", Xs.dot(T.cross(A)) - H)
    # n_t follows from differentiating both normal orthogonalities.
    nt = tangents * metric.inv() * Matrix([-Tt[2], -Ta[2]])
    K = 2*metric.inv()*tangents.T*nt/area
    L = metric.inv()[:, 1]
    F = Matrix([-db/b, 0]) - P/b**2*metric.inv()[:, 0]
    # w_t chosen so H_t vanishes. It drops out of the curl rows.
    area_t = normal.dot(Tt.cross(A) + T.cross(Ta))
    Xst = (-w*area_t/area*normal + w*nt + gt*Tt + ga*Ta
           + tangents*(F - H*K - C*L))
    Ht = Xst.dot(T.cross(A)) + Xs.dot(Tt.cross(A) + T.cross(Ta))
    check("volume derivative", Ht)
    # Exterior derivative of B.flat, including arbitrary tangential residual.
    Z = b*(Tt.dot(A) - Ta.dot(T))
    Rt = db*T.dot(T) + b*(Xst.dot(T) - Tt.dot(Xs))
    Ra = db*T.dot(A) + b*(Xst.dot(A) - Ta.dot(Xs))
    check("curl rows including transported tangential residual",
          Rt + P/b + ga*Z, Ra + b*C - gt*Z)
    current = Matrix([Z, -Ra, Rt])/H
    force = H*current.cross(Matrix([0, b, 0]))
    check("force minus dp and residual", *(force - Matrix([P + b*ga*Z, 0, b*Z])))


def layer():
    rho, z = symbols("rho z")
    r = Function("r")(rho, z)
    f, i, p = (Function(name)(r) for name in ("f", "i", "p"))
    rr, rz = diff(r, rho), diff(r, z)
    B = Matrix([-f*rz/rho, f*rr/rho, i/rho**2])
    beta = Matrix([B[0], B[1], i])
    J = Matrix([diff(i, z), -diff(i, rho),
                diff(beta[1], rho) - diff(beta[0], z)])/rho
    check("layer divergence and first integral", diff(rho*B[0], rho)
          + diff(rho*B[1], z), B[0]*rr + B[1]*rz)
    dstar = diff(rr, rho) + diff(rz, z) - rr/rho
    grad = Matrix([rr, rz, 0])
    gs = (f**2*dstar + f*diff(f, r)*(rr**2 + rz**2)
          + i*diff(i, r) + rho**2*diff(p, r))
    check("layer force minus dp plus GS times dr/rho^2",
          *(rho*J.cross(B) - diff(p, r)*grad + gs/rho**2*grad))
    check("pure poloidal reference curl",
          *(J.subs({i: 0, f: 1}).doit() - Matrix([0, 0, dstar/rho**2])))


def moments():
    # Normal variation of the signed curvature integral, keeping the total
    # arclength derivative explicit.  rho_ll = -kappa n_rho.
    r, dr, n, u, du, ddu, k, P = symbols("rho rho_l n_rho u u_l u_ll kappa P")
    us = u**2*(k-n/r) + P*r**2*u**3
    raw = 2*(u*n*k*u**2 + r*(-ddu-k**2*u)*u**2
             + 2*r*k*u*us + r*k*u**2*k*u)
    target = 4*(r*(u*du**2 + k**2*u**3) - k*n*u**3/3 + P*r**3*k*u**4)

    def dl(expr):
        return (dr*diff(expr, r) - k*n*diff(expr, dr)
                + du*diff(expr, u) + ddu*diff(expr, du))

    check("D_E derivative modulo exact meridian derivative",
          raw - target - dl(2*dr*u**3/3 - 2*r*u**2*du))
    raw_c = r*(2*P*r**4*k + 2*(dl(dl(r**2)) + (2*k**2+k*n/r)*r**2))
    check("C_0 at unit u modulo exact meridian derivative",
          raw_c - 4*r**3*k**2 - 2*P*r**5*k - dl(2*r**2*dr))

    # Derive the angle signs by taking oriented cross products on the polygon.
    polygon(Fraction(9, 2), Fraction(15, 4), False)
    polygon(Fraction(9), Fraction(6), True)


def polygon(R, a, decreasing):
    vertices = [(1, 0), (R, 0), (R, 5), (1, 5),
                (1, 4), (a, 4), (a, 3), (1, 3),
                (1, 2), (a, 2), (a, 1), (1, 1)]
    moments = [Fraction() for _ in (1, 3, 5, -3)]
    for j, (x, y) in enumerate(vertices):
        prev, post = vertices[j-1], vertices[(j+1) % len(vertices)]
        turn = (x-prev[0])*(post[1]-y) - (y-prev[1])*(post[0]-x)
        quarter = Fraction(1 if turn > 0 else -1, 4)
        for index, power in enumerate((1, 3, 5, -3)):
            moments[index] += quarter*Fraction(x)**power
    good_signs = moments[1] == 150 if decreasing else moments[1] < 0 < moments[2]
    if not (moments[0] == 0 and good_signs and moments[3] > 0):
        print("polygon signs FAILED", moments)
        raise SystemExit(3)
    print("right", R, "limiting polygon moments F1, F3, F5, F(-3) =", *moments)


def twist():
    # winding.md (4), before taking the last average.  R is the scalar
    # denoted by calligraphic R, not a rotation generator.
    g, h, j, l, R, zeta, D, qbar = symbols("g h j l R zeta D Qbar")
    et = Matrix([1, 0])
    S = Matrix([[g, h], [h, j]])
    L = S[:, 1]
    lam = Matrix([1, l])
    V = S*lam
    Q = lam.dot(V)
    K = Matrix(symbols("K1:3"))
    Ka = Matrix(symbols("A1:3"))
    U = K-R*L
    deta = D*et-U
    r = zeta*(qbar*et-V)
    dQ = (-deta[0]*Q - 2*lam.dot(deta)*V[0]
          - lam.dot(K)*V[0] - lam.dot(Ka)*V[1])
    dD = lam.dot(-r[0]*U-U[0]*r+(Ka+R*S[:, 0])*r[1])
    common = U[0]*Q+lam.dot(U)*V[0]-(lam.dot(Ka)+R*V[0])*V[1]
    # Q and V^t both average to Qbar, lambda.U and U^t to D.
    check("twist dQ integrand", dQ-common+D*(Q+2*V[0]))
    check("twist dD integrand", dD-zeta*(common-qbar*(lam.dot(U)+U[0])))
    check("twist correction minus zeta Qbar D",
          zeta*(-2*qbar*D)-zeta*(-3*qbar*D)-zeta*qbar*D)
    # Elimination in the layer (6), with j0 the derivative at fixed M.
    i, f, M, N, j0, eta, q, V0 = symbols("i f M N j0 eta q V0")
    a = i*eta*q/(f**2*M**2)
    Mv = V0/(1+a*N)
    iv = j0-eta*q*Mv/M**2
    check("twist layer pressure correction", -i*iv/f**2 + i*j0/f**2 - a*Mv)
    check("twist layer mean equation", Mv-V0+a*N*Mv)


if __name__ == "__main__":
    surface()
    layer()
    moments()
    twist()
