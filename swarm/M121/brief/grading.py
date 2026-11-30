"""M121 brief writer: the lattice of Z-gradings of a raw stage file (iiG = 1/g), and kappa spreads of candidates.

A grading is w on (unknowns, h, g, s) with w(iiG) = -w(g) such that every row is homogeneous.  Prints the rank of
the difference lattice, a basis of the gradings, and for candidate weightings (dilation a_kj -> k-1, h,g,s -> 1,
plus multiples of the gradings) the generator degrees after clearing 1/g and kappa-homogenising.
"""
import re
import sys
from fractions import Fraction
import sympy

rows = [r for line in open(sys.argv[1]).read().splitlines() for r in line.split(',') if r != '0']


def terms(poly):
    for word in re.findall(r'[+-]?[^+-]+', poly):
        e = {}
        for tok in word.lstrip('+-').split('*'):
            if not tok[0].isdigit():
                n, _, p = tok.partition('^')
                e[n] = e.get(n, 0) + int(p or 1)
        yield e


unk = sorted({n for r in rows for e in terms(r) for n in e if n.startswith('a')},
             key=lambda n: tuple(map(int, n[1:].split('k'))))
V = unk + ['h', 'g', 's']
idx = {n: i for i, n in enumerate(V)}
E = []
for r in rows:
    vs = []
    for e in terms(r):
        v = [0] * len(V)
        for n, x in e.items():
            if n == 'iiG':
                v[idx['g']] -= x
            else:
                v[idx[n]] += x
        vs.append(v)
    E.append(vs)
diffs = []
for vs in E:
    for v in vs[1:]:
        diffs.append([a - b for a, b in zip(v, vs[0])])
M = sympy.Matrix(diffs)
print('variables', V)
print('rank of difference lattice', M.rank(), 'of', len(V))
ker = M.nullspace()
for k in ker:
    k = k * sympy.ilcm(*[x.q for x in k])
    print('grading', dict(zip(V, list(k))))


def report(w, label):
    degs, spreads = [], []
    for vs in E:
        ws = [sum(a * b for a, b in zip(w, v)) for v in vs]
        # clear 1/g: multiply by g^N, N = max power of 1/g; shifts every weight by N*w(g)
        N = max(0, -min(v[idx['g']] for v in vs))
        degs.append(max(ws) + N * w[idx['g']])
        spreads.append(max(ws) - min(ws))
    print(f'{label}: generator degrees {degs}; kappa spreads {spreads}')


dil = [int(n[1:].split('k')[0]) - 1 for n in unk] + [1, 1, 1]
report(dil, 'dilation (a_kj -> k-1; h,g,s -> 1)')


def report_z(w, label):
    """1/g kept as z = kappa^2/g (weight w(g)): a term with (1/g)^m gains 2 m w(g)."""
    degs = []
    for vs in E:
        degs.append(max(sum(a * b for a, b in zip(w, v)) + 2 * max(0, -v[idx['g']]) * w[idx['g']] for v in vs))
    print(f'{label}: generator degrees {degs} (sum {sum(degs)})')


report_z(dil, 'dilation, z-form')
# substitution a_kj = g^m * b_kj, m = m(k): the weight of b_kj is k-1-m(k); search small m per k
import itertools
best = []
ks = sorted({int(n[1:].split('k')[0]) for n in unk})
for ms in itertools.product(range(0, 3), repeat=len(ks)):
    mk = dict(zip(ks, ms))
    if any(k - 1 - mk[k] < 1 for k in ks):
        continue
    w = [int(n[1:].split('k')[0]) - 1 - mk[int(n[1:].split('k')[0])] for n in unk] + [1, 1, 1]
    degs = []
    for vs in E:
        gex = [v[idx['g']] + sum(mk[int(n[1:].split('k')[0])] * v[i] for i, n in enumerate(unk)) for v in vs]
        ws = [sum(mk[int(n[1:].split('k')[0])] * v[i] for i, n in enumerate(unk)) * 0 + sum(a * b for a, b in zip(w, v))
              + (g_ - v[idx['g']]) for v, g_ in zip(vs, gex)]
        N = max(0, -min(gex))
        degs.append(max(ws) + N)
    best.append((max(degs), sum(degs), mk, degs))
best.sort(key=lambda x: (x[0], x[1]))
for b in best[:5]:
    print('substitution m(k) =', b[2], 'max', b[0], 'sum', b[1], b[3])
