"""Exact fold identities for orthogonal.md. Raw Taylor coefficients, no solver."""
import sys
import traceback
import sympy as sp


def check(label, expr):
    val = sp.cancel(expr)
    if val != 0:
        raise ValueError(f"{label} left residue {val}")
    print(label, "passed")


def main():
    r, a, b, d, v, H, x, q, B = sp.symbols("r a b d v H x q B")
    j, k, f, g = sp.symbols("j k f g")  # Y2,Y3,H3,H4
    h = 1+H*r**2/2+f*r**3/6+g*r**4/24
    z = v+d
    # z0=-x*z and z2=q at the fold.
    z1 = z+a*H*z*r**2/2
    z2 = q+v*x*z*r
    x2 = -v*x*z-a*H/x
    X = x-q*r+x2*r**2/2
    Y = d*r+j*r**2/2+k*r**3/6
    # Clear all denominators before comparing coefficients.
    F = ((X*Y).diff(r)*h-X*Y*h.diff(r)-h**2*(d/x*X**2+B*Y**2)).expand()
    Xrhs = (X*X.diff(r)+h*(X*z2+a*h.diff(r))).expand()
    Yrhs = (Y*Y.diff(r)-h*(Y*z1-b*h.diff(r))).expand()
    for i in [0, 1]:
        check(f"X degree {i}", Xrhs.coeff(r, i))
    check("volume degree zero", F.coeff(r, 0))
    check("Y degree one", Yrhs.coeff(r, 1)-(b*H-d*v))
    check("Y2 from volume", F.coeff(r, 1)-x*j)
    check("H3 from Y", Yrhs.coeff(r, 2).subs(j, 0)-b*f/2)
    K = d*(3*H+v*z+(a*H+2*q**2)/x**2+2*B*d/x)
    check("Y3 from volume", F.coeff(r, 2).subs(j, 0)-x*(k-K)/2)
    G = 3*d*H*(d+a*z)+(v-3*d)*k
    check("H4 from Y", Yrhs.coeff(r, 3).subs({j:0, f:0})-
          (b*g-G)/6 - H*(b*H-d*v)/2)
    c, L, w = sp.symbols("c L w")
    # H4/c, with b = 1-a, n = 1/L**2 and w = (B/(ab))/L.
    expr = G.subs(k, K).subs(q**2, 1-(1+x**2)*z**2)
    expr = expr.subs({x:L/a, B:w*L*a*b, H:c*v, d:c*b})
    poly = sp.Poly(sp.cancel((expr/(b*c)).subs(b, 1-a)), a)
    if poly.degree() > 5:
        raise ValueError(f"degree {poly.degree()}")
    check("coefficient of a^5", poly.nth(5)-6*c**2*(w-c/L**2))
    check("coefficient of a^4 after substitution",
          poly.nth(4).subs(w, c/L**2)-15*c**2*v/L**2)
    print("All checks passed over Q.")


if __name__ == "__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        print("stopped with no answer")
        sys.exit(3)
