"""Certify a spatial Hopf mode and the zero of its SE(3) torsion moment."""

import sympy as sp

from projection_rank import field_jet


def mode_vectors(pc, ps, real_q=0):
    """Cosine and sin(sqrt(2)*s)/sqrt(2) coefficients; delta kappa = cosine."""
    i = sp.I
    w, beta = sp.Rational(3, 2), sp.Rational(1, 4)
    tc, ts = -1 + (ps+4*real_q*pc)/(2*w), (-2*pc+4*real_q*ps)/(2*w)
    qc = pc/2 + i*(-2*w-tc)/2
    qs = (ps+2)/2 - i*ts/2
    q0 = real_q+i*beta
    q1c, q1s = qs + 2*i*qc + 2*i*tc*q0, -2*qc + 2*i*qs + 2*i*ts*q0
    q2c, q2s = q1s + 2*i*q1c - 4*tc*q0, -2*q1c + 2*i*q1s - 4*ts*q0
    def point(dk, dp, q, dq1, dq2):
        dj = sp.im(-4*q0*sp.conjugate(q) + sp.conjugate(q0)*dq2)
        return sp.Matrix([dk, dp, sp.re(q), sp.im(q), sp.re(dq1), sp.im(dq1), dj])
    return point(1, pc, qc, q1c, q2c), point(0, ps, qs, q1s, q2s), tc-1, ts


def numerator(expr):
    return sp.fraction(sp.factor(expr))[0]


def resonant_data(real_q, om_g):
    u, h2, aff, afg, agg, z, pc, ps = sp.symbols("u h2 aff afg agg z pc ps", real=True)
    r = sp.Rational
    constants = dict(hF=4*real_q**2-r(3,4), hFF=h2, omF=u, omG=om_g, lFF=aff,
                     lFG=afg, lGG=agg)
    point = [1, 2*real_q, real_q, r(1,4), -r(1,2), 2*real_q, 0]
    f, linear, jets = field_jet(point, r(3,2), constants)
    eq_h, = sp.solve(f[5], h2)
    eq_l, = sp.solve(f[6].subs(h2,eq_h), aff)
    base = {h2:eq_h, aff:eq_l}
    assert f.subs(base, simultaneous=True).applyfunc(sp.factor) == sp.zeros(7,1)
    linear = linear.subs(base, simultaneous=True).applyfunc(sp.factor)
    poly = linear.charpoly("z").as_expr()
    poly = poly.subs({var:z for var in poly.free_symbols if var.name == "z"})
    remainder = sp.Poly(sp.rem(poly, z*z+2, z), z)
    eqs = sp.Matrix([remainder.nth(0), remainder.nth(1)])
    jac = eqs.jacobian([afg,agg])
    assert not jac.has(afg,agg)
    free = -jac.inv()*eqs.subs({afg:0,agg:0})
    profile = {afg:sp.factor(free[0]), agg:sp.factor(free[1])}
    L = linear.subs(profile).applyfunc(sp.factor)
    complementary = sp.Poly(sp.cancel(poly.subs(profile)/(z*z+2)), z)
    # On the imaginary axis, P(i y) = even(y^2) + i y odd(y^2).
    x = sp.symbols("x")
    even = sum(complementary.nth(j)*(-x)**(j//2) for j in (0,2,4))
    odd = sum(complementary.nth(j)*(-x)**(j//2) for j in (1,3,5))
    xc, xs, bc, bs = mode_vectors(pc,ps,real_q)
    c3eqs = [(L*xc-xs)[5], (L*xs+2*xc)[5]]
    amp = sp.solve(c3eqs, (pc,ps), dict=True)[0]
    def amplitude(expr):
        return sp.factor(expr.subs(amp))
    xc, xs = xc.applyfunc(amplitude), xs.applyfunc(amplitude)
    bc, bs = amplitude(bc), amplitude(bs)
    assert (L*xc-xs).applyfunc(sp.factor) == sp.zeros(7,1)
    assert (L*xs+2*xc).applyfunc(sp.factor) == sp.zeros(7,1)
    dx = jets["Xi"][1].subs(base, simultaneous=True).subs(profile).applyfunc(sp.factor)
    fc, fs = sp.factor((dx*xc)[0]), sp.factor((dx*xs)[0])
    xi0 = sp.factor(jets["Xi"][0].subs(base, simultaneous=True).subs(profile))
    return dict(u=u, eq_h=eq_h, eq_l=eq_l, profile=profile, jac=jac, complementary=complementary,
                even=even, odd=odd, x=x, amp=amp, bc=bc, bs=bs, fc=fc, fs=fs, dx=dx, xi0=xi0)


def main():
    r = sp.Rational
    data = resonant_data(0, r(1,8))
    u, eq_h, eq_l, profile, bc, bs, fc, fs, dx, amp, jac, complementary = (
        data[key] for key in ("u","eq_h","eq_l","profile","bc","bs","fc","fs","dx","amp",
                              "jac","complementary"))
    resultant = sp.factor(sp.resultant(data["even"], data["odd"], data["x"]))
    moment = sp.factor(bc*fc + bs*fs/2)
    pol = sp.Poly(numerator(moment), u).primitive()[1]
    print("hFF, ellFF on equilibria:", eq_h, eq_l)
    print("ellFG, ellGG at the resonance:", profile)
    print("Angular moment numerator degree:", pol.degree())
    print("Angular moment numerator:", pol.as_expr())
    print("Real root intervals:", sp.polys.polytools.intervals(pol, eps=r(1,100)))
    assert pol.count_roots(r(69,25), r(58,21)) == 1
    assert sp.gcd(pol, pol.diff()).degree() == 0
    print("First derivatives of k*tau bending:", bc, bs)
    print("Xi_J:", dx[6])
    # Each expression must be finite and nonzero at the root used in the proof.
    guards = dict(crossing=jac.det(), zero=complementary.nth(0), extra_imag=resultant,
                  bending=bc**2+bs**2/2, varying_Xi=fc**2+fs**2/2, square_slack=dx[6])
    assert dx[6] == 9
    for name, expr in guards.items():
        num, den = sp.fraction(sp.factor(expr))
        assert sp.gcd(pol.as_expr(), num) == 1 and sp.gcd(pol.as_expr(), den) == 1
        print(name, "common-factor degrees numerator, denominator:",
              sp.degree(sp.gcd(pol.as_expr(), num), u), sp.degree(sp.gcd(pol.as_expr(), den), u))
    for expr in [*profile.values(), *amp.values(), moment, *complementary.all_coeffs()]:
        assert sp.gcd(pol.as_expr(), sp.factor(sp.denom(sp.cancel(expr)))) == 1
    print("Guards for the resonant profiles:", [sp.factor(sp.denom(v)) for v in profile.values()])
    print("Angular moment denominator:", sp.factor(sp.denom(moment)))


if __name__ == "__main__":
    main()
