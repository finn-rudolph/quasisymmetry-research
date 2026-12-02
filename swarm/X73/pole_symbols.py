"""Exact highest-degree parts of the unreduced axis equations at a pole of g/K.

Run from the repository root using SW_MEM_GB=2 swarm/sw run X73 swarm/X73/pole_symbols.py.
The input derivatives are Bishop derivatives, evaluated in the Frenet frame at the point.
"""
import json
from fractions import Fraction
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
LEVELS = json.loads((HERE / "brief" / "res_L45.json").read_text())
PARAMS = set("hF hFF omF omG hFFF lFF lFG lGG hFFFF mFFF mFFG mFGG mGGG".split())


def read_c3():
    # X64's polynomial text uses ^ for exponentiation. Reconstruct its small term table.
    source = (ROOT / "swarm/X64/lane/polys/C3.txt").read_text().replace("^", "**")
    poly = sp.sympify(source)
    terms = []
    for term in sp.Add.make_args(poly):
        coefficient, monomial = term.as_coeff_Mul()
        terms.append((int(coefficient.p), int(coefficient.q),
                      [(str(v), int(e)) for v, e in monomial.as_powers_dict().items() if v != 1]))
    return terms


RESIDUALS = {"C3": read_c3(), **LEVELS}


def initial(terms, weights, values):
    """Nominal top degree, factorized coefficient, units and profile parameters left in it."""
    degrees = [sum(weights[v] * e for v, e in factors) for _, _, factors in terms]
    top = max(degrees)
    monomials = [term for term, degree in zip(terms, degrees) if degree == top]
    used = set()
    coefficient = 0
    for n, d, factors in monomials:
        product = sp.Rational(n, d)
        for v, e in factors:
            used.add(v)
            product *= values[v] ** e
        coefficient += product
    return top, len(monomials), sp.factor(coefficient), sorted(used & PARAMS)


def separated():
    # b/a -> r != 1, D a/a^2 -> -1 + (1-r)u. k^2 = delta/(b-a).
    # Weights are pole exponents in a, doubled to avoid half-integer exponents.
    r, u, k = sp.symbols("r u k")
    weights = {p: 0 for p in PARAMS}
    weights.update(I=0, K0=-1, Kb0=-1, u0=1, ub0=1, g0=1, gb0=1)
    values = {p: sp.Symbol(p) for p in PARAMS}
    values.update(I=sp.I, K0=k, Kb0=k, u0=1/k, ub0=1/k, g0=k, gb0=k*r)
    velocity = -1 + (1-r)*u
    spin = 1 - (1+r)*u
    for base, start, twist in [("Q", u/2, spin), ("Qb", r*(1-u)/2, -spin)]:
        jet = start
        for j in range(7):
            weights[f"{base}{j}"] = 2*(1+j)
            values[f"{base}{j}"] = jet
            jet *= (j+1)*velocity + twist
    return weights, values


if __name__ == "__main__":
    weights, values = separated()
    for name, terms in RESIDUALS.items():
        top, count, coeff, params = initial(terms, weights, values)
        print(f"{name}, degree {Fraction(top,2)}, {count} terms, parameters {params}: {coeff}", flush=True)
