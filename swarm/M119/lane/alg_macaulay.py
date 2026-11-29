"""Parse the five-variable residuals and construct their exact weighted Macaulay matrix."""
import argparse
import math
import re
from fractions import Fraction
from functools import cache
from pathlib import Path

VARIABLES = ('a4k0', 'a4k1', 'a4k2', 'a3k0', 'a3k1')
WEIGHTS = (4, 3, 2, 2, 1)


def parse_polynomial(text):
    terms = {}
    for signed_term in re.findall(r'[+-]?[^+-]+', text):
        coefficient = Fraction(-1 if signed_term.startswith('-') else 1)
        exponents = [0] * len(VARIABLES)
        for factor in signed_term.lstrip('+-').split('*'):
            if factor[0].isdigit():
                coefficient *= Fraction(factor)
            else:
                name, *power = factor.split('^')
                exponents[VARIABLES.index(name)] += int(power[0]) if power else 1
        monomial = tuple(exponents)
        assert monomial not in terms
        terms[monomial] = coefficient
    return terms


def read_residuals(path, stages):
    lines = Path(path).read_text().splitlines()
    assert len(lines) >= stages
    return [parse_polynomial(f) for line in lines[:stages] for f in line.split(',')]


def weighted_degree(m):
    return sum(a * b for a, b in zip(m, WEIGHTS))


@cache
def monomials(weights, degree):
    if not weights:
        return [()] if degree >= 0 else []
    return [(a,) + suffix for a in range(degree // weights[0] + 1)
            for suffix in monomials(weights[1:], degree - a * weights[0])]


def write_matrix(equations, degree, output):
    basis = monomials(WEIGHTS, degree)
    assert not any(basis[0])
    index = {m: i for i, m in enumerate(basis)}
    multipliers = [monomials(WEIGHTS, degree - max(map(weighted_degree, f))) for f in equations]
    row_count = sum(map(len, multipliers))
    with open(output, 'w') as stream:
        print(row_count, len(basis), file=stream)
        for f, block in zip(equations, multipliers):
            den = math.lcm(*(c.denominator for c in f.values()))
            for shift in block:
                entries = []
                for m, c in f.items():
                    exponent = tuple(a + b for a, b in zip(m, shift))
                    entries.extend((index[exponent], int(c * den)))
                print(len(f), *entries, file=stream)
    print(f'Macaulay matrix: {row_count} rows, {len(basis)} monomials')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('input')
    parser.add_argument('nstages', type=int)
    parser.add_argument('--matrix', type=int, required=True)
    parser.add_argument('--output', default='alg_matrix.data')
    args = parser.parse_args()
    write_matrix(read_residuals(args.input, args.nstages), args.matrix, args.output)
