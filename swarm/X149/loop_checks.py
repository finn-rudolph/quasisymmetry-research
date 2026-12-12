"""Internal checks of local loop and toroidal equations over rational functions."""
from sympy import symbols, sqrt, cancel, diff, Matrix, Rational as Q


def check(name, expr):
    parts = list(expr) if isinstance(expr, Matrix) else [expr]
    for part in parts:
        if cancel(part) != 0:
            raise ArithmeticError(f"{name} failed, residual {cancel(part)}")
    print(f"ok   {name}")


def circle():
    R, z, a, x, b, C, S = symbols("R z a x b C S", positive=True)
    arg = (R**2+z**2+a**2)/(2*a*R)
    check("loop squared parameter gradient",
          diff(arg, R)**2+diff(arg, z)**2-(arg**2-1)/R**2)
    check("loop meridional parameter Laplacian",
          diff(arg, R, 2)+diff(arg, z, 2)-2*arg/R**2)
    # b denotes a*sqrt(x^2-1) on a fixed-argument meridian.
    # Use gradients in the form x_R=(R-ax)/(aR), x_z=z/(aR).
    dx, dz = (R-a*x)/(a*R), z/(a*R)
    BR = Matrix([[0, -dz/sqrt(R)]])
    Bz = Matrix([[Q(1, 2)/R**Q(3, 2), dx/sqrt(R)]])
    A = Matrix([[0, 1], [Q(3, 4)/(x**2-1), -2*x/(x**2-1)]])
    # dB=B wedge A dx in position coordinates.
    dB = Bz.diff(R)+Bz.diff(x)*dx-BR.diff(z)-BR.diff(x)*dz
    flat = dB-(BR*dz-Bz*dx)*A
    check("loop primitive row flatness",
          flat.applyfunc(lambda t: cancel(t).subs(z**2, 2*a*R*x-R**2-a**2)))
    pullback = -b*S*BR+b*C*Bz
    target = Matrix([[b*C/2, b*b/a]])/R**Q(3, 2)
    check("loop meridian one-form coefficients",
          (pullback-target).applyfunc(
              lambda t: cancel(t.subs({R: a*x+b*C, z: b*S})).subs(S**2, 1-C**2)))


def torus():
    # Scale factors (a/D,a/D,a sinh(eta)/D). Remove constants and divide
    # the scalar Laplacian by the leading scale D^2/a^2.
    u, s, c, t, l, j = symbols("u s c t l j")
    D = u-c
    P, Pu, Puu = symbols("P Pu Puu")
    # eta derivative, u=cosh eta, s=sinh eta
    def deta(f):
        return diff(f, u)*s+diff(f, s)*u+diff(f, P)*Pu*s+diff(f, Pu)*Puu*s
    # xi derivative of the coefficient of exp(i l xi)
    def dxi(f):
        from sympy import I
        return -t*diff(f, c)+c*diff(f, t)+I*l*f
    f = sqrt(D)*P
    lhs = (deta(deta(f))+(u/s-s/D)*deta(f)+dxi(dxi(f))
           -t/D*dxi(f)-j*j/s**2*f)
    rhs = (u*u-1)*Puu+2*u*Pu-(l*l-Q(1, 4)+j*j/(u*u-1))*P
    q = cancel(lhs/sqrt(D)-rhs)
    check("toroidal separation", q.subs({s**2: u**2-1, t**2: 1-c**2}))


if __name__ == "__main__":
    try:
        circle()
        torus()
    except Exception as exc:
        print(f"Unfinished. {exc}")
        raise SystemExit(3) from exc
    print("All loop and toroidal identities passed.")
