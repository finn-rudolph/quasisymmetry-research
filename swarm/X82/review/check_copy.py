"""Exact checks for X82. Run from the repository root through swarm/sw run."""
import sympy as sp


def require_zero(label, expression):
    value = sp.factor(expression)
    if value != 0:
        raise ArithmeticError(f"{label}: {value}")


def principal_plane():
    # In the definite case both signs of the transverse Hessian give the
    # same adjoints. Use its positive eigenvalue magnitudes a, b here.
    x, y, a, b = sp.symbols("x y a b")
    multipliers = (a**2*x**2 - b**2*y**2, 2*a*b*x*y)

    def weight(i, j):
        return sp.factorial(i)*sp.factorial(j) / (a**i*b**j)

    def pair(f, h):
        right = sp.Poly(h, x, y).as_dict()
        return sum(c*right.get((i, j), 0)*weight(i, j)
                   for (i, j), c in sp.Poly(f, x, y).terms())

    for degree in range(7):
        for i in range(degree + 1):
            q = x**i*y**(degree - i)
            for k in range(degree + 3):
                f = x**k*y**(degree + 2 - k)
                operators = (sp.diff(f, x, 2) - sp.diff(f, y, 2),
                             2*sp.diff(f, x, y))
                for op, mul in zip(operators, multipliers):
                    require_zero("Fischer adjoint", pair(op, q) - pair(f, mul*q))
    print("Both weighted Fischer adjoints, all monomial pairs in degrees 0 through 6: OK",
          flush=True)


def cartesian_propagation():
    # The physical derivative slots below are fixed Cartesian X,Y,Z.
    # The curve is a graph over Z. At Z=0 the axes are N,L,T.
    X, Y, Z = xyz = sp.symbols("X Y Z")
    kap = sp.Symbol("kappa", positive=True)
    tau, kap1 = sp.symbols("tau kappa1", real=True)
    A, D, E, H = sp.symbols("A D E H")  # normalized derivatives B_i,j / |B_axis|
    c, c1 = sp.symbols("c c1")
    hx = kap*Z**2/2 + kap1*Z**3/6
    hy = kap*tau*Z**3/6
    x, y = X - hx, Y - hy
    U = sp.diff(hx, Z) + A*x + D*y
    V = sp.diff(hy, Z) + E*x + H*y
    # B/B_Z = (U,V,1). The two covectors form a basis of its annihilator.
    u = sp.Matrix([1, 0, -U])
    v = sp.Matrix([0, 1, -V])

    def strain(p, q):
        # This lift imposes the kernel and trace exactly, at every point.
        return ((1 + V**2) * (p*u*u.T + q*(u*v.T + v*u.T))
                - ((1 + U**2)*p + 2*U*V*q) * v*v.T)

    def inc(S, i, j, k, l):
        def dd(a, b, f):
            return sp.diff(f, xyz[a], xyz[b]).subs(Z, 0)
        return (dd(k, l, S[i, j]) + dd(i, j, S[k, l])
                - dd(i, k, S[j, l]) - dd(j, l, S[i, k]))

    def check_leading(label, expression, degree, expected):
        terms = sp.Poly(expression, X, Y).terms()
        low = sum(coeff * X**i * Y**j for (i, j), coeff in terms if i + j <= degree)
        require_zero(label, low - expected)

    for m in range(1, 5):
        pc, qc = sp.symbols(f"p:{m+1}"), sp.symbols(f"q:{m+1}")
        P = sum(pc[i]*x**i*y**(m-i) for i in range(m+1))
        Q = sum(qc[i]*x**i*y**(m-i) for i in range(m+1))
        S = strain((1 + 2*Z)*P, (1 - 3*Z)*Q)
        p, q = P.subs(Z, 0), Q.subs(Z, 0)
        for i, j, target in [(0, 0, kap*sp.diff(p, X)), (0, 1, kap*sp.diff(p, Y)),
                             (1, 1, kap*(sp.diff(p, X) + 2*sp.diff(q, Y)))]:
            check_leading("two longitudinal slots", inc(S, i, j, 2, 2), m-1, target)

        # Build the surviving tensor on the moving curve in the fixed lab frame.
        # The Frenet N and L suffice through first order for this mixed component.
        # L is the normalized cross product of the first two curve derivatives.
        gamma = sp.Matrix([hx, hy, Z])
        velocity = gamma.diff(Z)
        cross = velocity.cross(velocity.diff(Z))

        def unit_jet(raw, norm0):
            e = raw.subs(Z, 0)/norm0
            d = raw.diff(Z).subs(Z, 0)/norm0
            return e + Z*(d - e*e.dot(d))

        tangent = unit_jet(velocity, 1)
        binormal = unit_jet(cross, kap)  # kappa is the positive curvature
        normal = binormal.cross(tangent).applyfunc(lambda f: f.subs(Z, 0) + Z*f.diff(Z).subs(Z, 0))
        xn = normal[0]*x + normal[1]*y
        amp = (c + c1*Z)*xn**m
        S = strain(2*normal[0]*binormal[0]*amp,
                   (normal[0]*binormal[1] + normal[1]*binormal[0])*amp)
        # Inc_{XZYY} has the sign opposite to equation (6) of X80.
        check_leading("mixed obstruction", inc(S, 0, 2, 1, 1), m-1,
                      m*(tau + D)*c*X**(m-1))
        print(f"Cartesian compatibility, m={m}: three curvature symbols and "
              "m*(tau+D)*c*X**(m-1) OK (D and E independent)", flush=True)


def pressure_seed():
    # Cylindrical orthonormal components (R, phi, z) with K=R e_phi.
    R = sp.Symbol("R", positive=True)
    z = sp.Symbol("z", real=True)
    psi = (R**2 - 4)**2/8 + 5*z**2/2
    flux = sp.sqrt(36 - 10*psi)
    K = sp.Matrix([0, R, 0])
    B = sp.Matrix([psi.diff(z)/R, flux/R, -psi.diff(R)/R])
    J = sp.Matrix([-B[1].diff(z), B[0].diff(z) - B[2].diff(R), (R*B[1]).diff(R)/R])
    grad_flux = sp.Matrix([psi.diff(R), 0, psi.diff(z)])
    for residual in [B.cross(K)-grad_flux, J.cross(B)+grad_flux,
                     J - (K + 5*B/flux)]:
        for component in residual:
            require_zero("Solovev equations", component)
    require_zero("div B", (R*B[0]).diff(R)/R + B[2].diff(z))
    require_zero("B.K", B.dot(K) - flux)
    core = {R: 2, z: 0}
    strength = sp.factor(B.dot(B))
    G = sp.factor(B[0]*strength.diff(R) + B[2]*strength.diff(z))
    W = (B[1]*(strength.diff(z)*G.diff(R) - strength.diff(R)*G.diff(z))).subs(core)
    b = B[1].subs(core)
    # N=-e_R, L=e_z, T=e_phi. The axis circle has zero torsion.
    upper = -B[0].diff(z).subs(core)
    lower = -B[2].diff(R).subs(core)
    nu = upper/b
    for expr in [lower - upper - J[1].subs(core), nu + psi.diff(z, 2).subs(core)/flux.subs(core),
                 W - 4*b**6*(sp.Rational(1, 2))**2*nu,
                 nu + sp.Rational(5, 6), W + sp.Rational(1215, 2)]:
        require_zero("Solovev axis", expr)
    print(f"Exact Solovev pressure equilibrium: upper={upper}, lower={lower}, "
          f"J_T={lower-upper}, b={b}, nu={nu}, W={W}.", flush=True)


if __name__ == "__main__":
    principal_plane()
    cartesian_propagation()
    pressure_seed()
    print("All exact checks passed.", flush=True)
