"""Find a real spatially resonant helical state with both Xi4 mode coefficients zero."""

import sympy as sp
from endpoint_witness import resonant_data


def residue(expr, substitutions, prime):
    num, den = sp.fraction(sp.together(sp.cancel(expr)))
    def evaluate(polynomial):
        result = 0
        for powers, coefficient in sp.Poly(polynomial, *substitutions, domain=sp.QQ).terms():
            term = int(coefficient.p)*pow(int(coefficient.q), -1, prime)
            for val, power in zip(substitutions.values(), powers):
                term = term*pow(val, power, prime) % prime
            result = (result+term) % prime
        return result
    return evaluate(num)*pow(evaluate(den),-1,prime) % prime


def main():
    g = sp.Symbol("g", real=True)
    data = resonant_data(sp.Rational(1,32), g)
    u = data["u"]
    f1, f2 = (sp.fraction(sp.factor(data[name]))[0] for name in ("fc","fs"))
    print("Mode numerator bidegrees:", [(sp.degree(f,u), sp.degree(f,g)) for f in (f1,f2)], flush=True)
    factor = sp.gcd(f1,f2)
    print("Common factor:", factor, flush=True)
    assert factor == 1
    # Work in Q[u][g] rather than floating-point shooting.
    domain = sp.QQ.poly_ring(u)
    p1,p2 = sp.Poly(f1,g,domain=domain),sp.Poly(f2,g,domain=domain)
    subs = p1.subresultants(p2)
    print("Subresultant degrees:", [p.degree() for p in subs],flush=True)
    factors = sp.factor_list(subs[-1].as_expr())[1]
    fac, = [expr for expr, power in factors if sp.degree(expr,u)==10 and power==1]
    poly = sp.Poly(fac,u,domain=sp.QQ)
    print("Irreducible degree-10 factor:", fac)
    assert poly.count_roots(sp.Rational(136,35),sp.Rational(35,9)) == 1
    print("First real root isolated in (136/35,35/9).")
    lin = subs[-2]
    assert lin.degree()==1
    gr = sp.factor(-lin.nth(0)/lin.nth(1))
    print("Degrees parametrizing g:", [sp.degree(el,u) for el in sp.fraction(gr)], flush=True)
    gn, gd = (sp.Poly(el,u,domain=sp.QQ).rem(poly) for el in sp.fraction(gr))
    gfield = (gn*gd.invert(poly)).rem(poly)
    for equation in (p1,p2):
        remainder = sp.Poly(0,u,domain=sp.QQ)
        for coeff in equation.all_coeffs():
            remainder = (remainder*gfield + sp.Poly(coeff,u,domain=sp.QQ)).rem(poly)
        assert remainder.is_zero
    print("Both mode numerators vanish exactly in Q[u]/(m).")
    # Nonzero residues at one root in a good finite field certify nonzero
    # algebraic numbers. The simultaneous zero itself follows over Q by S0,S1.
    prime, ua = 65521, 10177
    assert sp.isprime(prime)
    assert int(poly.eval(ua)) % prime == 0
    ga = residue(gr,{u:ua},prime)
    subs_mod = {u:ua,g:ga}
    def red(expr):
        return residue(expr,subs_mod,prime)
    print("Reduction p,u,g:",prime,ua,ga, flush=True)
    assert red(lin.nth(1)) and red(p1.LC()) and red(p2.LC())
    assert red(f1) == red(f2) == 0
    assert red(data["fc"]) == red(data["fs"]) == 0
    for val in [*data["profile"].values(), *data["amp"].values(), data["xi0"],data["bc"],data["bs"]]:
        red(val)  # also checks the denominator before specialization
    det = sp.diff(f1,u)*sp.diff(f2,g) - sp.diff(f1,g)*sp.diff(f2,u)
    x = data["x"]
    def in_x(expr):
        pol = sp.Poly(expr,x)
        reduced = sp.Poly.from_list([red(v) for v in pol.all_coeffs()],x,modulus=prime)
        assert reduced.degree() == pol.degree()
        return reduced
    even,odd = in_x(data["even"]),in_x(data["odd"])
    guards = dict(profile_crossing=red(data["jac"].det()), mode_crossing=red(det),
                  no_zero=red(data["complementary"].nth(0)),
                  no_extra_imag=int(even.resultant(odd)) % prime,
                  bending_sine=red(data["bs"]), square_slack=red(data["dx"][6]))
    print("Nonzero algebraic guards, reduced:",guards,flush=True)
    assert all(guards.values())
    aff = data["eq_l"].subs(data["profile"])
    profile = dict(hF=red(-sp.Rational(191,256)), hFF=red(data["eq_h"]),
                   hFFF=red(data["xi0"]), omF=ua, omG=ga, lFF=red(aff),
                   lFG=red(next(v for k,v in data["profile"].items() if str(k)=="afg")),
                   lGG=red(next(v for k,v in data["profile"].items() if str(k)=="agg")))
    amps = {str(key):red(val) for key,val in data["amp"].items()}
    print("Profile and p mode at reduction:",profile,amps,flush=True)
    from second_harmonic import check
    check(prime,profile,amps)


if __name__ == "__main__":
    main()
