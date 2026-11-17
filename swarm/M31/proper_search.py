"""search weight vectors w for which the top forms of the (AX)(i) core at p0 have only the trivial common zero
usage: proper_search.py h0 g0 s0 [maxw]"""
import sys, os, pickle, subprocess, itertools, time
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__)); RUNS = os.path.join(HERE, 'runs')
X = ['a2v', 'nr2', 'ni2', 'nr3', 'ni3']
tag = '_'.join(sys.argv[1:4]).replace('/', 'o')
maxw = int(sys.argv[4]) if len(sys.argv) > 4 else 4
spec = pickle.load(open(os.path.join(RUNS, 'i3_core_at_%s.pkl' % tag), 'rb'))
def fmt(sd, keys, p=32003):
    ts = []
    for xk in keys:
        v = sd[xk]
        if v == 0:
            continue
        c = v.numerator * pow(v.denominator, -1, p) % p
        if c == 0:
            continue
        mon = '*'.join('%s^%d' % (n, e) for n, e in zip(X, xk) if e)
        ts.append('%d%s' % (c, '*' + mon if mon else ''))
    return '+'.join(ts) if ts else '0'
def tops(w):
    out = []
    for st, sd in spec:
        dmax = max(sum(a * b for a, b in zip(w, xk)) for xk in sd)
        keys = [xk for xk in sd if sum(a * b for a, b in zip(w, xk)) == dmax]
        out.append((dmax, keys, sd))
    return out
good = []
t0 = time.time()
cands = [w for w in itertools.product(range(1, maxw + 1), repeat=5)]
from math import gcd
from functools import reduce
cands = [w for w in cands if reduce(gcd, w) == 1]
batch = []
for w in cands:
    tp = tops(w)
    # quick filter: variables occurring in multi-term or monomial top forms must cover everything
    polys = [fmt(sd, keys) for dmax, keys, sd in tp]
    batch.append((w, polys))
# one Singular process for all candidates (mod 32003: dimension test only; exact confirmation separately)
scr = 'ring r = 32003, (%s), dp;\nideal I; ideal G;\n' % ','.join(X)
for w, polys in batch:
    scr += 'I = %s;\nG = std(I);\nif (dim(G) == 0) { print("GOOD %s vdim " + string(vdim(G))); }\n' % (',\n'.join(p for p in polys if p != '0'), ','.join(str(v) for v in w))
scr += 'print("DONE");\nquit;\n'
r = subprocess.run(['taskset', '-c', '0-5', 'timeout', '3000', 'Singular', '-q'], input=scr, capture_output=True, text=True)
out = [l for l in r.stdout.split('\n') if l.startswith('GOOD') or l.startswith('DONE')]
print('\n'.join(out[:60]))
print('%d candidates, %d good (%.1fs)' % (len(cands), len(out) - 1, time.time() - t0))
