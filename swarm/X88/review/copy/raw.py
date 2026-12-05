"""X88 raw-row engine. Sources: one C3 polynomial and the L4/L5 Bishop rows.

The independent variables rj=Q^(j)/Q, sj=Qb^(j)/Qb have frame charge zero.
Normalize a row of charge m by K^(-m). Only t,c,d are Laurent variables.
The only solved equations here are raw C3 and W11/i. No exported flow is read.
"""
from collections import Counter, defaultdict
from functools import cache
from math import comb
from pathlib import Path

import json
import re
import sympy as sp
from flint import fmpq, fmpq_mpoly_ctx


HERE = Path(__file__).resolve().parent
ROOT = Path(__file__).resolve().parents[4]
PROFILE = "hF hFF hFFF hFFFF omF omG lFF lFG lGG mFFF mFFG mFGG mGGG".split()
STATE = ("t", "c", "d", "a", "u", "v", "eta")
OUTPUT = ("L4_H03", "L5_W12", "L5_W21", "L5_H04", "L5_H13", "L5_H22", "L5_H31", "L5_H40")
INV = {"t": "ti", "c": "ci", "d": "di"}


def monomial(powers):
    return tuple(sorted((key, power) for key, power in powers.items() if power))


@cache
def raw_rows():
    c3 = sp.Poly(sp.sympify((ROOT / "swarm/X64/lane/polys/C3.txt").read_text().replace("^", "**")))
    rows = json.loads((ROOT / "swarm/X73/brief/res_L45.json").read_text())
    rows["C3"] = [(int(co.p), int(co.q), [(str(k), e) for k, e in zip(c3.gens, ex) if e])
                  for ex, co in c3.terms()]
    assert {k for k in rows if k.startswith("L5_")} == set(OUTPUT[1:])
    return rows


@cache
def row(name):
    return section(name, raw_rows()[name])


def section(name, terms):
    """Return charge and a Laurent polynomial as [(monomial, coefficient)].

    At K=1, Kb=1/t, Q=tc, Qb=d/t, g=a and gb=(a+delta*t)/t.
    Resolve barred slope powers by the binomial formula. Combine exact terms
    before using either filtration. W rows are divided by their common i.
    """
    coeffs = defaultdict(fmpq)
    charges = set()
    for n, den, factors in terms:
        powers = Counter()
        charge = 0
        barred_slope = 0
        imaginary = 0
        for k, e in factors:
            if k in ("K0", "Kb0", "u0", "ub0", "g0", "gb0"):
                charge += (1 if k in ("K0", "ub0", "g0") else -1) * e
                if k in ("Kb0", "gb0"):
                    powers["t"] -= e
                if k == "ub0":
                    powers["t"] += e
                if k == "g0":
                    powers["a"] += e
                if k == "gb0":
                    barred_slope += e
            elif (jet := re.fullmatch(r"(Q|Qb)(\d+)", k)):
                side, j = jet[1] == "Q", int(jet[2])
                charge += (2 if side else -2) * e
                powers["t"] += (1 if side else -1) * e
                powers["c" if side else "d"] += e
                if j:
                    powers[(("r" if side else "s") + str(j)) if j > 1 else ("u" if side else "v")] += e
            elif k == "I":
                imaginary += e
            else:
                assert k in PROFILE, k
                powers[k] += e
        charges.add(charge)
        assert imaginary == int("_W" in name)
        for j in range(barred_slope + 1):
            p = powers.copy()
            p["delta"] += j
            p["t"] += j
            p["a"] += barred_slope - j
            coeffs[monomial(p)] += fmpq(n * comb(barred_slope, j), den)
    assert len(charges) == 1
    return charges.pop(), tuple(sorted((m, c) for m, c in coeffs.items() if c))


def weight(k, grading):
    assert grading in ("state", "velocity")
    if k in INV:
        return int(grading == "state")
    if k in ("a", "u", "v"):
        return 1
    if k == "eta":
        return 2
    if k[:1] in ("r", "s") and k[1:].isdigit():
        return int(k[1:])
    assert k in PROFILE or k == "delta", k
    return 0


def scores(terms, grading):
    return [sum(weight(k, grading) * e for k, e in m) for m, _ in terms]


def face(terms, grading, degree=None):
    degrees = scores(terms, grading)
    if degree is None:
        degree = max(degrees)
    assert max(degrees) <= degree
    return tuple(term for term, deg in zip(terms, degrees) if deg == degree)


def evaluate(terms, env, one):
    """Polynomial substitution. Negative torus powers use ti,ci,di in env."""
    out = 0 * one
    powers = {}
    for mon, co in terms:
        part = one * co
        for k, e in mon:
            if e < 0:
                k, e = INV[k], -e
            if (k, e) not in powers:
                powers[k, e] = env[k] ** e
            part *= powers[k, e]
        out += part
    return out


class TorusRing:
    """Encode Laurent monomials uniquely with positive/negative exponent slots."""

    def __init__(self, extra):
        self.names = ("t", "ti", "c", "ci", "d", "di", *extra)
        self.ring = fmpq_mpoly_ctx.get(self.names)
        self.env = dict(zip(self.names, self.ring.gens()))
        self.one = self.ring.constant(1)

    def normal(self, f):
        out = defaultdict(fmpq)
        for exps, co in f.terms():
            e = list(exps)
            for index in (0, 2, 4):
                n = min(e[index:index+2])
                e[index] -= n
                e[index + 1] -= n
            out[tuple(e)] += co
        return self.ring.from_dict(dict(out))

    def terms(self, f):
        out = []
        for exps, co in self.normal(f).terms():
            m = dict(zip(self.names, exps))
            for k, inv in INV.items():
                m[k] -= m.pop(inv)
            out.append((monomial(m), co))
        return tuple(sorted(out))


def check_pivots(terms, jet, expected):
    found = []
    for m, co in terms:
        p = dict(m)
        if jet in p:
            assert p.pop(jet) == 1
            found.append((monomial(p), co))
    assert found == [expected], (jet, found)


@cache
def solve_field():
    ring = TorusRing(("a", "u", "v", "eta", "delta", *PROFILE))
    env = ring.env.copy()
    t, ti, c, ci, d, di, a, u, v, eta, delta = [env[k] for k in ring.names[:11]]
    env.update(dict.fromkeys(("r2", "s2", "r3", "s3"), 0 * t))
    _, C3 = row("C3")
    _, W = row("L4_W11")
    for jet in ("r2", "s2"):
        check_pivots(C3, jet, (monomial(dict(t=-1, c=1, d=1)), 8))
    check_pivots(W, "r3", (monomial(dict(c=1, d=1)), 16))
    check_pivots(W, "s3", (monomial(dict(c=1, d=1)), -16))
    mean = ring.normal(-t * ci * di * evaluate(C3, env, ring.one) / 16)
    env.update(r2=mean+eta, s2=mean-eta)
    # r3 = D(mean)+D(eta)+u*r2, s3 = D(mean)-D(eta)+v*s2.
    # The two D(mean) terms cancel identically by the checked pivots.
    env.update(r3=u*env["r2"], s3=v*env["s2"])
    deta = ring.normal(-ci * di * evaluate(W, env, ring.one) / 32)
    env["r3"] += deta
    env["s3"] -= deta
    assert not ring.normal(evaluate(C3, env, ring.one))
    assert not ring.normal(evaluate(W, env, ring.one))
    twist = delta*t + 2*(c-d)
    field = dict(t=t*(2*(c+d-a)-delta*t), c=c*(u+twist), d=d*(v-twist),
                 a=env["hF"]-a*a-2*delta*t*c,
                 u=env["r2"]-u*u, v=env["s2"]-v*v, eta=deta)
    return ring, {k: ring.terms(p) for k, p in field.items()}


def principal_field(grading):
    _, field = solve_field()
    return {k: face(f, grading, weight(k, grading) + 1) for k, f in field.items()}


def audit():
    ring, field = solve_field()
    t, ti, c, ci, d, di, a, u, v, e = ring.ring.gens()[:10]
    s = u + v
    G = (ring.env["omF"] - 4) * ti * ci * di / 16
    expected = dict(t=-2*t*a, c=c*u, d=d*v, a=-a*a,
                    u=G*a*a-a*s/4+e-u*s, v=G*a*a-a*s/4-e-v*s,
                    eta=5*a*a*(v-u)/4+5*a*e/2-e*s)
    for grading in ("state", "velocity"):
        print(grading, "field: variable, nominal degree, universal/leading term counts")
        for k, f in principal_field(grading).items():
            print(k, weight(k, grading)+1, len(field[k]), len(f))
            if grading == "state":
                assert all(key not in PROFILE for mon, _ in f for key, _ in mon)
            else:
                assert not ring.normal(evaluate(f, ring.env, ring.one) - expected[k])
    print("C3 and W11 pivots: 16cd/t and 32cd; exact row substitution: both zero")
    print("rows: charge, state degree, velocity degree, state-face terms, velocity-face terms")
    for k in ("C3", "L4_W11", *OUTPUT):
        m, f = row(k)
        st, vel = (face(f, g) for g in ("state", "velocity"))
        assert all(key not in PROFILE for mon, _ in st for key, _ in mon)
        print(k, m, max(scores(f,"state")), max(scores(f,"velocity")), len(st), len(vel))


if __name__ == "__main__":
    audit()
