"""boundary restrictions mod p: D''(0, s), D''(h, 0), top forms; common roots"""
import sys, numpy as np
from flint import nmod_poly
Ds = []
for f in sys.argv[1:]:
    Z = np.load(f); P = int(Z['P']); D = Z['D'].astype(np.int64)
    Ds.append((f.split('/')[-1], P, D))
def facs(p):
    if p.degree() <= 0: return []
    return sorted([(q.degree(), e) for q, e in p.factor()[1]])
out = []
for name, P, D in Ds:
    a0 = nmod_poly(D[0, :].tolist(), P)      # D(0, s)
    b0 = nmod_poly(D[:, 0].tolist(), P)      # D(h, 0)
    tot = max(a + b for a, b in np.argwhere(D != 0))
    top = [int(D[a, tot - a]) if 0 <= tot - a < D.shape[1] and a < D.shape[0] else 0 for a in range(tot + 1)]
    ordh_top = next(i for i, x in enumerate(top) if x)
    t1 = nmod_poly(top[ordh_top:], P)
    print(name, 'D(0,s): deg %d' % a0.degree(), '| D(h,0): deg %d, ord_h %d' % (b0.degree(), next(i for i, x in enumerate(D[:, 0].tolist()) if x)),
          '| top form: degree %d, h-order %d (multiplicity of [0:1:0]), other factors %s' % (tot, ordh_top, facs(t1)[:6]))
    out.append((name, P, a0, b0, t1))
for i in range(len(out)):
    for j in range(i + 1, len(out)):
        n1, P, a1, b1, t1 = out[i]; n2, _, a2, b2, t2 = out[j]
        print('%s & %s: gcd on h=0 (in s) %s; gcd on s=0 (in h) %s; gcd of top forms (minus h-power) %s' % (n1, n2, facs(a1.gcd(a2)), facs(b1.gcd(b2)), facs(t1.gcd(t2))))
