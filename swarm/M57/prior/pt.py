"""Exact canonical solution at rational points (height proxy for the bivariate certificate).
usage: pt.py STRUCT"""
import sys, json, time
from fractions import Fraction
from math import lcm
from flint import fmpq_mat, fmpq
structf = sys.argv[1]
plane = json.load(open('/home/d92/Code/mhd/swarm/M53/runs/planeB_Q.json'))
polys = []
for r in plane['rows']:
    d = {}
    for es, c in r['terms'].items():
        e = tuple(map(int, es.split(',')))
        d.setdefault(e[2:] + (0,), []).append((e[0], e[1], Fraction(c)))
    polys.append(d)
G = {}
for es, c in plane['guard'].items():
    e = tuple(map(int, es.split(',')))
    G.setdefault(e[2:] + (1,), []).append((e[0], e[1], Fraction(c)))
G[(0,) * 6] = [(0, 0, Fraction(-1))]
polys.append(G)
st = json.load(open(structf))
piv = [(i, tuple(m)) for i, m in st['pivot_unknowns']]
rowpos = {tuple(m): a for a, m in enumerate(st['pivot_monomials'])}
n = len(piv); one = rowpos[(0,) * 6]
for (h, g) in [(1, 1), (1, -1), (2, 1), (Fraction(1, 2), Fraction(1, 3))]:
    t = time.time()
    A = [[Fraction(0)] * n for _ in range(n)]
    for c, (i, m) in enumerate(piv):
        for e, lst in polys[i].items():
            mu = tuple(x + y for x, y in zip(m, e))
            if mu in rowpos:
                A[rowpos[mu]][c] += sum(q * Fraction(h) ** a * Fraction(g) ** b for a, b, q in lst)
    M = fmpq_mat(n, n, [fmpq(x.numerator, x.denominator) for row in A for x in row])
    b = fmpq_mat(n, 1, [fmpq(1 if k == one else 0) for k in range(n)])
    x = M.solve(b)
    xs = [x[j, 0] for j in range(n)]
    nz = [q for q in xs if q != 0]
    den = lcm(*[int(q.q) for q in nz])
    nums = [abs(int(q.p) * (den // int(q.q))) for q in nz]
    print('point', h, g, 'nonzero', len(nz), 'common denominator bits', den.bit_length(),
          'max numerator bits (over common den)', max(v.bit_length() for v in nums),
          'max lowest-terms bits', max(max(abs(int(q.p)).bit_length(), int(q.q).bit_length()) for q in nz),
          '%.2f s' % (time.time() - t), flush=True)
