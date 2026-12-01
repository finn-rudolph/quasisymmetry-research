"""Exact coefficient checks used in result.md. Run with Python and SymPy."""

from pathlib import Path

import sympy as sp
from sympy.polys.domains import QQ_I
from sympy.polys.rings import ring


def original_polynomial(names):
    statement = Path(__file__).with_name("degenerate_axis.md").read_text()
    expression = statement.split("Phat = ", 1)[1].split("```", 1)[0].strip()
    return eval(expression, {"__builtins__": {}}, names)


def on_upper_plane(poly):
    # The first two ring variables are u,w. Impose uw=1 on monomials.
    terms = {}
    for (iu, iw, *rest), val in poly.items():
        index = (max(iu-iw, 0), max(iw-iu, 0), *rest)
        terms[index] = terms.get(index, 0) + val
    return poly.ring.from_dict(terms)


def reduced_moments():
    """Verify the bridge from the supplied polynomial on constant-energy arcs."""
    variables = "u,w,m,x,y,b,b1,b2,b3,d,g,f"
    algebra, u, w, m, x, y, b, b1, b2, b3, d, g, f = ring(variables, QQ_I)
    imaginary = QQ_I(0, 1)
    derivatives = {
        u: -2*u*x, w: 2*w*x, m: 2*u*y,
        x: (2*y-b)*y-w/4, y: (b-2*y)*x, b: b1, b1: b2, b2: b3,
    }

    def deriv(poly):
        return sum((poly.diff(var)*rhs for var, rhs in derivatives.items()), algebra.zero)

    def real_imag(poly, part):
        return algebra.from_dict({idx: getattr(val, part) for idx, val in poly.items()})

    names = dict(I=imaginary, u=u, m=m, aF=0, aG=0, dFG=d, dGG=g,
                 aFFF=f, aFF=0, eta=0)
    for prefix, jet in (("p", x+imaginary*y), ("q", x-imaginary*y)):
        for order in range(5):
            names[f"{prefix}{order}"] = jet
            if order < 4:
                jet = deriv(jet)
    polynomial = original_polynomial(names)

    r = x*x + y*y
    E = r+w/4
    j = (m*m+u*u)/2
    S = r*b+w*y/2
    H = 2*E**2-b*S
    a = r*b1
    C = u*deriv(a)+d*m+g*j
    F = d*m*m+g*m*j+d*j
    W = -2*u**2*(x*H+(r*b+E*y)*b1)
    assert not on_upper_plane(deriv(S)-a)
    assert not on_upper_plane(W-u*(deriv(u*H)-deriv(m)*a))
    assert not on_upper_plane(w*real_imag(polynomial, "y")-8*deriv(C))
    assert not on_upper_plane(real_imag(polynomial, "x")-4*f
                              -8*(deriv(W)-3*deriv(m)*C+deriv(F)))


def stretch_flux():
    names = "u,w,m,a,d,g,f,h,x0,x1,x2,x3,x4,y0,y1,y2,y3,y4"
    algebra, *variables = ring(names, QQ_I)
    u, w, m, a, d, g, f, h = variables[:8]
    x, y = variables[8:13], variables[13:18]
    imaginary = QQ_I(0, 1)
    derivatives = {u: -2*u*x[0], w: 2*w*x[0], m: 2*u*y[0]}
    derivatives.update(zip(x[:-1], x[1:]))
    derivatives.update(zip(y[:-1], y[1:]))

    def deriv(poly):
        return sum((poly.diff(var)*rhs for var, rhs in derivatives.items()), algebra.zero)

    substitutions = dict(I=imaginary, u=u, m=m, aF=a, aG=0, dFG=d, dGG=g,
                         aFFF=f, aFF=0, eta=0)
    for i in range(5):
        substitutions[f"p{i}"] = x[i]+imaginary*y[i]
        substitutions[f"q{i}"] = x[i]-imaginary*y[i]
    polynomial = original_polynomial(substitutions)
    imag = algebra.from_dict({idx: val.y for idx, val in polynomial.items()})

    G = x[0]**2+w/4
    E = G+y[0]**2
    r = E-w/4
    V = h+a*m
    Z = x[0]*y[1]-y[0]*x[1]
    S = Z+(E+r)*y[0]
    moment_terms = d*m+g*(m**2+u**2)/2
    C = (u*deriv(deriv(S))-3*V*(y[1]+2*x[0]*y[0])
         +a*u*(3*x[1]+(x[0]**2-11*y[0]**2)/2)+moment_terms)
    error = deriv(E)-w*V
    remainder = u*(-16*y[0]*deriv(deriv(error))
                   +32*(x[0]*y[0]-y[1])*deriv(error)+(16*Z-24*y[2])*error)
    assert not on_upper_plane(w*imag-8*deriv(C)-remainder)

    D = 2*x[0]**2+w/4-x[1]
    linear_part = deriv(deriv(x[0]*y[1]+D*y[0]))-3*deriv(deriv(G)*y[0])
    simplified = u*(linear_part+a*(3*x[1]+(x[0]**2+y[0]**2)/2))+moment_terms
    assert not on_upper_plane(C-simplified-3*u*deriv(y[0]*error))

    # At a simple time pole with w unbounded, x=2V in the residue field.
    boundary = dict(substitutions, u=0, p0=2*V+imaginary*y[0], q0=2*V-imaginary*y[0])
    for i in range(1, 5):
        boundary[f"p{i}"] = boundary[f"q{i}"] = 0
    assert original_polynomial(boundary) == 4*(f-9*V**2-3*h**2)


def constant_speed():
    """Check X59's two constant-speed coefficients used for the stretch case."""
    algebra, x, y, beta, ib, c, ic, Q, m0, f = ring(
        "x,y,beta,ib,c,ic,Q,m0,f", QQ_I)
    imaginary = QQ_I(0, 1)
    u, m = (c-y)*ib, m0-x*ib
    g = beta**2*(2*c**2+Q/4)*ic
    names = dict(I=imaginary, u=u, m=m, aF=-beta/2, aG=0, dFG=-m0*g,
                 dGG=g, aFFF=f, aFF=0, eta=0)
    for prefix, jet in (("p", x+imaginary*y), ("q", x-imaginary*y)):
        for i in range(5):
            names[f"{prefix}{i}"] = jet
            jet = 2*(c-y)*(x*jet.diff(y)-y*jet.diff(x))
    result = original_polynomial(names)
    mean = algebra.zero
    for index, coeff in result.items():
        exponent = index[0]
        if exponent % 2 == 0 and coeff.x:
            mean += (Q-y**2)**(exponent//2)*algebra.from_dict({(0, *index[1:]): coeff.x})
    expr = mean.as_expr()
    ys, bs, ibs, cs, ics, qs = (v.as_expr() for v in (y, beta, ib, c, ic, Q))
    coeff4 = expr.coeff(ys, 4).subs({ibs: 1/bs, ics: 1/cs})
    assert sp.cancel(coeff4+192*(cs*bs-2*cs**2*qs+qs**2)/bs**2) == 0
    coeff2 = expr.coeff(ys, 2).subs({ibs: 1/bs, ics: 1/cs})
    expected = 2*(32*cs**4-38*cs**2*qs+7*qs**2)/(qs*(2*cs**2-qs))
    assert sp.cancel(coeff2.subs(bs, qs*(2*cs**2-qs)/cs)-expected) == 0


def horizontal_moment_chart():
    r, E, n = sp.symbols("r E N", nonzero=True)
    U = sp.Function("U")(r)
    V = -32*E**2/U
    Y, Z = U+V*r, U-V*r
    B = Z**2*sp.diff(U, r)/U

    def moments(y):
        a = -sp.I*n*r*sp.diff(y, r, 2)
        j = 32*E**2 + sp.diff(y, r)*(y-r*sp.diff(y, r)) + a
        return a, j

    a, j = moments(Y)
    assert sp.cancel(a-r*n/(sp.I*Z)*(sp.diff(B, r)-Y*B**2/Z**3)) == 0
    assert sp.cancel(j-a-B+r*B**2/Z**2) == 0

    Z = sp.Function("Z")(r)
    Y = sp.sqrt(r)*Z
    B = Z*sp.diff(Z, r)
    j0 = n/(sp.I*Y)
    a, j = moments(Y)
    assert sp.simplify(a-j0*(-Z**2/4+r*B+r**2*sp.diff(B, r)-r**2*B**2/Z**2)) == 0
    assert sp.simplify(j-32*E**2-(1-j0)*Z**2/4
                       -j0*(r*B+r**2*sp.diff(B, r))+(1+j0)*r**2*B**2/Z**2) == 0

    w = 4*(E-r)
    b0 = 32*E-32*r/7
    j_part = r*b0+r**2*sp.diff(b0, r)
    assert sp.simplify(sp.diff(j_part, r)-b0/2-4*w) == 0
    assert sp.simplify((32*E**2+w**2/2+j_part).subs(r, E)-384*E**2/7) == 0

    m, u, d, g, c, k, t = sp.symbols("m u d g c k t", real=True)
    P = k+3*c*t-3*d*t**2/2-g*t**3/2
    phi = (c-d*m-g*(m*m+u*u)/2)/u
    psi = (k+2*c*m-d*(m*m+u*u)/2)/u
    zeta = m-sp.I*u
    assert sp.expand(psi+zeta*phi-P.subs(t, zeta)/u
                     -2*sp.I*sp.diff(P, t).subs(t, zeta)/3) == 0


def leading_balance_and_rod():
    """Check both dominant terms retained in the algebraic dimension argument."""
    r, w, E, x, y, b, Q, Q1 = sp.symbols("r w E x y b Q Q1")
    den = r*b+E*y
    H = 2*E**2-r*b**2-w*y*b/2
    num = -x*H-Q

    def base(f):
        return (-w*x*sp.diff(f, r)/2+2*x*w*sp.diff(f, w)
                +((2*y-b)*y-w/4)*sp.diff(f, x)+(b-2*y)*x*sp.diff(f, y)
                +Q1*sp.diff(f, Q))

    # den**3 times the arclength derivative of num/den when b'=num/den.
    numerator = (den*(den*base(num)-num*base(den))
                 +num*(den*sp.diff(num, b)-num*sp.diff(den, b)))
    remainder = sp.Poly(numerator+y*b**2*den**3+r*Q**2, Q, Q1)
    assert set(remainder.monoms()) == {(0, 0), (1, 0), (0, 1)}
    for powers, coefficient in remainder.terms():
        assert sp.degree(coefficient, b) <= (4 if powers == (0, 0) else 2)

    P0 = 2*w*y-b*w
    force_squared = (w/2-E)**2+w*(r-y**2+(y-b)**2)
    assert sp.expand(force_squared-(E**2-b*P0+w*(r+w/4-E))) == 0
    mixed = w*(y-b)+b*(w/2-E)
    assert sp.expand(mixed-P0/2+b*E) == 0

    # t=exp(asinh(chi*e1)), q=sqrt(r).
    q, t = sp.symbols("q t", positive=True)
    momentum = 4*sp.sqrt(2)*E*q*(t-1/t)
    for field in (sp.sqrt(2)*E/(q*t), -sp.sqrt(2)*E*t/q):
        assert sp.expand(q**2*field**2+momentum*field/4-2*E**2) == 0


def cyclic_lift():
    """Check the Routhian and the horizontal relative equilibria."""
    speed, shift, angular_speed, fiber_momentum = sp.symbols("h A omega J")
    lifted = (speed**2 + (angular_speed + shift)**2)/2
    assert sp.diff(lifted, angular_speed) == angular_speed + shift
    reduced = (lifted - fiber_momentum*angular_speed).subs(
        angular_speed, fiber_momentum - shift)
    assert sp.expand(reduced - (speed**2/2 + fiber_momentum*shift
                                - fiber_momentum**2/2)) == 0

    w, energy = sp.symbols("w E", positive=True)
    r = energy - w/4
    chi = w/(4*sp.sqrt(2)*energy)
    signed_ratio = sp.sqrt(2)*r/(energy*sp.sqrt(1+chi**2))
    horizontal_equation = (sp.diff(sp.asinh(chi), w)
                           + signed_ratio*sp.diff(sp.log(r/energy), w)/2)
    assert sp.simplify(horizontal_equation) == 0


def curvature_cubic():
    w, D, b, p0, wp = sp.symbols("w D b P0 wp")
    cubic = -w**3 + D*w**2 - 2*b*p0*w - p0**2
    g2 = D**2/12 - b*p0/2
    g3 = -D**3/216 + b*p0*D/24 + p0**2/16
    assert sp.expand(cubic.subs(w, D/3-4*wp) - 16*(4*wp**3-g2*wp-g3)) == 0

    t = sp.symbols("t", positive=True)
    scaled = cubic.subs({D: 4-t, b: sp.sqrt(t), p0: (8-4*t)/sp.sqrt(t)})
    assert scaled.subs({t: 3, w: -3}) == sp.Rational(20, 3)
    assert scaled.subs({t: 8, w: 2}) == 0


def circle_speed_equation():
    """Check the jet weights and leading speed coefficient for arbitrary constants."""
    parameters = "aF aG dFG dGG eta aFF aFFF".split()
    jets = [f"{prefix}{j}" for prefix in ("p", "q") for j in range(5)]
    labels = ["u", "m", *parameters, *jets]
    _, *variables = ring(",".join(labels), QQ_I)
    poly = original_polynomial(dict(zip(labels, variables), I=QQ_I(0, 1)))
    for powers in poly:
        has_parameter = any(powers[2:2+len(parameters)])
        weight = sum((j % 5 + 1)*n for j, n in enumerate(powers[-10:]))
        assert weight <= (3 if has_parameter else 6)

    ell, v, curvature, offset = sp.symbols("ell v k c")
    w = sp.Function("w")(ell)

    def derivative(f):
        return v*sp.diff(f, ell) - sp.diff(w, ell)*sp.diff(f, v)/2

    shape_moment = curvature*v**3/4 + (curvature*w+offset)*v/8
    flux = derivative(derivative(derivative(shape_moment))/w)
    leading = sp.Poly(flux, v).LC()
    assert sp.degree(flux, v) == 4
    assert sp.simplify(leading + curvature*sp.diff(sp.diff(w, ell, 2)/w, ell)/4) == 0

    k, momentum = (sp.Function(label)(ell) for label in ("k", "K"))
    general_moment = k*v**3/4 + momentum*v/8
    flux = derivative(derivative(derivative(general_moment))/w)
    assert sp.degree(flux, v) == 6
    assert sp.simplify(sp.Poly(flux, v).LC() - sp.diff(sp.diff(k, ell, 2)/w, ell)/4) == 0


if __name__ == "__main__":
    reduced_moments()
    stretch_flux()
    constant_speed()
    horizontal_moment_chart()
    leading_balance_and_rod()
    cyclic_lift()
    curvature_cubic()
    circle_speed_equation()
    print("All exact moment, branch, lift, leading-order, and constant-speed checks passed.")
