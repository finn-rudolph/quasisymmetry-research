"""Internal cross-check against the X151 exporter for absent modes.
Run at the repository root with swarm/sw run X218 swarm/X218/compare.py.
Lean proves its own identity without using this script.
"""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / 'lean-pressure/gen'), str(ROOT / 'swarm/X151')]

from pressure_input_tables import LP, lean_defs, parse_terms, jet
from speed import raw, deg_table
from pole7 import reduce, step, lower


def main():
    a, rows = raw(4)
    f = reduce(a, rows)
    f['M'] = step(a, f)
    nrow = lower(a, f, rows['C43'], 'drop43')
    g = a.g
    k, n, ni, x, b, j = (g[key] for key in ('k', 'nu', 'ni', 'x', 'c03', 'j2'))
    values = [k, g['ki'], n, ni, x]
    values += [g[f'{s}{i}'] for s in 'PT' for i in range(7)]
    values += [a.zero] * 6
    values += [g[s] for s in 'b20 b11 b02 c30 c21 c12 c03 j2 j4'.split()]
    values += [j * ni ** 2]
    values += [g[s] for s in 'I2 I4 pp pp2'.split()]
    values += [None] * 5
    values += [g[s] for s in 'e31 e22 e13 e04'.split()]

    def read(poly):
        total = a.zero
        for code, coeff in poly.items():
            term = coeff * a.one
            i = 0
            while code:
                code, r = divmod(code, 256)
                if r:
                    term *= values[i] ** r
                i += 1
            total += term
        return a.red(total)

    data = LP / 'QS/Data'
    diff = read(parse_terms(lean_defs(data / 'PlaceProjection.lean')['row']))
    assert read(jet('C43')) + diff == a.red(360 * rows['C43'])
    c = a.red(24 * f['C'] - read(jet('C')))
    m = a.red(12 * f['M'] - read(jet('M')))
    mult = lean_defs(data / 'RowLiftMultN.lean')
    deltas = {10: a.D(c), 12: c, 15: a.D(a.D(c)), 24: a.D(m), 25: m, 26: c, 27: a.D(c)}
    changes = sum((read(parse_terms(mult[f'mult_N_{i}'])) * t for i, t in deltas.items()), a.zero)
    pilot = read(jet('N'))
    assert a.red(pilot + diff + changes - 360 * nrow) == a.zero
    lead = k**4 * (432 * n * b * (3 * x**2 - n**2) - 144 * x * j * (ni * x**2 + n))
    rem = a.red(lead - diff - changes)
    weights = [(d + t, q, q + t, q + d + t) for q, d, t in deg_table(a, rem)]
    peaks = tuple(map(max, zip(*weights)))
    print('X151 C43 and N match. Terms in the remainder', len(rem), 'maxima', peaks)
    assert (len(rem), peaks) == (105, (4, 2, 3, 6))


if __name__ == '__main__':
    main()
