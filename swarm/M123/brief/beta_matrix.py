"""M123 brief writer: M120's line Macaulay matrix in one graded piece, with the line's slope as an indeterminate:
(b, g) = s (beta, 1), i.e. beta = b/g. Output: a polynomial matrix in beta mod p, in the format of line_matrix.py,
with the target monomial as column 0 (so that price_series.c computes the annihilator of the target).

usage: swarm/sw run M123 swarm/M123/brief/beta_matrix.py RAWJSON D TARGET OUT [--zero v1,v2] [--prime P]
  RAWJSON  an M120 system with b, g free and a = 0 (lane/raw29.json, lane/raw_m7.json)
  TARGET   a monomial in k, s and the unknowns, e.g. k^10*s^2*r2 (its z-parity selects the piece)
Rows: all m * F_j of weighted degree D and the target's parity (maccert.rows_of on the supports), F_j homogenised with
k as in maccert.line_generators (weights k, b, g, s: 1; r_j, i_j, b_j, t_j: j) and scaled to integer coefficients.
Entries are polynomials in beta (b^i g^j -> beta^i s^(i+j)).
"""
import argparse
import json
import sys
from fractions import Fraction
from math import lcm
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'M120' / 'lane'))
import maccert  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument('raw'); ap.add_argument('D', type=int); ap.add_argument('target'); ap.add_argument('out')
ap.add_argument('--zero', default=''); ap.add_argument('--prime', type=int, default=2147483647)
args = ap.parse_args()
P, D = args.prime, args.D
zero = tuple(v for v in args.zero.split(',') if v)
d = json.loads(Path(args.raw).read_text())
names0 = d['names']
assert 'a' not in names0, 'part (ii-a) systems only (a = 0)'
unk = [n for n in names0 if n not in ('b', 'g')]
names = [n for n in unk if n != 'r2' and n not in zero] + ['r2', 's', 'k']
w = [maccert.weight(n) for n in names]
odd = [int(maccert.is_odd(n)) for n in names]
pos = {n: i for i, n in enumerate(names)}
gens = []
for grp in sorted(d['groups'], key=int):
    for text in d['groups'][grp]:
        f = maccert.parse(text, names0)
        top = max(sum(maccert.weight(n) * e for n, e in zip(names0, m)) for m in f)
        h = {}
        for m, c in f.items():
            e = [0] * len(names); bdeg = 0; dead = False; deg = 0
            for n, x in zip(names0, m):
                deg += maccert.weight(n) * x
                if not x:
                    continue
                if n == 'b':
                    bdeg += x; e[pos['s']] += x
                elif n == 'g':
                    e[pos['s']] += x
                elif n in zero:
                    dead = True
                else:
                    e[pos[n]] += x
            if dead:
                continue
            e[pos['k']] = top - deg
            poly = h.setdefault(tuple(e), {})
            poly[bdeg] = poly.get(bdeg, 0) + c
        h = {m: {k: c for k, c in pl.items() if c} for m, pl in h.items()}
        h = {m: pl for m, pl in h.items() if pl}
        if h:
            den = lcm(*[c.denominator for pl in h.values() for c in pl.values()])
            gens.append({m: {k: int(c * den) for k, c in pl.items()} for m, pl in h.items()})
tgt = maccert.parse(args.target, names)
assert len(tgt) == 1
T = next(iter(tgt))
assert sum(a * b for a, b in zip(w, T)) == D, 'target degree != D'
parity = sum(a * b for a, b in zip(odd, T)) % 2
support = [{m: 1 for m in g} for g in gens]
rows, _ = maccert.rows_of(names, w, odd, support, D, parity)
cols = maccert.monomials(w, odd, D, parity)
Tp = maccert.pack(T)
order = [Tp] + [c for c in cols if c != Tp]
cidx = {c: i for i, c in enumerate(order)}
packed = [[(maccert.pack(m), pl) for m, pl in g.items()] for g in gens]
maxdeg = max(max(pl) for g in gens for pl in g.values())
with open(args.out, 'w') as f:
    f.write(f'{len(rows)} {len(order)} {maxdeg} {P}\n')
    for mult, j in rows:
        ent = []
        for t, pl in packed[j]:
            dg = max(pl)
            ent.append(f'{cidx[mult + t]} {dg} ' + ' '.join(str(pl.get(k, 0) % P) for k in range(dg + 1)))
        f.write(f'{len(ent)}  ' + '  '.join(ent) + '\n')
print(f'{len(gens)} generators; piece of degree {D}, parity {parity}: {len(rows)} rows, {len(order)} columns; '
      f'max beta-degree {maxdeg}; target {args.target} = column 0; wrote {args.out}')
