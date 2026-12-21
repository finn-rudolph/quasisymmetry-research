"""Generate the P5 pivot relations from the kernel input of conic_lower.py.

Replay the high cubic after gen/projected_third_convert.py with
    swarm/sw run X328 lean-pressure/gen/conic_pivots.py

The pivot order is X158 C, with z = -Dk/ω and η = kz. We work modulo
A Ai - 1 and ω ωi - 1. Each row, before *any* substitution, occurs in
a checked integer linear combination. No pivot assumes B03 = 0.
"""
from fractions import Fraction as F
from math import lcm

from conic_lower import b, define, lower, mon, slots, write
from pressure_input_tables import digit, padd, pmul, pscale, var

GUARDS = [('inverseA', mon(0, 1), {mon(0, 1): 1, 0: -1}),
          ('inverseW', mon(2, 3), {mon(2, 3): 1, 0: -1})]
SLOTS = {'I4': 13, 'J2': 14, 'J4': 15, 'PP': 16, 'PP2': 17, 'U': 7, 'V': 8}


def index(name):
    if name in SLOTS:
        return SLOTS[name]
    assert len(name) == 3 and name.startswith('B')
    return 20 + 6*int(name[1]) + int(name[2])


def fifth_poly(data):
    """Conic.fifthPoly: move a numerator of 19π or a raw test into Conic.base."""
    codes = [0, 1, 2, 3, 4] + list(map(index, [
        'V', 'U', 'I4', 'PP', 'PP2', 'J2', 'B20', 'B11', 'B02', 'B30', 'B21', 'B12',
        'B40', 'B31', 'B22', 'B13', 'B04']))
    assert len(set(codes)) == len(codes) and max(data) < 256**len(codes)
    return {sum(digit(m, i)*mon(j) for i, j in enumerate(codes)): c for m, c in data.items()}


def divide(p, rules):
    """Successive division by already solved variables and the two guards."""
    qs = []
    for label, key, r in rules:
        q = {}
        support = b.variables({key: 1})
        while True:
            step = {m-key: F(c, r[key]) for m, c in p.items()
                    if all(digit(m, i) >= digit(key, i) for i in support)}
            if not step:
                break
            p = padd(p, pmul(step, r), -1)
            q = padd(q, step)
        if q:
            qs.append((label, q))
    return p, qs


def inverse(p):
    """A Laurent unit in A, ω. Every other pivot fails closed."""
    (m, c), = p.items()
    assert m < 256**4
    return {sum(digit(m, i)*mon(i ^ 1) for i in range(4)): F(1, c)}


def denominator(p):
    return lcm(*(x.denominator for x in p.values()))


def integers(p, D):
    out = pscale(p, D)
    assert all(c.denominator == 1 for c in out.values())
    return {m: int(c) for m, c in out.items()}


class Pivots:
    def __init__(self, rows):
        self.rows = {k: (D, slots(row, D)) for k, (_, _, row, _, D, *_) in rows.items()}
        self.rules = []
        self.out = []

    def reduce(self, p):
        return divide(p, self.rules + GUARDS)[0]

    def assume_zero(self, name):
        i = index(name)
        self.rules.append((f'Quartic.Tables.atom {i}', mon(i), var(i)))

    def column(self, key, weight):
        """One weighted slot, accounting for the integer scale of the column."""
        row, e, f = key
        D, coeffs = self.rows[row]
        return f'slot p{row} {e+10} {f}', pscale(coeffs[e, f], D), pscale(weight, F(1, D))

    def relation(self, name, key, target, weight):
        self.combine(name, target, [self.column(key, weight)])

    def combine(self, name, target, sources):
        """Express target in terms of weighted inputs and previously solved equations."""
        parts = []
        r = target
        for label, poly, weight in sources:
            r = padd(r, pmul(weight, poly), -1)
            parts.append((label, pscale(weight, -1)))
        r, qs = divide(r, self.rules + GUARDS)
        assert not r, (name, len(r), list(r.items())[:2])
        parts.extend((label, pscale(q, -1)) for label, q in qs)
        N = lcm(*(denominator(q) for _, q in parts))
        print(name, 'terms', len(target), 'multipliers', sum(len(q) for _, q in parts),
              'from', ', '.join(k for k, _ in parts))
        inputs = []
        for i, (src, q) in enumerate(parts):
            label = f'{name}_m{i}'
            self.out.append(define(label, integers(q, N)))
            inputs.append(f'({label}, {src})')
        terms = ',\n    '.join(inputs)
        self.out.append(f'''def {name}_inputs : List (CPoly × CPoly) :=
  [{terms}]

theorem {name}_check : checkSum (([({N}, 0)], {name}) :: {name}_inputs) = true := by
  decide +kernel
''')

    def solve(self, row, e, f, name):
        key = row, e, f
        idx = index(name)
        reduced = self.reduce(self.rows[row][1][e, f])
        coeff = b.pderiv(reduced, idx)
        unit = inverse(coeff)
        eq = self.reduce(pmul(unit, reduced))
        assert b.pderiv(eq, idx) == {0: 1}
        D = denominator(eq)
        eq = integers(eq, D)
        label = 'solve' + name
        self.out.append(define(label, eq))
        self.relation(label, key, eq, pscale(unit, D))
        self.rules.append((label, mon(idx), eq))

    def finish(self, row, e, f, name, target):
        reduced = self.reduce(self.rows[row][1][e, f])
        # Only the point (A, Ai, ω, ωi, I₂) survives.
        assert all(m < 256**5 for m in reduced)
        D = denominator(reduced)
        assert integers(reduced, D) == target, name
        self.relation(name, (row, e, f), target, {0: D})


CUBIC = [('Q2', 0, 1, 'B11'), ('C32', 0, 1, 'B21'), ('Q2', 1, 0, 'B02'),
         ('C32', 1, 0, 'B20'), ('Q3', 1, 0, 'B12'), ('Q2', 0, 0, 'PP'),
         ('C32', 0, 0, 'I4'), ('Q3', 0, 0, 'B30')]

THIRD = [('C43', 2, 0, 'U'), ('C42', 2, 0, 'V'), ('C43', 0, 0, 'B13'),
         ('C42', 0, 1, 'B31'), ('C43', 0, 1, 'B04'), ('C42', 0, 0, 'PP2'),
         ('C42', 1, 0, 'B22'), ('Q4', 1, 0, 'B40')]


def third(convert):
    rows = lower('third')
    p = Pivots(rows)
    p.assume_zero('J2')
    for key in CUBIC + THIRD:
        p.solve(*key)
    # Check X325's free B03 observation symbolically before using M330.
    c03 = var(index('B03'))
    assert p.reduce(c03) == c03
    assert p.reduce(var(index('B21'))) == c03
    for name in ['B13', 'B31']:
        assert p.reduce(pscale(var(index(name)), 2)) == c03
    assert p.reduce(var(index('U'))) == {}
    assert p.reduce(pscale(var(index('V')), 243)) == {mon(2, 2, 2): 4}
    # Repeat only the 11 pivots needed for the four final equations.
    # In particular B03, B21, B13 and B31 never have to be eliminated.
    print('Reduced solve, with U, B21, B13, B31, B40 left free')
    p = Pivots(rows)
    p.assume_zero('J2')
    for key in CUBIC + THIRD:
        if key[-1] not in {'U', 'B21', 'B13', 'B31', 'B40'}:
            p.solve(*key)
    inputs = b.lean_defs(convert)
    for row, e, name in [('Q2', -1, 'rawQ2'), ('Q3', -1, 'rawQ'),
                         ('Q4', -1, 'rawR'), ('Q4', 0, 'rawS')]:
        p.finish(row, e, 0, name, b.parse_terms(inputs[name]))
    write('ThirdSpeedPivots', ['Lib.ConicSlots', 'Data.ThirdSpeedLowerJets',
          'Data.ThirdSpeedExclusionConvert'], 'ThirdSpeed',
          'Generated by gen/conic_pivots.py. X158 C, high cubic.\n'
          'Each pivot uses the original row, earlier pivots and the two unit relations.', p.out)


if __name__ == '__main__':
    third(b.LP / 'QS/Data/ThirdSpeedExclusionConvert.lean')
