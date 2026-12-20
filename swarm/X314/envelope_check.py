"""Exact local checks of the contour equations in envelope.md."""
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
    print("All checks passed over Q.")


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        print("stopped with no answer")
        sys.exit(3)
