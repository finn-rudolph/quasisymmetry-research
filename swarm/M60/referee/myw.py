"""Referee M60: independent writer (no qslib, no M60 script) for CORE10 (M43) or M50's core on an affine line
(h0, g0, s0) = (a0 + a1 t, b0 + b1 t, c0 + c1 t), with an optional Kummer substitution x_j -> x_j^w_j of the unknowns
(s1v, s2v, nr2, nr3, ni2) and guard zg * G(t) - 1, G = h0 g0 s0 (CORE10) or h0 g0 s0 (8 h0 - g0) (M50) on the line.
usage: python myw.py --src core10|m50 --p P --line "a0,a1;b0,b1;c0,c1" [--w 2,5,1,3,2] [--polys 0-18] [--plant N]
                     [--search B] --out PREFIX
--search B: print the weight vectors in 1..B for which every unknown occurs in some weighted top form (my own code)."""
import argparse, json, gzip, re, random, itertools, sys
from fractions import Fraction
from flint import fmpz_mpoly_ctx, nmod_mpoly_ctx

ap = argparse.ArgumentParser()
ap.add_argument('--src', default='core10'); ap.add_argument('--p', type=int, default=65521)
ap.add_argument('--line', required=True); ap.add_argument('--w', default='1,1,1,1,1')
ap.add_argument('--polys', default='0-18'); ap.add_argument('--plant', type=int, default=0)
ap.add_argument('--search', type=int, default=0); ap.add_argument('--out', default='')
A = ap.parse_args()
p = A.p
use = ['s1v', 's2v', 'nr2', 'nr3', 'ni2', 'h0', 'g0', 's0']
CZ = fmpz_mpoly_ctx.get(use, 'degrevlex')
import os
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')) + '/'   # repository root (ORCH: was an absolute local path)
if A.src == 'core10':
    r = json.load(gzip.open(R + 'rounds/R8/cluster_out/M43_CORE10/coresym_L10.json.gz', 'rt'))
    names = r['names']; ix = [names.index(n) for n in use]
    def load(P):
        d = {}
        for mon, c in P:
            assert all(mon[i] == 0 for i in range(len(names)) if i not in ix)
            k = tuple(mon[i] for i in ix); d[k] = d.get(k, 0) + int(Fraction(c))
        return CZ.from_dict({k: v for k, v in d.items() if v})
    F = [load(P) for P in r['stage10']['polys']]
else:
    F = []
    vix = {n: i for i, n in enumerate(use)}
    for line in open(R + 'swarm/M50/runs/elim_sym.core.out'):
        _, st, body = line.split(None, 2)
        d = {}
        for sign, mon in re.findall(r'([+-]?)([^+-]+)', body.strip()):
            c, e = 1, [0] * 8
            for f in mon.split('*'):
                if f.isdigit():
                    c *= int(f)
                else:
                    v, _, ex = f.partition('^'); e[vix[v]] += int(ex) if ex else 1
            e = tuple(e); d[e] = d.get(e, 0) + (-c if sign == '-' else c)
        F.append(CZ.from_dict({k: v for k, v in d.items() if v}))
assert len(F) == 19
sel = []
for part in A.polys.split(','):
    a, _, b = part.partition('-'); sel += list(range(int(a), int(b or a) + 1))
G = [F[i] for i in sel]
out = ['s1v', 's2v', 'nr2', 'nr3', 'ni2', 't']
CN = nmod_mpoly_ctx.get(out, p, 'degrevlex')
gN = CN.gens(); t = gN[5]
def fr(x):
    q = Fraction(x); return CN.constant(q.numerator * pow(q.denominator, -1, p) % p)
(a0, a1), (b0, b1), (c0, c1) = [tuple(s.split(',')) for s in A.line.split(';')]
H = fr(a0) + fr(a1) * t; Gg = fr(b0) + fr(b1) * t; Ss = fr(c0) + fr(c1) * t
w = [int(x) for x in A.w.split(',')]
img = [gN[i] ** w[i] for i in range(5)] + [H, Gg, Ss]
CZp = nmod_mpoly_ctx.get(use, p, 'degrevlex')
def red(f):
    return CZp.from_dict({tuple(m): int(c) % p for m, c in zip(f.monoms(), f.coeffs()) if int(c) % p})
GN = [red(f).compose(*img, ctx=CN) for f in G]
GN = [g for g in GN if not g.is_zero()]
guard = H * Gg * Ss * (fr(8) * H - Gg if A.src == 'm50' else fr(1))
assert not guard.is_zero()
if A.search:
    # weights on the 5 unknowns (parameter t weight 1) on the line polys WITHOUT Kummer (w given must be 1s)
    assert w == [1] * 5
    import numpy as np
    Es = [np.array([list(m) for m in g.monoms()], dtype=np.int64) for g in GN]
    res = []
    for W in itertools.product(range(1, A.search + 1), repeat=5):
        Wv = np.array(list(W) + [1])
        cov = [False] * 5; mx = 0; sm = 0
        for E in Es:
            d = E @ Wv; top = d.max(); mx = max(mx, top); sm += top
            T = E[d == top]
            for j in range(5):
                if (T[:, j] > 0).any():
                    cov[j] = True
        if all(cov):
            res.append((mx, sm, W))
    res.sort()
    print('%d weight vectors cover all unknowns; best:' % len(res))
    for x in res[:10]:
        print(x)
    sys.exit(0)
if A.plant:
    rnd = random.Random(A.plant)
    while True:
        pt = [rnd.randrange(1, p) for _ in range(6)]
        if int(guard(*pt)) != 0:
            break
    GN = [g - CN.constant(int(g(*pt))) for g in GN]
    GN = [g for g in GN if not g.is_zero()]
    print('planted point', pt)
def txt(g):
    s = []
    for m, c in zip(g.monoms(), g.coeffs()):
        mon = '*'.join(('%s^%d' % (v, e) if e > 1 else v) for v, e in zip(out, m) if e)
        s.append('%d' % int(c) + ('*' + mon if mon else ''))
    return '+'.join(s)
gtxt = []
for m, c in zip(guard.monoms(), guard.coeffs()):
    e = m[5]
    gtxt.append('%d*zg' % int(c) + ('*t^%d' % e if e > 1 else ('*t' if e == 1 else '')))
body = [txt(g) for g in GN] + ['+'.join(gtxt) + '+%d' % (p - 1)]
with open(A.out + '.ms', 'w') as fh:
    fh.write('zg,' + ','.join(out) + '\n%d\n' % p + ',\n'.join(body) + '\n')
print('n polys', len(GN), 'terms', sum(len(g) for g in GN), 'max tdeg', max(g.total_degree() for g in GN),
      'guard', guard, '->', A.out + '.ms')
