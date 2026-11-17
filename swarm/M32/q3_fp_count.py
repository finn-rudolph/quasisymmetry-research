"""M32 q3: number of F_p-rational points of the invariant stage-9 system at a rational axis-type second jet (h0,g0,s0)
(5 equations in (s1, nr2, nr3, ni2, ni3) over Q from qad.QAd), for small primes p, by brute force (numpy).
Calibration for gx5 (general exporter at the same second jet, symmetric type: (P,T,u11,u12,u21) = (0,-h,0,h-g/2,2s-h+g/2))."""
import sys, argparse, time, itertools
import numpy as np
from qad import *
ap = argparse.ArgumentParser()
ap.add_argument('--L', type=int, default=9)
ap.add_argument('--h0', default='1'); ap.add_argument('--g0', default='6'); ap.add_argument('--s0', default='1')
ap.add_argument('--primes', default='11,13,17,19,23')
A = ap.parse_args()
E = QAd(A.L, A.h0, A.g0, A.s0)
conds = E.run()
vs = E.used()
idx = [E.ix[v] for v in vs]
polys = []
for st, f in conds:
    f = E.primitive(f)
    terms = [(tuple(m[i] for i in idx), int(c.p), int(c.q)) for m, c in zip(f.monoms(), f.coeffs())]
    polys.append(terms)
print('system: %d equations in %s; terms %s' % (len(polys), vs, [len(t) for t in polys]))
nv = len(vs)
for p in [int(x) for x in A.primes.split(',')]:
    t0 = time.time()
    if any(q % p == 0 for t in polys for (_, _, q) in t):
        print('p = %d: bad prime (denominator)' % p); continue
    maxdeg = max(max(e) for t in polys for (e, _, _) in t)
    # grid over the last nv-1 variables, loop over the first
    grids = np.meshgrid(*[np.arange(p, dtype=np.int64)] * (nv - 1), indexing='ij')
    pw = [[np.ones_like(grids[0])] for _ in range(nv - 1)]
    for k in range(nv - 1):
        for d in range(1, maxdeg + 1):
            pw[k].append(pw[k][-1] * grids[k] % p)
    count = 0; pts = []
    for x0 in range(p):
        x0p = [pow(x0, d, p) for d in range(maxdeg + 1)]
        ok = None
        for t in polys:
            acc = np.zeros_like(grids[0])
            for e, cn, cd in t:
                c = cn % p * pow(cd, -1, p) % p * x0p[e[0]] % p
                if c == 0:
                    continue
                m = pw[0][e[1]]
                for k in range(1, nv - 1):
                    if e[k + 1]:
                        m = m * pw[k][e[k + 1]] % p
                acc = (acc + c * m) % p
            z = (acc == 0)
            ok = z if ok is None else (ok & z)
            if not ok.any():
                break
        if ok.any():
            for pt in np.argwhere(ok):
                pts.append((x0,) + tuple(int(v) for v in pt))
            count += int(ok.sum())
    print('p = %d: %d F_p-rational points %s (%.1fs)' % (p, count, pts[:6], time.time() - t0), flush=True)
