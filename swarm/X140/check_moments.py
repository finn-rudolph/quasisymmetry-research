"""X140 exact arithmetic check of both moment identities, retaining quadratic G.

Run from the repository root:
    SW_THREADS=1 swarm/sw run X140 swarm/X140/check_moments.py

This is an internal check of the written algebra, not evidence that the geometric
reduction to the algebra is valid. Arbitrary k!=0, no conditions on x, y or E'.
"""
import sys
import sympy as s


def check(name, residual):
    for expr in residual if isinstance(residual, s.MatrixBase) else [residual]:
        r = s.cancel(expr)
        if r != 0:
            raise ArithmeticError(f"{name} failed: {r}")
    print("PASS", name, flush=True)


def main():
    k, x, y, m, alpha, beta = s.symbols("k x y m alpha beta")
    dx, ddx, dddx, dy, ddy, dddy = s.symbols("dx ddx dddx dy ddy dddy")
    w, r = k**2, x*x+y*y
    nu = 1/w
    rules = {k: k*x, x: dx, dx: ddx, ddx: dddx, y: dy, dy: ddy, ddy: dddy,
             m: 2*nu*y+alpha}

    def d(f):
        return sum(s.diff(f, v)*g for v, g in rules.items())

    E = r+w/4
    p, q = dx-2*y*y, dy+2*x*y
    S = x*q-y*p+w*y/4
    H = 2*E**2+w**2/16-p**2-q**2
    Tmom = nu*H-m*d(S)
    om = s.Matrix([[0, -k, 0], [k, 0, -y], [0, y, 0]])
    A = s.Matrix([[0, k, 0], [k, -x, -y], [0, -y, x]])
    C0 = A.applyfunc(d)+om*A-A*om
    D = A*A+C0
    check("C0", C0-s.Matrix([[-2*w, 2*k*x, 2*k*y], [2*k*x, 2*w-p, -q], [2*k*y, -q, p]]))
    check("D0", D-s.Matrix([[-w, k*x, k*y], [k*x, 3*w+r-p, -q], [k*y, -q, r+p]]))
    V, U = (A*A).trace(), (A*A*A).trace()
    check("trace identity", d(V)+U-2*d(E))

    # Quadratic G = A2 X^2 + beta X Y with X_1=k a, Y_1=b/k+m k a.
    # Trace imposes w(A2+beta*m)=4E'. A2 need not be differentiated.
    A2 = 4*nu*d(E)-m*beta
    Ghalf = s.Matrix([[0, 0, 0], [0, 4*d(E), beta/2], [0, beta/2, 0]])
    C1k = Ghalf-D.applyfunc(d)-(om+A)*D-D*(om+A).T
    a = d(q)+2*y*(r+p-w)+beta/2
    b = -d(r+p)-2*x*(r+p)
    check("k C1", C1k-s.Matrix([[2*w*x, k*(2*w-p), -k*q],
                                 [k*(2*w-p), -b-2*w*x, a], [-k*q, a, b]]))
    C2k = s.Matrix.vstack(k*C0[2, :], C1k[2, :],
                          s.Matrix([[k*C0[2, 2], C1k[2, 2], -k*C0[2, 0]-C1k[2, 1]]]))
    check("k C2", C2k-s.Matrix([[2*w*y, -k*q, k*p], [-k*q, a, b], [k*p, b, -2*w*y-a]]))

    jV = 2*(A*C2k).trace()
    jU = 3*(A*A*C2k).trace()
    lV = 2*nu*(A*C1k).trace()
    lU = 3*nu*(A*A*C1k).trace()
    check("binormal V", jV+4*d(S)+3*d(w*y)-8*y*d(E)+2*x*beta)
    check("binormal U", jU-3*d(d(w*y))-3*w*beta/2)
    check("normal V", lV+2*V+9*r+3*p-6*w-27*E+4*nu*H
          +nu*(8*x*d(E)+2*d(d(E))+2*y*beta))
    check("normal U", lU-3*(d(2*r+p)+2*x*p-4*w*x))
    check("binormal Laplacian", d(jV)+jU+4*d(d(S))-8*d(y*d(E))+2*beta*dx-3*w*beta/2)
    comp = d(lV-m*jV)+2*d(V)+alpha*jV+lU-m*jU
    form = d(21*E-4*Tmom-nu*(8*x*d(E)+2*d(d(E))+2*y*beta)
             -8*m*y*d(E)+2*m*x*beta)+3*w*A2/2+alpha*(-4*d(S)+8*y*d(E)-2*x*beta)
    check("companion Laplacian", comp-form)

    # Cross-check both geometric cubic traces. The normal form of Y has one
    # still free second derivative at a point, denoted t11 here.
    a0, b0, t11 = s.symbols("a0 b0 t11")
    A3, B3, C3, D3 = s.symbols("A3 B3 C3 D3")
    X1, Y1 = k*a0, b0/k+m*k*a0
    X2 = D[1, 1]*a0**2/2+D[1, 2]*a0*b0+D[2, 2]*b0**2/2
    t12, t22 = 1-nu*D[1, 1]+m*D[1, 2], -nu*D[1, 2]+m*D[2, 2]
    Y2 = t11*a0**2/2+t12*a0*b0+t22*b0**2/2
    det = s.diff(X1+X2, a0)*s.diff(Y1+Y2, b0)-s.diff(X1+X2, b0)*s.diff(Y1+Y2, a0)
    check("linear area", s.Matrix([det.subs({a0: 0, b0: 0})-1,
          s.diff(det, a0).subs({a0: 0, b0: 0})-k, s.diff(det, b0).subs({a0: 0, b0: 0})]))
    G2 = A2*X1**2+beta*X1*Y1
    G3 = (A3*X1**3+B3*X1**2*Y1+C3*X1*Y1**2+D3*Y1**3
          +2*A2*X1*X2+beta*(X1*Y2+X2*Y1))
    lap = s.diff(G3, a0, 2)+s.diff(G3, b0, 2)-k*s.diff(G2, a0)
    n = m*m+nu*nu
    binormal = w*(2*B3+4*m*C3+6*n*D3)-16*q*d(E)+beta*(-2*w+2*r+4*p)
    normal = (w*(6*A3+4*m*B3+2*n*C3)+2*A2*(8*w+4*r-2*p+2*m*w*q)
              +beta*(3*t11+m*(9*w+3*r-5*p)-(nu-4*m*m*w)*q))
    check("physical cubic binormal", k*s.diff(lap, b0)-binormal)
    check("physical cubic companion", s.diff(lap, a0)/k-m*k*s.diff(lap, b0)-normal)
    # For zero Hessian, A2=beta=alpha=0 and E'=0, these are X62 (1).
    j = n/2
    c, d0, g, k0 = -B3/8, C3/4, 3*D3/4, -3*A3/8
    check("X62 C", -(2*B3+4*m*C3+12*j*D3)/16+d0*m+g*j-c)
    check("X62 K", -(6*A3+4*m*B3+4*j*C3)/16-2*m*c+d0*j-k0)


if __name__ == "__main__":
    try:
        print("SymPy", s.__version__)
        main()
    except Exception as error:
        print("INCOMPLETE:", error, file=sys.stderr)
        sys.exit(3)
    print("All identities passed.")
