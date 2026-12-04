"""M138 referee (own code, not the lane's): for a core60 pickle,
(1) kappa-homogenise every generator (weights given; params, kappa weight 1) and check that every homogenised generator
    is even in kappa; list all Z/2 gradings (GF(2) null space of the exponent differences, own linear algebra);
(2) per generator: least parameter degree e_j, and whether the lowest and highest weighted-degree parts are pure
    parameter terms (the lane's 'all unknowns lie over the parameter origin');
(3) exact sizes of the kappa-even Macaulay block by power series: columns = monomials of weighted degree D with even
    kappa exponent; rows = sum over generators of the even multipliers of degree D - top_j.
usage: ref_struct.py CORE.pkl --w name=w,... [--D 36:41]"""
import sys, pickle, argparse
ap = argparse.ArgumentParser(); ap.add_argument('core'); ap.add_argument('--w', required=True); ap.add_argument('--D', default='36:41')
a = ap.parse_args()
C = pickle.load(open(a.core, 'rb'))
P, names, params = C['p'], list(C['names']), list(C['params'])
W = dict((kv.split('=')[0], int(kv.split('=')[1])) for kv in a.w.split(','))
w = [W[x] if x not in params else 1 for x in names]
pi = [i for i, x in enumerate(names) if x in params]
ui = [i for i, x in enumerate(names) if x not in params]
n = len(names)
H = []          # homogenised: exponent tuples over names + kappa
for poly in C['polys']:
    d = {tuple(e): c % P for e, c in poly.items() if c % P}
    wd = {e: sum(x * y for x, y in zip(e, w)) for e in d}
    top = max(wd.values())
    H.append((top, min(wd.values()), {e + (top - wd[e],): c for e, c in d.items()}, wd))
odd_k = [g for g in H if any(e[-1] % 2 for e in g[2])]
print('%s: p %d, %d generators, names %s, params %s, weights %s' % (a.core, P, len(H), names, params, w))
print('(1) generators with an odd kappa power after homogenisation: %d' % len(odd_k))
# Z/2 gradings: vectors c in GF(2)^(n+1) with c . (e - e0) = 0 for all terms of each generator
rows = []
for top, bot, g, wd in H:
    ex = list(g); e0 = ex[0]
    for e in ex[1:]:
        rows.append([(x - y) & 1 for x, y in zip(e, e0)])
# row-reduce over GF(2)
m = n + 1; piv = []; R = []
for r in rows:
    r = r[:]
    for (pc, rr) in zip(piv, R):
        if r[pc]: r = [x ^ y for x, y in zip(r, rr)]
    c = next((j for j, x in enumerate(r) if x), None)
    if c is None: continue
    R = [[x ^ y for x, y in zip(rr, r)] if rr[c] else rr for rr in R]
    R.append(r); piv.append(c)
free = [j for j in range(m) if j not in piv]
basis = []
for f in free:
    v = [0] * m; v[f] = 1
    for pc, rr in zip(piv, R):
        v[pc] = rr[f]
    basis.append(v)
allv = names + ['k']
print('    rank of the parity relations %d of %d variables; Z/2 gradings: dimension %d; basis (odd variables): %s' % (
    len(piv), m, len(basis), [[allv[i] for i in range(m) if v[i]] for v in basis]))
# (2) structure
es, purebot, puretop = [], 0, 0
for top, bot, g, wd in H:
    e = min(sum(ex[i] for i in pi) for ex in wd)
    es.append(e)
    tb = [ex for ex in wd if wd[ex] == bot]; tt = [ex for ex in wd if wd[ex] == top]
    purebot += all(all(ex[i] == 0 for i in ui) for ex in tb)
    puretop += all(all(ex[i] == 0 for i in ui) for ex in tt)
print('(2) least parameter degree per generator: min %d, max %d, list %s' % (min(es), max(es), es))
print('    lowest weighted-degree part purely in the parameters: %d of %d; highest: %d of %d' % (purebot, len(H), puretop, len(H)))
print('    tops %s' % sorted(g[0] for g in H))
# (3) sizes by power series in the weighted degree; kappa restricted to even powers
D0, D1 = map(int, a.D.split(':'))
N = D1 + 1
ser = [1] + [0] * (N - 1)
for wt in w:             # 1/(1 - x^wt)
    for d in range(wt, N):
        ser[d] += ser[d - wt]
ev = [0] * N             # times 1/(1 - x^2) for kappa^2
for d in range(N):
    ev[d] = ser[d] + (ev[d - 2] if d >= 2 else 0)
for D in range(D0, D1 + 1):
    cols = ev[D]
    rws = sum(ev[D - g[0]] for g in H if D >= g[0])
    print('(3) D %d even block: columns %d, rows %d' % (D, cols, rws))
