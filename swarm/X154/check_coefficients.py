"""Exact internal checks of coefficients. This does not certify the PDE argument.

Run with SW_MEM_GB=2 swarm/sw run X154 swarm/X154/check_coefficients.py
The recurrent divergence calculation starts in the transverse moving frame.
No external algebra beyond SymPy is needed.
"""
from __future__ import annotations

from math import comb

import sympy as sy

I = sy.I
checks = 0


def verify_zero(expr):
    global checks
    value = sy.cancel(sy.expand(expr))
    if value != 0:
        raise ValueError(f"nonzero identity residual {value}")
    checks += 1


def transverse_system():
    """Use [D,X_i] and the transport blocks of the moving-frame equations."""
    x, y, r, alpha, beta, delta, eps, c, h, p2 = sy.symbols(
        "X Y r alpha beta delta epsilon c h p2"
    )
    # x,y formal transverse derivatives. r=b*tau, h=b*curvature.
    # M_{ij}=<e_i, nabla_{e_j} B>.  The frame rotation along B has
    # N,L block [[0,-r],[r,0]].  Longitudinal commutators add only
    # first derivatives of u when taking D of the divergence.
    M = sy.Matrix([[alpha, beta], [delta, eps]])
    rotation = sy.Matrix([[0, -r], [r, 0]])
    commutator = rotation - M
    output = -M - rotation
    p = sy.Matrix([x, y])
    u, z, v, w = sy.symbols("u z v w")
    pair = sy.Matrix([v, w])
    # Terms with order zero in u are not needed for this symbol check.
    Dpair = -p * u + output * pair - sy.Matrix([2 * h * p2 * z, 0])
    Dp = commutator.T * p
    lap = p.dot(p)
    shear = p.dot(M * p)
    Dlap = 2 * p.dot(Dp)
    # E4=-D(div V), omitting terms of degree <=1 in derivatives of u
    # and zero-order terms of the undifferentiated solution.
    first = -(Dp.dot(pair) + p.dot(Dpair))
    verify_zero(first - lap * u - 2 * p.dot(M * pair) - 2 * h * p2 * x * z)
    verify_zero(Dlap + 2 * shear)

    k = beta + r
    A1, Dc, Dk = sy.symbols("A1 Dc Dk")
    Dz = w + eps * z  # plus a multiple of u
    Du = c * v + A1 * u + c * k * z
    DDu = Dc * v + c * Dpair[0] + A1 * Du + (Dc * k + c * Dk) * z + c * k * Dz
    # DDu is read modulo the unknown zero-order term in u.
    DDu = sy.expand(DDu).subs(u, 0) - c * x * u
    verify_zero(DDu.diff(w) - 2 * c * r)
    verify_zero(DDu.diff(v) - Dc - c * (A1 - alpha))
    verify_zero(
        DDu.diff(z) - (Dc*k + c*Dk + c*k*(A1+eps) - 2*c*h*p2)
    )

    # Second equation E5 at order 2.
    second = lap * Du + Dlap * u + (first - lap*u).subs(
        {v: -x*u, w: -y*u, z: 0}, simultaneous=True
    )
    verify_zero(second - (lap * Du - 4 * shear * u))

    # D E5, keeping the terms of order 2 on v,w,z and the order 3
    # term -c X Delta u.  The other new order-2 terms are in u only.
    third = Dlap * Du + lap * DDu - 4 * shear * Du
    cubic = -c * x * lap * u
    third = third - cubic + c * x * (first - lap*u)
    third = sy.expand(third.subs(u, 0))

    # D E6 at order 3, eliminating a derivative of Delta u.
    fourth = third.subs({v: -x*u, w: -y*u, z: 0}, simultaneous=True)
    fourth += (x * DDu.diff(v) + y * DDu.diff(w)) * lap * u
    verify_zero(fourth - 4 * c * x * shear * u)

    for sign in [1, -1]:
        e2 = I * sign
        lam = (alpha - eps) + e2 * (beta + delta)
        verify_zero(third.subs({v: 1, w: e2, z: 0, x: 1, y: e2}) + 4*c*lam)
        verify_zero(fourth.subs({x: 1, y: e2, u: 1}) - 4*c*lam)

    # Exact real columns at any degree j. Apply the symbol to homogeneous
    # streams z=E*xi^j, v=-k*z, w=W*xi^j+j*k*E*xi^(j-1)*eta.
    # Divide by j*(j-1)*xi^(j-2), and put t=eta/xi.
    j, t, E, W = sy.symbols("j t E W")
    subs_xx = {v: -k*E, w: W+(j-2)*k*E*t, z: E}
    subs_xy = {v: 0, w: k*E, z: 0}
    col = third.subs({x: 1, y: 0}).subs(subs_xx)
    col += third.coeff(x, 1).coeff(y, 1).subs(subs_xy)
    verify_zero(col.diff(W) - 2*c*k)
    verify_zero(col.diff(t) - 2*c*k**2*(j-2)*E)
    # When p2=0, Y(D^2 H) = D(c*k)+(A1+eps)*c*k.
    G_L = Dc*k + c*Dk + (A1+eps)*c*k
    remainder = (col.diff(E).subs({t: 0, p2: 0}) - G_L)
    verify_zero(remainder - k * (-DDu.diff(v) + 2*c*(eps-alpha)))
    print("Moving-frame divergence: E4, E5, both E6 complex and real columns, E7 verified.")
    print("Real W and E*(eta/xi) coefficients:", sy.factor(col.diff(W)),
          sy.factor(col.diff(t).diff(E)))


def circular_field():
    """Compute D^j of the divergence at the circular field by the product rule."""
    rho, A = sy.symbols("rho A", positive=True)
    speed = A/rho**2
    c = A**2/rho**3
    u, v, w = [sy.Function(name)(rho, sy.Symbol("y")) for name in ("u", "v", "w")]
    y = sy.Symbol("y")
    transport = {
        u: c*v,
        v: sy.diff(u, rho)+2*u/rho,
        w: -sy.diff(u, y),
    }

    def D(expr):
        # D=speed * partial_phi. On transverse slots use ordinary
        # commutation with partial_phi, rather than a [D,X] formula.
        out = 0
        variables = list(expr.atoms(sy.Derivative))
        for term in variables + [u, v, w]:
            multiplier = expr.coeff(term)
            if not multiplier:
                continue
            if term in transport:
                new = transport[term]
            else:
                new = speed * sy.diff(transport[term.expr]/speed, *term.variables)
            out += multiplier*new
        return sy.expand(out)

    residual = -sy.diff(v, rho)+sy.diff(w, y)-2*v/rho
    first = -D(residual)
    second = D(first)
    lap = lambda f: sy.diff(f, rho, 2) + sy.diff(f, y, 2)
    verify_zero(first - lap(u) - 6*sy.diff(u, rho)/rho - 6*u/rho**2)
    verify_zero(second - c * (lap(v) + 4*sy.diff(v, rho)/rho + 2*v/rho**2))
    third = sy.expand(D(second) - c*sy.diff(first, rho))
    cx = third.coeff(sy.diff(u, rho, 2))
    cy = third.coeff(sy.diff(u, y, 2))
    verify_zero(cx - cy - 2*c/rho)
    for term in third.atoms(sy.Derivative):
        if term.derivative_count > 2:
            raise ValueError(f"unexpected derivative {term}")
    fourth = D(third)
    dx = fourth.coeff(sy.diff(v, rho, 2))
    dy = fourth.coeff(sy.diff(v, y, 2))
    verify_zero(dx - dy - 2*c*c/rho)
    print("Circular divergence: Delta u and Delta v reductions verified.")
    print("Circular E6 and E7 harmonic coefficients:", sy.factor(cx-cy), sy.factor(dx-dy))

    # Relation at harmonic degree m for the unit circle.
    m, P, lam, a = sy.symbols("m P lambda a")
    upper_u = -(dx-dy).subs({rho: 1, A: 1})*a/(4*lam*(m+1))
    upper_v = (cx-cy).subs({rho: 1, A: 1})*upper_u/(4*lam)
    frequency = sy.factor(lam**2*(m+1)*(-upper_u + P*upper_v)/a)
    verify_zero(frequency - lam/2 + P/4)
    print("Unit circular leading coefficients for i*n*lambda^2:", frequency)


def angular_cross():
    """Check mixed derivatives in (26), (27), (69), including powers of rho."""
    rho, l, C, Cy = sy.symbols("rho l C C_y")
    a, z, zr = sy.symbols("a Z Z_r")
    ar, ay = (1+l*l)*a/rho, l*l*z/rho
    zy = -ar
    cross_a = sy.diff(ar, a)*ay - sy.diff(ay, rho) - sy.diff(ay, z)*zr
    verify_zero(cross_a.subs(zr, (l*l+2)*z/rho))
    zr = ay + 2*z/rho + C/l
    cross_z = sy.diff(zy, rho) + sy.diff(zy, a)*ar - sy.diff(zr, z)*zy - Cy/l
    verify_zero(cross_z - 2*(1+l*l)*a/rho**2 + Cy/l)
    print("Cylinder: both mixed-derivative identities verified.")


def first_possible_term():
    """Test the full signed twist column and the degree-two resonance."""
    a, beta, c, f, m, x, y, l = sy.symbols("a beta c f m x y l")
    s, q = a*x + beta*y, c*x + a*y
    p = sy.Function("p")(x, y)
    # Formal partial_x Z=m f x^(m-1), parametrized by
    # u0=x^(m-2) so no branch conventions for symbolic powers enter.
    u0 = sy.Symbol("u0")
    zx = m*f*x*u0
    T1 = q*zx - q*p
    T2 = -s*zx - s*p
    rhs = sy.diff(T2, x) + sy.diff(T2, u0)*(m-2)*u0/x - sy.diff(T1, y)
    Lp = s*sy.diff(p, x) - q*sy.diff(p, y)
    expected = m*f*((m+1)*a*x + (m-1)*beta*y)*u0
    verify_zero(rhs + Lp + expected)
    col = (l+3*a)*x + beta*y
    mode = l*col + s*sy.diff(col, x) - q*sy.diff(col, y)
    verify_zero(sy.expand(mode).coeff(y) - 2*beta*(l+a))
    print("First possible Taylor degree: (83) and the m=2 resonance coefficient verified.")


def meridian_signs():
    """Check cylindrical curl, pressure and defect signs directly."""
    rho, y = sy.symbols("rho y")
    psi = sy.Function("psi")(rho, y)
    profile = sy.Function("A")(psi)
    b = sy.Matrix([sy.diff(psi,y)/rho, profile/rho, -sy.diff(psi,rho)/rho])
    k = sy.Matrix([0, rho, 0])
    grad = sy.Matrix([sy.diff(psi,rho), 0, sy.diff(psi,y)])
    current = sy.Matrix([-sy.diff(b[1], y), sy.diff(b[0], y)-sy.diff(b[2], rho),
                         sy.diff(rho*b[1], rho)/rho])
    star = sy.diff(psi,rho,2) + sy.diff(psi,y,2) - sy.diff(psi,rho)/rho
    aprime = sy.diff(profile, psi)
    for entry in b.cross(k)-grad:
        verify_zero(entry)
    for entry in current + aprime*b - k*(star+profile*aprime)/rho**2:
        verify_zero(entry)
    for entry in current.cross(b)+(star+profile*aprime)*grad/rho**2:
        verify_zero(entry)
    verify_zero(current.dot(k) - 2*b[2] - (star+2*sy.diff(psi,rho)/rho))
    print("Meridian: signed B cross K, current, force and ordinary Laplacian verified.")


def polynomial_columns():
    """Verify the particular vector polynomial in (55) for symbolic j."""
    j, i, zb, z = sy.symbols("j i zb z")
    # v=zb*z^(j-1), w=i*zb*z^(j-1)+2*i*z^j/j in (xi,eta)
    # where z=xi+i*eta.  Here i is the imaginary unit after substitution.
    v = zb * z**(j-1)
    w = i * zb * z**(j-1) + 2*i*z**j/j
    div = sy.diff(v,z) + sy.diff(v,zb) + i*(sy.diff(w,z)-sy.diff(w,zb))
    verify_zero(sy.powsimp(sy.expand(div.subs(i, I)), force=True))
    verify_zero(sy.expand(4*sy.diff(v,z,zb) - 4*(j-1)*z**(j-1)/z))
    # Core cubic trace obstruction of continuation.md, with completely
    # free matrices except for the required projection coefficients.
    x, y, b, f, e, c = sy.symbols("x y beta f e c")
    m11, m21, m22, m13, G, pt, zt = sy.symbols("m11 m21 m22 m13 G P_T z_T")
    W = e*x**3
    v = -b*W
    w = 3*b*e*x**2*y + f*x**3
    t = zt*W
    trace = (m11*sy.diff(v,x) + b*sy.diff(w,x) + m13*sy.diff(t,x)
             + m21*sy.diff(v,y) + m22*sy.diff(w,y))
    obs = sy.expand(G*sy.diff(W,x,2) + pt*sy.diff(t,x,2) + 2*c*sy.diff(trace,x))
    verify_zero(obs.coeff(y) - 12*c*b**2*e)
    verify_zero(obs.subs(e,0).coeff(x) - 12*c*b*f)
    print("Particular lift and fifth-order trace obstruction verified.")


def tensor_contractions():
    """Check real symmetric tensor contractions in (75) and (78)."""
    a, b, c, d, f = sy.symbols("a b c d f")
    t = [a, b, c, d, f]
    def contract(signs, shift=0):
        terms = [sy.Integer(1)]
        for sign in signs:
            nxt = [sy.Integer(0)]*(len(terms)+1)
            for ix, q in enumerate(terms):
                nxt[ix] += q
                nxt[ix+1] += I*sign*q
            terms = nxt
        return sy.expand(sum(q*t[shift+ix] for ix, q in enumerate(terms)))
    verify_zero(contract([1,1]) - (a-c+2*I*b))
    verify_zero(contract([1,1], 1) - (b-d+2*I*c))
    verify_zero(contract([1,1,-1,-1]) - (a+2*c+f))
    verify_zero(contract([1,1])+contract([1,1],2) - (a-f+2*I*(b+d)))
    # For three width-d subspaces, use a small symbolic control at their
    # minimal dimension. General directness is proved in the text.
    for width in (0, 1, 2, 3):
        deg = 3*(width+1)-1
        block = sy.Matrix([
            [comb(deg-b, k-b)*q**(k-b) if k >= b and q != 0
             else int(k == b) for q in (I,-I,0) for b in range(width+1)]
            for k in range(deg+1)
        ])
        if sy.expand(block.det()) == 0:
            raise ValueError(f"dependent flag at width {width}")
    print("Transverse cubic and quartic contractions verified.")
    print("Three-direction interpolation matrices have full rank at widths 0 through 3.")


def finite_slow_controls():
    """Build the disk jets in real coordinates and check the original force row."""
    x, y, k, alpha = sy.symbols("x y k alpha")
    rho = 1 + x
    radius2 = x*x + y*y
    w = sy.Function("w")(x, y)
    v = alpha*radius2 + w

    def lap(f):
        return sy.diff(f, x, 2) + sy.diff(f, y, 2)

    def grad2(f):
        return sy.diff(f, x)**2 + sy.diff(f, y)**2

    def linear(f, index):
        euler = x*sy.diff(f, x) + y*sy.diff(f, y)
        return radius2*lap(f) + 4*(index-1)*(euler-f)

    verify_zero(v*lap(v) + (k-1)*grad2(v) - 4*k*alpha*v
                - alpha*linear(w, k) - w*lap(w) - (k-1)*grad2(w))
    verify_zero(linear(x*radius2, k) - 8*k*x*radius2)

    def homogeneous(poly, degree):
        return sum(value*x**a*y**b for (a, b), value in poly.terms()
                   if a+b == degree)

    top = 10
    for index in (2, 3, 5):
        jet = radius2
        for degree in range(3, top+1):
            residual = rho*(jet*lap(jet) + (index-1)*grad2(jet)
                            - 4*index*rho**2*jet) - jet*sy.diff(jet, x)
            rhs = -homogeneous(sy.Poly(residual, x, y), degree)
            monomials = [x**(degree-b)*y**b for b in range(degree+1)]
            images = [sy.Poly(linear(entry, index), x, y) for entry in monomials]
            operator = sy.Matrix([
                [col.coeff_monomial(entry) for col in images] for entry in monomials
            ])
            diagonal = [4*(a*(degree-a)+(index-1)*(degree-1))
                        for a in range(degree+1)]
            verify_zero(operator.det() - sy.prod(diagonal))
            rhs = sy.Poly(rhs, x, y)
            correction = operator.inv() * sy.Matrix(
                [rhs.coeff_monomial(entry) for entry in monomials]
            )
            jet += sum(entry*q for entry, q in zip(monomials, correction))
        verify_zero(homogeneous(sy.Poly(jet, x, y), 3)
                    - sy.Rational(8*index+2, 8*index)*x*radius2)
        # Differentiate the actual primitive instead of its root, keeping
        # all terms up to the last degree certified by the order-10 input.
        root = sy.Poly(jet, x, y)
        h = root**index
        radial = sy.Poly(rho, x, y)
        force = (radial*(h.diff((x, 2)) + h.diff((y, 2))) - h.diff(x)
                 - 4*index**2*radial**3*root**(index-1))
        last = top + 2*index - 4
        verify_zero(sum(homogeneous(force, d) for d in range(last+1)))
        print(f"Rotational disk k={index}: through degree {top}, "
              f"primitive force row through degree {last}.")


if __name__ == "__main__":
    transverse_system()
    circular_field()
    angular_cross()
    first_possible_term()
    meridian_signs()
    polynomial_columns()
    tensor_contractions()
    finite_slow_controls()
    print(f"PASS: {checks} exact equalities and four finite rank controls.")
