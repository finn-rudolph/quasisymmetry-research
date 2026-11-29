"""Check the kernel certificate over Q(g) for h=s=1, using exact integers."""
import gzip
import json
import re
import subprocess
import sys
from fractions import Fraction
from functools import cache
from math import lcm
from pathlib import Path
from tempfile import NamedTemporaryFile

VARIABLES = ("a4k0", "a4k1", "a4k2", "a3k0", "a3k1")
WEIGHTS = (4, 3, 2, 2, 1)
CUTOFF = 18
LOWEST_WEIGHT = 15


def weight(monomial):
    return sum(x * y for x, y in zip(monomial, WEIGHTS))


@cache
def monomials(index, budget):
    if index == len(WEIGHTS):
        return [()]
    w = WEIGHTS[index]
    return [(i,) + rest for i in range(budget // w + 1)
            for rest in monomials(index + 1, budget - i * w)]


def summands(expression):
    start = depth = 0
    for i, symbol in enumerate(expression):
        if not depth and i and symbol in "+-":
            yield expression[start:i]
            start = i
        depth += (symbol == "(") - (symbol == ")")
    yield expression[start:]


def parameter_monomial(text):
    m = re.fullmatch(r"([+-]?)(?:(\d+)\*?)?(?:g(?:\^(\d+))?)?", text)
    assert m, text
    coefficient = int((m[1] or "+") + (m[2] or "1"))
    return coefficient, int(m[3] or ("1" if "g" in text else "0"))


def laurent_coefficient(text):
    parts = text.replace("(", "").replace(")", "").split("/")
    den, power = parameter_monomial(parts[1]) if len(parts) == 2 else (1, 0)
    return {e - power: Fraction(c, den)
            for c, e in map(parameter_monomial, summands(parts[0]))}


def necessary_equations():
    with NamedTemporaryFile(dir=".", prefix=".ax-line-", mode="w+") as residuals:
        cmd = [sys.executable, "alg_jets.py", "10", "--h", "1", "--s", "1",
               "--g", "g", "--gb", "--manual", "--save-remainders", residuals.name]
        program = subprocess.check_output(cmd, text=True)
        run = subprocess.run(["Singular", "-q"], input=program, capture_output=True,
                             text=True, check=True)
        assert not run.stderr and not re.search(r"^\s*\?", run.stdout, re.MULTILINE), run
        equations = [eq for line in residuals.read().splitlines() for eq in line.split(",")]
    assert len(equations) == 10
    return equations


def make_matrix():
    columns = sorted((m for m in monomials(0, CUTOFF) if weight(m) >= LOWEST_WEIGHT),
                     key=lambda m: (-weight(m), m))
    column_index = {m: i for i, m in enumerate(columns)}
    rows, coefficients, degrees = [], [], []
    for equation in necessary_equations():
        terms = {}
        for term in summands(equation):
            first_variable = re.search(r"a[34]k\d", term)
            coefficient = term[:first_variable.start()].rstrip("*") if first_variable else term
            if coefficient in ("", "+", "-"):
                coefficient += "1"
            powers = [re.search(var + r"(?:\^(\d+))?", term) for var in VARIABLES]
            exponents = tuple(int(m[1] or 1) if m else 0 for m in powers)
            assert exponents not in terms
            terms[exponents] = laurent_coefficient(coefficient)
        degree = max(map(weight, terms))
        degrees.append(degree)
        leading = {m: q for m, q in terms.items() if degree - weight(m) <= CUTOFF - LOWEST_WEIGHT}
        den = lcm(*(v.denominator for q in leading.values() for v in q.values()))
        shift = -min(e for q in leading.values() for e in q)
        indices = {}
        for m, q in leading.items():
            indices[m] = len(coefficients)
            coefficients.append([int(q.get(i - shift, 0) * den) for i in range(max(q) + shift + 1)])
        for multiplier in monomials(0, CUTOFF - degree):
            row = []
            for m, i in indices.items():
                col = column_index.get(tuple(a + b for a, b in zip(multiplier, m)))
                if col is not None:
                    row.append((col, i))
            if row:
                rows.append(row)
    assert degrees == [7, 6, 9, 8, 10, 9, 8, 11, 10, 12]
    assert (len(rows), len(columns)) == (1208, 874)
    return rows, coefficients


def evaluate(polynomial, x):
    value = 0
    for coefficient in reversed(polynomial):
        value = x * value + coefficient
    return value


def main():
    rows, coefficients = make_matrix()
    certificate = json.loads(gzip.decompress(Path("line_kernel.json.gz").read_bytes()))
    assert len(certificate) == 59
    matrix_degree = max(len(a) - 1 for a in coefficients)
    kernel_degree = max(len(a) - 1 for vector in certificate for _, a in vector)
    for x in range(1, matrix_degree + kernel_degree + 2):
        values = [evaluate(a, x) for a in coefficients]
        vectors = [{i: evaluate(a, x) for i, a in vector} for vector in certificate]
        if x == 1:
            # Each vector has a nonzero coordinate private to that vector.
            private = set()
            for i in range(874):
                active = [j for j, v in enumerate(vectors) if v.get(i, 0)]
                if len(active) == 1:
                    private.update(active)
            assert len(private) == 59
        for v in vectors:
            for row in rows:
                assert sum(values[k] * v[i] for i, k in row if i in v) == 0
    print(f"59 independent kernel vectors verified. The products have degree at most "
          f"{matrix_degree + kernel_degree}.")


if __name__ == "__main__":
    main()
