"""M136: structure of the top-rung level-5 system (from build_l5.py --top --dump): degrees per variable, sign
symmetries (each variable flipped alone and in pairs: invariant / anti-invariant), quasi-homogeneity (a weight
vector making each polynomial weighted-homogeneous, by linear algebra on exponent differences)."""
import pickle, sys, itertools
import numpy as np
from sympy import Matrix
dd = pickle.load(open(sys.argv[1], 'rb'))
names = dd['names']; nv = len(names)
polys = {('N%d' % k): v for k, v in dd['N'].items()}
polys.update({('W%d' % k): v for k, v in dd['W'].items()})
polys.update({('KC%d' % (i + 1)): v for i, v in enumerate(dd['KC'])})
print('variables', names)
for nm, f in polys.items():
    degs = [max(e[j] for e in f) for j in range(nv)]
    mins = [min(e[j] for e in f) for j in range(nv)]
    print('%-5s terms %6d  deg per var %s  min %s' % (nm, len(f), degs, mins))
# sign symmetries: parity classes of exponent vectors mod 2
print('\nparity: for each poly, the set of parity vectors (mod 2) of its monomials, rank over F_2 of differences')
for nm, f in polys.items():
    par = {tuple(x % 2 for x in e) for e in f}
    base = next(iter(par))
    diffs = [tuple((a - b) % 2 for a, b in zip(v, base)) for v in par]
    # F2 rank
    rows = [int(''.join(map(str, v)), 2) for v in diffs if any(v)]
    basis = []
    for r in rows:
        for b in basis:
            r = min(r, r ^ b)
        if r:
            basis.append(r)
    print('%-5s %d parity classes, F2-rank of differences %d' % (nm, len(par), len(basis)))
# common sign symmetries: s in F2^nv with s.e constant mod 2 on each poly
good = []
for s in itertools.product((0, 1), repeat=nv):
    if not any(s):
        continue
    ok = True
    for nm, f in polys.items():
        vals = {sum(a * b for a, b in zip(s, e)) % 2 for e in f}
        if len(vals) > 1:
            ok = False; break
    if ok:
        good.append(s)
print('\nsign symmetries (flip set) common to all polys incl. KC:', [[names[j] for j in range(nv) if s[j]] for s in good])
# quasi-homogeneity: weights w with w.(e - e0) = 0 for all monomials e of each poly
rows = []
for nm, f in polys.items():
    es = list(f)
    e0 = es[0]
    for e in es[1:]:
        rows.append([a - b for a, b in zip(e, e0)])
M = Matrix(rows)
ns = M.nullspace()
print('\nweight vectors making every poly quasi-homogeneous:', [list(v) for v in ns])
