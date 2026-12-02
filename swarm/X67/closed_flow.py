"""Exact shooting and resonance checks for the reversible level-four flow."""

import sympy as sp

from projection_rank import field_jet


R = sp.Rational
EVEN = [0, 3, 4, 7, 8]  # k, Im Q, Re Q', hFF, lFF
ODD = [1, 2, 5, 6]       # p, Re Q, Im Q', J


def equilibrium(k, tau, beta, om_f, ell_gg):
    w = k**2 * (tau + 2*beta)
    constants = dict(hF=4*beta**2 - tau**2, hFF=0, omF=om_f, omG=0,
                     lFF=0, lFG=0, lGG=ell_gg)
    pt = sp.Matrix([k, 0, 0, beta, -2*tau*beta, 0, 0])
    varying = ("hFF", "lFF")
    f, lin, _ = field_jet(pt, w, constants, varying=varying, include_xi=False)
    # On this section X(Im Q') is affine in hFF, and XJ is affine in hFF,lFF.
    a = lin.extract([5, 6], [7, 8])
    correction = -a.inv()*f.extract([5, 6], [0])
    constants.update(zip(varying, correction))
    f, lin, jets = field_jet(pt, w, constants, varying=varying)
    assert f == sp.zeros(7, 1)
    aug = lin.col_join(sp.zeros(2, 9))
    assert aug.extract(EVEN, EVEN) == sp.zeros(5)
    assert aug.extract(ODD, ODD) == sp.zeros(4)
    return aug.extract(EVEN, ODD), aug.extract(ODD, EVEN), constants, jets


def main():
    k, tau, beta, om_f = R(1), R(1), R(1, 4), R(0)
    freq2 = k**2 + tau**2
    ell, z = sp.symbols("ell z")
    a, b0, _, _ = equilibrium(k, tau, beta, om_f, 0)
    a1, b1, _, _ = equilibrium(k, tau, beta, om_f, 1)
    assert a == a1
    # The exported field is affine in ellFF,ellGG, which occur only in ImQQ3.
    # The equilibrium changes ellFF affinely while hFF and the state stay fixed.
    b = b0 + ell*(b1 - b0)
    charpoly = sp.factor((b*a).charpoly(z).as_expr())
    print("Characteristic polynomial of BA:", charpoly)
    resonances = sp.solve(charpoly.subs(z, -freq2), ell)
    assert len(resonances) == 1
    ell_star, = resonances
    a, b_star, constants, jets = equilibrium(k, tau, beta, om_f, ell_star)
    assert b.subs(ell, ell_star) == b_star
    print("Resonant equilibrium:", constants)
    print("Characteristic polynomial there:", sp.factor(charpoly.subs(ell, ell_star)))
    slope = sp.diff(charpoly, ell).subs({ell:ell_star, z:-freq2})
    assert slope == -R(1107,4)
    assert b_star[:, 1:].det() == R(9,32)
    assert sp.factor(charpoly.subs(ell, ell_star)
                     - z*(z+2)*(2624*z**2-172692*z+1241973)/2624) == 0
    print("d_ell det(-freq2-BA):", slope)
    print("det B at fixed initial k:", b_star[:, 1:].det())
    print("A:", a.tolist())
    print("B:", b_star.tolist())
    mode, = (a*b_star + freq2*sp.eye(5)).nullspace()
    print("Even cosine mode:", list(mode))
    delta_k, delta_d = mode[0], mode[1]
    w = k**2*(tau + 2*beta)
    delta_tau = -2*w*delta_k/k**3 - 2*delta_d
    assert k*delta_tau - tau*delta_k == -R(589,52)
    print("k*delta_tau - tau*delta_k:", k*delta_tau - tau*delta_k)
    xi_even = jets["Xi"][1].extract([0], EVEN)
    assert (xi_even*mode)[0] == -R(110912365,136448)
    print("Xi4, cosine amplitude:", jets["Xi"][0], (xi_even*mode)[0])


if __name__ == "__main__":
    main()
