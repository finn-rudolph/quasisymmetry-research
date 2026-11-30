"""M121 brief writer: write a raw stage file (gen_raw.py) in M120's raw_*.json format, so that M120's
lane/luprobe.py and lane/maccert.py read it unchanged.

- 1/g (iiG) is cleared: each row is multiplied by g^N, N its largest power of iiG.
- M120's tools take an unknown's weight from the second character of its name and its z-parity from the first
  (i, b, t: odd).  The dilation weight of a_kj is k - 1; its z-parity is that of n - j (n = k or k - 1), the sign of
  the monomial x^p y^j z^(n-j) under z -> -z.  So a_kj is renamed  i<k-1>x<k><j>  (odd) or  e<k-1>x<k><j>  (even).
- Parameters: M119's (h, g, s) become (b, g, a) (all of weight 1 and odd, as in M120's (i) systems), so M120's line
  syntax A:B1:B0 means (h, g, s) = t (B1, B0, A).

Usage: python3 to_json.py RAWFILE OUT.json [--stages 7-10]
"""
import json
import re
import sys
from fractions import Fraction

src, out = sys.argv[1], sys.argv[2]
# optional: weights for a30,a31,a40,..,a92 (comma-separated, in that order) instead of the dilation weights k - 1
WT = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else None
ORDER = ['a3k0','a3k1','a4k0','a4k1','a4k2','a5k0','a5k1','a5k2','a6k0','a6k1','a6k2','a7k0','a7k1','a7k2','a8k0','a8k1','a8k2','a9k2']
rows = [r for line in open(src).read().splitlines() for r in line.split(',') if r != '0']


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


def rename(n):
    if n in ('h', 'g', 's'):
        return {'h': 'b', 'g': 'g', 's': 'a'}[n]
    k, j = map(int, n[1:].split('k'))
    nn = k - (1 - k % 2)
    wt = WT[ORDER.index(n)] if WT else k - 1
    return f"{'i' if (nn - j) % 2 else 'e'}{wt}x{k}{j}"


names = set()
groups = {}
for i, r in enumerate(rows):
    T = list(terms(r))
    N = max(e.get('iiG', 0) for c, e in T)
    acc = {}
    for c, e in T:
        e = dict(e)
        gpow = N - e.pop('iiG', 0)
        if gpow:
            e['g'] = e.get('g', 0) + gpow
        key = tuple(sorted((rename(n), x) for n, x in e.items()))
        acc[key] = acc.get(key, 0) + c
    words = []
    for key, c in acc.items():
        if not c:
            continue
        names.update(n for n, _ in key)
        mon = '*'.join(n if x == 1 else f'{n}^{x}' for n, x in key)
        words.append(f'{c}*{mon}' if mon else f'{c}')
    poly = '+'.join(words).replace('+-', '-')
    groups.setdefault(str(i + 1), []).append(poly)
json.dump({'groups': groups, 'names': sorted(names)}, open(out, 'w'))
print('wrote', out, len(rows), 'generators,', len(names), 'names:', sorted(names))
