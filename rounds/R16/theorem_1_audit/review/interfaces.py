"""Exact checks of the flux convention and the real level-two quotient."""

from sympy import I, Matrix, conjugate, expand, im, re, simplify, symbols


def check_flux():
    # p, q, B represent grad F, grad G, grad chi in a Cartesian frame.
    p = Matrix(symbols("p:3"))
    q = Matrix(symbols("q:3"))
    field = Matrix(symbols("B:3"))
    w = field.dot(p.cross(q))
    numerator = p.cross(q)  # W times the normalized witness
    assert numerator.dot(field) == w
    assert (field.cross(numerator) - field.dot(q)*p + field.dot(p)*q).applyfunc(expand).is_zero_matrix
    print("B x u = (H grad F - G grad G)/W; the M24 flux has the opposite sign.")


def check_quotient():
    # Choose the Bishop axes to agree with the Frenet axes at one point.
    # Their derivatives still obey the Bishop equations there.
    kappa, omega = symbols("kappa omega", real=True, nonzero=True)
    x, h, q_re, q_im = symbols("x h q_re q_im", real=True)
    quadrupole = q_re + I*q_im
    slope = x + I*omega/kappa**2  # g/K from W = 4 Im(conj(K) g)
    g = kappa*slope
    K_prime = g - 2*kappa*quadrupole
    g_prime = h*kappa - 2*conjugate(g)*quadrupole
    slope_prime = expand((g_prime - slope*K_prime)/kappa)
    torsion = im(K_prime/kappa)
    z = -conjugate(slope)/omega
    a_prime = -re(slope_prime)/omega  # a = Re(z) in M126
    assert simplify(im(z) - 1/kappa**2) == 0
    assert simplify(a_prime + 2*torsion/kappa**2 - omega*z*conjugate(z) + h/omega) == 0
    delta = expand(kappa*conjugate(g) - kappa*g)
    assert delta == 4*omega/(2*I)
    print("z has Im(z) = 1/kappa^2; omega a' + 2 omega tau/kappa^2 = omega^2 |z|^2 - h_F.")
    print("delta = w0/(2i), w0 = 4 omega. All identities hold symbolically.")


if __name__ == "__main__":
    check_flux()
    check_quotient()
