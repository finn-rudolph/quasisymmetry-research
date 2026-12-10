"""Check the stationary-slope resultant faces directly on the chart tables.

Run from the repository root with swarm/sw run X111 swarm/X111/stationary_faces.py.
The formal variables c,d range independently. C is the invertible constant
t*c or t*d. The diagonal c=d=1 specializes only the highest homogeneous
parts, after differentiating with c and d independent.
"""
from fractions import Fraction
from pathlib import Path
import re
import sys
import sympy as sp

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "swarm/M146/attach/rows"
sys.path.insert(0, str(SOURCE))
import laurent

DATA = laurent.load(SOURCE)
NAMES = laurent.ALL
WEIGHT = {"t": -1, "c": 1, "d": 1, "u": 1, "v": 1, "e": 2}
VARS = dict(zip(NAMES, sp.symbols(" ".join(NAMES)), strict=True))
C, Z = sp.symbols("C Z")
c, d, eta = (VARS[i] for i in ("c", "d", "e"))



def check_frozen_tables():
    text = (ROOT / "lean/QS/Data/TStar4.lean").read_text()
    chunks = dict(re.findall(r"def (\w+_terms\d+) : List .*? :=\s*\[(.*?)\]", text, re.S))
    tables = {f"D_{k}": f for k, f in DATA.field.items()} | {"R0_Xi": DATA.chart["R0_Xi"]}
    for name, expected in tables.items():
        scale, parts = re.search(
            rf"def {name} : TermTable where\s*scale := 1 / (\d+)\s*chunks := \[(.*?)\]", text, re.S
        ).groups()
        actual = {}
        for part in parts.replace(",", " ").split():
            for value, code in re.findall(r"\((-?\d+), (\d+)\)", chunks[part]):
                exp = [0] * len(NAMES)
                m = int(code)
                while m:
                    m, j = divmod(m-1, 24)
                    coord, power = (j, 1) if j < 7 else ((j-7, -1) if j < 10 else (j-3, 1))
                    exp[coord] += power
                monomial = tuple(exp)
                assert monomial not in actual
                actual[monomial] = Fraction(int(value), int(scale))
        assert actual == expected, name
    print("The seven frozen field tables and R0 agree term by term with the source.")

def weight(m):
    return sum(e * WEIGHT.get(i, 0) for i, e in zip(NAMES, m, strict=True))


def face(table, degree, mapping):
    assert all(weight(m) <= degree for m in table)
    return sp.expand(sum(
        sp.Rational(v) * sp.prod(mapping[i] ** j for i, j in zip(NAMES, m, strict=True) if j)
        for m, v in table.items() if weight(m) == degree
    ))


def velocity_degree(table, variable):
    return max(m[NAMES.index(variable)] + m[NAMES.index("e")] for m in table)


def check(side):
    # fixed coordinate, stationary velocity, free velocity, coefficient of eta
    j, stationary, free, sign = ("c", "u", "v", 1) if side == "a" else ("d", "v", "u", -1)
    # The full eliminated eta is affine in the free velocity. The full W
    # has degree at most two. This bounds the first Sylvester degree
    # before taking a homogeneous part or specializing any parameters.
    eta_exponent = NAMES.index("e")
    e_terms = [(m, v) for m, v in DATA.field[stationary].items() if m[eta_exponent]]
    assert len(e_terms) == 1 and sum(abs(b) for b in e_terms[0][0]) == 1 and e_terms[0][1] == sign
    assert velocity_degree(DATA.field[stationary], free) <= 1
    assert velocity_degree(DATA.field[free], free) <= 2
    assert velocity_degree(DATA.field["e"], free) <= 2
    for name in ("c", "d"):
        assert velocity_degree(DATA.field[name], free) <= 1

    mapping = VARS | {"t": C/VARS[j], stationary: -4*VARS[j], free: Z}
    field = {i: face(DATA.field[i], 1 + WEIGHT[i], mapping) for i in ("c", "d", "u", "v", "e")}
    eface = sp.expand(-sign * (field[stationary].subs(eta, 0) + 4*field[j]))
    reduce_eta = lambda f: f.subs(eta, eface)
    derivative = sum(eface.diff(z) * reduce_eta(field[i])
                     for z, i in ((c, "c"), (d, "d"), (Z, free)))
    print(f"{side} stationary.  Eta = {sp.factor(eface)}")
    W = sp.factor((derivative - reduce_eta(field["e"])).subs({c: 1, d: 1}))
    R = sp.factor(reduce_eta(face(DATA.chart["R0_Xi"], 4, mapping)).subs({c: 1, d: 1}))
    res = sp.factor(sp.resultant(W, R, Z))
    assert sp.degree(W, Z) == 2 and sp.degree(R, Z) == 3
    assert sp.factor(res / C**4).is_Rational and res != 0
    print(f"W = {W}\nR0 = {R}\nresultant = {res}")


if __name__ == "__main__":
    check_frozen_tables()
    for side in ("a", "b"):
        check(side)
