"""Short identities supporting Proposition 11 and Theorem M."""
import sympy as sp
import sys
import traceback


def verify(label, expression):
    if sp.cancel(expression) != 0:
        raise ValueError(f"{label} failed, residue {sp.cancel(expression)}")
    print(label, "passed")


def main():
    j, b, e, c, k, l, w, v, G, C, S = sp.symbols("j b e c k l w v G C S")
    b0, e0 = (k*w-l*v)/(k-l), c*(w-v)/(k-l)
    rhs = j*(c*C+k*G)+w*(c*S+k*C)
    rhs2 = j*(c*C+l*G)+v*(c*S+l*C)
    gram = j*G+b0*C+e0*S
    verify("two-pass subtraction", rhs-rhs2-(k-l)*gram)
    verify("elimination", rhs-k*gram-(c*j+k*(w-b0))*C-(c*w-k*e0)*S)

    # Coefficients through order three for m and n, not differentiated at top order.
    t, r, H, K, L, X, s, J, Gamma = sp.symbols("t r H K L X s J Gamma")
    m2, m3 = sp.symbols("m2 m3")
    h = 1+H*t**2/2+K*t**3/6
    m = 1+m2*t**2/2+m3*t**3/6
    n = L*t-r*L*t**2/2
    zprime = s-H*r*t/(2*L)
    m_eq = (X*(1+r*t)*sp.diff(m, t)-2*h*(zprime*n+m*sp.diff(h, t))).expand()
    D = 2*J+b
    verify("m second", m_eq.coeff(t, 1)-X*m2+2*(s*L+H))
    verify("m third", (2*m_eq.coeff(t, 2)-X*(m3+3*r*m2)+2*K).subs(m2, 2*(s*L+H)/X))
    gr = ((J+Gamma*(h**2-1))*(m**2+n**2)+b*m+e).expand()
    g2, g3 = 2*gr.coeff(t, 2), 6*gr.coeff(t, 3)
    verify("fold equation two", X*g2.subs(m2, 2*(s*L+H)/X)/2-
           (D*(s*L+H)+J*X*L**2+Gamma*X*H))
    verify("fold equation three",
           X*(g3+3*r*g2).subs(m3, -3*r*m2+2*K/X)/2-
           ((D+Gamma*X)*K+3*Gamma*r*X*H))

    a, n0, f = sp.symbols("a n f")
    # At a degenerate fold s*d=-J*X*L and d=J-e.
    d = J-e
    val = (J*n0/(n0-1)+d*(s/((n0-1)*L*X)-1)-Gamma*X)
    verify("first change of Gram at arbitrary order", val.subs(s, -J*X*L/d)-e+Gamma*X)
    mu, u = sp.symbols("mu u")
    c0 = a*mu*(3-a*mu**2)*u/(1-a*mu**2)
    verify("logarithmic derivative", c0-u/mu-2*a*mu*u/(1-a*mu**2)+u*(1-a*mu**2)/mu)
    sh = -X*L**2-s*L/(1+X)
    lhs = (J*(s*L+H)/(1+X)+J*X*L**2+Gamma*X*H)
    verify("vertical arc obstruction", (lhs-X*H*(Gamma-J/(1+X))).subs(H, sh))
    print("All checks passed over Q.")


if __name__ == "__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        print("stopped with no answer")
        sys.exit(3)
