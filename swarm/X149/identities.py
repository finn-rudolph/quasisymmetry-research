"""Exact internal algebra checks. This does not certify the analytic proofs."""
from sympy import symbols, cancel, diff, expand, discriminant, Rational as Q


def check(name, expression):
    if cancel(expression) != 0:
        raise ArithmeticError(f"mismatch in {name}: {cancel(expression)}")
    print(f"ok   {name}")


def section():
    # Sine section. Expand along q(t) through degree two at physical time 0.
    t, h, hz, hx, L, x, z, P = symbols("t h hz hx L x z P")
    jx, jz = h**2*x/L, h**2*z/L   # q'' from field flow
    hline = h + (hx*jx + hz*jz)*t**2/2
    axial = L + (P + x*jx + z*jz)*t**2/2
    F = (axial/hline)**2 + t**2*(x**2+z**2)
    K = cancel(diff(F, t, 2).subs(t, 0)/(2*L**2))
    check("finite section second potential derivative",
          K - (P/(h**2*L) + 2*(x*x+z*z)/L**2 - (hx*x+hz*z)/(h*L)))
    # For single.md scale gradients of the harmonic by 1/n.
    n, d, u, v = symbols("n d u v")
    one = K.subs({L: h, x: (1+d*u)/n, z: d*v/n, hx: 1/n,
                  hz: 0, P: 1-h})
    err = one*h**2 - ((2*d**2+3*d*u+1)/n**2-1+1/h)
    check("single harmonic section", expand(err).subs(v**2, 1-u**2))
    e = symbols("e")
    for alpha in (27, 11):
        if not discriminant(-6+alpha*e-47*e**2, e) < 0:
            raise ArithmeticError("quadratic sign")
    print("ok   strict sign of both upper quadratics")
    r, S, Pr, D, Ur, V, Y, eps = symbols("r S Pr D Ur V Y eps")
    # U + S Y = d r L at the crossing
    varied = K.subs({L: L+eps*D*r*L, h: 1+eps*D*r, hx: eps*D,
                     hz: 0, x: S+eps*(Ur+(-P-S/r)*Y), z: 0,
                     P: P+eps*(V+Pr*Y)})
    test = cancel(L**2 * diff(varied, eps).subs(eps, 0))
    check("linearized section with metric variation",
          test-(L*(V+Pr*Y-3*D*r*P)+4*S*(Ur+(-P-S/r)*Y-D*r*S)-D*S*L))
    # X-linear terms at highest degree, scaling by g
    g, ell, U0, V0, H0, H1 = symbols("g ell U0 V0 H0 H1")
    test = expand(S*test.subs({Y: (D*r*(1+ell*g)-(U0-D*r*ell*g/2))/S,
                               V: V0-D*r*P*g/2, Ur: H0+g*H1,
                               P: P*g, L: 1+ell*g}, simultaneous=True))
    check("highest-degree bending coefficient",
          test.coeff(g, 2)-D*r*ell*(3*Pr*ell-19*S*P)/2)


def pole():
    L, J, r, S, U, P, T = symbols("L J r S U P T")
    # P and T denote sum k^3 p X and sum k^3 q Z
    deriv = {r: J/L, L: U+J*S/L, J: S-J*(U+J/r)/L,
             S: -T+(J/L)*(P-S/r), U: -P-J*T/L}

    def along(expr):
        return sum(diff(expr, var)*val for var, val in deriv.items())

    b2 = L**2+J**2
    alpha = along(b2)/(2*b2)
    N = (L**2-J**2)*S-2*L*J*U-L*J**2/r
    check("waveform displacement numerator", b2*(along(J)-alpha*J)-N)
    u = (L**2-J**2)*S/(2*L*J)-J/(2*r)
    E = u+J*S/L
    check("pole time factor", alpha.subs(U, u)-E/L)
    target = ((L**2-J**2)*deriv[S]-2*L*J*deriv[U]
              -J**2*E/r+J**3/r**2)
    check("pole transversality derivative", along(N).subs(U, u)-target)
    check("pole leading coefficient",
          cancel(L**2*target.subs(P, P/L)).subs(L, 0)+J**3*P)
    check("even perturbation time derivative",
          along(alpha).subs({J: 0, U: 0}) - (-P/L+2*S*S/L**2))


def radial():
    r, k, X, Z = symbols("r k X Z")

    def dr(expr):
        return diff(expr, r)+k*Z*diff(expr, X)+(k*X-Z/r)*diff(expr, Z)

    w = -(r*X+k*r**2*Z)/2
    check("forced modified Bessel solution",
          dr(dr(w))+dr(w)/r-(1/r**2+k**2)*w + (k*Z+2*k**2*r*X))


if __name__ == "__main__":
    try:
        section()
        pole()
        radial()
    except Exception as exc:
        print(f"Unfinished. {exc}")
        raise SystemExit(3) from exc
    print("All internal algebra checks passed.")
