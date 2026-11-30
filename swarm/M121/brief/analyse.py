"""M121 brief writer: inspect a raw stage file from gen_raw.py: unknowns, powers of 1/g, degrees, gradings."""
import re
import sys
from fractions import Fraction
from collections import Counter

rows = [line.split(',') for line in open(sys.argv[1]).read().splitlines()]


def terms(poly):
    for word in re.findall(r'[+-]?[^+-]+', poly):
        c = Fraction(-1 if word[0] == '-' else 1)
        e = {}
        for tok in word.lstrip('+-').split('*'):
            if tok[0].isdigit():
                c *= Fraction(tok)
            else:
                n, _, p = tok.partition('^')
                e[n] = e.get(n, 0) + int(p or 1)
        yield c, e


def dil(name):
    if name in ('h', 'g', 's'):
        return 1
    if name == 'iiG':
        return -1
    return int(name[1:name.index('k')]) - 1


def zpar(name):
    if name in ('h', 'g', 's', 'iiG'):
        return 1
    k, j = map(int, name[1:].split('k'))
    n = k - (1 - k % 2)
    return (n - j) % 2


allv = Counter()
for st, rr in enumerate(rows, start=5):
    for i, p in enumerate(rr):
        T = list(terms(p))
        vs = Counter()
        for c, e in T:
            for n in e:
                vs[n] += 1
        allv.update(vs.keys())
        maxG = max(e.get('iiG', 0) for c, e in T)
        minGpos = max(e.get('g', 0) for c, e in T)
        tdeg = max(sum(v for n, v in e.items() if n not in ('iiG',)) for c, e in T)
        udeg = max(sum(v for n, v in e.items() if n.startswith('a')) for c, e in T)
        # dilation weight with iiG -> -1: range
        wts = sorted({sum(dil(n) * v for n, v in e.items()) for c, e in T})
        pars = {sum(zpar(n) * v for n, v in e.items()) % 2 for c, e in T}
        unk = sorted(n for n in vs if n.startswith('a'))
        print(f'stage {st} row {i+1}: {len(T)} terms, max iiG^{maxG}, max g^{minGpos}, deg(all) {tdeg}, '
              f'deg(unknowns) {udeg}, dilation weights {wts[0]}..{wts[-1]}, z-parities {pars}, unknowns {unk}')
print('all variables', sorted(allv))
