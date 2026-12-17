"""Reproduce the two mismatches at b5cfcce and test the fix at d894257.

Run from the root of the pressure worktree. Only the Lean kernel test
establishes the identities used in the proofs. This script uses the
standard library and integer dictionaries for diagnosis.
"""

import ast
import re
import sys
from fractions import Fraction
from functools import reduce
from operator import or_
from pathlib import Path


def exports(log):
    """Read the small #reduce outputs, ignoring Lake's replayed warnings."""
    lines = []
    for line in Path(log).read_text().splitlines():
        if line.startswith(('[(', '([')):
            lines.append(line)
        elif line.startswith(' ') and lines:
            lines[-1] += line
    for s in lines:
        s = re.sub(r'Int\.negSucc (\d+)', lambda m: str(-int(m[1])-1), s)
        yield ast.literal_eval(s.replace('Int.ofNat ', '').replace('true', 'True')
                               .replace('false', 'False'))


def pack(terms):
    out = {m: c for c, m in terms}
    assert [m for c, m in terms] == sorted(out) and all(out.values())
    return out


def row(file, name):
    """Parse the original packed lists in the generated Lean source."""
    s = Path(f'lean-pressure/QS/Data/{file}.lean').read_text()
    pieces = re.findall(r'^def ' + name + r'(?:_c?\d+)? : CPoly :=\n  \[(.*?)\]',
                        s, flags=re.M | re.S)
    pat = r'\(Int\.(negSucc|ofNat) \(nat_lit (\d+)\), nat_lit (\d+)\)'
    terms = [(int(a) if k == 'ofNat' else -1-int(a), int(b))
             for k, a, b in re.findall(pat, ' '.join(pieces))]
    assert terms and len(terms) == sum(piece.count('Int.') for piece in pieces)
    return pack(terms)


def jet(k, j):
    return row('RowLiftJet' + k, f'jet_{k}_{j}')


def digit(m, i):
    return m >> (8*i) & 255


def mono(*slots, c=1):
    return {sum(256**j for j in slots): c}


def addto(p, m, c):
    p[m] = p.get(m, 0) + c
    if not p[m]:
        del p[m]


def add(*polys):
    r = {}
    for p in polys:
        for m, c in p.items():
            addto(r, m, c)
    return r


def carry(p, q):
    a, b = reduce(or_, p, 0), reduce(or_, q, 0)
    while a and b:
        assert (a & 255) + (b & 255) < 256
        a >>= 8
        b >>= 8


def mul(p, q):
    carry(p, q)
    r = {}
    for i, a in p.items():
        for j, b in q.items():
            addto(r, i+j, a*b)
    return r


def rewrite(p, rules):
    """One factor per rule, with the original integer divisibility test."""
    for c, ids, rhs, ok in rules:
        assert ok
        keep, quot = {}, {}
        for m, a in p.items():
            n = m
            for i in ids:
                if not digit(n, i):
                    break
                n -= 256**i
            else:
                if a % c == 0:
                    quot[n] = a // c
                    continue
            keep[m] = a
        p = add(keep, mul(quot, pack(rhs)))
    return p


def diff(p):
    r = {}
    allowed = set(consts)
    prev = -1
    for i, terms in rates:
        assert i > prev
        prev = i
        allowed.add(i)
        q = pack(terms)
        carry(p, q)
        d = {m-256**i: a*digit(m, i) for m, a in p.items() if digit(m, i)}
        r = add(r, mul(d, q))
    mask = reduce(or_, p, 0)
    assert mask < 256**64 and all(not digit(mask, j) or j in allowed for j in range(64))
    return r


def adjusted():
    full = row('ClockDiskInputRow42', 'row42')
    p = {m: a for m, a in full.items() if not any(digit(m, i) for i in range(31, 35))}
    print('C42 terms', len(full), 'active', len(p))
    assert len(full) == 7811 and len(ops) == 10
    for j, (q, ok) in enumerate(ops):
        assert ok
        k, b, last = ('Q2', j, 5) if j < 6 else ('C', j-6, 3)
        z = jet(k, b) if b < last else diff(jet(k, b-1))
        if 0 < b < last:
            assert z == diff(jet(k, b-1))
        p = add(p, mul(pack(q), z))
    p = rewrite(p, simplify)
    print('Derivatives, support and carries passed. Adjusted terms', len(p))
    return p


def lead(label, p, src, fast, d):
    h, weights = {}, []
    for m, c in p.items():
        assert m < 256**48
        y = sum(digit(m, j) for j in [*range(12, 19), 43])
        a = digit(m, 19) + digit(m, 20)
        z = sum(digit(m, j) for j in [23, 24, 40, 41])
        w = digit(m, 0) - digit(m, 1) + (y if fast else 2*a) + 4*z
        weights.append(w)
        assert w <= d, (m, w, d)
        if w == d:
            t = {0: c}
            for j in range(48):
                for _ in range(digit(m, j)):
                    t = mul(t, src[j])
            h = add(h, t)
    print(label, 'safe, max weight', max(weights), 'leading terms', weights.count(d))
    return h


def bounded_tests(A, M, rules):
    """Test C42 separately at the two pilot speeds. A and M carry 120 and 12."""
    def at(p, r, sign, zero_slots):
        result = {}
        for m, c in rewrite(mul(mono(c=1152), p), rules).items():
            if any(digit(m, j) for j in zero_slots):
                continue
            d, s = digit(m, 40), digit(m, 41)
            addto(result, m - d*256**40 - s*256**41, Fraction(c, 1152) * r**d * sign**s)
        return result

    q = add(mul(mono(c=4), A), mul(mono(2, c=5), M))
    assert at(q, Fraction(1, 4), 1, (42, 47)) == add(mono(2, 2, 2, c=-108), mono(2, 2, 2, 46, c=96))
    print('Positive quarter, (4A + 5nM)/n^3 = 96l - 108')
    b = add(A, mul(mono(2, c=8), M))
    assert at(b, Fraction(1, 2), -1, (46, 47)) == add(mono(2, 2, 2, c=-432), mono(2, 2, 2, 42, c=84))
    print('Negative half, (A + 8nM)/n^3 = 84a - 432')


ops, (rates, consts), simplify, old0, old1, new0, new1, src0, src1, target = exports(sys.argv[1])
p = adjusted()
for fast, source, old, new in [(False, src0, old0, new0), (True, src1, old1, new1)]:
    print('Fast' if fast else 'Bounded')
    assert len(source) == 48 and all(ok for _, ok in source)
    src = [pack(q) for q, ok in source]
    A = lead('A', p, src, fast, 4)
    N = lead('N', jet('N', 0), src, fast, 4)
    M = lead('M', jet('M', 0), src, fast, 2)
    # Slots 2, 26, 35, 39, 40, 41, 42 are n, b11, I2, i, r, s, a.
    factor = add(mono(2, c=-9), mono(2, 40, 40, c=4), mono(2, 40, 41, c=-8))
    lhs = mul(mono(c=1152), add(A, mul(mono(39, 41, c=-1), N), mul(factor, M)))
    rhs = pack(target)
    residual = add(rewrite(lhs, old), mul(mono(c=-1), rhs))
    if fast:
        assert residual == mono(2, 2, 2, 42, c=414720)
        print('Original residual 414720 n^3 a')
    else:
        bounded_tests(A, M, new)
        pre = rewrite(lhs, old[:2])
        print('Largest sign power with a after profile', max(digit(m, 41) for m in pre if digit(m, 42)))
        factor = add(mono(c=-600), mono(2, 35, c=-480), mono(26, 39, c=-2181), mono(42, c=200))
        assert residual == mul(mono(2, 2, 2, 42, c=1024), mul(add(mono(), mono(41)), factor))
        print('Original residual 1024 n^3 a (1+s) (-600-480 n I2-2181 i b11+200 a)')
    assert rewrite(lhs, new) == rewrite(rhs, new)
    print('Corrected residual 0')
