"""Algebraic checks of the variable profiles in fixed.md."""

from sympy import Function, Matrix, diff, factor, sqrt, symbols


def check(label, *expressions):
    for expr in expressions:
        error = factor(expr)
        if error != 0:
            print(label, "FAILED", error)
            raise SystemExit(3)
    print(label, "= 0")


def seed():
    R, s = symbols("rho psi")
    x = R**2
    P, K, a = (Function(name)(s) for name in ("P", "K", "a"))
    f = R*(K-P*x/2)
    c = x-a-f**2
    compatibility = (2*c*diff(f, s)-f*diff(c, s)-diff(c, R))/(2*R)
    rows = [K**2-1-a*diff(K, s)+diff(a, s)*K/2,
            (2*diff(K, s)+a*diff(P, s)-diff(a, s)*P/2-4*K*P)/2,
            -(diff(P, s)-3*P**2/2)/2]
    check("profile integrability", compatibility-sum(x**i*r for i,r in enumerate(rows)))
    check("isodynamic GS", diff(f, R)+f*diff(f, s)+diff(c, s)/2-f/R+x*P+diff(a, s)/2)
    v, e, u = symbols("v e u")
    # Divide by m L^2, then replace L^{-2} by its defining polynomial.
    cubic = u*(e**2+v+v**2/4)-v*(1-e**2)-u*(1-v/2-u)**2
    check("root factorization", cubic-(u+v)*(e**2-(u-1)**2))
    mat = Matrix([[2, -P/2], [a, -K/2]])
    check("profile determinant", mat.det()+K-a*P/2)


def insert():
    # Differentiate the physical cylindrical field directly, before using (1).
    R, z = symbols("rho z")
    s = Function("psi")(R, z)
    w, a, P = (Function(name)(s) for name in ("w", "a", "P"))
    I = sqrt(1+a*w**2)
    sr, sz = diff(s, R), diff(s, z)
    B = Matrix([-w*sz/R, w*sr/R, I/R**2])
    beta = Matrix([B[0], B[1], I])
    J = Matrix([diff(I, z), -diff(I, R),
                diff(beta[1], R)-diff(beta[0], z)])/R
    check("insert divergence", diff(R*B[0], R)+diff(R*B[1], z))
    check("insert tangency", B[0]*sr+B[1]*sz)
    err_strength = sr**2+sz**2+a-R**2
    err_gs = diff(sr, R)+diff(sz, z)-sr/R+R**2*P+diff(a, s)/2
    check("insert strength with seed residual", B.dot(beta)-w**2-1/R**2-w**2*err_strength/R**2)
    dp = P*w**2-w*diff(w, s)
    correction = (w**2*err_gs+w*diff(w, s)*err_strength)/R**2
    check("insert force with seed residuals",
          *(R*J.cross(B)-(dp-correction)*Matrix([sr, sz, 0])))


if __name__ == "__main__":
    seed()
    insert()
