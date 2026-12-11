"""Check the 38 rational polynomial identities in the serialized Lean tables.

Run from the repository root with swarm/sw run X138 swarm/X138/check_collision_rows.py.
The quotient uses X² = s0 + s1 X and truncates in the two positive-weight variables.
The Lean job also checks the packed arithmetic used to implement these operations.
"""

import re
from collections import defaultdict
from functools import cache
from pathlib import Path

from flint import fmpq, fmpq_mpoly_ctx


DATA = Path(__file__).resolve().parents[2] / "lean/QS/Data"
TERMS = re.compile(r"Int\.(ofNat|negSucc) \(nat_lit (\d+)\), nat_lit (\d+)")
RING = fmpq_mpoly_ctx.get(tuple(f"x{j}" for j in range(15)))
X = RING.gens()
ZERO, ONE = RING.constant(0), RING.constant(1)
CASES = [("K135", 4, 5, 45, 3, 5), ("G135", 2, 3, 27, 3, 5), ("G123", 2, 3, 27, 2, 3)]


def digits(code, length):
    return tuple((code >> (8 * j)) % 256 for j in range(length))


def terms(text, length):
    entries = TERMS.findall(text)
    assert len(entries) == text.count("Int.")
    for kind, magnitude, monomial in entries:
        code = int(monomial)
        assert code < 256**length
        coefficient = int(magnitude) if kind == "ofNat" else -1 - int(magnitude)
        yield coefficient, digits(code, length)


def polynomial(text, denominator):
    coefficients = {}
    assert int(denominator) > 0
    for coefficient, exponent in terms(text, 15):
        assert exponent not in coefficients
        coefficients[exponent] = fmpq(coefficient, int(denominator))
    return RING.from_dict(coefficients)


def projected_row(i, direction, weights, precision, profile):
    group = (DATA / f"NZeroC1Group{i // 3}.lean").read_text()
    denominator = int(re.search(rf"def den{i} : ℤ := (\d+)", group)[1])
    bias = 16 * (1 + i % 3)
    velocity_target = [4, 5, 5][i // 3] + i % 3
    state_target = velocity_target + [2, 1, 0][i // 3] + 2 + 3 * bias
    C, D = direction
    grouped = defaultdict(lambda: defaultdict(fmpq))

    for path in sorted(DATA.glob(f"NZeroC1Row{i}Block*.lean")):
        for coefficient, t in terms(path.read_text(), 21):
            velocity = t[3] + t[4] + t[5] + 2 * t[6]
            z, h = state_target - velocity - sum(t[:3]), velocity_target - velocity
            assert min(z, h) >= 0 and t[7] == 0
            if weights[0] * z + weights[1] * h > precision:
                continue
            factor = fmpq(coefficient * C**t[1] * D**t[2], denominator * (C * D) ** bias)
            powers = (z, h, *t[8:12], 0, t[13], t[14], 0, t[16], t[17], t[18], 0, t[20])
            key = t[4] + 256 * t[5] + 65536 * t[6]
            for monomial, scalar in profile(t[12], t[15], t[19]).terms():
                exponent = tuple(a + b for a, b in zip(powers, monomial, strict=True))
                grouped[key][exponent] += factor * scalar

    return {key: RING.from_dict(entry) for key, entry in grouped.items() if any(entry.values())}


def check_case(name, wz, wh, precision, C, D):
    jets = (DATA / "NineRowsGenericFibreCollisionJets.lean").read_text()
    block = jets.split(f"namespace {name}\n")[1].split(f"end {name}")[0]
    pivots = {key: polynomial(text, denominator) for key, text, denominator in
              re.findall(r"def (\w+) : Poly := ⟨\[(.*?)\], (\d+)⟩", block, re.S)}
    source = (DATA / f"NineRowsGenericFibreCollisionRows{name}.lean").read_text()

    def cut(p):
        return RING.from_dict({m: c for m, c in p.terms() if wz * m[0] + wh * m[1] <= precision})

    def multiply(left, right):
        a, b = left
        c, d = right
        bd = cut(b * d)
        return cut(a * c + bd * pivots["s0"]), cut(a * d + b * c + bd * pivots["s1"])

    @cache
    def velocity_monomial(u, v, e):
        if u:
            return multiply((ZERO, ONE), velocity_monomial(u - 1, v, e))
        if v:
            return multiply((pivots["v0"], pivots["v1"]), velocity_monomial(0, v - 1, e))
        if e:
            return multiply((pivots["e0"], pivots["e1"]), velocity_monomial(0, 0, e - 1))
        return ONE, ZERO

    @cache
    def profile(a, b, c):
        F = 4 + X[6]
        K = X[9] if name == "K135" else ZERO
        return F**a * ((K - F * X[7]) / 2)**b * (X[13] - F * X[10])**c

    rows = [0, 1, 2, 3, 6] if name == "K135" else [0, 1, 2, 3, 4, 6, 7]
    for i in rows:
        block = source.split(f"def row{i} : List (ℕ × Poly) := [\n")[1].split("\n\n")[0]
        table = {int(key): polynomial(text, denominator) for key, text, denominator in
                 re.findall(r"\(nat_lit (\d+),⟨\[(.*?)\], (\d+)⟩\)", block, re.S)}
        assert len(table) == block.count("⟨") > 0
        assert table == projected_row(i, (C, D), (wz, wh), precision, profile), (name, i, "source")

        result = [ZERO, ZERO]
        for key, coefficient in table.items():
            value = velocity_monomial(*digits(key, 3))
            for j in range(2):
                result[j] += cut(coefficient * value[j])
        expected = (ZERO, ZERO) if i in (0, 3, 6) else (pivots[f"a{i}"], pivots[f"b{i}"])
        assert tuple(result) == tuple(X[1] * x for x in expected), (name, i, "division")
        print(name, i, "source and divided polynomial agree", flush=True)


if __name__ == "__main__":
    for case in CASES:
        check_case(*case)
    print("All 38 identities agree over the exact rational polynomial ring.")
