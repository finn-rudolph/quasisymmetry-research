"""M121 brief writer: weights for the unknowns of the raw system on a line (params = t, weight 1) that minimise the
sum of kappa spreads after clearing 1/g, with sum of weights fixed to that of the dilation weights (LP, then round).
Rows: exponent vectors in (unknowns, t) after clearing: t-exponent = h+g+s exponents - iiG + N."""
import re, sys
import numpy as np
from scipy.optimize import linprog
rows = [r for line in open(sys.argv[1]).read().splitlines() for r in line.split(',') if r != '0']
H, G, S = (int(x) for x in sys.argv[2].split(','))
def terms(poly):
    for word in re.findall(r'[+-]?[^+-]+', poly):
        e = {}
        for tok in word.lstrip('+-').split('*'):
            if not tok[0].isdigit():
                n, _, p = tok.partition('^'); e[n] = e.get(n, 0) + int(p or 1)
        yield e
unk = sorted({n for r in rows for e in terms(r) for n in e if n.startswith('a')}, key=lambda n: tuple(map(int, n[1:].split('k'))))
U = len(unk); ix = {n: i for i, n in enumerate(unk)}
R = []
for r in rows:
    T = list(terms(r)); N = max(e.get('iiG', 0) for e in T); vs = set()
    for e in T:
        if (H == 0 and e.get('h', 0)) or (S == 0 and e.get('s', 0)) : continue
        v = [0] * (U + 1)
        for n, x in e.items():
            if n.startswith('a'): v[ix[n]] += x
        v[U] = e.get('h', 0) + e.get('g', 0) + e.get('s', 0) - e.get('iiG', 0) + N
        vs.add(tuple(v))
    R.append(sorted(vs))
dil = [int(n[1:].split('k')[0]) - 1 for n in unk]
# variables: w (U), hi_r, lo_r (2 per row); t weight 1
nr = len(R); nv = U + 2 * nr
c = np.zeros(nv); c[U:U + nr] = 1; c[U + nr:] = -1
A, b = [], []
for r, vs in enumerate(R):
    for v in vs:
        row = np.zeros(nv); row[:U] = v[:U]; row[U + r] = -1; A.append(row); b.append(-v[U])      # w.v + t <= hi
        row = np.zeros(nv); row[:U] = [-x for x in v[:U]]; row[U + nr + r] = 1; A.append(row); b.append(v[U])  # lo <= w.v + t
Aeq = np.zeros((1, nv)); Aeq[0, :U] = 1
res = linprog(c, A_ub=np.array(A), b_ub=np.array(b), A_eq=Aeq, b_eq=[sum(dil)], bounds=[(1, 9)] * U + [(None, None)] * (2 * nr))
w = [round(x) for x in res.x[:U]]
def spreads(w):
    return [max(sum(a * b for a, b in zip(w, v[:U])) + v[U] for v in vs) - min(sum(a * b for a, b in zip(w, v[:U])) + v[U] for v in vs) for vs in R]
def degs(w):
    return [max(sum(a * b for a, b in zip(w, v[:U])) + v[U] for v in vs) for vs in R]
print('unknowns', unk)
print('dilation', dil, 'spread sum', sum(spreads(dil)), 'degrees', degs(dil))
print('LP      ', w, 'spread sum', sum(spreads(w)), 'degrees', degs(w), res.status)
