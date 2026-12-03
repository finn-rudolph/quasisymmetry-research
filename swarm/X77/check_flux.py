"""Exact check of the normal Codazzi equations and Fourier elimination in flux_tori.md."""
import sympy as sp


def zero(expr):
    reduced = sp.simplify(sp.expand(expr))
    assert reduced == 0, reduced


def main():
    x = sp.symbols("u", real=True)
    k, c = sp.symbols("k c", real=True, nonzero=True)
    N = sp.Function("N", positive=True)(x)
    l = sp.Function("l", positive=True)(x)
    w = sp.Function("w")(x)
    Q = c/N
    m = Q/l
    n = N.diff(x)/N
    p = l.diff(x)/l
    d = l*(l.diff(x, 2)-n*l.diff(x))

    # Obtain the strain on the torus directly by Lie derivative, Fourier mode k.
    q = sp.diag(1, l**2)
    velocity = sp.Matrix([w, -m*w])
    derivative = sp.Matrix.hstack(velocity.diff(x), sp.I*k*velocity)
    H = (q.diff(x)*w + derivative.T*q + q*derivative)/(2*N)
    # First row is the ut,u Codazzi defect, second row the ut,t defect, times simple scalars.
    first = (l*H[0, 1]).diff(x) - sp.I*k*l*H[0, 0]
    second = (H[1, 1]/l).diff(x) - sp.I*k*H[0, 1]/l - l.diff(x)*H[0, 0]
    M = (k**2+2*d)/(k*l*Q)
    growth = 3*n-p-sp.I*M
    zero(second.subs(w.diff(x), growth*w))
    U = l*Q*(p-n)
    Z = k+d/k
    zero(N*H[0, 1].subs(w.diff(x), growth*w)/w - U - sp.I*Z)
    expected = (U+sp.I*Z).diff(x) + (2*n-sp.I*M)*(U+sp.I*Z) - sp.I*k*growth
    first_reduced = first.subs(w.diff(x, 2), (growth.diff(x)+growth**2)*w)
    first_reduced = first_reduced.subs(w.diff(x), growth*w)*N/(l*w)
    zero(first_reduced-expected)
    # Pull imaginary part by conjugating the single explicit complex constant.
    odd = (expected - expected.xreplace({sp.I: -sp.I}))/(2*sp.I)
    zero(k*odd - d.diff(x) - (4*n-2*p)*d)
    print("General real base coefficients: both Codazzi reductions and d'+(4n-2p)d=0 verified.")

    # N=l, Q=1/l, k=1: the first retained equation; N general, l=1: the second.
    mode = l**2*sp.exp(-sp.I*x)
    first_model = first.subs({c: 1, k: 1, N: l, w: mode}, simultaneous=True).doit()
    zero(first_model)
    radial = sp.Function("phase", real=True)(x)
    mode = N**3*sp.exp(-sp.I*radial)
    second_model = second.subs({c: 1, k: 1, l: 1, w: mode}, simultaneous=True).doit()
    zero(second_model.subs(radial.diff(x), N))
    print("Both single-component shell countermodels solve their asserted full Fourier equation.")

    # Verify the two core-mode equations at positive radius as geometric
    # identities, without expanding the equilibrium at its axis.
    r, theta, R = sp.symbols("r theta R", positive=True)
    axis_l = R + r*sp.cos(theta)
    F = sp.sqrt(R**2-r**2)
    JM = F/axis_l + 2*F*sp.diff(axis_l.diff(theta), theta)/r**2
    phase_derivative = 2*F*sp.cos(theta)/r-F/axis_l
    zero(JM+phase_derivative)
    profile_term = ((r**2/axis_l).diff(r)/r - 1/axis_l)
    zero(profile_term - R/axis_l**2)
    regular_l = sp.Function("L")(x)
    j = sp.Function("j")(x)
    arclength_density = r*regular_l*j
    meridian_mode = r**2 * regular_l**2 * sp.exp(-sp.I*radial)
    m = r/(F*regular_l**2)
    cross = (sp.I*meridian_mode - regular_l**2*(m*meridian_mode).diff(x)/arclength_density)/2
    zero((cross-sp.I*meridian_mode).subs(radial.diff(x), F*regular_l*j))
    print("Filled tubes: analytic circle-component mode and smooth meridional phase satisfy their exact equations.")
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
