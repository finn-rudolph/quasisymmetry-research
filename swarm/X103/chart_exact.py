"""Coefficientwise comparison of the two frozen alphabets for QS.ChartIdentities.

Run from the repository root with SW_CORES=8-11 SW_MEM_GB=2 swarm/sw run X103 swarm/X103/chart_exact.py.
The chart field is read from the frozen chart, and the jets of that field are differentiated as Laurent
polynomials. The two triangular pivots show that C3 and W11 force this field, including at special values
of the parameters. The frame charge computed on every monomial restores the arbitrary nonzero K.
"""
from collections import Counter
from pathlib import Path
import sys

from flint import fmpq

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "swarm/M175/check"))
import chart_check as reader
sys.path.insert(0, str(ROOT / "swarm/X88"))
from raw import INV, PROFILE, STATE, TorusRing, check_pivots, evaluate, monomial, section

TABLE_ALPHABET = (*STATE, "ti", "ci", "di", "delta", *PROFILE)
RAW_ALPHABET = ("I", "K0", "Kb0", "u0", "ub0", "g0", "gb0", *PROFILE,
                *(f"{q}{j}" for j in range(7) for q in ("Q", "Qb")))


def raw_terms(row):
    terms, den = row
    for coeff, code in terms:
        factors = []
        for symbol in RAW_ALPHABET:
            code, degree = divmod(code, 256)
            if degree:
                factors.append((symbol, degree))
        assert code == 0
        yield coeff, den, factors


def chart_terms(table):
    scale, terms = table
    for coeff, code in terms:
        exponents = Counter(TABLE_ALPHABET[j] for j in reader.cc171.factors(code))
        yield monomial(exponents), fmpq(coeff * scale.numerator, scale.denominator)


def main():
    rows = reader.cc.load_rows()
    tables = reader.cc171.load_tables()
    ring = TorusRing(("a", "u", "v", "eta", "delta", *PROFILE))
    env = ring.env.copy()
    one = ring.one
    fields = {k: evaluate(chart_terms(tables["D_" + ("e" if k == "eta" else k)]), env, one)
              for k in STATE}
    t, c, d, a, u, v, eta = (env[k] for k in STATE)
    twist = env["delta"] * t + 2 * (c - d)
    for k, derived in zip(STATE[:4], (t * (2 * (c + d - a) - env["delta"] * t),
                                       c * (u + twist), d * (v - twist),
                                       env["hF"] - a*a - 2 * env["delta"] * t*c)):
        assert not ring.normal(fields[k] - derived), k
    print("Four level-two components agree coefficientwise.", flush=True)

    full = {**fields, **{inv: -env[inv]**2 * fields[k] for k, inv in INV.items()}}
    partials = [(ring.names.index(k), p) for k, p in full.items()]
    for vel, code in (("u", "r"), ("v", "s")):
        jet = env[vel]
        for j in range(2, 7):
            jet = ring.normal(sum((jet.derivative(i) * p for i, p in partials), env[vel] * jet))
            env[code + str(j)] = jet
    assert not ring.normal(env["r2"] - env["s2"] - 2 * eta)
    for name, indices, pivots in (("C3", ("r2", "s2"), (8, 8)), ("W11", ("r3", "s3"), (16, -16))):
        phase_name = "L4_" + name if name == "W11" else name
        charge, terms = section(phase_name, raw_terms(rows[name]))
        assert charge == 0
        for key, pivot in zip(indices, pivots):
            powers = {"c": 1, "d": 1}
            if name == "C3":
                powers["t"] = -1
            check_pivots(terms, key, (monomial(powers), pivot))
        assert not ring.normal(evaluate(terms, env, one)), name
        print(name, "pivots", *pivots, "times", powers, "and zero remainder.", flush=True)

    for name, target, charge, scale in (("H03", "R0_Xi", 3, 6), ("W12", "R1_W12", 1, 1),
                                         ("W21", "R2_W21", -1, 1), ("H04", "R3_H04", 4, 1)):
        actual, terms = section(("L4_" if name == "H03" else "L5_") + name, raw_terms(rows[name]))
        assert charge == actual
        physical = ring.normal(scale * evaluate(terms, env, one))
        chart = ring.normal(evaluate(chart_terms(tables[target]), env, one))
        assert physical == chart and chart, name
        print(target, name, "charge", charge, "scale", scale, "terms", len(chart), "difference 0", flush=True)


if __name__ == "__main__":
    main()
