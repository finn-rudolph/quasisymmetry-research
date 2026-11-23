# Last updated 2026-11-23 04:22 by the referee of M75 (Claude Opus 5.5)
"""Referee test: generic rank of the linearised matrix N (rows of X41's line reduction guard11_<line>, s0 dropped, split by
monomials of a3..a8 times the remaining normal columns u) at random (tau, a2) mod 65521: rank N - rank N_hi = #u means
the linear criterion of swarm/M75/theorem.md Prop. 1 holds generically on the line. usage: line_rank.py line"""
import sys, gzip, json, random
import sympy as sp
from flint import nmod_mat
line = sys.argv[1]; p = 65521
d = json.loads(gzip.open('swarm/X41/runs/guard11_%s.json.gz' % line).read())
par = d['par']; S = {n: sp.Symbol(n) for n in par}; tau, a2 = S['tau'], S['a2v']; hi = [S[n] for n in par[2:]]
res = [r for r in d['residual'] if r['st'] <= 11]
ucols = sorted(set(c for r in res for c in r['r'] if c != 's0'))
rows, keys = [], set()
for r in res:
    ent = {}
    for c in ucols:
        if c not in r['r']: continue
        P = sp.Poly(sp.sympify(r['r'][c], locals=S), *hi)
        for mon, co in zip(P.monoms(), P.coeffs()):
            ent[(mon, c)] = ent.get((mon, c), 0) + co
    ent = {k: sp.expand(v) for k, v in ent.items() if sp.expand(v) != 0}
    if ent: rows.append(ent); keys |= set(ent)
cols = sorted(keys, key=lambda k: (sum(k[0]) > 0, k))
rnd = random.Random(3)
for _ in range(3):
    b = {tau: rnd.randrange(1, p), a2: rnd.randrange(1, p)}
    M = nmod_mat(len(rows), len(cols), p)
    for i, ent in enumerate(rows):
        for k, v in ent.items():
            q = sp.Rational(v.subs(b)); M[i, cols.index(k)] = int(q.p) * pow(int(q.q), -1, p) % p
    hic = [j for j, k in enumerate(cols) if any(k[0])]
    Mh = nmod_mat(len(rows), len(hic), p)
    for i in range(len(rows)):
        for jj, j in enumerate(hic): Mh[i, jj] = int(M[i, j])
    print(line, 'u =', ucols, 'rows', len(rows), 'cols', len(cols), 'rank N, N_hi:', M.rank(), Mh.rank(), 'diff', M.rank() - Mh.rank(), flush=True)
