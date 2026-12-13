"""X156 referee. Curve variations and a curvature-parameter calculation.

No imports from the lane. All the identities are over Q or Q(i).
See REVIEW.md for the differential geometry and pole arguments.
"""
import sys
import traceback

import sympy as sp


def zero(label, *entries):
    for entry in entries:
        residual = sp.cancel(entry)
        if residual != 0:
            raise ValueError(f"{label} residual {residual}")
    print("OK", label, flush=True)


def derivative(speeds):
    return lambda a: sum(sp.diff(a, z)*v for z, v in speeds.items())


def variations():
    # c,d are the variations of the two normal first integrals.
    k, x, y, m, c, d, lm, gamma, vl = sp.symbols("k x y m c d lm gamma vl")
    xp, yp, xpp, ypp = sp.symbols("xp yp xpp ypp")
    w = k**2
    ds = derivative({k:k*x, m:2*y/w, x:xp, y:yp, xp:xpp, yp:ypp})
    tau = y+lm/2
    r = x*x+y*y
    E = r+w/4
    a, b = c/k, k*(d-c*m)
    # Unit tangent variation by differentiating a displaced curve.
    u = ds(a)-tau*b
    v = ds(b)+tau*a
    spin = (ds(v)+tau*u)/k
    dk = ds(u)-tau*v+k*c
    dtau = ds(spin)+k*v+tau*c
    dx = ds(dk/k)+c*x
    dy = dtau-(gamma*c+vl*(d-c*m))/2
    dE = 2*x*dx+2*y*dy+k*dk/2
    # Check the trace cancellation using material differentiation of DT.
    D = sp.Matrix([[0,0,0], [k, u.diff(c)+m*u.diff(d), u.diff(d)],
                   [0, v.diff(c)+m*v.diff(d), v.diff(d)]])*sp.diag(1,k,1/k)
    zero("velocity gradient, trace invariant and cubic contraction",
         D.trace(), D[2,1]-D[1,2]-lm,
         (D**2+D.T*D).trace()-4*E,
         (D.T*D**2).trace()+ds(w)/2)
    S = x*yp-y*xp+(E+r)*y
    G = (2*E**2+w**2/16-(xp-2*y*y)**2-(yp+2*x*y)**2-lm*S-lm**2*E/2)
    T = G/w-(lm-gamma/2)*y-m*ds(S)
    error = c*(4*x*ds(E)-ds(ds(E)))/w+(d-c*m)*((4*y-lm)*ds(E)-y*vl)
    zero("arbitrary curve variation, including off-energy corrections",
         dE+2*(c*T+d*ds(S))-c*(7*E/2-3*lm**2/8)-error)
    # All fourth powers suffice by polarization. The trace of (A u+B v)^3
    # uses its physical covector, without differentiating in a moving frame.
    A, B = sp.symbols("A B")
    cov = sp.Matrix([k*(A+m*B), B/k])
    poly = sp.Poly(sp.cancel(24*B*(a*cov[0]+b*cov[1])*cov.dot(cov)), A, B)
    weights = [poly.nth(4-j, j) for j in range(5)]
    zero("five quartic coefficients in any direction",
         weights[0], weights[1]-24*w*c, weights[2]-24*w*(d+2*m*c),
         weights[3]-24*w*(c*(m*m+w**-2)+2*d*m),
         weights[4]-24*w*d*(m*m+w**-2))


def curvature_parameter():
    # w as independent variable. Y(w) and its derivatives are free.
    w, E, Y, Yw, Yww, Ywww, speed, m = sp.symbols("w E Y Yw Yww Ywww N m")
    g, lm, C = sp.symbols("g lm C")
    r = E-w/4
    speed2 = 4*w**2*r-Y**2
    partial = derivative({w:1, Y:Yw, Yw:Yww, Yww:Ywww})
    dw = derivative({w:1, Y:Yw, Yw:Yww, Yww:Ywww,
                     speed:partial(speed2)/(2*speed), m:Y/(w**2*speed)})

    def reduce_norm(expr):
        num, den = sp.fraction(sp.cancel(expr))
        return sp.rem(num, speed**2-speed2, speed)/den

    x, y = speed/(2*w), Y/(2*w)
    dx, dy = speed*dw(x), speed*dw(y)
    S = reduce_norm(x*dy-y*dx+(E+r)*y)
    G = reduce_norm(g+w*w/16-(dx-2*y*y)**2-(dy+2*x*y)**2-lm*S)
    a = speed*dw(S)
    T = G/w-C*y-m*a
    phi = speed*dw(a)
    chi = speed*dw(T)+m*phi
    zero("w-parametrized moments without a moving-frame ansatz",
         S-r*Yw-Y/4, a-speed*r*Yww, G-g+(Yw+lm)*S,
         reduce_norm(w*chi/2+x*(G+C*w*(Yw-2*y)/2)
                     +(r*Yw+E*y+lm*r/2)*speed*Yww))
    i = sp.I
    A = -16*i*speed*r*Yww
    J = 16*g+A-4*(Yw+lm)*(Y+4*r*Yw)-8*C*Y
    z = m-i/w
    zero("untranslated polynomial comparison and drift sign",
         -4*dw(A)-64*i*phi/speed,
         -4*dw(J/w)+64*(chi-i*phi/w)/speed+4*i*dw(z)*A)


def square_branch():
    # U = Y^2/r, b = dU/dr. The nonlinear speed correction is kept.
    r, Y, U, b, bp, j = sp.symbols("r Y U b bp j")
    q = 1/(2*r)+b/(2*U)
    dr = derivative({r:1, Y:q*Y, U:b, b:bp})
    A = sp.cancel(j*Y*r*dr(dr(Y))).subs(Y**2, r*U)
    quad = sp.cancel(dr(Y)*(Y-r*dr(Y))).subs(Y**2, r*U)
    zero("square branch in U and dU/dr",
         A-j*(-U/4+(r*b+r*r*bp)/2-r*r*b*b/(4*U)),
         quad-U/4+r*r*b*b/(4*U))
    E, K, t, s = sp.symbols("E K t s")
    w = 4*(E-r)
    b0 = t+s*r
    J0 = K+w**2/2+(r*b0+r*r*s)/2
    system = sp.Poly(J0.diff(r)-b0/4, r)
    sol = sp.solve(system.all_coeffs(), [t,s], dict=True)
    if len(sol) != 1:
        raise ValueError(sol)
    zero("degree-zero balance at infinity, free constant K",
         b0.subs(sol[0])-64*E+64*r/7,
         sp.limit((J0.subs(sol[0])/w).diff(r), r, sp.oo)-sp.Rational(2,7))


if __name__ == "__main__":
    try:
        variations()
        curvature_parameter()
        square_branch()
        print("PASS")
    except Exception:
        traceback.print_exc()
        print("INCOMPLETE", file=sys.stderr)
        sys.exit(3)
