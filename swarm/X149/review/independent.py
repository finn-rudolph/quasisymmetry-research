"""Local algebra for the X149 review. No lane equations or code imported."""
from sympy import Function, Matrix, cancel, diff, sqrt, symbols


def check(label, *expressions):
    for expr in expressions:
        residual = cancel(expr)
        if residual != 0:
            raise ArithmeticError(f"{label}: {residual}")
    print("ok", label)


def endpoints():
    # Straight cylindrical gradient of t+a*v. Let g,j be v_t,v_r.
    # At a fixed physical time the variations are Y in r and W in v
    # (Eulerian). Solve simultaneously for the endpoint shifts at fixed tau.
    a, g, j, W, Y = symbols("a g j W Y")
    L, J = 1+a*g, a*j
    F = L**2+J**2
    dt, dr = Matrix([[L, J], [-J/L, 1]]).inv() * Matrix([-a*W, Y])
    dv = W+g*dt+j*dr
    check("endpoint v at fixed potential", dv - (W+j*Y)*L/F)
    # Vary the integral of dt/L directly at fixed physical limits, then
    # add the endpoint time terms. The bulk integrand differs from the
    # energy integrand by a total derivative and a constant.
    H = (g**2+j**2)/L
    check("bulk total derivative", 1/L - a*a*H - 1 + a*(g+j*J/L))
    end = (-a*(W+j*Y) + dt/L)/a**2
    check("endpoint in divided period", end+(1+1/F)*(W+j*Y)/a,
          (2+a*a*H)*L/F - (1+1/F))
    gap = cancel(((2+a*a*H)/L - (1+1/F)))
    check("excess multiplier in cyclic (5)", gap-(1+1/F)*J**2/L**2)


def loop():
    # Obtain the scalar equation by taking curl curl of an azimuthal
    # vector potential R^(-1/2) p(x) in physical cylindrical coordinates.
    R, z, a = symbols("R z a", positive=True)
    x = (R*R+z*z+a*a)/(2*a*R)
    p = Function("p")(x)
    u = symbols("u")
    A = p/sqrt(R)
    br, bz = -diff(A,z), diff(R*A,R)/R
    rot = diff(br,z)-diff(bz,R)
    f = Function("p")(u)
    legendre = diff((u*u-1)*diff(f,u),u)-3*f/4
    check("loop companion from curl curl", rot*R**2*sqrt(R)+legendre.subs(u,x),
          diff(R*br,R)/R + diff(bz,z))


def meridional_section():
    # Time = lifted potential angle n*chi. Differentiate the velocity
    # in (h,y,t) directly. At a reflection plane sin t = 0, cos t = 1.
    h, eta, u, ux, uy, C, S, d, v = symbols("h eta u ux uy C S d v")
    F = (1+u*C)**2/h**2+eta*(ux**2+uy**2)*S**2
    angular = (1+u*C)/(h**2*F)
    velocity = [eta*ux*S/F, eta*uy*S/F, angular]
    at = {S: 0, C: 1, u: h-1}
    section = lambda expr: cancel(expr.subs(at))
    Dt = lambda expr: C*diff(expr,S)-S*diff(expr,C)
    # At the plane only angular velocity survives. Transverse derivatives
    # of ux,uy multiply S^2 in dF, so no Hessian entries are needed.
    accel = [section(angular*Dt(z)) for z in velocity]
    grad = [diff(F,h)+ux*diff(F,u), uy*diff(F,u), Dt(F)]
    K = (section(angular**2*Dt(Dt(F))) +
         sum(section(g)*b for g,b in zip(grad,accel)))/2
    K = cancel(K.subs({ux: 1+d*v, uy**2: d*d*(1-v*v)}))
    check("potential-time curvature", K*h*h-(eta*(1+3*d*v+2*d*d)-1+1/h))


if __name__ == "__main__":
    try:
        endpoints()
        loop()
        meridional_section()
    except Exception as error:
        print("Unfinished.", error)
        raise SystemExit(3) from error
    print("All referee identities passed.")
