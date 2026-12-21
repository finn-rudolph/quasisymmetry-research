"""Exact internal checks for ellipse.md and poloidal_ellipse.md.
SW_MEM_GB=2 SW_THREADS=1 SW_ULIMIT=1 swarm/sw run X335 swarm/X335/check_ellipse.py
"""
import sys

import sympy as sp

C, S = sp.symbols("C S")


def normal(expr):
    top, bot = sp.fraction(sp.cancel(expr))
    if S in bot.free_symbols:
        raise ValueError(f"Unexpected denominator {bot}")
    top = sp.rem(top, S**2+C**2-1, S)
    return sp.expand(top/bot)


def verify(label, *expressions):
    for expr in expressions:
        residual = normal(expr)
        if residual != 0:
            print("FAIL", label, sp.factor(residual))
            sys.exit(3)
    print("PASS", label)


def ds(expr, values):
    return sum(value*sp.diff(expr, variable) for variable, value in values.items())


def dt(expr):
    return C*sp.diff(expr, S)-S*sp.diff(expr, C)


def even(expr):
    return normal(expr).subs(S, 0)


def odd(expr):
    return normal(expr).coeff(S)


def verify_orbit():
    # Componentwise acceleration and magnetic force.
    u, v, k, e, f = sp.symbols("u v k e f")
    x = k+u*(C+e)+v*(S+f)
    D = 1+e*C+f*S
    verify("central acceleration numerator", D*dt(dt(x))-dt(D)*dt(x)+x-k)
    up, vp, kp, ep, fp = sp.symbols("up vp kp ep fp")
    w = {u: up, v: vp, k: kp, e: ep, f: fp}
    W = dt(dt(x))*ds(x, w)-dt(x)*ds(dt(x), w)
    verify("ellipse bracket only has degrees 0 and 1",
           W + (u*C+v*S)*ds(k+u*e+v*f, w) + u*up + v*vp)
    z = sp.Symbol("z")
    for j in (2, 3):
        F = dt(x)**2
        y, yp = sp.symbols("y yp")
        high = y*z**j*W-sp.I*j*y*z**j*dt(x)*ds(x, w)+F*yp*z**j
        high = sp.expand(high.subs({C: (z+1/z)/2, S: (z-1/z)/(2*sp.I)}))
        X1 = (u-sp.I*v)/2
        verify(f"inverse speed coefficient at {j}+2",
               high.coeff(z, j+2) + X1**2*yp - j*y*X1*ds(X1, w))


def verify_winding():
    A, d, g, e, k, l, m, j, b, p = sp.symbols("A d g e k l m j b p")
    Ap, dp, gp, ep, kp = sp.symbols("Ap dp gp ep kp")
    D = 1+e*C
    F = A-d*C**2-2*g*C*S
    R = A*(C+e)**2+(A-d)*S**2+2*g*(C+e)*S
    z = k+l*(C+e)+m*S
    rho2 = R-(z-k)**2
    rates = {A: Ap, d: dp, g: gp, e: ep, k: kp, l: j*l, m: j*m}
    def deriv(expr):
        return ds(expr, rates)
    H = deriv(rho2)*dt(z)-dt(rho2)*deriv(z)
    J = even(H).coeff(C, 3)
    K = odd(H).coeff(C, 2)
    # The third harmonics are tested in the phase where l,m have fixed ratio.
    verify("highest volume harmonics",
           J - (m*(dp-2*j*d)+2*l*(gp-2*j*g)),
           K - (-l*(dp-2*j*d)+2*m*(gp-2*j*g)))
    eq = (2*p*D**3+2*b*F*D+deriv(F)*D-2*F*deriv(D)
          + deriv(R)+2*(z-k)*kp)
    verify("tangential tension",
           D*dt(F)-2*F*dt(D)+dt(R))
    verify("second and third force harmonics",
           even(eq).coeff(C, 2)-2*(3*p*e**2-b*d),
           odd(eq).coeff(C, 1)+4*b*g,
           even(eq).coeff(C, 3)-(2*p*e**3-2*b*e*d-dp*e+2*d*ep),
           odd(eq).coeff(C, 2)-(-4*b*g*e-2*gp*e+4*g*ep))

    subs = {g: 0, gp: 0, dp: 2*j*d, kp: 0}
    H0 = even(H).subs(subs)
    verify("active pressure even volume",
           H0 - m*(2*j*A*e+2*((Ap-j*A)*e+A*ep)*C**2
                     +(Ap*(1+e**2)+2*A*e*ep)*C))
    subs = {b: 0, p: 0, ep: j*e, dp: 2*j*d, gp: 2*j*g}
    verify("remaining constant-speed-profile force equations",
           eq.subs(subs) - ((2+e**2)*Ap+2*j*(A*e**2-d)+2*kp*l*e
                            + C*(3*e*Ap+2*kp*l)+S*(6*j*g*e+2*kp*m)))

    # Circle case in a vertical phase, z=k+h(S+f).
    h, f, fp, hp = sp.symbols("h f fp hp")
    D = 1+e*C+f*S
    z = k+h*(S+f)
    R = A*(1+e**2+f**2+2*e*C+2*f*S)
    rates.update({h: hp, f: fp})
    eq = 2*b*A*D+Ap*D-2*A*deriv(D)+deriv(R)+2*(z-k)*kp
    verify("circle force",
           eq - ((2*b*A+3*Ap)*(e*C+f*S)+2*kp*h*(S+f)
                 + 2*b*A+(2+e**2+f**2)*Ap+2*A*(e*ep+f*fp)))
    alpha, beta = sp.symbols("alpha beta")
    U = A+alpha*h*C+beta*h*S
    z0 = beta*h*h/A
    z = k+z0+h*S
    rates[k] = 0
    verify("circle volume at constant focus",
           deriv(U)*dt(z)-dt(U)*deriv(z)
           - (alpha*h*hp+h*(Ap-beta*deriv(z0))*C+alpha*h*deriv(z0)*S))

    E, Y, a, r, L, M, gam = sp.symbols("E Y a r L M gam")
    R = a*(1+E)**2+2*gam*(E+E**2+Y**2)*Y
    k = -3*gam*(E**2+Y**2)/(2*M)
    z = k+L*(E+E**2+Y**2)+M*Y
    rho2 = R-(z-k)**2
    H = sp.expand((rho2.diff(E)*z.diff(Y)-rho2.diff(Y)*z.diff(E))/2)
    part = H.subs(L, 0)
    verify("odd volume at inclined axes",
           (part-part.subs(Y, -Y))/2 - gam*Y*(M*(1-E)-3*a*(1+E)/M))
    verify("odd volume at orthogonal axes",
           H.subs(gam, 0)-a*(1+E)*(M+2*L*Y))


def verify_kepler():
    e, r, a, Z, L = sp.symbols("e r a Z L")
    D = 1+e*C
    t = D/r
    W = (1-e**2)/r
    A = L/r**2+Z/r
    d = L*e**2/r**2
    R = A*(C+e)**2+(A-d)*(1-C**2)
    F = A-d*C**2
    Q = L*r/2+r**3*F/(2*D**2)
    verify("first integrals in exterior",
           R - (L*t**2+2*Z*t-Z*W),
           Q - (L/t+Z/(2*t**2)))
    verify("cancellation of derivatives in the force",
           *(2*t**3*Q.diff(v)+R.diff(v)-3*t*Z.diff(v)+(Z*W).diff(v)
             for v in (r, e, Z, C)))

    d, w, u, v, f, g = sp.symbols("d w u v f g")
    A1 = f*(C+e)+g-d*S*w
    A2 = f*d*S-e*S*g/d+(C+e)*w
    H2 = (A1*d*C+A2*S)
    verify("in-plane determinant with d^2=1-e^2",
           sp.rem(sp.expand(d*(H2-D*(d*f+(C-e)*g/d+e*S*w))),
                  d**2+e**2-1, d))
    h, t, i, j, k, l = sp.symbols("h t i j k l")
    # h=f^eta, t=f^zeta, i=de^eta, j=de^zeta, k=w^eta, l=w^zeta
    area = ((d*h+(C-e)*i/d+e*S*k)*(C+e)
            + (d*t+(C-e)*j/d+e*S*l)*d*S)
    verify("orientation area coefficients",
           even(area).coeff(C, 1)-d*h, odd(area).coeff(C, 1)-j-e*k,
           odd(area).coeff(C, 0)-d**2*t+e*j-e**2*k,
           even(area).coeff(C, 2)-i/d+e*d*l)


def verify_poloidal():
    x, z, a, b, c, ap, bp, cp, app, bpp, cpp = sp.symbols(
        "x z a b c ap bp cp app bpp cpp")
    Q = z*z+a*x*x+b*x*z+c*x+1
    F = Q/x
    L = ap*x+bp*z+cp
    M = app*x+bpp*z+cpp
    U, V = Q.diff(x), Q.diff(z)
    eq = ((F.diff(x, 2)+F.diff(z, 2)-F.diff(x)/x)*L**2
          - 2*L*(F.diff(x)*ap+F.diff(z)*bp)
          + M*(F.diff(x)**2+F.diff(z)**2))
    E = ((2-4*a)*x-3*(b*z+c))*L**2-2*x*L*(ap*U+bp*V)+M*(U**2+V**2)
    verify("implicit vacuum equation on conic",
           sp.rem(sp.fraction(sp.cancel(x**2*eq-E))[0], Q, z))
    v = sp.rem(E.subs({b: 0, bp: 0, bpp: 0}), Q.subs(b, 0), z).expand()
    verify("axis-aligned vacuum coefficients",
           v.coeff(x, 0)+3*c*cp**2-(c**2-4)*cpp,
           v.coeff(x, 1) - ((2-4*a)*cp**2-8*c*ap*cp+(c**2-4)*app+4*(a-1)*c*cpp),
           v.coeff(x, 3) - ((2-8*a)*ap**2+4*a*(a-1)*app))
    A, B, D = sp.symbols("A B D")
    t = A*c*c+B*c+D
    cp2 = 3*c/(c*c-4)
    poly = v.subs({a: t, ap: t.diff(c), app: t.diff(c, 2)+cp2*t.diff(c),
                   cp: 1, cpp: cp2})
    poly = sp.cancel((c*c-4)*poly).expand()
    verify("quadratic and pencil contradictions",
           poly.coeff(x, 1).coeff(c, 3)-3*B,
           poly.subs(A, 0).coeff(x, 3).coeff(c, 3)-4*B**3)


if __name__ == "__main__":
    verify_orbit()
    verify_winding()
    verify_kepler()
    verify_poloidal()
    print("All ellipse algebra checks passed.")
