"""Internal exact checks for the identities used in the X145 exclusion proofs."""
import sympy as sp

I = sp.I


def check(expr, circle=None):
    num = sp.cancel(expr).as_numer_denom()[0]
    if circle is not None:
        x, y = circle
        num = sp.rem(num, x**2 + y**2 - 1, x)
    if sp.expand(num) != 0:
        raise AssertionError(sp.factor(num))


def closed_pressure():
    # w = exp(i N zeta). The unit common prefactor of the horizontal field drops out.
    w, a, b, d, e, E = sp.symbols("w a b d e E")
    def horiz(w):
        return a / w + d + I * e - b * w
    f = sp.expand(horiz(w) * horiz(1/w).subs(I, -I) + a*b*(w + 1/w)**2)
    check(f.coeff(w, 2))
    check(f.coeff(w, 0) - ((a+b)**2 + d**2 + e**2))
    amp = f.coeff(w, 1)
    check(amp - ((a-b)*d + I*(a+b)*e))
    power = sp.expand(amp * amp.subs(I, -I)).subs(e**2, E-(a+b)**2-d**2)
    check(power - (a+b)**2 * E + (a+b)**4 + 4*a*b*d**2)
    print("Arbitrary N: mean, N and 2N coefficients and fixed-E power OK")

    # Here w = exp(i (2 zeta + gamma)).
    u, v, om, eps, r, t = sp.symbols("u v Omega eps r t")
    z = (v*(w+1/w) + I*u*(w-1/w))/(2*om**2)
    bz = 2*I*om*w*sp.diff(z, w)
    fourth = sp.expand(bz**2).coeff(w, 2)
    mod = (u**2+v**2)/om**2
    check(fourth*fourth.subs(I, -I)-mod**2)
    circle = mod.subs({u: -om**2*eps/2+r*sp.cos(t), v: r*sp.sin(t)})
    check(sp.trigsimp(sp.diff(circle, t)) - eps*r*sp.sin(t))
    print("Stretched equilibria: fourth power and modulus derivative OK")


def confocal():
    # a,b are semiaxes. C,S are cos zeta,sin zeta. All coefficient symbols real.
    a, b, C, S = sp.symbols("a b C S", real=True)
    omega, K = a*C + I*b*S, b*C - I*a*S
    eps, sig, h = b**2-a**2, a*b, b**2+a**2
    D = (h+eps*(C**2-S**2))/2
    es = (b*C+I*a*S)/h
    et = -a*S+I*b*C
    check(K**2-omega.conjugate()**2-eps, (C, S))
    check(omega*K-sig-I*eps*S*C, (C, S))
    check(K*K.conjugate()-D, (C, S))
    check(et-I*K.conjugate())
    check(es.conjugate()*et-I*D/h, (C, S))
    # p,q are cos xi,sin xi. A,B are cosh nu,sinh nu.
    p, q, A, B, L, Y = sp.symbols("p q A B L Y", real=True)
    Z = -(L+I*Y)*(q*A+I*p*B)
    W = (L+I*Y)*(p*A-I*q*B)

    def trig(expr):
        for x, val in [(L, 1-Y**2), (A, 1+B**2), (p, 1-q**2)]:
            expr = sp.rem(sp.expand(expr), x**2-val, x)
        check(expr)

    X, T = sp.re(Z), sp.re(W)
    trig(X+q*A*L-p*B*Y)
    trig(X**2+Y**2-q**2-(p*A*Y-q*B*L)**2)
    trig(X**2+Y**2+T**2-A**2)
    trig(W*W.conjugate()-p**2-B**2)
    dot_omega = I*W/(2*K)
    dot_Xi = dot_omega*K+omega*omega.conjugate()*dot_omega.conjugate()/K
    check(dot_Xi-I*(W-omega*omega.conjugate()*W.conjugate()/(K*K.conjugate()))/2)
    trig(sp.re(-I*X*Z-I*W**2/2)-Y*L)
    print("Confocal geometry, domain bound, field strength and tangency OK")


def shear(sign):
    # Local displacements u=chi-chi*, w=zeta-zeta*, v=sigma-sigma*.
    # C=eps cos(2 zeta*), S=eps sin(2 zeta*), nu*=0 mod 2 pi i.
    # r=cos(xi*) and sign*k=sin(xi*). Keep h exact as a function of v.
    u, w, v, C, S, h, k, r, lam, sig = sp.symbols("u w v C S h k r lambda sigma")
    nu = (C*sp.sin(2*w) + S*(sp.cos(2*w)-1))/2
    sine = sign*k*sp.cos(v) + r*sp.sin(v)
    cosine = r*sp.cos(v) - sign*k*sp.sin(v)
    X = -sign*k*sp.cos(u)
    Y = sign*k*sp.sin(u)
    L = sp.sqrt(1 - Y**2)
    # Formal local expression for h with h(0)=h.
    hv = h * sp.sqrt(1 + (8*sig*v+4*v**2)/h**2)
    D = (hv + C*sp.cos(2*w) - S*sp.sin(2*w))/2
    vert = -sine*sp.cosh(nu)*L + cosine*sp.sinh(nu)*Y
    tor = (cosine*sp.cosh(nu)*L + sine*sp.sinh(nu)*Y)/(2*D)
    F = (cosine**2+sp.sinh(nu)**2)/(4*D) + vert**2/lam**2
    implicit = vert-X

    def jet(expr, *dirs):
        return sp.diff(expr, *dirs).subs({u: 0, w: 0, v: 0}) if dirs else expr.subs({u: 0, w: 0, v: 0})

    def eq(expr):
        check(expr, (k, r))

    eq(jet(implicit))
    eq(jet(implicit, v) + r)
    eq(jet(implicit, u))
    eq(jet(implicit, w))
    # Both implicit first derivatives are zero, so these are the complete second jets.
    vuu = -jet(implicit, u, u)/jet(implicit, v)
    vuw = -jet(implicit, u, w)/jet(implicit, v)
    eq(vuu+sign*k*r)
    eq(vuw-sign*k*C)
    D0 = jet(D)
    Fu, Fw = jet(F, u), jet(F, w)
    eq(Fu)
    eq(Fw - r**2*S/(4*D0**2))
    Fuu = jet(F, u, u) + jet(F, v)*vuu
    Fuw = jet(F, u, w) + jet(F, v)*vuw
    Gu = jet(L)*Fuu + jet(L, u)*Fu + jet(tor)*Fuw + jet(tor, u)*Fw
    target = k**2*r**2*h/(4*D0**2) + sign*k*r**3*sig/(4*D0**3) - 2*k**2/lam**2
    eq(Gu-target)
    b_chi = jet(vert)/lam * jet(-sp.asin(Y)/lam, u)
    c_chi = -D0/(lam*h*r)*jet(tor)
    eq(b_chi-k**2/lam**2)
    eq(c_chi+1/(2*lam*h))
    print(f"Shear section sign {sign:+d}: inverse derivatives, F jets, (BF)_chi, b_chi, c_chi OK")


def vacuum():
    # The root direction written in the moving frame, w=exp(i t).
    w, rho, x, y, h = sp.symbols("w rho x y h")
    z = rho*w
    N = sp.Matrix([1-z**2, I*(1+z**2), 2*z])
    er = sp.Matrix([(w+1/w)/2, (w-1/w)/(2*I), 0])
    et = sp.Matrix([-er[1], er[0], 0])
    ez = sp.Matrix([0, 0, 1])
    check(N.dot(N))
    check(N.dot(er) - w*(1-rho**2))
    check(N.dot(et) - I*w*(1+rho**2))
    check(N.dot(ez) - 2*z)
    check(N.dot(sp.Matrix([x, y, h])) - (x+I*y+2*h*z-(x-I*y)*z**2))
    print("Vacuum: null vector, moving frame and translation OK")

    # Use R=rho^m and P=rho^j. m=1 is the Lopez class.
    R, P, j, m, c, f = sp.symbols("R P j m c f")
    a = (1-R**2)/(1+R**2)
    b = 2*R/(1+R**2)

    def A(k):
        return k+m*a

    def D(k):
        return A(k)-m**2*b**2/k

    def p(k):
        return k*(k+m)+(2*k**2-4*m**2)*R**2+k*(k-m)*R**4

    K, H = c*R*P/(1+R**2), f*R/P/(1+R**2)
    linear = D(j)*K+D(-j)*H
    check(j*(1+R**2)**3*P/R*linear - c*P**2*p(j) + f*p(-j))
    check(linear.subs({j:m, P:R}) - 2*m*R**2*(1-R**2)*(c+f)/(1+R**2)**3)
    # Positive-frequency coefficients of the two components of X_t.
    normal = I*(A(j)*K-A(-j)*H)/2
    tangent = linear/2
    top = sp.Poly(sp.expand((normal**2+tangent**2)), c, f)
    for index, power, target in [((2,0), P**2*R**4, -2*m**2*(j+m)/j),
                                 ((0,2), R**4/P**2, 2*m**2*(m-j)/j),
                                 ((1,1), R**2, m**2-j**2)]:
        check(sp.cancel(top.coeff_monomial(index)/power).subs(R, 0)-target)
    check((normal**2+tangent**2).subs({j:m, P:R, f:0}) + 4*m**2*c**2*R**6/(1+R**2)**6)
    print("Vacuum: sparse polynomial, exceptional frequency, all three top terms OK")


if __name__ == "__main__":
    closed_pressure()
    confocal()
    shear(1)
    shear(-1)
    vacuum()
    print("PASS")
