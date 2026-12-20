"""Exact local checks for envelope.md and the curvature comparison in paired.md."""
import sys
import traceback
import sympy as sp


def check(name, expr):
    discrepancy = sp.cancel(expr)
    if discrepancy:
        raise ValueError(f"{name} discrepancy {discrepancy}")
    print(name, "passed")


def main():
    a, m, H, F, P, k, K, u, b, d, w, V, W, r = sp.symbols("a m H F P k K u b d w V W r")
    # K=kappa, k=K+d, V=T m, W=T H, u=mu
    k = d+K
    lam = a*k+V
    ap = P*a+K*(F-a*a)+d*H
    mp = -a*K*m+u*(F-a*a-m*m-H)-W/2
    dp = d*(u*m-lam-a*K)
    T_d = sp.Symbol("T_d")
    da = d*m
    Tap = (-P-2*a*K)*da+u*d*(F-a*a)+T_d*H+d*W
    check("commutator",dp*m+d*mp-Tap+lam*da-d*(P*m-3*W/2-u*H)+T_d*H)
    check("mean radial",ap-K*m*m-a*P-K*(F-a*a-m*m)-d*H)
    check("mean tangential",mp+K*m*a-u*(F-a*a-m*m)+u*H+W/2)
    c = sp.Symbol("c")
    J = {H:0, W:P*m/c}
    lp = 2*r**2*(a*K+u*m)*(F-a*a-m*m)+r**2*(2*a*a*P-2*a*ap-2*m*mp)
    check("momentum",lp.subs(J)-r**2*P*m*m/c)

    # Derivative in s of the regularized compatibility relation, after
    # factoring D0=s**j times a smooth unit. D is log-unit derivative
    # plus initial log-radius derivative.
    s, j, x, z, bs, es, D = sp.symbols("s j x z bs es D")
    chi = x*s+z*s*s/2
    c0 = j+sp.Rational(3,2)
    L = x*c0*(1+s*(b*V/m-2*b*d*m/a+3*bs+4*es))
    Df = sp.Rational(3,2)*sp.diff(chi,s)+chi*(j/s+D-4*bs-4*es)
    check("compatibility constant",sp.expand(L-Df).coeff(s,0))
    check("compatibility next",sp.expand(L-Df).coeff(s,1)/x-
          ((3*c0+4)*bs+(4*c0+4)*es+c0*b*(V/m-2*d*m/a)-D-(j+3)*z/(2*x)))
    Es = sp.Symbol("Es")
    Hs = chi/(b*(1+s*bs))**2/(Es*(1+s*es))**4
    THs = sp.diff(Hs,s)/(b*(1+s*bs))
    check("contour derivative 2",(sp.diff(THs,s)-(z/x-5*bs-8*es)*THs).subs(s,0))

    # paired.md section 6. Here B is speed, U azimuthal speed.
    B, U, h, gp = sp.symbols("B U h gp")
    g = a*P
    N = sp.Matrix([h/B, -a*m/(B*h), -a*U/(B*h)])
    Z = sp.Matrix([0, -U/h, m/h])
    Hess = sp.Matrix([[(gp + P*d*m*m)/a, -P*d*m, 0],
                      [-P*d*m, g*(K+d), 0], [0, 0, g*K]])
    H0 = h*h/B**2 * (gp/a - g*K - 3*g*g/B**2)
    X = H0 + P*d*(B**2*m**2-a*a*U**2)/(a*h*h)
    Y = 2*P*d*B*U*m/(h*h)
    def frame_check(name, expr):
        num = sp.cancel(expr).as_numer_denom()[0]
        rem = sp.rem(num, B**2-a*a-h*h, B)
        check(name, sp.rem(rem, h*h-m*m-U*U, h))
    frame_check("Jacobi diagonal difference",
                N.dot(Hess*N)-Z.dot(Hess*Z)-3*g**2*h**2/B**4-X)
    frame_check("Jacobi mixed term", 2*N.dot(Hess*Z)-Y)
    ratio = a*U/(B*m)
    check("strict curvature inequality", (X+ratio*Y)**2-X**2-Y**2-4*a*P*d*U**2*H0/h**2)
    check("curvature logarithmic derivative", H0 - h*h*P/B**2*(gp/g-a*K-3*a*g/B**2))
    print("All checks passed over Q.")


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        print("stopped with no answer")
        sys.exit(3)
