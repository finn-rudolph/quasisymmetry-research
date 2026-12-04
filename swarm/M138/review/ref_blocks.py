"""M138 referee: exact sizes of the two Macaulay blocks of the kappa-homogenised core under an arbitrary weighting,
split by the Z/2 grading that contains kappa (found from the generators), not by kappa's parity.  Compares with the
lane's kappa-even count (sizes_even.py), which equals a block only when every generator is even in kappa.
usage: ref_blocks.py CORE.pkl --w s1v=..,nr2=..,nr3=..,ni2=..,ni3=.. --D a:b"""
import pickle, argparse
ap = argparse.ArgumentParser(); ap.add_argument('core'); ap.add_argument('--w', required=True); ap.add_argument('--D', required=True)
a = ap.parse_args()
C = pickle.load(open(a.core, 'rb')); P, names, params = C['p'], list(C['names']), list(C['params'])
W = dict((kv.split('=')[0], int(kv.split('=')[1])) for kv in a.w.split(','))
w = [W[x] if x not in params else 1 for x in names] + [1]          # last: kappa
H = []
for poly in C['polys']:
    wd = {e: sum(x * y for x, y in zip(e, w)) for e, c in poly.items() if c % P}
    top = max(wd.values()); H.append((top, [tuple(e) + (top - wd[e],) for e in wd]))
# Z/2 gradings: GF(2) null space of exponent differences
n = len(w); rows = []
for top, T in H:
    for e in T[1:]: rows.append([(x - y) & 1 for x, y in zip(e, T[0])])
piv, R = [], []
for r in rows:
    for pc, rr in zip(piv, R):
        if r[pc]: r = [x ^ y for x, y in zip(r, rr)]
    c = next((j for j, x in enumerate(r) if x), None)
    if c is None: continue
    R = [[x ^ y for x, y in zip(rr, r)] if rr[c] else rr for rr in R]; R.append(r); piv.append(c)
basis = []
for f in [j for j in range(n) if j not in piv]:
    v = [0] * n; v[f] = 1
    for pc, rr in zip(piv, R): v[pc] = rr[f]
    basis.append(v)
g = next(v for v in basis if v[-1])                                 # a grading in which kappa is odd
allv = names + ['k']
print('weights %s; grading used (odd variables): %s' % (w, [allv[i] for i in range(n) if g[i]]))
par = [sum(e[i] for i in range(n) if g[i]) % 2 for top, T in H for e in T[:1]]
D0, D1 = map(int, a.D.split(':')); N = D1 + 1
def series(sign):
    s = [1] + [0] * (N - 1)
    for i, wt in enumerate(w):
        eps = -1 if (sign and g[i]) else 1
        for d in range(wt, N): s[d] += eps * s[d - wt]
    return s
A, B = series(False), series(True)
cnt = lambda d, p: (A[d] + (B[d] if p == 0 else -B[d])) // 2 if d >= 0 else 0
for D in range(D0, D1 + 1):
    out = []
    for p in (0, 1):
        c = cnt(D, p); r = sum(cnt(D - top, (p - pj) % 2) for (top, T), pj in zip(H, par) if D >= top)
        out.append('block %d: columns %d, rows %d, min(r,c) x c x 4 B = %.2f TB' % (p, c, r, min(r, c) * c * 4 / 1e12))
    print('D %d: %s' % (D, ' | '.join(out)))
