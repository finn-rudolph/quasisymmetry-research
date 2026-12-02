"""Unreduced level equations on the spatially resonant cosine at a symmetric helix."""

import re
from math import prod
from pathlib import Path
import sympy as sp


POLYS = Path(__file__).resolve().parents[1] / "X64/lane/polys"


def read_terms(name):
    encoded = (POLYS / (name + ".txt")).read_text().strip().replace(" - ", " + -")
    for term in encoded.split(" + "):
        coef = -1 if term.startswith("-") else 1
        factors = []
        for atom in term.lstrip("-").split("*"):
            if atom[0].isdigit():
                coef *= sp.Rational(atom)
            else:
                match = re.fullmatch(r"([A-Za-z0-9]+)(?:\^(\d+))?", atom)
                assert match, atom
                factors.append((match[1], int(match[2] or 1)))
        yield sp.Rational(coef), factors


def first_jet(name, values, changes):
    value, change = 0, 0
    for coef,factors in read_terms(name):
        powers = [values[name]**e for name, e in factors]
        value += coef*prod(powers)
        for j, (name, e) in enumerate(factors):
            if name in changes:
                change += (coef*prod(powers[:j])*prod(powers[j+1:])*e
                           * values[name]**(e-1)*changes[name])
    return sp.factor(value), sp.factor(change)


def symbol(k, tau, beta):
    u, ell, h2, l2, h3, v = sp.symbols("u ell h2 l2 h3 v", real=True)
    i = sp.I
    w = k**2*(tau + 2*beta)
    h = 4*beta**2-tau**2
    nu2 = k**2+tau**2
    # delta kappa = cos(nu s), delta p = v sin(nu s)/nu.
    dtau = -k*h/w - w/k**3 + k**2*v/(2*w)
    dd = (-2*w/k**3-dtau)/2
    values = dict(K0=k, Kb0=k, u0=1/k, ub0=1/k, g0=i*w/k, gb0=-i*w/k,
                  I=i, hF=h, hFF=h2, hFFF=h3, omF=u, omG=0, lFF=l2, lFG=0, lGG=ell)
    changes = dict(K0=1, Kb0=1, u0=-1/k**2, ub0=-1/k**2, g0=-i*w/k**2, gb0=i*w/k**2)
    q, cosine, sine = i*beta, i*dd, (v+nu2/k)/2
    for j in range(5):
        values["Q"+str(j)] = q
        values["Qb"+str(j)] = sp.conjugate(q)
        changes["Q"+str(j)] = cosine
        changes["Qb"+str(j)] = sp.conjugate(cosine)
        cosine, sine = (sp.expand(sine + 2*i*tau*cosine + 2*i*dtau*q),
                        sp.expand(-nu2*cosine + 2*i*tau*sine))
        q *= 2*i*tau
    jets = {name: first_jet(name, values, changes) for name in ("C3", "w11", "e03", "e12")}
    fixed = {}
    for name, unknown in [("C3", h2), ("w11", l2), ("e03", h3)]:
        fixed[unknown], = sp.solve(jets[name][0].subs(fixed, simultaneous=True), unknown)
    assert sp.factor(jets["e12"][0].subs(fixed, simultaneous=True)) == 0
    for name, unknown in [("C3", v), ("w11", ell)]:
        fixed[unknown], = sp.solve(jets[name][1].subs(fixed, simultaneous=True), unknown)
        fixed = {x: sp.factor(y.subs(unknown, fixed[unknown])) for x, y in fixed.items()}
    residual = sp.factor(6*jets["e03"][1].subs(fixed, simultaneous=True)/k**3)
    assert sp.factor((jets["e12"][1] - 3*jets["e03"][1]).subs(fixed, simultaneous=True)) == 0
    return u, fixed, sp.factor((k*dtau-tau).subs(fixed, simultaneous=True)), residual


def main():
    u, fixed, bending, residual = symbol(sp.S.One, sp.S.One, sp.Rational(1,4))
    print("Omega_F variable:", u)
    for name, expr in fixed.items():
        print(name, "=", expr)
    print("k*delta_tau-tau*delta_k:", bending)
    print("Xi4 cosine:", residual)
    numerator, denominator = sp.fraction(residual)
    print("Real root intervals:", sp.polys.polytools.intervals(numerator, eps=sp.Rational(1,100)))
    assert residual.subs(u,0)*sp.Rational(41,13) == -sp.Rational(110912365,136448)


if __name__ == "__main__":
    main()
