"""Exact real linearization of the level-four field at the rational Killing helix."""

import json
from math import prod
from pathlib import Path

import sympy as sp
from sympy.polys.domains import QQ_I


SOURCE = Path(__file__).resolve().parents[1] / "X64/lane/r4_exact.json"


def polynomial_first_jet(terms, values, raw_jacobian, names, ring):
    """Value and differential of an exported polynomial, then the chain rule."""
    index = {name: j for j, name in enumerate(names)}
    value = ring.zero
    partial = [ring.zero] * len(names)
    for num, den, factors in terms:
        coef = ring.convert(sp.Rational(num, den))
        powers = [values[v] ** e for v, e in factors]
        value += coef * prod(powers, start=ring.one)
        for j, (name, exponent) in enumerate(factors):
            other_factors = powers[:j] + powers[j + 1 :]
            remaining_power = ring.one if exponent == 1 else values[name] ** (exponent - 1)
            partial[index[name]] += (
                coef * exponent * remaining_power
                * prod(other_factors, start=ring.one)
            )
    gradient = sp.Matrix([[ring.to_sympy(x) for x in partial]]) * raw_jacobian
    return ring.to_sympy(value), gradient.applyfunc(sp.expand)


def field_jet(point, w, constants, *, varying=(), include_xi=True):
    """First jet on the aligned real section, with optional constant directions."""
    i = sp.I
    state = sp.Matrix(sp.symbols("k p c d m n J", real=True))
    k, p, c, d, m, n, angular = state
    symbols = {name: sp.Symbol(name, real=True) for name in varying}
    coords = sp.Matrix([*state, *symbols.values()])
    point = sp.Matrix([*point, *(constants[name] for name in varying)])
    at = dict(zip(coords, point))
    a, q, q1 = p + i*w/k**2, c + i*d, m + i*n
    tau = sp.im(a - 2*q)
    env = {
        "K0": k, "Kb0": k, "g0": k*a, "gb0": k*sp.conjugate(a),
        "Q0": q, "Qb0": sp.conjugate(q), "Q1": q1, "Qb1": sp.conjugate(q1),
        "u0": 1/k, "ub0": 1/k, "q0": 1/q, "qb0": 1/sp.conjugate(q),
        "J": angular, "I": i, **constants, **symbols,
    }
    names = list(env)
    expressions = sp.Matrix(list(env.values()))
    parameters = set().union(*(sp.sympify(x).free_symbols for x in constants.values()))
    ring = QQ_I.poly_ring(*sorted(parameters, key=str)) if parameters else QQ_I
    values = dict(zip(names, (ring.from_sympy(sp.expand(x)) for x in expressions.subs(at))))
    raw_jacobian = expressions.jacobian(coords).subs(at)
    polynomials = json.loads(SOURCE.read_text())
    jets = {name: polynomial_first_jet(terms, values, raw_jacobian, names, ring)
            for name, terms in polynomials.items() if include_xi or name != "Xi"}
    assert jets["Qb2"] == (sp.conjugate(jets["Q2"][0]), sp.conjugate(jets["Q2"][1]))

    def linearized(name):
        value, gradient = jets[name]
        return value + (gradient * (coords - point))[0]

    q2 = linearized("Q2")
    dq = q1 - 2*i*tau*q
    dq1 = q2 - 2*i*tau*q1
    field = sp.Matrix([
        k*sp.re(a - 2*q), sp.re(env["hF"] - a**2 - 2*(sp.conjugate(a) - a)*q),
        sp.re(dq), sp.im(dq), sp.re(dq1), sp.im(dq1),
        sp.im(sp.conjugate(q1)*q2) + linearized("ImQQ3"),
    ])
    linear = field.jacobian(coords).subs(at).applyfunc(sp.expand)
    return field.subs(at).applyfunc(sp.expand), linear, jets


def main():
    r = sp.Rational
    h, w = -r(4, 5), r(7, 5)
    constants = dict(hF=h, hFF=-r(616, 125), omF=r(3, 10), omG=-r(1, 5),
                     lFF=-r(11241, 700), lFG=r(2, 5), lGG=r(1, 2))
    point = sp.Matrix([1, r(1, 5), r(1, 10), r(1, 5), -r(2, 5), r(1, 5), 0])
    value, linear, jets = field_jet(point, w, constants)
    assert value == sp.zeros(7, 1)
    coords = sp.Matrix(sp.symbols("k p c d m n J", real=True))
    k, p, c, d, m, n, angular = coords
    at = dict(zip(coords, point))
    tau = w/k**2 - 2*d
    a_proj = k**2 * (p**2 + w**2/k**4 - h) / (2*w)
    assert [sp.simplify(x.subs(at)) for x in (k, tau, a_proj)] == [1, 1, 1]

    def diff(expr):
        return sp.Matrix([expr]).jacobian(coords).subs(at).applyfunc(sp.expand)

    # With k = tau = A = 1 at a stationary point, differentiate
    # R = tau ((A'/k)' + k A)' - tau' ((A'/k)' + k A) + tau^3 A'/k.
    d_a = diff(a_proj)
    d_r = (d_a * linear**2 + 2*d_a + diff(k) - diff(tau)) * linear
    xi_value, d_xi = jets["Xi"]
    assert xi_value == r(1424911, 21875)
    rows = sp.Matrix.vstack(*(d_xi * linear**j for j in range(1, 8)))
    assert all(v.is_Rational for v in [*linear, *rows, *d_r])
    print("Coordinates: kappa, Re(g/K), Re and Im of aligned Q and Q', J")
    print("Fixed constants:", constants)
    print("Fixed W0/4:", w, "point:", list(point))
    print("Stationary field verified, Xi4 =", xi_value)
    print("dR:", list(d_r))
    for j in range(1, 8):
        prefix = rows[:j, :]
        print("N1..N%d: rank %d, rank with dR %d" %
              (j, prefix.rank(), prefix.col_join(d_r).rank()))
    for label, matrix in [
        ("N1..N6,R", rows[:6, :].col_join(d_r)),
        ("N1..N7", rows),
        ("Xi,N1..N5,R", d_xi.col_join(rows[:5, :]).col_join(d_r)),
        ("Xi,N1..N6", d_xi.col_join(rows[:6, :])),
    ]:
        det = matrix.det()
        assert det != 0
        print("det(" + label + ") =", det)


if __name__ == "__main__":
    main()
