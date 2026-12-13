"""Referee checks. From root use SW_MEM_GB=2 swarm/sw run X154 swarm/X154/review/independent.py.
This file has no dependency on the lane's program. See REVIEW.md for the arguments.
"""
from math import comb
import sympy as s


def check(expr):
    residual = s.expand(expr)
    if residual != 0:
        raise ValueError(residual)


def advected_covector():
    """Time jets of minus the divergence with a transported covector.
    Compute only the leading symbols as detailed in the review.
    M derivatives make no contribution to the rows tested, modulo u at
    order two in the third row and the trace in the fourth row.
    """
    M = s.Matrix(3, 3, s.symbols('m:9'))
    c = s.Matrix(s.symbols('c:3'))
    r = s.symbols('r')
    x = s.Matrix(s.symbols('x:3'))
    u, d, w = s.symbols('u d w')
    V = s.Matrix(s.symbols('v:3'))
    # w stands for the zero order part of D^2 u.
    # D^3 u has no second derivatives. Keep the derivative of d, as
    # only multiples of the traced u drop out at top order.
    pressure = [u, d, w - r*c.dot(x)*u, -r*c.dot(x)*d]
    phase = [r*x]
    velocity = [V]
    for j in range(4):
        phase.append(-M.T*phase[-1])
        source = sum((comb(j, h)*phase[h]*pressure[j-h] for h in range(j+1)),
                     s.zeros(3, 1))
        velocity.append(-M*velocity[-1]-source)

    def row(j, order):
        val = -sum(comb(j, h)*phase[h].dot(velocity[j-h]) for h in range(j+1))
        return s.expand(val).coeff(r, order)

    norm = x.dot(x)
    S = x.dot(M*x)
    F = x.dot(M*V)
    check(row(1, 1) - 2*F)
    check(row(1, 2) - norm*u)
    check(row(2, 2) - norm*d + 4*S*u)
    check(row(3, 3) + norm*c.dot(x)*u)
    check(row(3, 2).subs(u, 0) - norm*w + 6*S*d)
    # Eliminate the traced d by the second row. Derivatives of M
    # multiplying degree-three terms in u only occur with a trace of u.
    check(row(4, 3) + c.dot(x)*row(2, 2) - 4*S*c.dot(x)*u)
    print("Advected covector, arbitrary Cartesian M. Divergence rows through D^4 passed.")


def circular_pullback():
    """Use the flow phi(t) = phi(0) + A t / rho^2 in the linearized
    equation. The radial derivative at fixed final longitude is
    partial_rho + (2t/rho) partial_t on pulled-back scalars.
    """
    R, y, A = s.symbols('R y A')
    c = A**2/R**3
    u = s.Function('u')(R, y)
    v = s.Function('v')(R, y)

    def radial(j, h):
        return s.diff(h, R) + 2*j*h/R

    def div_row(j, f):
        return radial(j+1, radial(j, f)) + s.diff(f, y, 2)

    # u' = c v with v inward. Eliminate radial trace derivatives
    # from the third and fourth material derivatives of div V.
    for j, h in [(1, u), (2, c*v)]:
        second_time = c*radial(j, h)
        high = div_row(j+2, second_time)
        low = div_row(j, h)
        reduced = s.expand(high-c*s.diff(low, R))
        trial = u if j == 1 else v
        for deriv in reduced.atoms(s.Derivative):
            if deriv.derivative_count > 2:
                raise ValueError(deriv)
        coeff = reduced.coeff(s.diff(trial, R, 2))-reduced.coeff(s.diff(trial, y, 2))
        check(coeff-2*c**j/R)
        print(f"Circular pullback, divergence row {j+2}. Harmonic coefficient {s.factor(coeff)}")


def meridian():
    """Obtain the angular obstruction from the coordinate Lie derivative
    and the solenoidal constraint. Use one Fourier frequency l.
    """
    r, y, t, l = s.symbols('r y t l')
    a, b, z = [s.Function(name)(r, y) for name in ('a', 'b', 'z')]
    B1, B3, h1, h3 = s.symbols('B1 B3 h1 h3')
    metric = s.diag(1, r**2, 1)
    field = s.Matrix([a, b/r, z])
    jac = field.jacobian([r, t, y])
    jac[:, 1] = l*field
    strain = a*metric.diff(r)+jac.T*metric+metric*jac
    defect = s.Matrix([h1, -r*(B1*h1+B3*h3), h3])
    eq = strain*s.Matrix([B1, 1/r, B3])+defect
    br, by = s.diff(b, r), s.diff(b, y)
    mixed = s.solve([eq[0], eq[2]], [br, by])
    err = s.expand(eq[1].subs(mixed)/2)
    quad = B1**2*a.diff(r)+B1*B3*(a.diff(y)+z.diff(r))+B3**2*z.diff(y)
    check(err - a - l*b + r*(quad+B1*h1+B3*h3))
    div = jac.trace()+a/r
    check(div-err/r-a.diff(r)-z.diff(y)-quad-B1*h1-B3*h3)
    # Zero meridional direction and no forcing. Eliminate b, then
    # solve the two Frobenius compatibility rows.
    sol = s.solve([e.subs({B1: 0, B3: 0, h1: 0, h3: 0, b: -a/l}).doit()
                   for e in [*eq, div]], [a.diff(r), a.diff(y), z.diff(y)])
    ar, ay, zy = (sol[q] for q in [a.diff(r), a.diff(y), z.diff(y)])
    zr = s.solve((ar.diff(y)-ay.diff(r)).subs(sol), z.diff(r))[0]
    residual = (zy.diff(r)-zr.diff(y)).subs(sol)
    check(residual-2*(1+l*l)*a/r**2)
    print("Cylindrical metric Lie derivative. Mixed rows and crossed derivatives passed.")




def slow_disk(k, shift, maximum=12):
    """Solve for v/(x^2+y^2) directly in the primitive force row.
    A A_v = shift*k^2 v^(2k-2), p_v = -(4k+shift)*k^2 v^(2k-2).
    z and b here stand for x+iy and x-iy. No use of the lane's inverse.
    """
    z, b = s.symbols('z b')
    poly = lambda t: s.Poly(t, z, b, domain=s.QQ)
    R = poly(z*b)
    x = poly((z+b)/2)
    rho = x + 1
    g = (4*k+shift)*rho**2-shift
    W = poly(1)

    def derivative(f):
        return f.diff(z)+f.diff(b)

    def lap(f):
        return 4*f.diff(z).diff(b)

    def force(w):
        v = R*w
        flux = v**k
        return rho*lap(flux)-derivative(flux)-k*rho*g*v**(k-1)

    for n in range(1, maximum-1):
        residual = force(W)
        delta = poly(0)
        for (i, j), val in residual.terms():
            if i+j != 2*k-2+n:
                continue
            a, bdeg = i-k+1, j-k+1
            if min(a, bdeg) < 0:
                raise ValueError("source not divisible by radial power")
            delta -= poly(val*z**a*b**bdeg/(4*k*(k*(n+1)+a*bdeg)))
        W += delta
    order = maximum + 2*k-4
    if any(i+j <= order for (i, j), val in force(W).terms()):
        raise ValueError("primitive force row failed")
    if W.coeff_monomial(z) != s.Rational(8*k+2*shift+2, 16*k):
        raise ValueError("cubic correction failed")
    print(f"Disk k={k}, shift={shift}, v through degree {maximum}, primitive row through {order} passed.")


if __name__ == "__main__":
    advected_covector()
    circular_pullback()
    meridian()
    for k, shift in [(2, 0), (3, 0), (5, 0), (4, 2)]:
        slow_disk(k, shift)
