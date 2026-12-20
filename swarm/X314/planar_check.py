"""Exact internal algebra checks for planar-jet and the associated arguments."""
import sys
import sympy as sp


def zero(expr):
    value = sp.factor(sp.cancel(expr))
    if value != 0:
        raise ValueError(f"nonzero expression {value}")


def jet():
    # Keep K,H independent as formal coordinates in their two-dimensional space.
    t, A, B, C, a, K, H = sp.symbols("t A B C a K H", nonzero=True)
    chi = t**2-B*t+A*C
    g = chi.diff(t)/(2*chi)
    h = (A*K+t*H)/a
    G = (B-t)*K+C*H
    phi = a*K/H
    da = lambda f: f.diff(t)+a*g*f.diff(a)
    alpha = a**2*(1+g*(B-t))/A
    psi = alpha*K/H
    G2 = (a*g*C-t*alpha/a)*K
    bracket = lambda f, u: f.diff(K)*u.diff(H)-f.diff(H)*u.diff(K)
    zero(h*phi+G-(A*K**2+B*K*H+C*H**2)/H)
    zero(bracket(h, G)-chi/a)
    zero(h*psi+G2-(G*da(phi)-da(G)*phi))
    mixed = alpha*chi/a**2 - bracket(h, G2)+bracket(G, da(G))
    zero(mixed*A-(4*A*C-B**2)/2)
    print("Rank-one coefficients, comparison and discriminant agree.")


def offset():
    a, f, u, v, w, h = sp.symbols("a f u v w h", nonzero=True)
    # h is the angular-independent evaluation of H2, w is a'/a.
    # G(t), G'(t), G''(t) evaluate to f, u, v respectively.
    ph = -u*a/h
    pt = -a*(v+2*w*u)/(2*h)
    zero(2*ph*(-2*w*h/a)/2+2*(h/a)*pt+v)
    zero((f*pt-u*ph)*h/a+(f*v+2*w*f*u-2*u**2)/2)
    print("Pencil-center coefficient agrees.")


def support():
    p, b, alpha, t = sp.symbols("p b alpha t", nonzero=True)
    s = p**2
    c = p*(s-alpha)/b
    t2 = 1-c**2
    v = -b*t/(3*s-alpha)
    x = p*c-v*t
    y = p*t+v*c
    zero(x.subs(t**2, t2)-(2*s**2*(s-alpha)+b*b)/(b*(3*s-alpha)))
    zero(y-2*p**3*t/(3*s-alpha))
    zero(sp.factor(y**2).subs(t**2, t2)-4*s**3*(b*b-s*(s-alpha)**2)/(b*b*(3*s-alpha)**2))
    zero(y*p/v+2*s**2/b)
    print("Dependent support parameter and fractional-order terms agree.")


def wronskian():
    r, a, b, D, d, dp, v, w, U = sp.symbols("r a b D d dp v w U", nonzero=True)
    # The trace has r'=a, r''=b and D'=0. Vary r,r',D by v,w,d D.
    energy = D**2*(r*r+a*a)/(2*r**4)
    variation = v*energy.diff(r)+w*energy.diff(a)+d*D*energy.diff(D)
    U = D**2*(r*b-r*r-2*a*a)/r**5
    zero((variation+dp-U*v)*r**4/D**2-(a*w-b*v+d*(r*r+a*a)+dp*r**4/D**2))
    print("Force Wronskian agrees.")


if __name__ == "__main__":
    try:
        jet()
        offset()
        support()
        wronskian()
    except Exception as exc:
        print("Check failed", repr(exc), flush=True)
        sys.exit(3)
    print("All exact checks completed.")
